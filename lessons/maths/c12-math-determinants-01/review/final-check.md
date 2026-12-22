# Final check: c12-math-determinants-01 (2026-12-21, first final check)

Reviewer: fresh agent; did not write or review this lesson before. State checked: `lesson.json` 19:28, `script.md` 19:33, screenshots 19:30 to 19:32 (taken after the last change to `lesson.json`, so they show the current lesson).

## C. The numbers

- `validate.py`: **PASS, 0 errors, 12 warnings**. 9 are "three or more = on one line" on the cofactor lines, written that way so every product Sir says is on the board. 3 are C8 line counts (11 / 7 / 19 lines for 1 / 1 / 2 marks), which follow from the teacher's "write every step".
- Budget (validate.json): main-path voice 137 s of 210 s; 4 asks (3 or 4 allowed); first ask at 19 s; longest talk 43 s; choose-one 2 of 4 (ceil(4/3) = 2 allowed).
- `test/360x640-wrong`, `test/1280x720`, `test/390x844` report.json: finished true; errors, overflow, hidden, sizeChanges, figure, figureNotes, tapWarnings and figcut all empty. Every ask found and answered; at 360x640 a wrong answer was tried first on each ask.
- Python check:
  - |A| = −22.
  - Minors [[−2, 5, 3], [10, 19, 7], [8, 13, −1]].
  - Cofactors [[−2, −5, 3], [−10, 19, −7], [8, −13, −1]].
  - adj A = [[−2, −10, 8], [−5, 19, −13], [3, −7, −1]].
  - 22·A⁻¹ = [[2, 10, −8], [5, −19, 13], [−3, 7, 1]], and A·A⁻¹ = I.
  - Prices come out as 10, 20, 50, a sanity check.
  - Each written line matches: 5(1×4−3×2)−3(2×4−3×1)+1(2×2−1×1) = −22, and the products in every cofactor line agree.
  - Every distractor comes from the mistake it is said to come from:
    - s04: 8 is the middle term taken +; −28 is the last term taken −; 22 is each minor worked as bc − ad.
    - s07: 7 is the minor with no sign; −13 is A₃₂.
    - s09: −2, −5, 3 is the cofactors' row 1; −2, 10, 8 is the minors of column 1.
  - All match the teachers' model answer in `question.json`.

## A. The asks

| Scene | Kind | On the board / said before the ask opens | Verdict | Why |
|---|---|---|---|---|
| s02 | cell (9 cells of A) | Bills figure (the three bills side by side, so the figure's layout gives the transpose); "Let the cost … ₹ x, ₹ y and ₹ z"; "(i)"; "(to find : A, X and B, with AX = B)". Sir: "The three bills will make one matrix equation: AX = B." | **fail (hint)** | The ask itself is fine: an outsider is split between (2,3) and the figure's (3,2), and the chapter decides. It earns the (i) mark. But the idle hint "The row tells whose bill; the column tells x, y or z" states the whole rule the ask tests, which leaves only reading Vikram → row 2, box → column 3. A hint hands over the answer (brief A2). |
| s04 | mcq (4) | "(ii)", figure of the determinant \|A\| only, A from part (i). No expansion, no signs. | pass | Asked before any working. An outsider cannot expand a 3 × 3 determinant. Every wrong option is a computed real mistake. The hint gives the method (delete the row and column of 5), not the value. |
| s07 | tiles (3) | A₁₁ to A₂₂ lines with their products; the sign grid shows row 1 only; (A_ij = (−1)^{i+j} M_ij). No strike-out for A₂₃. | pass | The student must find the minor (10 − 3) and apply the sign. 7 and −13 are real mistakes. The hint "Delete row 2 and column 3; then put the sign" is the method; the minor and the sign are still the student's work. |
| s09 | mcq (3) | Nine cofactor lines; figure: cofactor grid and an empty adj A grid. Nothing about the transpose has been said or written. | **fail (hint)** | The ask is right and earns the adj A mark: the trap "−2, −5, 3" is the guide's named trap "adj A not transposed". But the idle hint "adj A is the transpose of the matrix of cofactors" is the one fact the ask tests, which leaves only reading off column 1. A hint hands over the answer. |

Wording:
- Every prompt can be understood without hearing Sir.
- Praise is a word plus the reason in every case (13 words at most).
- Every nudge is 12 to 16 words and ends "phir socho".
- Sir's sentences are at most 16 words, with everyday English words and the book's terms.
- The screen is all English.

Earlier `review/ask-review-1.md`: all six fixes were applied, and I checked each one in `lesson.json`:
1. |A| is asked before the expansion.
2. Row 1 of adj A is asked before the transpose is said.
3. s02 is a cell build asked before "one row a bill".
4. There is no sign row 2 or strike-out before the A₂₃ answer, and the prompt is plain.
5. There is one build ask.
6. Every minor's products are in the written lines.

Teacher's complaint:
- Every calculation Sir says is a written line in the same scene: "1 into 4 minus 3 into 2", "12 minus 2", "20 minus 1", the "10 minus 3" in the s07 praise (the A₂₃ line), "minus 10, minus 15, plus 3", "−1 into every entry".
- The end Model answer holds the teachers' whole path (iii)(a) solution: the "Let" line, the three equations, the matrix form, A, X, B, the \|A\| chain, "Since \|A\| ≠ 0", all nine cofactors, adj A, and A⁻¹ with both lines. I checked this in `lesson.json` (`answer: true` plus the marked lines) and on `1280x720/28_end.png`, `360x640-wrong/40_end.png` and `390x844/27_end.png`. No end line is cut at the right edge.

## B. Screens

I looked at all four 360x640-wrong sheets and all three 1280x720 sheets. I opened these singly: `360x640-wrong/02_1-0-ask.png`, `22_3-1-s07.png`, `23_3-1-ask.png`, `39_5-0-end.png`, `40_end.png`; `1280x720/03_ask-s02.png`, `18_ask-s07.png`, `23_ask-s09.png`, `28_end.png`; `390x844/17_ask-s07.png` and `sheet2.png`.

No fault that blocks the lesson:
- No stamp sits over numbers, and no label sits on a line.
- All options are fully visible at every size.
- Only the cells and options look tappable.
- The figures are clean textbook grids: bills, a sign grid, A, the cofactor and adj A grids.
- The question data stay visible in the bills figure when s02 opens.
- There is no "draft" tag and no Devanagari.

Polish. None of these misleads a student; they are not required for PASS.
- `360x640-wrong/23_3-1-ask.png`, `24_ask-s07.png`, `1280x720/18_ask-s07.png`: when the A₂₃ card opens, the board does not glide to the newest lines. A₂₁ and A₂₂ (at 1280x720 also A₁₃) sit under the card, and a half line peeks at the card's top edge. At 390x844 (`17_ask-s07.png`) they are visible. The ask needs only A, which the figure shows. The writer saw this and left it.
- `360x640-wrong/39_5-0-end.png`: the shared player's "Earlier boards · 6" pill sits over "adj A" of the top line while the board glides at the end. This is a player issue (KNOWN-ISSUES), not this lesson.
- `1280x720/28_end.png`: the end card leaves about 100 px empty under "Watch the lesson again". This is the shared player.
- s07 praise clip `s07_ok` is 6.6 s, a little over R8's 6 s; validate's slack allows it.
- s02 card: R4 asks for the count of choices. "Tap the cell of A where this 3 goes" could end "(one of 9 cells)". Optional, no voice change.
- s09: option "−2, 10, 8" (minors, sign dropped) is a weak distractor, since the signed cofactors are on the board. It is still a real mistake. Keep it.
- The word card "adjoint (adj A)" under the Aa button says "its rows are written as columns". It is one tap away during s09, but it is never pushed to the student. Leave it, for R11.

## Fixes

1. **s02 hint (required).**
   - Replace the `hint` of the s02 ask with:
     - hi: "Pehle Vikram ka bill x, y aur z ki equation me likho."
     - en: "First write Vikram's bill as an equation in x, y and z."
   - Record again only `s02_hint` (`voice.py c12-math-determinants-01 --only s02_hint --force --batch 1`).
   - The ask, the prompt, the two nudges and the praise stay as they are.
2. **s09 hint (required).**
   - Replace the `hint` of the s09 ask with:
     - hi: "Adjoint A ki definition yaad karo: cofactors ki matrix se ye kaise banta hai?"
     - en: "Recall the definition of adj A: how is it made from the matrix of cofactors?"
   - Record again only `s09_hint` (`--only s09_hint --force --batch 1`).
   - The options, nudges and praise stay as they are.

After both fixes:
- Run validate, build and the three screen tests.
- Check that no hint, prompt or status line states "one row a bill" or "transpose" before the s02 and s09 answers.
- A fresh agent then re-checks the lesson.

Verdict: FIX
