# Ask review 1: c12-math-determinants-01 (4 marks, case: AX = B, |A|, A⁻¹)

State reviewed: `lesson.json` as on disk 21 Dec 2026, 17:26 (rules 2). Reviewer did not write the lesson.

## Every ask

| Scene | Kind | Prompt | Outsider test |
|---|---|---|---|
| s02 | tiles (3) | "Which three numbers make row 1 of A?" | FAIL. Sir has just said and written "one row for each bill", and the bills table shows Gautam 5, 3, 1. The answer is read off the figure. |
| s05 | mcq (3) | "Multiply out and add: the value of \|A\| is" | FAIL. The board shows = 5(−2)−3(5)+1(3). Finishing arithmetic Sir has set up; the sign mistakes behind 8 and −28 are no longer possible because the signs are written. |
| s07 | tiles (3) | "Minor with its sign: the cofactor A_{23} is" | PASS (narrow). The 2 × 2 determinant of the four numbers left needs the chapter. But the figure has already struck out row 2 and column 3, and the sign grid shows "−" for that place (Sir also says "minus, plus, minus"), so the sign, the point of this ask, is read off the board. |
| s09 | pick (3 cells of the adj A grid) | "Where does −5 (A_{12}) go in adj A?" | FAIL. "adj A : transpose of the cofactor matrix" is written, Sir says rows become columns, and the corner pair 3 and 8 has just been moved as an example. The same move on the next entry, with one of the three cells being "not moved". |

Checks (Python): |A| = −22; the nine cofactors, adj A and A⁻¹ = {1/22}[2,10,−8; 5,−19,13; −3,7,1] are as keyed and as in the teachers' answer; A·A⁻¹ = I. Wrong options: 8 (middle term taken +), −28 (last term taken −), A₂₃ = 7 (sign missed), −13 (that is A₃₂) are real mistakes. Marks 1 + 1 + 2 are on the board. Praise, nudges and sentences are inside the limits.

## Fixes

1. s05 (fails): ask for |A| before the expansion is written. Board: A and "expanding along R₁" only. Prompt: "Expand |A| along R₁ on paper, then tap its value (one of 4)." Options: −22 (right); 8 (middle term taken +); −28 (last term taken −); 22 (each 2 × 2 worked as bc − ad). Sir writes the lines of s04 and s05 after the answer, as the proof.
2. s09 (fails): ask before "rows become columns" is said, written or shown. Either the nine-cell empty grid (kind `cell`, name "adj A =", no entry placed): "Tap the cell of adj A where −5 (A₁₂) goes"; or tiles "Row 1 of adj A is": −2, −10, 8 (right); −2, −5, 3 (cofactors copied, transpose forgotten); −2, 10, 8 (minors, signs dropped). The corner demonstration comes after the answer.
3. s02 (fails): ask before Sir says "one row for each bill" and before the bills table is shown. "Which matrix is A in AX = B? Tap one of the 3": [5,3,1; 2,1,3; 1,2,4] (right); [5,2,1; 3,1,2; 1,3,4] (one row for each item: the transpose); the 3 × 4 grid with 160, 190, 250 as a fourth column (B put inside A). Sir then proves it: row 1 times X gives 5x + 3y + z.
4. s07 (the sign is given away): do not show row 2 of the sign grid or the strike-out for A₂₃ before the answer, and drop "Row 2 ke signs: minus, plus, minus" (Sir can give the sign with each cofactor, as he does for A₂₁). Prompt in plain words: "Work out the cofactor A₂₃ on paper. Tap its value (one of 3)."
5. All four asks are "tap one of three". After fixes 1 to 3 at least one must be a build or a mark (the `cell` grid in fix 2 does this).
6. s04 and s06 to s08, board: the products inside each minor (1×4, 3×2, 3×4, 1×2, …) are only in the figure label, which is swapped away. Keep them in the written line, for example `A_{21} = −(3×4 − 1×2) = −(12−2) = −10` (teacher: every step written).

Verdict: FIX
