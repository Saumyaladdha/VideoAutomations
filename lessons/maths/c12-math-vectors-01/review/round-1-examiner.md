# Examiner review, round 1: c12-math-vectors-01

Mathematics, Class 12, Ch 10 Vector Algebra, Case Based Q3 (iii) (a), 2 marks, format `numerical`.
Read: question.json, lesson.json, script.md, subjects/maths/guide.md sections 2, 3, 5 (Ch 10) and 7, pipeline/rules/exam-first.md, formats.md, and the final-board screenshots (test/1280x720/19_1-2-end.png, test/390x844/18_1-2-s04-ok.png).

## 1. The copy as the board shows it at the end

| # | Scene | Block | Text on the board | Mark |
|---|---|---|---|---|
| 1 | s01 | write (wrap) | Let p⃗ = î+2ĵ−k̂ and q⃗ = 4î−ĵ+5k̂. | |
| 2 | s03 | heading | (iii) (a) | |
| 3 | s03 | write (wrap) | Position vector of R, dividing PQ internally in the ratio 2:1, | |
| 4 | s03 | write > | = {2q⃗+1⋅p⃗ / 2+1} | 1 |
| 5 | s03 | write > | = {(8î−2ĵ+10k̂)+(î+2ĵ−k̂) / 3} | |
| 6 | s04 (after the right answer) | write > | = {9î+0ĵ+9k̂ / 3} | |
| 7 | s04 (after the right answer) | write > (green) | = 3î+3k̂ | |
| 8 | s04 (after the right answer) | write (wrap, green) | Hence, the position vector of the checkpoint R is 3î+3k̂. | 1 |

Not copy lines: the figure (segment PQ in three equal parts, R two parts from P, labels 1⋅p⃗, 2q⃗, and 3î+3k̂ shown at the end) and the status line "R is nearer Q: Q's vector takes the 2". Both are teaching aids, and neither repeats or contradicts the copy.

Marks: 1 + 1 = 2, which matches the question's 2 marks. Seven lines including the heading, inside the 6-to-8 band for 2 marks.

## 2. Model answer against the copy

| Model answer line | On the copy? | Note |
|---|---|---|
| Let p⃗ = î+2ĵ−k̂ and q⃗ = 4î−ĵ+5k̂. | Yes, line 1 | Same words, signs and order. Written before the part label, as in the model. |
| (iii) (a) | Yes, line 2 (heading) | The part label sits alone on its line. No "OR" is written. |
| Position vector of R, dividing PQ internally in the ratio 2:1, | Yes, line 3 | Word for word. |
| = {2q⃗+1⋅p⃗ / 2+1} | Yes, line 4 [1] | Same. The 2 is on q⃗ and the 1 is on p⃗, with "⋅" as the model writes it. The set-up mark sits here, per the guide's working rule in section 2. |
| = {(8î−2ĵ+10k̂)+(î+2ĵ−k̂) / 3} | Yes, line 5 | Same brackets and signs. Every unit vector has its cap inside the stacked numerator, which I checked on the screenshot. |
| = {9î+0ĵ+9k̂ / 3} | Yes, line 6 | Keeps 0ĵ as the model does. |
| = 3î+3k̂ [2 in the bank] | Yes, line 7 | Same value. The bank puts all 2 marks on this line. The copy splits them as set-up 1 + "Hence" 1, which follows guide section 2 ("the set-up line … and the 'Hence' line carry the marks"). |
| (not in the model) | Line 8, "Hence, …" | Required by guide section 7, item 14 ("every part ends 'Hence, …' in the story's words"). It uses the story's word "checkpoint", needs no unit, and states nothing beyond what was asked. |

No mark-earning step of the model is missing. The order is the same, and nothing the question did not ask for is on the copy.

## 3. Format against the Maths guide

- Every vector has its arrow or cap, also inside the stacked fractions and on the answer line (item 8). No scalar is set equal to a vector.
- Every fraction is stacked `{a/b}`, with a real minus "−". The values are exact, with no decimals.
- The "Let …" line opens the copy. The part label is a `heading`. Each "=" step is on its own indented line, one operation per line: the formula with values, then substitution, then addition, then division.
- The answer line starts with "Hence," and is in the story's words. The marked line 4 is well under 40 characters. Line 8 is a wrapped "Hence" sentence, like the guide's own examples.
- The question card matches question.json word for word once the `[[id|…]]` marks are removed (checked in Python). Underlines go on the givens and the highlight on what is asked, with no circles.

## 4. Numbers recomputed (Python, exact fractions)

- 2q⃗ = 2(4, −1, 5) = (8, −2, 10) ✓
- 2q⃗ + p⃗ = (8+1, −2+2, 10−1) = (9, 0, 9) ✓
- ÷ 3 gives (3, 0, 3), so 3î+3k̂ ✓
- Check: |PR| / |RQ| = 2.0, so R really divides PQ internally in 2:1 ✓
- Figure: R at x = 40 + (2/3)(320) = 253.33 and the cuts at 146.67 and 253.33, which matches the SVG ✓

## 5. The asks

- **s02 examine (Aman's copy).** Line 1, r⃗ = {mq⃗+np⃗ / m+n}, is marked right, and it is right. Line 2, m : n = PR : RQ = 2 : 1, is marked right, and it is right. Line 3, {2p⃗+1⋅q⃗ / 2+1}, is marked wrong, and it is wrong: this is the classic swap, which puts R nearer P (it gives 2î+ĵ+k̂). This ask is how the student earns the set-up mark (line 4) before Sir writes it, and line 4 is not on the board while the ask is open.
- **s04 mcq "What is the position vector of R?"** The right option, 3î+3k̂, is correct. The two wrong options are real mistakes:
  - 9î+9k̂: the student forgets to divide by 3.
  - 3î−{4/3}ĵ+3k̂: a sign slip on the ĵ terms, (−2) + (−2) = −4, then ÷ 3.

  Lines 6 to 8 and the figure's "ans" label are written only after the right answer, so nothing asked is already on the board.
- The student does both mark-carrying decisions: the formula with the weights, and the final value. That meets the exam-first rule.
- The end card asks for the 1:2 case, and the clue "Aman's line 3" is mathematically right: {2p⃗+q⃗ / 3} is the point that divides PQ in 1:2. It is spoken and on the end card, not on the copy, so the copy stays clean.

## 6. Problems

None that affects marks, facts or numbers. One note for the screen reviewer, not an examiner fix: on 390×844 and 1280×720, the closing panel covers the second wrapped line of the "Hence" sentence and its [1] tick (screenshots 18_1-2-s04-ok.png and 19_1-2-end.png). If the board does not scroll that line into view before the panel rises, the student never sees the second mark on the final copy.

Examiner verdict: PASS

Fixes: none.
