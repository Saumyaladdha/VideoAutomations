# Writer notes: c12-math-determinants-01

## 21 Dec 2026, 19:35 (check of ask-review-1.md; no final check yet)

All six fixes of `review/ask-review-1.md` were already in `make_lesson.py` (and `lesson.json` was its exact output):
1. |A| asked first (s04, mcq, 4 options −22 / 8 / −28 / 22, each asserted in Python); the expansion is written after, in s05.
2. Row 1 of adj A asked before the transpose is said or shown (s09: −2, −10, 8 right; −2, −5, 3 copied row; −2, 10, 8 sign dropped).
3. s02 is a build (`cell`): where Vikram's 3 boxes go in A, before "one row a bill" is written; the bills stand side by side, so A is not read off the figure.
4. A23 (s07): no sign row 2 and no shading for A23 before the answer; prompt "Work out the cofactor A_{23} on paper. Tap its value (one of 3)".
5. One build ask (the cell grid).
6. Every minor's products are in the written lines (`cof_line`: A_{21} = −(3×4−1×2) = −(12−2) = −10; s05: = 5(1×4−3×2)−3(2×4−3×1)+1(2×2−1×1)).

Changed now (screen only, no voice): the end Model answer was only the six marked lines. As in the vectors lesson's final check, the teachers' unmarked lines are flagged `"answer": true` (the "Let …" line, the three equations and the matrix-form lines, "= −10−15+3", "Since |A| = −22 ≠ 0 …", "Cofactors of the elements of A:", the nine cofactor lines, "= −{1/22} adj A"), done by a list in `make_lesson.py` that asserts each line is found.

Seen, left: at 360x640 the A23 card covers the A21 and A22 lines (the figure change before the ask makes the board glide up); at 390x844 they are visible. Nothing the ask needs is covered.

## 21 Dec 2026, 19:55 (final check fixes)

- Fix 1: s02 hint now "Pehle Vikram ka bill x, y aur z ki equation me likho." / "First write Vikram's bill as an equation in x, y and z."
- Fix 2: s09 hint now "Adjoint A ki definition yaad karo: cofactors ki matrix se ye kaise banta hai?" / "Recall the definition of adj A: how is it made from the matrix of cofactors?"
- Clips recorded again: s02_hint, s09_hint only. Checked: "one row a bill" and "transpose" now appear only after the answers (the "ans" lines, the s09 copy-row nudge) and in the word card, which the reviewer said to leave.
- 22 Dec 2026, 01:10, tests: voice and speech check passed and the lesson is built, but the screen tests cannot finish on this machine at the moment. The Mac is on battery and sleeps for about 15 minutes at a time (tool calls and test timestamps jump by 15 minutes). Every run stops wherever it was when the machine slept ("did not reach the end"). Other subjects' tests fail the same way. Rerun the three test.js runs when the Mac is awake on power.
