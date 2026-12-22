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

## Re-check after the fixes

Reviewer: a new fresh agent (did not write this lesson, did not make the first final check). State checked: `lesson.json` 21 Dec 22:06, `index.html` and the voice clips `s02_hint`, `s09_hint` 22:28, screenshots of all three sizes 22 Dec 11:09 to 11:12, so they were taken after the last change and show the current lesson. (The writer's note that the tests could not finish is out of date: all three runs finished on 22 Dec.)

### The numbers
- `validate.py`: PASS, 0 errors, 12 warnings (the same 9 "three or more =" on the cofactor lines and 3 C8 line counts as before; they follow from "write every step").
- `test/360x640-wrong`, `test/1280x720`, `test/390x844` `report.json`: finished true; errors, overflow, hidden, sizeChanges, figure, figureNotes, tapWarnings, figcut all empty; every ask found; at 360x640 a wrong answer was tapped first on each of the 4 asks.
- Speech check 0 wrong. `s02_hint` 12 words, 3.23 words/s; `s09_hint` 14 words, 3.02 words/s.
- Python, again from A = [[5,3,1],[2,1,3],[1,2,4]]:
  - |A| = −22.
  - Cofactors [[−2,−5,3],[−10,19,−7],[8,−13,−1]], adj A = [[−2,−10,8],[−5,19,−13],[3,−7,−1]].
  - 22·A⁻¹ = [[2,10,−8],[5,−19,13],[−3,7,1]], A·A⁻¹ = I, prices 10, 20, 50.
  - All nine written cofactor lines agree term by term.
  - The distractors are right: s04 gives 8 (middle term +), −28 (last term −) and 22 (each minor as bc − ad). s07 gives 7 (no sign) and −13 (A₃₂). s09 gives −2, −5, 3 (row 1 of the cofactors) and −2, 10, 8 (minors of column 1).
  - s02: A[2][3] = 3, and the nudged cells hold (3,2) = 2 and (1,3) = 1.
  - Everything matches the teachers' model answer in `question.json`.

### The two fixes
1. **s02 hint: applied, and it passes.** The new hint is "First write Vikram's bill as an equation in x, y and z." That is the first line of the model method. It does not say that a bill is a row of A or that the unknowns are its columns. Between (2,3) and the figure's (3,2), the student still has to know how the coefficient matrix is laid out.
2. **s09 hint: applied, and it passes.** The new hint is "Recall the definition of adj A: how is it made from the matrix of cofactors?" It asks for the definition without giving it. The word "transpose" appears only after the answer: in the ans line, in the green status, in the copy-row nudge, and in the end Remember.

Nothing that states the rule comes before either answer. I checked the hook, the intro, Sir's lines, the prompts, the status lines, the figures (data-p groups `hc1`, `r1`, `sr2`, `h23`, `x23` only at "ans"), and the remember list, which the player shows only at the end.

### The asks (judged again from the start)

| Scene | Kind | On the board / said before the ask opens | Verdict | Why |
|---|---|---|---|---|
| s02 | cell (9 cells) | The bills figure side by side with "1 pen = ₹ x" and so on; "(i)"; "(to find : A, X and B, with AX = B)". Sir: "The three bills will make one matrix equation: AX = B." | pass | An outsider is split between (2,3) and the figure's own (3,2), so the chapter's layout of A decides. This is the (i) mark. The hint is now the method, not the rule. The nudges come only after a wrong tap. |
| s04 | mcq (4) | "(ii)", the figure of \|A\| alone, with no signs and no shading. | pass | No working is shown, and an outsider cannot expand a 3 × 3. All three wrong values are computed real mistakes. The hint gives the method (the minor of 5), not a value. |
| s07 | tiles (3) | A₁₁ to A₂₂ with their products; the sign grid with row 1 only; the A_ij formula. No shading for A₂₃. | pass | The student finds the minor (10 − 3) and its sign. 7 and −13 are real mistakes. The hint is the method. |
| s09 | mcq (3) | The cofactor grid and an empty adj A grid. Nothing about the transpose is said or written. | pass | Row against column of the cofactors is the guide's named trap, and the chapter decides it. The hint no longer states the fact. |

Wording:
- Every prompt can be understood without Sir.
- Praise is at most 13 words, a word and the reason.
- Nudges are 12 to 18 words and all end "phir socho" / "think again".
- The hints are 11 and 15 words.
- The screen is English, with no Devanagari.

Every calculation Sir says is a written line in the same scene. The end shows the whole (iii)(a) model answer, `answer: true` plus the marked lines: the "Let" line, the three equations, AX = B with A, X and B, the \|A\| chain, "Since \|A\| ≠ 0", all nine cofactors, adj A and A⁻¹ with both lines.

### Screens
I looked at all four `360x640-wrong` sheets, all three `1280x720` sheets, and `390x844/sheet1.png`. I opened these singly: `360x640-wrong/02_1-0-ask.png`, `23_ask-s07.png`, `30_4-0-ask.png`, `38_5-0-end.png`, `39_end.png`; `1280x720/21_4-0-ask.png`, `26_5-0-end.png`, `27_end.png`; `390x844/27_end.png`.

I found no fault that blocks the lesson:
- No stamp sits on numbers.
- All options are fully visible.
- Only the cells, options and tiles look tappable.
- The bills stay visible when s02 opens.
- No end line is cut at the right edge.
- There is no draft tag.

Polish. None of it misleads a student, and none of it is required.
- `360x640-wrong/23_ask-s07.png`: the A₂₃ card covers the A₂₁ and A₂₂ lines, and half of the A₁₂ line peeks at the card's top edge. At 390x844 (`17_ask-s07.png`) they are visible. The ask needs only A and the formula, which are both shown.
- `360x640-wrong/38_5-0-end.png` and `1280x720/26_5-0-end.png`: while the board glides at the end, the "Earlier boards · 6" pill touches "adj A" of the top line and the last letter of "THE INVERSE". This is a shared-player issue already in `pipeline/KNOWN-ISSUES.md`.
- s02 card: it could end "(one of 9 cells)" for R4. The cell grid makes the choice obvious, and the C4 test raised no warning.
- s09: the option "−2, 10, 8" is the weakest distractor, because the signed cofactors are on the board. It is still a real mistake, so keep it.
- The word card "adjoint (adj A)", one tap away under Aa, gives the book's definition (R11). The new hint "Recall the definition" may send a student there. That is learning the definition, and the student still has to apply it. Leave it.

### Fixes
None.

Verdict: PASS

## Final check, 22 December 2026 (after the teachers' second review)

Reviewer: a fresh agent. I did not write this lesson and did not make either earlier check.

What changed since the last PASS, as the writer describes it:
- (iii) (b) "Determine P = A² − 5A" is now a part of its own, the OR of (iii) (a): key `iiib`, `alt` `iiia`, section `sq`, scenes s11 (a tiles ask) and s12 (the exam copy), new figure `fig_sq`.
- The marks of (i) and (iii) (a) are spread over the working, ½ a line. The nine cofactor lines are now bracketed side notes, followed by a marked "Matrix of cofactors" line. The A⁻¹ formula line no longer carries a mark.
- One sentence in s08 changed.
- A `check_text` on the (i) line makes the copy check show "The three equations: …".

The Maths teacher's three remarks of 22 Dec were: the OR part was not asked about in the check and marks were cut; there was no option to choose 3(b); and full marks were given for the first and last step only.

State checked:
- `lesson.json`, `make_lesson.py` and `index.html` are from 19:51:40. `pipeline/player/runtime.js` is from 19:51:30; it now gives a "= …" line in the copy check the left side of the line above.
- These screenshots were taken after that build: `test/390x844` (19:52 to 19:53), `test/360x640-wrong` (19:53 to 19:54) and `test/copy-check` (19:55 to 19:57). The coordinator's queue re-ran them while I worked, and I judged the fresh ones.
- These were taken before that build: `test/1280x720` (19:44 to 19:45), the writer's (iii) (b) run `scratchpad/det01-iiib-360/` (19:48 to 19:49) and the chooser shots `scratchpad/det01-q/` (19:40). The 19:51 change touched only the copy check (the `check_text` and the player's left-side rule), so these screens still show the current lesson run.

### The numbers
- `validate.py`: PASS, 0 errors, 15 warnings.
  - 9 warnings are the old "three or more =" on the cofactor lines.
  - 3 are false "number and unit" warnings on "5A" and "A^2 − 5A".
  - 3 are C8 line counts.
- Budget (main run): voice 141 s of 210 s. 4 asks, with 3 or 4 allowed. The first ask comes at 19 s and the longest talk is 43 s. Choose-one asks are 2 of 4. `alt_parts` is `iiib`, so the budget counts the main run only, as T4 says.
- `report.json` for 360x640-wrong, 390x844, 1280x720 and the writer's (iii) (b) run at 360x640 --wrong:
  - finished is true.
  - errors, overflow, hidden, sizeChanges, figure, figureNotes, tapWarnings and figcut are all empty.
  - Every ask was found. At 360 a wrong answer was tapped first on every ask, including s11 (25 first).
- `test/copy-check/report.json`: finished, with no errors. All six runs scored as expected: main all 4, none 0, half 4; iiib all 4, none 0, half 4. "half 4" means no half was offered anywhere. The report is clean, but see screen fault 1: the test does not read what a line says.
- Python, from A = [[5,3,1],[2,1,3],[1,2,4]]:
  - |A| = −22.
  - Cofactors [[−2,−5,3],[−10,19,−7],[8,−13,−1]]. All nine bracketed lines agree product by product, for example A₃₂ = −(5×3−1×2) = −(15−2) = −13.
  - adj A = [[−2,−10,8],[−5,19,−13],[3,−7,−1]].
  - 22·A⁻¹ = [[2,10,−8],[5,−19,13],[−3,7,1]], and A·A⁻¹ = I.
  - A² = [[32,20,18],[15,13,17],[13,13,23]]. The sums line is [25+6+1, 15+3+2, 5+9+4; 10+2+3, 6+1+6, 2+3+12; 5+4+4, 3+2+8, 1+6+16], entry by entry.
  - 5A = [[25,15,5],[10,5,15],[5,10,20]].
  - The difference line is [32−25, 20−15, 18−5; 15−10, 13−5, 17−15; 13−5, 13−10, 23−20].
  - P = [[7,5,13],[5,8,2],[8,3,3]].
  - The s11 answer note is 5×5+3×2+1×1 = 25+6+1 = 32.
  - Every line matches the teachers' model answer in `question.json`.
- s11 distractors:
  - 25 is a₁₁² (A squared entry by entry).
  - 35 is row 1 · row 1 = 25+9+1.
  - 30 is column 1 · column 1 = 25+4+1.

### The asks
s02, s04, s07 and s09 are unchanged since the PASS: the same prompts, options, hints and nudges. I judged them again from what is on the board.

| Scene | Kind | On the board / said before the ask opens | Verdict | Why |
|---|---|---|---|---|
| s02 | cell (9 cells) | The bills side by side; "(i)"; "(to find : A, X and B, with AX = B)". Sir: "The three bills will make one matrix equation: AX = B." | pass | An outsider is split between (2,3) and the figure's own (3,2), so the layout of A decides. This earns the (i) mark. The hint is the method. |
| s04 | mcq (4) | "(ii)" and the figure of \|A\| alone. | pass | Asked before any expansion. 8, −28 and 22 are computed sign mistakes. |
| s07 | tiles (3) | A₁₁ to A₂₂ as bracketed lines; the sign grid shows row 1 only. | pass | The student finds the minor 10 − 3 and its sign. 7 and −13 are real mistakes. |
| s09 | mcq (3) | The cofactor grid, an empty adj A grid, and now also the "Matrix of cofactors = […]" line from s08. Nothing says or shows the transpose. | pass | The new line only repeats the cofactor grid the figure already shows. Row against column of the cofactors is still the student's decision. |
| s11 | tiles (4) | Figure: A × A, with no row or column lit. "(iii) (b)", "(to find : P = A² − 5A)", "A² = [A][A]". Sir: "A² means A times A: the product of two matrices." Hint: "what do you take from the first A, and what from the second?" | pass | Nothing on the board or in Sir's words gives 32: row 1, column 1 and the sum light up and are written only on "ans". An outsider squares the 5 and taps 25, which is a listed trap with its own nudge. 32 needs row-by-column multiplication, which is the step that earns the sums ½ and A² ½. 25 (entry-wise square) and 35 (row × row) are classic mistakes. 30 (column × column) is the weakest but is still a real, computed mistake. |

Wording:
- The s11 prompt "Work out A^2, row 1, column 1, on paper. Tap its value (one of 4)" can be understood without Sir.
- Praise: "Right! Row 1 into column 1: 25 + 6 + 1, that is 32." That is 13 words, and the sum is written on the board in the same scene (R9).
- Nudges are 14 to 16 words, and each ends "phir socho".
- The new s08 sentence "Ab nau cofactors unki position par ek matrix me likho" is fine.
- The screen is all English.

`review/ask-review-1.md`: all six fixes are still in place, and nothing in s02 to s09 changed.

### The marks split (T3) and the bracketed cofactors
- **(i):** the three equations ½, the matrix form ½. **(ii):** the expansion ½, −22 ½. **(iii) (b):** the sums ½, A² ½, 5A ½, P ½.
  - These are the usual CBSE steps. A² gets 1 in total, as in the board schemes.
  - No line carries more than 1, and each part adds up: 1, 1, 2, 2.
- **(iii) (a):** "Since |A| ≠ 0, A⁻¹ exists" ½, the matrix of cofactors ½, adj A ½, A⁻¹ ½.
  - A Maths teacher would accept this. The existence statement is a standard ½. Cofactors ½ plus adj A ½ equals the usual "correct adj A: 1".
  - Dropping the mark on the formula line is normal when the answer line shows it was used.
  - A strict teacher might move the existence ½ onto the cofactors. The check's own note "Marks split is a sample" covers that difference.
- **The bracketed cofactor lines:**
  - They are honest working. All nine are written in full on the board and in the end model answer.
  - Brackets are this lesson's convention for side working, as in "(expanding along R₁ …)" and "(∵ |A| = −22)".
  - Their share of the marks really is carried by the marked "Matrix of cofactors" line that collects them.
- **What is not honest yet is how the copy check shows that line** (fix 2).
  - The teachers' own model answer lists A₁₁ = −2, …, A₃₃ = −1 and has no "Matrix of cofactors" line.
  - A student who wrote that model answer word for word is asked "Did you write this? Matrix of cofactors = […]". They will tap "No" and lose a ½ that an examiner gives.
  - That is the teachers' "marks kat lie" again. The (i) line got a `check_text` for exactly this reason, and this line needs one too.

### Point 9: the copy check (R13)
- **OR chooser:** `copy-check/00_or-question.png` first asks "(iii) had an OR. Which one did you solve?", with "(iii) (a) The inverse by the adjoint" and "(iii) (b) P = A² − 5A". The iiib run then checks (i), (ii) and (iii) (b): 8 lines, 4 marks (`19_iiib-all-end.png`).
- **Parts menu:** it offers "(iii) (b) 2 m OR", and choosing it gives "Solve (iii) (b)" (`det01-q/q_360_top.png`, `q_360_chose_iiib.png`, `q_1280_top.png`).
- **The whole case:** the question card holds the whole case with every part, (iii) (b) included (T5).
- **Line choices:** every line offers only "Yes, I wrote it" and "No, or it is wrong". There is no half, and there is no MCQ in this question (T1, T2).
- **Line 1** now reads "The three equations: 5x+3y+z = 160, 2x+y+3z = 190, x+2y+4z = 250" (`01_line-1-line.png`). The `check_text` works.
- **Line 4** now reads "|A| = −22", because the player's new left-side rule gives it the left side of the line above.

### Screens
Opened singly:
- `copy-check/00`, `01`, `08`, `19` (fresh run) and the older `05`, `06`, `15`, `18`, `09`.
- `1280x720/06_1-1-s03.png`, `20_3-2-s08.png`.
- `390x844/27_end.png`, `28_end-answer.png`.
- `det01-iiib-360/29_ask-s11.png`, `36_6-1-end.png`.
- `det01-q/end_answer_iiib.png`, `q_360_top.png`, `q_360_chose_iiib.png`, `q_1280_top.png`.

Contact sheets looked at: all of `360x640-wrong` (sheets 0 to 3), `1280x720` (0 to 2), `390x844` (1 and 2) and `det01-iiib-360` (2 and 3).

Faults:
1. **`copy-check/08_line-8-line.png` (fresh run, 19:56): the A⁻¹ line reads "(∵ |A| = 1/22 [2 10 −8; 5 −19 13; −3 7 1]".**
   - It is the same in the line list of `01_line-1-line.png` and `09_main-all-end.png`.
   - It states that |A| equals a matrix, and it opens a bracket it never closes. Every Maths teacher who opens the check sees wrong maths on the last, answer line.
   - Cause: the player's new rule (runtime.js `copySteps`, `lhsOf`) takes the left side from the last line with "=". In s10 that line is the side note "(∵ |A| = −22)", which comes just before "= {1/22} […]".
   - The test reports nothing, because it does not read the text.
   - I reproduced it in Python from `lesson.json`: the iiib lines get "|A| = −22" and "∴ P = […]", which are right, and only this line is wrong.
2. **`copy-check/06_line-6-line.png`: "Matrix of cofactors = […]" does not say that the nine cofactors written as a list count.** See the marks section above.

Polish (not required on its own):
- `copy-check/15_iiib-line-5.png`, `16_iiib-line-6.png` and the list in `19_iiib-all-end.png` read "= [25+6+1 …]" and "= [32 20 18; …]" with no "A² =".
  - The s11 answer note "(R₁ × C₁ : …)" has no short left side, so it clears the remembered one.
  - The list order makes the meaning clear.
- The (iii) (b)-only run ends with "Remember: in adj A the columns of cofactors become rows" and the card "Write first: |A| ≠ 0, so A⁻¹ exists" (`det01-iiib-360/36_6-1-end.png`, `37_end.png`). This is known and logged in `pipeline/KNOWN-ISSUES.md` ("An OR-only run ends with the main part's closing points"), so it is not this lesson's fault. The end model answer of that run is right and complete: (i), (ii), (iii) (b) and P, 4 of 4 (`det01-q/end_answer_iiib.png`).
- The (iii) (b) board is clean at 360. The A × A figure is a plain textbook product with no clip-art. Row 1 and column 1 light up only after the answer. The sums, A², 5A and P lines fit with their marks (`det01-iiib-360/sheet2.png`, `sheet3.png`).
- The main run end at 390x844 (`27_end.png`, `28_end-answer.png`) is the whole (iii) (a) model answer. "Matrix of cofactors =" wraps above its matrix, and nothing is cut at the right edge.
- Earlier polish still stands and is the shared player's: the "Earlier boards" pill touches the top line while the end board glides (`360x640-wrong/38_5-0-end.png`), and at 360 the A₂₃ card covers A₂₁ and A₂₂.
- There is no draft tag and no Devanagari anywhere.

### Fixes
1. **s10 A⁻¹ line: give it its own check text (required).**
   - In `make_lesson.py`, on the board item `"= {1/22} \\mat{2,10,−8;5,−19,13;−3,7,1}"` (mark ½, s10), add `"check_text": "A^{−1} = {1/22} \\mat{2,10,−8;5,−19,13;−3,7,1}"`.
   - The copy check's line 8 must then read "A⁻¹ = 1/22 [2 10 −8; 5 −19 13; −3 7 1]".
   - No voice change.
   - For the coordinator ([player], shared, not this lesson's to edit): `lhsOf` in `pipeline/player/runtime.js` should skip side notes, that is, lines whose text starts with "(", so that "(∵ |A| = −22)" or "(to find : P = …)" never becomes a left side. Any lesson with a "(∵ … = …)" note before a marked "= …" line shows the same wrong line. Add it to `pipeline/KNOWN-ISSUES.md` until it is fixed.
2. **s08 "Matrix of cofactors" line: let the check accept the teachers' list form (required).**
   - On the board item `"Matrix of cofactors = \\mat{−2,−5,3;−10,19,−7;8,−13,−1}"` (mark ½, s08), add `"check_text": "The nine cofactors (as a list or as one matrix): A_{11} = −2, A_{12} = −5, A_{13} = 3, A_{21} = −10, A_{22} = 19, A_{23} = −7, A_{31} = 8, A_{32} = −13, A_{33} = −1"`.
   - The board and the voice stay as they are.
3. **(iii) (b) sums and A² lines: name A² in the check (recommended, same pass).**
   - On `"= \\mat{25+6+1,15+3+2,5+9+4;10+2+3,6+1+6,2+3+12;5+4+4,3+2+8,1+6+16}"` (s12), add `"check_text": "A^2 = \\mat{25+6+1,15+3+2,5+9+4;10+2+3,6+1+6,2+3+12;5+4+4,3+2+8,1+6+16}"`.
   - On `"= \\mat{32,20,18;15,13,17;13,13,23}"` (s12), add `"check_text": "A^2 = \\mat{32,20,18;15,13,17;13,13,23}"`.

After the fixes:
- Run `validate.py` and `build.py`, then `copycheck.js` only. No clip changes, and the lesson run screens are unaffected.
- Open `copy-check/06`, `08`, `15` and `16` and confirm the four texts above.
- A fresh agent then re-checks the lesson.

Verdict: FIX

## Final check, 22 December 2026 (re-check after the copy-check fixes)

Reviewer: a fresh agent. I did not write this lesson and did not make any earlier check of it.

What I was asked to check: the three items of the last FIX, and the new OR runs of (iii) (b).

### State
- `lesson.json` 20:01:31, `index.html` 20:01:44. `pipeline/player/runtime.js` 19:58:48, so the page was built after the player change. The built page holds the new left-side rule (it skips lines that start with "(" or "=", and strips a leading ∴ or ∵).
- No player file changed after 20:01.
- `make_lesson.py` line 430 (the s08 MCOF line) now has `"check_text": "The nine cofactors (as a list or as one matrix): A_{11} = −2, … A_{33} = −1"`. It is in `lesson.json` too.
- Every `report.json` is newer than `index.html`: 390x844 20:02, 360x640-wrong 20:04, 1280x720 20:05, copy-check 20:06, 360x640-or-iiib 21:14, 1280x720-or-iiib 21:15.

### The numbers
- `validate.py`: PASS, 0 errors, 15 warnings. These are the same 15 as before: 9 "three or more =" on the bracketed cofactor lines, 3 false "number and unit" warnings on 5A and A², and 3 C8 line counts.
- Python, from A = [[5,3,1],[2,1,3],[1,2,4]]:
  - |A| = −22.
  - A₁₁ = −2, A₁₂ = −5, A₁₃ = 3, A₂₁ = −10, A₂₂ = 19, A₂₃ = −7, A₃₁ = 8, A₃₂ = −13, A₃₃ = −1. All nine match the new check text and the teachers' list in `question.json`.
  - adj A = [[−2,−10,8],[−5,19,−13],[3,−7,−1]]. A · adj A = −22 I.
  - 22 A⁻¹ = [[2,10,−8],[5,−19,13],[−3,7,1]].
  - A² = [[32,20,18],[15,13,17],[13,13,23]]. P = [[7,5,13],[5,8,2],[8,3,3]].
  - s11 tiles: 32 = 25+6+1 (row 1 into column 1). 25 = 5², 35 = 25+9+1 (row 1 into row 1), 30 = 25+4+1 (column 1 into column 1).
- `test/copy-check/report.json`: finished, no errors, overflow, hidden, sizeChanges or figure. main all 4, none 0, half 4; iiib all 4, none 0, half 4.
- `test/360x640-or-iiib/report.json`: finished, wrong first, all lists empty. s02, s04 and s11 found; a wrong tile (25) was tapped first at s11.
- `test/1280x720-or-iiib/report.json`: finished, all lists empty, s02, s04 and s11 found.
- `360x640-wrong`, `390x844` and `1280x720` reports: finished, all lists empty, every ask found.

### The copy check (every step label read)
Main run (`copy-check/01` to `10`):
- `00_or-question.png`: "(iii) had an OR. Which one did you solve?" with "(iii) (a) The inverse by the adjoint" and "(iii) (b) P = A² − 5A". Both in sight.
- `01`: "The three equations: 5x+3y+z = 160, 2x+y+3z = 190, x+2y+4z = 250".
- `02`: the matrix equation. `03`: "|A| = 5(4−6)−3(8−3)+1(4−1)". `04`: "|A| = −22". `05`: "Since |A| = −22 ≠ 0, A⁻¹ exists."
- `06_line-6-line.png`: "The nine cofactors (as a list or as one matrix): A₁₁ = −2, A₁₂ = −5, A₁₃ = 3, A₂₁ = −10, A₂₂ = 19, A₂₃ = −7, A₃₁ = 8, A₃₂ = −13, A₃₃ = −1". Fix 2 is done. A student who wrote the teachers' list now taps "Yes".
- `07`: "adj A = […]".
- `08_line-8-line.png`: "A⁻¹ = 1/22 [2 10 −8; 5 −19 13; −3 7 1]". The same in the line list of `01` to `10`. Fix 1 is done: no "(∵ |A| =" left.
- `09_main-all-end.png`: 8 lines of ½, 4 / 4. `10_main-none-end.png`: 0 / 4.

(iii) (b) run (`copy-check/11` to `20`):
- Lines 1 to 4 are the same as the main run.
- `15_iiib-line-5.png`: "A² = [25+6+1 15+3+2 5+9+4; …]". `16_iiib-line-6.png`: "A² = [32 20 18; 15 13 17; 13 13 23]". Fix 3 is done.
- `17`: "5A = [25 15 5; 10 5 15; 5 10 20]". `18`: "P = [7 5 13; 5 8 2; 8 3 3]" (the ∴ is stripped, which reads well).
- `19_iiib-all-end.png`: 4 / 4. `20_iiib-none-end.png`: 0 / 4.

Every line offers only "Yes, I wrote it" and "No, or it is wrong", both fully in sight at 360x640. No half anywhere. Each part adds up: (i) 1, (ii) 1, (iii) (a) 2, (iii) (b) 2.

### The (iii) (b) OR runs
- **s11 ask** (`360x640-or-iiib/23_ask-s11.png`, `1280x720-or-iiib/17_ask-s11.png`). Before it opens, the board shows the A × A figure with nothing lit, "(iii) (b)", "(to find : P = A² − 5A)" and "A² = [A][A]". Nothing shows 32. The row, column and sum light up only after the answer. Pass on the outsider test: an outsider squares the 5 and taps 25, which is a trap with its own nudge.
- **Wrong nudge** (`24_after-s11.png`): "a matrix is not squared entry by entry; think again." The voice is "Ye sirf 5 ka square hai; matrix ka square entry by entry nahi hota, phir socho" (16 words). The nudges for 35 and 30 (data) are 16 Hinglish words each and end "phir socho". None gives the answer away.
- **Praise** (`27_after-s11.png`): "Right! Row 1 into column 1: 25 + 6 + 1, that is 32." The board writes "(R₁ × C₁ : 5×5+3×2+1×1 = 25+6+1 = 32)".
- **s12 board** (`29_6-1-s12.png`, `1280x720-or-iiib/20_6-1-s12.png`, `30_6-1-end.png`): sums ½, A² ½, 5A ½, then "∴ P = A²−5A", the difference line, and P ½ in green. Every line matches the teachers' model answer. Nothing is cut at the right edge.
- **Figure**: a plain A × A product. The highlights sit inside the brackets. The R₁ × C₁ note sits below the figure and touches nothing.
- **End** (`1280x720-or-iiib/22_end.png`, `23_end-answer.png`; `360x640-or-iiib/31_end.png`, `32_end-answer.png`): the model answer runs (i), (ii), then (iii) (b): sums, A², 5A, "∴ P = A²−5A", the difference line, and P. It ends "Marks: 4 of 4". There is no (iii) (a) in it. The runtime drops the partner part when an alternative is chosen.
- The OR run ends with "Remember: in adj A the columns of cofactors become rows" and the card "Write first: |A| ≠ 0, so A⁻¹ exists" (`30_6-1-end.png`). This is the known issue "An OR-only run ends with the main part's closing points" in `pipeline/KNOWN-ISSUES.md`, so I do not count it.

### Screen faults
None.

Polish (no fix needed):
- `copy-check/19_iiib-all-end.png` was taken while the end card was still sliding up, so "Go through it with Sir too" is half below the frame. The same card is complete in `09_main-all-end.png`.
- `1280x720-or-iiib/20_6-1-s12.png` shows two pens at once: the third column of 5A is still being written when "∴ P" starts. The test plays at 3x (the header says "3x"). This is not a fault in the lesson data.
- At 360 the nudge bubble shows only the current clause, so it can start with a small letter ("a matrix is …"). This is the shared player's subtitle chunking, and s04 does the same.

### Fixes
None. The three fixes of the last check are all in place:
1. The A⁻¹ line reads "A⁻¹ = 1/22 […]". This came from the shared player's new rule, with no lesson change.
2. The cofactors line accepts the teachers' list of nine.
3. Both (iii) (b) lines read "A² = …".

Verdict: PASS
