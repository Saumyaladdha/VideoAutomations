# Examiner review, round 1: c12-math-determinants-01 "Three bills, one matrix"

Mathematics, Class 12, Chapter 4 Determinants · teachers' bank, Chapter 4 · Case Based Q2 · 4 marks (1 + 1 + 2) · format `case` · OR path taught: (iii) (a).

Read: `question.json`, `lesson.json`, `script.md`, `plan.md` (marks table), `subjects/maths/guide.md` §2, §3, §7, `pipeline/rules/exam-first.md`, `pipeline/rules/formats.md`, the `adj` figure and `fig_adj.py`, the 360 × 640 test screens.

## 1. The copy as the board shows it at the end

```
[question card: Gautam / Vikram / Ankur bills underlined; "matrix equation of the form AX = B", "Find |A|", "Find A^{−1}" highlighted; (iii)(b) not marked]
write (wrap)  Let the cost of one pen, one bag and one instrument box be ₹ x, ₹ y and ₹ z respectively.     s02
heading       (i)                                                                                      s03
write         According to the given information,                                                      s03
write         5x+3y+z = 160                                                                            s03 (after ask 1)
write         2x+y+3z = 190                                                                            s04
write         x+2y+4z = 250                                                      [½]                   s04
write         In matrix form,                                                                          s04
write         \mat{5,3,1;2,1,3;1,2,4}\mat{x;y;z} = \mat{160;190;250}              [½]                   s04
write         that is, AX = B, where                                                                   s04
write         A = \mat{5,3,1;2,1,3;1,2,4}, X = \mat{x;y;z}, B = \mat{160;190;250}                      s04
heading       (ii)                                                                                     s05
write         |A| = 5(4−6)−3(8−3)+1(4−1)                                         [½]                   s05
write >       = −10−15+3                                                                               s05 (on the answer)
write > green = −22                                                              [½]                   s05 (ask 2)
heading       (iii) (a)                                                                                s06
write         Since |A| = −22 ≠ 0, A^{−1} exists.                                                      s06
write         Cofactors of the elements of A:                                                          s06
write         A_{11} = −2, A_{12} = −5, A_{13} = 3                                                     s06
write (sm)    A_{21} = (−1)^{2+1} \det{3,1;2,4} = −(12−2)                                              s07
write         A_{21} = −10, A_{22} = 19, A_{23} = −7                                                   s07
write         A_{31} = 8, A_{32} = −13, A_{33} = −1                              [1]                   s07
fig           adj (cofactor grid → adj A grid; no marks)                                               s08
write         adj A = \mat{−2,−10,8;−5,19,−13;3,−7,−1}                            [½]                   s08 (ask 3, pick)
write         ∴ A^{−1} = {1/|A|} adj A                                                                 s09
write >       = −{1/22} \mat{−2,−10,8;−5,19,−13;3,−7,−1}                                               s09
write > green = {1/22} \mat{2,10,−8;5,−19,13;−3,7,1}                             [½]                   s09 (ask 4)
```

Marks: (i) ½ + ½ = 1 · (ii) ½ + ½ = 1 · (iii) (a) 1 + ½ + ½ = 2 · **total 4**, matching the bank's 1 + 1 + 2.
Carry-over lines for "Only this part": (ii) carries A; (iii) (a) carries A and the |A| expansion with = −22. Both correct.

## 2. Model answer line → on the copy?

| # | Model answer line | On the copy? | Note |
|---|---|---|---|
| 1 | Let the cost of one pen, one bag and one instrument box be ₹ x, ₹ y and ₹ z respectively. | Yes, word for word (s02) | Before "(i)", as in the model |
| 2 | (i) | Yes, heading | |
| 3 | According to the given information, | Yes | |
| 4 | 5x+3y+z = 160 | Yes | Written after ask 1 |
| 5 | 2x+y+3z = 190 | Yes | |
| 6 | x+2y+4z = 250 | Yes [½] | ½ for the three equations |
| 7 | In matrix form, [A][X] = [B], that is, AX = B, | Yes, split over 3 lines | Same words and order |
| 8–10 | where A = …, X = …, B = … [1] | Yes, on one line | Model has three lines (A / X / B). On one line it fits at 360 × 640 (screen 18), and validate.py only warns about it (three "="). The model's 1 mark for (i) is split ½ on the equations and ½ on the matrix equation, as guide §2 allows. Acceptable |
| 11 | (ii) | Yes, heading | |
| 12 | \|A\| = 5(4−6)−3(8−3)+1(4−1) | Yes [½] | |
| 13 | = −10−15+3 | Yes | indent 1 |
| 14 | = −22 [1] | Yes [½] | |
| 15 | (iii) (a) | Yes, heading | |
| 16 | Since \|A\| = −22 ≠ 0, A^{−1} exists. | Yes, word for word | |
| 17 | Cofactors of the elements of A: | Yes | |
| 18–26 | A_{11} … A_{33} (nine values) | Yes, three per line; one extra `sm` working line for A_{21} | All nine values match. The A_{21} working line is not in the model. It is a correct, unmarked working line, not a side topic, so I keep it (plan §2 gives the reason) |
| 27 | adj A = \mat{−2,−10,8;−5,19,−13;3,−7,−1} | Yes [½] | |
| 28 | ∴ A^{−1} = {1/\|A\|} adj A | Yes | |
| 29 | = −{1/22} \mat{…} | Yes | indent 1 |
| 30 | = {1/22} \mat{2,10,−8;5,−19,13;−3,7,1} [2] | Yes [½] | Final answer, student's (ask 4) |
| — | OR / (iii) (b) A^2 − 5A | Not taught | The guide allows one OR path, and "OR" is never written on the copy. Correct |

Nothing on the copy goes beyond the question. No mark-earning line is missing. The order matches the model.

## 3. Format against the Maths guide

- Part labels are `heading` items "(i)", "(ii)", "(iii) (a)"; "OR" is not written. ✓ (in the data; see the player note below)
- Matrices use `\mat{…}` for A, X, B, adj A and A^{−1}. Determinant bars are used only for the 2 × 2 minor (`\det{3,1;2,4}`) and for \|A\|, so the two are never mixed. ✓ (guide §7.5)
- Fractions are stacked: `{1/|A|}`, `−{1/22}`, `{1/22}`. Real minus signs throughout. Money is written "₹ x" with a space. ✓
- adj A is the transpose of the cofactor grid, the cofactor signs are right, and A^{−1} keeps the sign of \|A\|. ✓ (guide §7.6)
- Exact values: nothing is rounded. ✓
- Chains are indented under the "=" above. Marked lines are under 40 characters (a matrix counts as its widest row). ✓
- "Hence, …" line (guide §7.14): the teachers' model answer has no Hence line in any part, and the copy follows the model. No change (the model answer is the answer of record).

## 4. Numbers recomputed in Python (Fractions)

- \|A\| = 5(4−6) − 3(8−3) + 1(4−1) = −10 − 15 + 3 = −22 ✓ (equal to the row-1 cofactor expansion)
- Cofactors: [[−2, −5, 3], [−10, 19, −7], [8, −13, −1]] ✓. Every minor spoken in s06/s07 is right: 4−6, 8−3, 4−1, 12−2, 20−1, 10−3, 9−1, 15−2, 5−6.
- adj A = [[−2, −10, 8], [−5, 19, −13], [3, −7, −1]] ✓
- 22·A^{−1} = [[2, 10, −8], [5, −19, 13], [−3, 7, 1]] ✓, and A·A^{−1} = I ✓
- End line "A^{−1}B gives the prices": X = (10, 20, 50), and A·X = (160, 190, 250) ✓ (the prices are whole rupees, so the real-life link holds)
- Figure `adj`: the left grid holds the nine cofactors in their places. The right grid has diagonal −2, 19, −1; corners 3 at (3,1) and 8 at (1,3); v21 = −5 at (2,1); the rest are −10 at (1,2), −13 at (2,3), −7 at (3,2). All ✓, and `fig_adj.py` asserts pass.

## 5. Asks against the copy

| Scene | Ask | Right option | Wrong options: real mistakes? | Already on the board? |
|---|---|---|---|---|
| s03 | mcq: which three numbers make row 1 of A | 5, 3, 1 ✓ | 5, 2, 1 (the x column: a row/column mix-up) ✓; 160, 190, 250 (the amounts paid) ✓ | No: the equation is written only on the right answer |
| s05 | tiles: \|A\| | −22 ✓ | 8 (= −10+15+3, the middle sign lost) ✓; −28 (= −10−15−3) ✓; 22 (sign dropped) ✓ | No: "= −10−15+3" is written only on the answer |
| s08 | pick: where −5 (A_{12}) goes in adj A | row 2, col 1 ✓ | row 1, col 2 (no transpose) ✓; row 3, col 2 (only the row moved) ✓ | No: the cell stays empty until the answer |
| s09 | mcq: row 1 after the minus goes inside | 2, 10, −8 ✓ | −2, −10, 8 (sign of \|A\| dropped) ✓; 2, 10, 8 (only negatives flipped) ✓ | No |

The final answer is the student's. Every feedback line ends "phir socho" and names the real mistake.

## 6. Problems

No lesson problem blocks marking. One display issue is in the shared player, not in `lesson.json`:

- **[player] Part labels shown in capitals** (s03, s05, s06; every Maths case lesson). `.slab` in `pipeline/player/player.css:785` has `text-transform:uppercase`, so the heading "(iii) (a)" shows as "(III) (A)" and "(i)" as "(I)" (test/360x640-wrong/29_3-1-s07.png, 18_2-0-s05.png). On a Maths copy, "(III) (A)" is not the bank's label. Fix in the shared player (not for this lesson alone): keep the uppercase for section titles, but render a part `heading` with `text-transform:none`; for example, give the heading's `brk` a class (`.slab.hd{text-transform:none}`). If that is not done now, add it to `pipeline/KNOWN-ISSUES.md`.

Optional, no change needed for marks:
- s04: the A, X, B line has three "=" (validate.py warns). It fits at every size. If the screen reviewer finds it crowded, split it back into the bank's three lines "where A = …", "X = …", "B = …".

Examiner verdict: PASS

Fixes: none in `lesson.json`. One shared-player note above (part labels in capitals), for the orchestrator to fix in the player or log in KNOWN-ISSUES.md.
