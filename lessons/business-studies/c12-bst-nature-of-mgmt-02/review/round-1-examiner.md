# Examiner review, round 1: c12-bst-nature-of-mgmt-02

Question: Business Studies, Class 12, Ch. 1 Nature and Significance of Management, teachers' bank Q3, 3 marks, pattern identify-from-case, format case.
"Quoting lines, identify and state the objectives of management discussed in the above case which 'Quick Solutions' seeks to achieve."

Read: question.json, lesson.json, script.md, subjects/business-studies/guide.md (sections 2, 3, 7), pipeline/rules/exam-first.md, pipeline/rules/formats.md, validate.json, compare.json, dur.json, plan.md (the notes on asks), test/390x844/27_2-2-end.png (the finished copy on screen).

## 1. The copy as the board shows it at the end

| # | Scene | Block | Text | Mark |
|---|---|---|---|---|
| 0 | s03 | `write wrap` (blue) | The case shows the three **organisational objectives** of management: survival, profit and growth. | none |
| 1 | s03 | `point 1)` head **Survival** | quote: "Since its inception, 'Quick Solutions' was earning enough revenue to cover the costs." / text: Management must earn enough revenue to cover costs so that the business continues to exist. | 1 |
| 2 | s04 (after the right answer, `ok:1.3`) | `point 2)` head **Profit** | quote: "... the company started making profits. It was a big incentive for Sana and Mihir for the continued successful operation of the enterprise." / text: Profit covers costs and risks and gives an incentive to carry on the business. | 1 |
| 3 | s06 | `point 3)` head **Growth** | quote: "... decided to make additional capital investment and hired more employees ... expanded their product line ..." / text: Growth (more capital, employees, products, customers) shows the long-term success of the business. | 1 |

Total on the copy: 1 + 1 + 1 = 3 = the question's 3 marks. No `given` block (correct: the guide forbids one in this subject). Question card: the case and the ask are word for word as in question.json (checked in Python after stripping the `[[key|...]]` markup); `obj` and `ql` highlighted in s01, `surv` underlined in s02, no circle.

## 2. Model answer line, on the copy?

Checked in Python, field by field (`n`, `head`, `quote`, `text`, `mark`) against question.json `model_answer`.

| Model answer line | On the copy? | Note |
|---|---|---|
| Opening: "The case shows the three **organisational objectives** of management: survival, profit and growth." | Yes, s03, identical | No mark, as in the bank and guide section 2 (Q3). |
| 1) Survival, quote, sentence, 1 mark | Yes, s03, identical in all five fields | Quote found word for word in the case (position 241). |
| 2) Profit, quote, sentence, 1 mark | Yes, s04, identical in all five fields | Quote (after the leading "...") found word for word in the case (position 572). |
| 3) Growth, quote, sentence, 1 mark | Yes, s06, identical in all five fields | Both pieces, "decided to make additional capital investment and hired more employees" and "expanded their product line", are word for word in the case (position 784 onward); skipped words shown as "...". |

- Order: Survival, Profit, Growth, the bank's order and the order of the story. Same.
- Keywords, names: "organisational objectives" bold once, British spelling on the copy; 'Quick Solutions' in single quotes, unchanged; Sana and Mihir unchanged. Headings are the NCERT terms, no full stop.
- Nothing extra on the copy: no introduction, conclusion, social or personal objective, or fourth point.
- Length: 108 words on the copy against the guide's 50 to 75 for 3 marks. This is the teachers' model answer word for word, and the guide says never to shorten the teachers' words, so no fix.
- Point size: the `text` of each point is 91, 78 and 98 characters, under the 200 limit. The finished copy renders at 390x844 with every quote and sentence in full (27_2-2-end.png), and all three test reports have no errors.

## 3. Format against the guide

Every rule in guide section 3 and every item of the section 7 reviewer's list that applies is met: heading = NCERT term (1), quote on every point, word for word (3), no neighbour concept (4), exactly three points, from the right list (5), "state" answered with one sentence per point (6), the case unchanged (10), no "etc." and no extra chapter content (14), no ask on a story detail (15). There are no ₹ amounts, sub-parts or tables.

## 4. Numbers and facts

- Numbers on the copy: none. Marks: 1 + 1 + 1 = 3 (Python). Main path speech from dur.json: intro 16.98 + s01 35.80 + s02 21.25 + s02_ok 9.92 + s03 30.74 + s04 21.82 + s04_ok 21.69 + s05 16.94 + s05_ok 7.52 + s06 25.32 + end 21.70 = 229.68 s. That is inside 165 to 255 s for 3 marks. 3 asks, inside 2 to 3.
- s02 "Stop at the third line of the story": "Since its inception..." is the third sentence of the case. Correct.
- s02 "According to NCERT, an organisation has three objectives: survival, profit and growth": these are NCERT's organisational objectives. Correct, and the same as the model answer.
- s04 wrong option "Personal": "a personal objective is about the needs of employees". This matches NCERT (the diverse personal objectives of the people working in the organisation). Correct.
- **s03 say[2]: "That is one full mark: half for the objective with its line, half for this sentence."** This mark split is not in the model answer. The teachers' bank marks each point as a whole (1 mark), and guide section 2 says "The bank marks each point as a whole (1 or 2): put the bank's marks on the board." The split also does not match the CBSE "quoting lines" scheme that the guide quotes (½ quote + ½ concept + ½ explanation). Sir would be telling students a marking scheme that has no source. See fix 1.

## 5. The asks

| Ask | Scene | Right option | Wrong options: real mistakes and really wrong? | Already on the board? |
|---|---|---|---|---|
| A, `mcq` + bet | s02 | Survival: correct, as in the model answer | Profit: the classic trap (revenue = costs means nothing is left over), wrong. Growth: wrong, the line is about the start. Both real mistakes. | No. The copy is empty, and Sir lists the three objectives but does not say which one fits. |
| B, `tiles` | s04 | Profit: correct, since "It" = making profits, and the model answer keeps this sentence inside the Profit quote | Survival ("continued operation"): a real mistake, wrong. Personal (the owners' names): a real mistake, wrong. | **Partly given away.** The opening line on the board already lists "profit" as the second objective. Then s04 say[0] ends "so the second objective is plain, Profit" just before the ask "Which objective?". A student can tap Profit from the last word Sir said without deciding where the "It was a big incentive..." line belongs. validate.json warns about this too. See fix 2. |
| C, `mcq` | s05 | "decided to make additional capital investment and hired more employees": correct, word for word from the case, and it is the model answer's Growth quote | "learned from their mistakes and continuously improved their product" and "developed in such a way that it caters to the needs of all sections": both are word for word from the case, both are real "good thing, not growth" mistakes, and neither shows a countable increase, so both are wrong. | No. Point 3 is written only afterwards, in s06. |

A `catch` ask on the question card (validate.json warning, guide section 4): plan.md records that a catch was tried and failed `compare.py`, because lesson -01 of the chapter already has one. Ask C finds the line among the case's own words instead. I accept this and give no fix.

## Problems and exact fixes

1. **s03, say[2] (fact: a mark split that no source gives).** Replace the line with:
   - hi: "Ye ek poora mark hai: objective, uski line, aur ye sentence, teeno milkar."
   - en: "That is one full mark: the objective, its line and this sentence, together."
   - Update `dev` to match.
   Re-voice clip s03 only.
2. **s04, say[0] (the ask's answer is spoken just before the ask).** Replace it with:
   - hi: "Ab story aage badhti hai: software ko recognition mila aur company ne profits banane shuru kiye."
   - en: "Now the story moves on: the software gained recognition and the company started making profits."
   - Update `dev` to match.
   This drops "so the second objective is plain, Profit". say[1] and say[2] stay as they are, so the student must still decide whether the "It was a big incentive ... continued successful operation" line goes under Survival, Personal or Profit. The s04_ok lines already name Profit after the answer. Re-voice clip s04 only.

No mark-earning line is missing or wrong, the marks add up, and the copy matches the teachers' model answer in every field. Fix 1 is a wrong statement about marking, spoken to the student, so the verdict is FIX.

Examiner verdict: FIX
1. s03 say[2]: remove the made-up "half ... half" mark split; say the whole point earns the one mark (exact text above).
2. s04 say[0]: stop naming "Profit" just before the tiles ask (exact text above).
