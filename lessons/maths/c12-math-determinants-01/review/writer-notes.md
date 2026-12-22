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

## 22 Dec 2026, 19:50 (teachers' second review: the OR part and marks on the working)

The Maths teacher: "Agar 3rd question ka 'OR' wala solve kiya … solution me uske bare me pucha hi nahi or marks kat lie" and "3(b) choose krne ka koi option nahi dikh rha".

- T4: (iii) (b) "Determine P = A^2 − 5A" is now a part of its own (`"key": "iiib", "alt": "iiia"`, 2 marks), section `sq` (scenes s11, s12), with a carry of A from (i) and Sir's line `p_iiib`. Its copy is the bank's seven lines after "OR", each built from the numbers in `make_lesson.py` and asserted equal to `question.json` model_answer. New figure `sq` (`fig_sq.py`): A × A; row 1 of the first A and column 1 of the second light up only on the answer.
- Ask s11 (tiles, compute): the entry in row 1, column 1 of A^2, worked on paper before any row or column is named, written or lit. Right 32 (25+6+1); wrong 25 (the 5 squared: what an outsider does), 35 (row 1 with row 1), 30 (column 1 with column 1); all asserted.
- T3, marks on the working (½ a line, no line over 1; every part adds up, asserted in the script): (i) x+2y+4z = 250 ½ (the three equations), matrix form ½. (ii) unchanged: expansion ½, −22 ½. (iii) (a) "Since |A| = −22 ≠ 0, A^{−1} exists." ½, the new line "Matrix of cofactors = […]" ½ (s08, one new sentence), adj A ½, A^{−1} ½; the formula line is now unmarked. The nine cofactor workings are now side notes in brackets, so no run of 3+ unmarked working lines leads to a mark (validate C14). (iii) (b) sums ½, A^2 ½, 5A ½, P ½.
- Clips recorded: s08, s11 (+ _ok, _w0, _w2, _w3, _hint), s12, p_iiib. Main path 349 words (~134 s of 210 s); (iii) (b) alone ~41 s.
- Shared faults reported to the coordinator and fixed by them: validate counted the OR part's marks in the question's total; the player offered (iii) (a)'s answer check when only (iii) (b) was chosen.
- Left: in the copy check the ½ for "the three equations" shows as the line "x+2y+4z = 250" only (a marked line has no label of its own in the player).
- Results (after the coordinator's two shared fixes, rebuilt 19:41): validate 0 errors; voice 39/39 clips and speech check pass; tests 390x844, 360x640-wrong, 1280x720 and copy check (6 runs: main and (iii) (b), all/none/half) pass with nothing flagged. `#…@part=iiib` at 360x640 --wrong passes and no longer shows the (iii) (a) check. script.md exported.
