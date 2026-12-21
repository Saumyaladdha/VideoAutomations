# Round 1 · Examiner · c12-eco-national-income-01

Economics, Class 12, Chapter 1 (National Income and Related Aggregates). Teachers' bank Q2, Assertion and Reason, 1 mark. Format `assertion-reason`.

## The copy as the board shows it at the end

| # | Scene | Item | Text | Mark |
|---|---|---|---|---|
| 0 | s01 | question card | A and R, four options; "Choose the correct option" highlighted | |
| 1 | s02 | point, after the ask (`ok:1.4`) | **Check Assertion (A)**: Cars and refrigerators are not non-durable goods. They last for many years, so they are durable goods, whether households or firms use them. So A is **false**. | |
| 2 | s03 | point, after the ask (`ok:0.5`) | **Check Reason (R)**: Consumer durable goods (used by households) and capital goods (used by firms) both last for many years. Only their end users are different. So R is **true**. | |
| 3 | s03 | write, wrap, green (`ok:2.3`) | Answer: (D) Assertion (A) is false, but Reason (R) is true. | 1 |

Marks on the copy: 1. Question marks: 1. They add up.

Question card marks: s01 highlight "Choose the correct option"; s02 underline "regardless of whether they are used by households or firms", then (after the ask) highlight "non-durable"; s03 underline "a common feature of durability" and "different end users".

## Model answer line → on the copy? → note

| Model answer line | On the copy? | Note |
|---|---|---|
| **Answer:** (D) Assertion (A) is false, but Reason (R) is true. [1] | Yes, item 3, mark 1 | Word for word the option's full text (checked in Python: equals option (D)). Placed last, as the guide asks (the bank prints it first). Green, `wrap` (59 characters). |
| **Assertion (A):** Cars and refrigerators are not non-durable goods … So A is **false**. | Yes, item 1 | Text identical to `model_answer[1].text`, bold kept. Head "Check Assertion (A)" as guide section 2 prescribes. |
| **Reason (R):** Consumer durable goods (used by households) and capital goods (used by firms) both last … So R is **true**. | Yes, item 2 | Text identical to `model_answer[2].text`, including the two bracketed users. Head "Check Reason (R)". |
| (no Link step) | Correctly absent | A is false, so no "does R explain A" step (guide section 7, item 9). |

Order: Check A, Check R, Answer, matching the guide's Q2 copy. Nothing on the copy that the question did not ask for: no introduction, no definitions written on the board, no side topic.

## Format check (guide sections 2, 3, 7)

- Answer line: "Answer:", the letter, the option's full text, green, wrapped past 40 characters. Correct. (The 40-character limit on a marked line in `exam-first.md` is overridden here by the guide's own Q2 copy, which wraps this line.)
- Point heads have no full stop and are within about 48 characters.
- Each point is under 200 characters (159 and 157), so no continuation lines are needed and the teachers' words are not cut.
- British spelling, no money or units involved. Question text and options on the card are identical to `question.json` once the marked pieces are stripped (checked in Python).
- Reviewer's list item 9: no Link step with A false; the answer line has the full text, not only the letter. Pass.
- Item 13: no word of the statements or of the bank's answer changed. Pass.

## Numbers and facts

No numbers to recompute. Facts: cars and refrigerators are durable goods (consumer durables for households, capital goods for firms). A is false, R is true, so option (D). This agrees with the teachers' model answer.

## Asks against the copy

**s02, mcq "Is Assertion (A) true or false?"** Asked before the Check A point appears (`ok:` timing), so nothing asked is already on the board.
- Right: "False: they last for many years, so they are durable". Correct and matches the copy.
- "True: a car lasts for years with a household or a firm": a real mistake (a true fact taken as proof of A, missing the flipped word). Wrong.
- "True: goods that households consume get used up": a real mistake (non-durable consumption goods confused with consumer durables). Wrong.
- "False: at home it is a consumer good, in a firm a capital good": right verdict, wrong reason (about the user, not the life of the good). It is a genuine wrong reason, and the feedback says "verdict theek hai" so the student is not told the verdict is wrong. Acceptable.

**s03, lightning "Judge each card about R"** Asked before the Check R point and the answer line appear.
- "Both kinds of goods in R last for many years." True: correct.
- "Only capital goods are durable." False: correct.
- "Both kinds of goods have the same end users." False: correct.
- "A is false, so R must be false." False: correct (the trap the guide names: judge R on its own).
- "So Reason (R) is true." True: correct.

## Problems

No mark-earning line is missing or wrong, the marks add up, and every fact matches the model answer. Nothing must be fixed.

Notes, not marks (for the director's choice, no change required by the examiner):
- s03: the guide's pattern note for misconception-check suggests an `mcq` with `bet` for R; the lesson uses a `lightning`. Every card is correct, so this does not affect the copy.
- s03: the student never picks option (D) itself; Sir writes it after the two verdicts. `exam-first.md` says the final answer is always the student's, but for Assertion and Reason the format allows only the A, R and Link asks, and the two verdicts fully decide (D). Left as is.

Examiner verdict: PASS

Fixes: none.
