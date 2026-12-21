# Final review, round 2: c12-math-determinants-01 "Three bills, one matrix"

Mathematics, Class 12, Chapter 4 Determinants · teachers' bank, Chapter 4 · Case Based Q2 · 4 marks (1 + 1 + 2) · format `case` · OR path taught: (iii) (a).

Reviewer: a fresh final reviewer, who did not write or fix this lesson. I read the step 9 guide; the examiner, content-reviewer and screen-reviewer briefs; `subjects/maths/guide.md` §2, §3 and §7; `question.json`; `lesson.json`; `script.md`; the three round-1 reviews; `review.md`; and the "Needs" section of `plan.md`.

## 1. Round-1 fixes: did they land?

| Round-1 fix | Where | Landed? | Evidence |
|---|---|---|---|
| Content 1: show the trap once in red | s08 | Yes | Board item `{"at":"ok:3.3","type":"stamp","text":"Not moved = not adj A","tone":"red"}`. The stamp sits clear of the "Cofactors" and "adj A" titles at 360 (37_4-0-s08-ok), 390 (31_4-0-ask) and 1280 (31_4-0-s08-ok). The green status is unchanged. |
| Content 2: end, sentence 4 rewritten | end.say[3] | Yes | `hi`, `dev` and `en` now match the reviewer's wording ("…kisi bhi shop ke bills ke prices aise hi nikalte hain."). `card_at` is 3.3, so it is still on this sentence. |
| Content 3: spell "डिटर्मिनेंट" the same way everywhere | parts[2].say | Yes | 0 left of "डिटरमिनेंट"; "डिटर्मिनेंट" appears 10 times. |
| Screen 1: s09 in its own section with no figure | s09 | Yes | New section `inv` "The inverse and the sign of \|A\|" (part iiia) with no `fig`. The `adj A = \mat{…}` [½] line was moved to s09 at 0.1. All four lines are in full view at rest: 360 screens 39–44, 390 screens 33–35, 1280 screens 34–36. The half-matrix fragment and the chip over "Cofactors" are gone. |
| Screen 2: s03 board was empty, and the voice gave row 1 away | s03 | Yes | A sticky note "Matrix A / A holds the numbers that multiply x, y and z." appears at 0.3, and "According to the given information," at 1.3. Sentence 2 no longer recites 5, 3, 1. `5x+3y+z = 160` is still written only at `ok:1.35`. Checked at 360 screens 07–14 and 390 screens 07–11. |
| Screen 3: question-card label clipped "4 marks" | s01 | Yes | `label` is now "Case-based · teachers' bank". "4 MARKS" is whole inside the card at 360, 390 and 1280 (screens 00–06). `source.label` is unchanged. |
| Examiner / Screen 4: part labels shown in capitals | player | Refused for the lesson, with a good reason | This is the shared `.slab` rule (`text-transform:uppercase`), and the writer may not edit `pipeline/player/`. It is logged under "Needs" in `plan.md`. **It is not yet in `pipeline/KNOWN-ISSUES.md`.** The orchestrator should add it (see note A below). |

All lesson-level fixes landed. The one player item was correctly refused for the lesson.

## 2. Checks run now

- `python3 pipeline/steps/step05_validate/validate.py c12-math-determinants-01`: **PASS**. 0 errors and 4 warnings. All four warnings are "three '=' on one line", on s04[5] (the A, X, B line) and on s06[3], s07[1] and s07[2] (cofactors three to a line). These follow the bank's own grouping of values, not a chain of operations. `plan.md` justifies them, and every one of these lines fits at 360 px. Pattern T T A:mcq T A:tiles T T A:pick A:mcq; about 7.4 min of speech; 30 clips.
- `python3 pipeline/steps/step05_validate/compare.py c12-math-determinants-01`: **PASS**. 2 peers, 0 errors, 0 warnings.
- **Freshness.** `index.html` was built at 18:12:07 and `lesson.json` was last changed at 18:10:52. Every test screenshot and sheet is newer:
  - 360 run: 18:12:15 to 18:14:28;
  - 390 run: 18:14:37 to 18:16:20;
  - 1280 run: 18:16:45 to 18:18:28.

  No rebuild was needed.
- **`report.json`, all three runs.** Every run finished with 0 errors, 0 overflow, 0 hidden and 0 size changes, and every ask was found:
  - 390: 38 screens;
  - 360 wrong-first: 47 screens, 8 taps, with each wrong option tapped and then recovered;
  - 1280: 39 screens.
- **Contact sheets.** I opened all 12 sheets (360 sheets 0–3, 390 sheets 0–3, 1280 sheets 0–3), plus full-size screens 360/37, 360/45, 1280/36 and 1280/37.
  - Nothing is cut off, overlapping or wrapping badly.
  - Matrix brackets and determinant bars draw cleanly, including `(−1)^{2+1}\det{3,1;2,4}`.
  - No answer is visible before its ask:
    - s03: no equation is on the board before the answer;
    - s05: `= −10−15+3` appears only on the answer, and not after the wrong "8" (360/20);
    - s08: the three dashed cells are empty, and (1,2), (2,3) and (3,2) stay blank until the answer;
    - s09: the `{1/22}` line is written only on the answer.
  - There is no Devanagari on screen: a script found no Devanagari in any field other than `dev`.

## 3. The copy against the teachers' model answer

The copy at the end of the lesson:

```
write (wrap)  Let the cost of one pen, one bag and one instrument box be ₹ x, ₹ y and ₹ z respectively.   s02
heading       (i)                                                                                    s03
[note, not copy] Matrix A: A holds the numbers that multiply x, y and z.                            s03
write         According to the given information,                                                    s03
write         5x+3y+z = 160                                                                          s03 (ok)
write         2x+y+3z = 190                                                                          s04
write         x+2y+4z = 250                                                      [½]                 s04
write         In matrix form,                                                                        s04
write         \mat{5,3,1;2,1,3;1,2,4}\mat{x;y;z} = \mat{160;190;250}              [½]                 s04
write         that is, AX = B, where                                                                 s04
write         A = \mat{5,3,1;2,1,3;1,2,4}, X = \mat{x;y;z}, B = \mat{160;190;250}                    s04
heading       (ii)                                                                                   s05
write         |A| = 5(4−6)−3(8−3)+1(4−1)                                         [½]                 s05
write >       = −10−15+3                                                                             s05 (ans)
write > green = −22                                                              [½]                 s05 (ok)
heading       (iii) (a)                                                                              s06
write         Since |A| = −22 ≠ 0, A^{−1} exists.                                                    s06
write         Cofactors of the elements of A:                                                        s06
write         A_{11} = −2, A_{12} = −5, A_{13} = 3                                                   s06
write (sm)    A_{21} = (−1)^{2+1} \det{3,1;2,4} = −(12−2)                                            s07
write         A_{21} = −10, A_{22} = 19, A_{23} = −7                                                 s07
write         A_{31} = 8, A_{32} = −13, A_{33} = −1                              [1]                 s07
fig           adj (cofactor grid → adj A grid; no marks)                                             s08
write         adj A = \mat{−2,−10,8;−5,19,−13;3,−7,−1}                            [½]                 s09
write         ∴ A^{−1} = {1/|A|} adj A                                                               s09
write >       = −{1/22} \mat{−2,−10,8;−5,19,−13;3,−7,−1}                                             s09
write > green = {1/22} \mat{2,10,−8;5,−19,13;−3,7,1}                             [½]                 s09 (ans)
```

| Model answer line | On the copy? | Note |
|---|---|---|
| Let the cost … ₹ x, ₹ y and ₹ z respectively. | Yes, word for word | |
| (i) / According to the given information, | Yes | |
| 5x+3y+z = 160 · 2x+y+3z = 190 · x+2y+4z = 250 | Yes | [½] on the third line |
| In matrix form, […][…] = […], that is, AX = B, | Yes | Split over three lines; same words and order. [½] |
| where A = …, X = …, B = … [1] | Yes, on one line | Fits at 360. The part's 1 mark is split ½ + ½, which guide §2 allows. |
| (ii) \|A\| = 5(4−6)−3(8−3)+1(4−1) = −10−15+3 = −22 [1] | Yes | ½ + ½ |
| (iii) (a) Since \|A\| = −22 ≠ 0, A^{−1} exists. | Yes, word for word | |
| Cofactors of the elements of A: A_{11} … A_{33} | Yes, three per line, all nine values | Plus one unmarked `sm` working line for A_{21}. It is correct and on topic. [1] |
| adj A = \mat{−2,−10,8;−5,19,−13;3,−7,−1} | Yes | [½] (moved to s09 in round 1; the order is unchanged) |
| ∴ A^{−1} = {1/\|A\|} adj A = −{1/22}\mat{…} = {1/22}\mat{2,10,−8;5,−19,13;−3,7,1} [2] | Yes | [½] on the final line |
| OR / (iii) (b) | Not taught | One OR path (guide §2). "OR" is not written on the copy. |

- No mark-earning line is missing, and the order matches the model.
- Nothing on the copy goes beyond the question. The "Matrix A" note is a sticky `note`, not a copy line.
- The marks are ½ + ½ + ½ + ½ + 1 + ½ + ½ = 4, with part totals 1 + 1 + 2.
- "Hence, …" lines: the teachers' model answer has none, and the model answer is the answer of record, so this is accepted, as in round 1.
- Format (guide §3 and §7.5, §7.6, §7.12):
  - `\mat` and `\det` are never mixed;
  - the fractions are stacked;
  - every minus sign is a real "−";
  - money is written "₹ x";
  - adj A is the transpose of the cofactor matrix;
  - A^{−1} keeps the sign of \|A\|;
  - every value is exact.

## 4. Every number recomputed (Python, `fractions`)

- **Minors and cofactors.** Each minor below is the value Sir speaks:

  | Element | Minor | Cofactor |
  |---|---|---|
  | (1,1) | \|1 3; 2 4\| = 4−6 | −2 |
  | (1,2) | \|2 3; 1 4\| = 8−3 | −5 |
  | (1,3) | \|2 1; 1 2\| = 4−1 | 3 |
  | (2,1) | \|3 1; 2 4\| = 12−2 | −10 |
  | (2,2) | \|5 1; 1 4\| = 20−1 | 19 |
  | (2,3) | \|5 3; 1 2\| = 10−3 | −7 |
  | (3,1) | \|3 1; 1 3\| = 9−1 | 8 |
  | (3,2) | \|5 1; 2 3\| = 15−2 | −13 |
  | (3,3) | \|5 3; 2 1\| = 5−6 | −1 |

- **\|A\|.** 5(−2) − 3(5) + 1(3) = −10 − 15 + 3 = −22 ✓
- **Distractors in s05 are real mistakes:**
  - 8 = −10 + 15 + 3: the middle sign lost;
  - −28 = −10 − 15 − 3: the last 3 subtracted;
  - 22: the sign dropped.
- **adj A** = [[−2, −10, 8], [−5, 19, −13], [3, −7, −1]] ✓
  - The figure's diagonal is −2, 19, −1; the corners are 8 at (1,3) and 3 at (3,1); −5 goes to (2,1).
  - The "rest" cells are −10 at (1,2), −13 at (2,3) and −7 at (3,2). All ✓
- **A^{−1}.** 22·A^{−1} = [[2, 10, −8], [5, −19, 13], [−3, 7, 1]] ✓, and A·A^{−1} = I ✓
- **s09 options:**
  - 2, 10, −8 is the right row;
  - −2, −10, 8 is the sign of \|A\| dropped;
  - 2, 10, 8 is only the negatives flipped.

  Both wrong options are real mistakes.
- **s03 options:**
  - 5, 3, 1 is Gautam's row;
  - 5, 2, 1 is the x column;
  - 160, 190, 250 is the amounts paid.
- **End line "A^{−1}B gives the prices".** X = (10, 20, 50), and A·X = (160, 190, 250) ✓
- **The OR path, for completeness (not taught).** A² = [[32, 20, 18], [15, 13, 17], [13, 13, 23]] and P = [[7, 5, 13], [5, 8, 2], [8, 3, 3]], which matches the model answer.

## 5. Remaining problems

**No blocking problem is left in the lesson:**
- no wrong fact or number;
- no missing mark-earning line;
- no broken or cut-off screen at rest;
- no answer given away.

Notes for the orchestrator, none of which is a lesson fix:

- **A. [player] Part labels in capitals.** "(I)", "(II)" and "(III) (A)" appear at 360 screens 18–29 and 390 screens 15–24. This comes from the shared `.slab` rule. It is logged only in this lesson's `plan.md`. Add it to `pipeline/KNOWN-ISSUES.md`, or fix it in the player: `.slab.sb span{text-transform:none}` for part headings. It affects every Maths case lesson.
- **B. [player] Two more items to log in `pipeline/KNOWN-ISSUES.md`:**
  - "QHEAD does not wrap the marks under a long source chip";
  - "a glide can leave half of a multi-row block under a pinned figure".

  Both are logged only in `plan.md` "Needs".
- **C. [player] Desktop end card.** On 1280x720, as the end begins (1280/37_5-0-end), the end card covers rows 2 and 3 of the final `{1/22}` matrix. The student has already seen the whole answer at rest above the praise card (1280/36), and on 360 and 390 the answer stays whole at the start of the end. So this is not a lesson fix. Log it with the existing desktop glide note in `KNOWN-ISSUES.md`.
- **D. Glide moments.** The "Earlier boards" chip briefly sits on the top line while the board glides: 360/45, 390/25, and 390/36 and 1280/37 (the section title). These are the same transient as the existing KNOWN-ISSUES desktop note; nothing to change in the lesson.

Final verdict: PASS. 0 fixes for the writer.
