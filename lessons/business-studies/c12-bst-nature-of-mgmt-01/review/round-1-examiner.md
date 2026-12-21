# Examiner review, round 1: c12-bst-nature-of-mgmt-01

Question: Teachers' bank Q1, MCQ on a mini case, 1 mark (Business Studies, Ch 1). Format `mcq`, pattern situation-application.
Read: question.json, lesson.json, script.md, subjects/business-studies/guide.md (sections 2, 3, 7), pipeline/rules/exam-first.md, pipeline/rules/formats.md, test/390x844 end-of-lesson screen.

## 1. The copy as the board shows it at the end

| # | Scene / at | Item | Text | Mark |
|---|---|---|---|---|
| 1 | s02 / 0.35 | write wrap | **Effectiveness** means completing the given task (achieving the goal) on time. | none |
| 2 | s02 / 2.3 | write wrap | The team finished the software within six months, so it was **effective**. | none |
| 3 | s03 / 1.3 | write wrap | **Efficiency** means doing the task at minimum cost, with the right use of resources. | none |
| 4 | s04 / ok:1.2 | write wrap | The team spent ₹ 2,00,000 more than the budget of ₹ 12,00,000, so it was **not efficient**. | none |
| 5 | s04 / ok:2.4 | write green | Answer: (C) Effective but not efficient | 1 |

No `given`, `point`, `table`, `journal` or `account` blocks (correct: the guide forbids `given` for this subject except a trading-on-equity sum).
Question card: s01 underlines "within six months" and "budget of ₹ 12,00,000", highlights the ask; s02 underlines "on time"; s03 underlines "additional expense of ₹ 2,00,000" after the catch. All `underline`/`highlight`, no `circle`.

## 2. Model answer line → on the copy?

| Model answer line | On the copy? | Note |
|---|---|---|
| **Effectiveness** means completing the given task (achieving the goal) on time. | Yes, line 1 | Word for word. |
| The team finished the software within six months, so it was **effective**. | Yes, line 2 | Word for word. |
| **Efficiency** means doing the task at minimum cost, with the right use of resources. | Yes, line 3 | Word for word. |
| The team spent ₹ 2,00,000 more than the budget of ₹ 12,00,000, so it was **not efficient**. | Yes, line 4 | Word for word; ₹ figures quoted, not worked on. |
| **Answer:** (C) Effective but not efficient [1] | Yes, line 5, mark 1 | Matches the guide's Q1 copy ("Answer:" unbolded, as guide section 2 prints it). Full option text, letter as printed "(C)". |

Checked in Python: the five lines joined equal the model answer joined (with "Answer:" ↔ "**Answer:**"): True. Order is the teachers' order. Nothing extra is on the copy.

Marks: one mark, on the answer line only, as the bank and guide place it. Sum 1 = question marks 1.

## 3. Format against the guide

- `write wrap` lines are 79, 74, 85, 91 characters (limit 110). Marked line is 39 characters (exam-first limit 40), no `wrap` needed.
- Each scoring term is bold once per line (Effectiveness / effective / Efficiency / not efficient).
- Rupees: `₹ 12,00,000`, `₹ 2,00,000`: sign, space, Indian commas. Company name `'CARO Tech Solutions'` in single quotes, unchanged.
- British spelling; no "etc."; no introduction or conclusion line.
- The rendered end screen (390x844) shows the copy in this order, nothing cut off; test reports at all three sizes have no errors, overflow or hidden items.

## 4. Numbers and facts

- ₹ 12,00,000 (budget) and ₹ 2,00,000 (additional expense) match the case exactly. No sum appears anywhere in lesson.json (searched for 14,00,000 / 14 lakh / chaudah: none). The end speech tells the student not to add them, as guide section 4 (situation-application trap) asks.
- "within six months" and "on time" match the case. Effective = task done on time; not efficient = cost over budget: agrees with the model answer and NCERT.
- Option (C) "Effective but not efficient" is the right option.

## 5. Asks against the copy

- **s03 catch** ("Which words show what happened to the cost?"): right = "additional expense of ₹ 2,00,000". Wrong options are real mistakes: the budget (the plan, not what happened), "on time" (the effectiveness clue, the neighbour concept), "outsourcing a part of the project" (the method, not its cost). The clue is not on the board before the ask; line 4 is written only after the right answer. Deciding idea first, as `formats.md` requires for `mcq`.
- **s04 tiles** (option): right = (C). (A) misses the additional expense; (B) swaps the two words (the guide's named trap); (D) wrongly makes the overrun cost the goal too. Each wrong option is wrong, and each nudge ends "phir socho". The answer line appears only after the right answer (ok:2.4).
- Two asks for a 1-mark lesson: allowed by guide section 4 ("one or two asks: the clue, then the option"); validate.json has no errors.
- Main path: intro 7.9 + s01 15.7 + s02 14.6 + s03 12.4 + s03_ok 6.4 + s04 9.2 + s04_ok 12.1 + end 14.8 = 93.1 s (1-mark limit 40 to 100 s).

## 6. Problems

No mark-earning line is missing or wrong, the marks add up and every fact and number is right. Non-blocking notes for the writer (not fixes, no change needed to pass):

- Word cards (`words`, not on the copy): "Efficiency: ... with fewer resources" and "Effectiveness: ... it looks at the end result" differ slightly from the model answer's wording ("with the right use of resources", "on time"). Optional: align them with copy lines 1 and 3 so the student sees one wording.
- s01 reads the question in 15.7 s, just over exam-first's 10 to 15 s. Within tolerance; no action needed.

Examiner verdict: PASS

Fixes: none.
