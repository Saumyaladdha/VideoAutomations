# Examiner review, round 1: c12-acc-partnership-basics-01

Question: Bank Q2, Assertion–Reason, 1 mark, chapter 1 (Accounting for Partnership: Basic Concepts).
Format: `assertion-reason`. Guide §2 copy: Check A · Check R · Link · Answer.

Sources read: `question.json`, `lesson.json`, `script.md`, `subjects/accountancy/guide.md` §2, §3, §7, `pipeline/rules/exam-first.md`, `pipeline/rules/formats.md`, the test reports and end sheets.

## 1. The copy as the board shows it at the end

| # | Scene | Block | Text | Mark |
|---|---|---|---|---|
| 0 | s01 | question card | A and R with options (A) to (D); underlines on "debited to Profit and Loss Appropriation Account", "not to Profit and Loss Account" (s01), "not a charge against profits", "an appropriation of profit" (s02); highlight on "Choose the correct option" | – |
| 1 | s03 | point | **Check A: correct** · Salary to a partner is allowed **only out of profits**, so it is shown on the debit side of the Profit and Loss Appropriation Account, not in the Profit and Loss Account. | – |
| 2 | s03 | point | **Check R: correct** · An appropriation is a division of profit among the owners; a charge (like rent or interest on a partner's loan) must be paid **whether there is profit or not**. Partners' salary is an appropriation. | – |
| 3 | s04 | point | **Link: R explains A** · Salary goes to the Appropriation Account **because** it is an appropriation. | – |
| 4 | s04 | write, wrap, green | Answer: (A) Both A and R are correct and R is the correct explanation of A. | 1 |

Total marks on the copy: 1 = the question's 1 mark.

## 2. Model answer line → on the copy? → note

| Model answer line | On the copy? | Note |
|---|---|---|
| **Check A:** Salary to a partner is allowed only out of profits, so it is shown on the debit side of the Profit and Loss Appropriation Account, not in the Profit and Loss Account. A is correct. | Yes, item 1 | Body identical word for word (checked in Python after removing the `**` bold markup). "A is correct." moved into the head "Check A: correct". Bold on "only out of profits" is emphasis only. |
| **Check R:** An appropriation is a division of profit among the owners; a charge (like rent or interest on a partner's loan) must be paid whether there is profit or not. Partners' salary is an appropriation. R is correct. | Yes, item 2 | Body identical word for word. "R is correct." is in the head "Check R: correct". |
| **Link:** Salary goes to the Appropriation Account **because** it is an appropriation. So R correctly explains A. | Yes, item 3 | Body identical; "So R correctly explains A." is the head "Link: R explains A". |
| **Answer:** (A) [1] | Yes, item 4 [1] | Option letter right; the option's words added, as guide §2 shows for Q2 and as `formats.md` requires ("Answer with the option's full text"). Mark sits on the answer line, where the bank puts it. |

Order: Check A → Check R → Link → Answer, same as the model answer and guide §2.
Nothing on the copy that the question did not ask for (no account drawn, no journal, no extra theory).

## 3. Format against the guide

- Copy matches the guide's Q2 template exactly (heads, texts, `wrap`, green pen, `[1]`).
- Account names written in full as the question spells them: "Profit and Loss Appropriation Account", "Profit and Loss Account". No "A/c" needed in theory text.
- No money, ratio, date or fraction anywhere, so §3 rules on ₹ and commas do not apply.
- Line lengths (Python): Check A text 166 characters, Check R 194, Link 72 (each within the 200-character point limit); Answer line 75 characters, written with `wrap` (wrapped-line limit 110). The 40-character limit for a marked line in `exam-first.md` is waived for this line by the subject guide's own Q2 template, which writes it wrapped.
- Pen: green on the answer; no red trap line (the guide's Q2 template has none).

## 4. Numbers and facts

- No numbers on the copy; nothing to recompute.
- Facts checked against the model answer and NCERT Class 12 Accountancy Part I, ch. 1:
  - Partners' salary is an appropriation of profit, debited to the P&L Appropriation Account: correct.
  - Rent to a partner and interest on a partner's loan are charges against profit (P&L Account): correct (the model answer names both).
  - Interest on capital is an appropriation, allowed only out of profits: correct (bank Q5 (iv) says the same).
  - A partner gets a salary only if the deed provides for it (word card): correct (Section 13(a), Indian Partnership Act, 1932; not shown on the board, so no citation issue).
- Spoken lines agree with the board: s03 "A correct … Appropriation Account ke debit me", "R bhi correct … appropriation hai, charge nahi"; s04 "answer option A". The end card's "rent aur staff ki salary … wahi charge hai" is correct (staff salary is an expense; only partners' salary is an appropriation).

## 5. The ask

s02 `sort`, bins "Yes: charge" / "No: appropriation":

| Card | Bin in lesson | Correct? |
|---|---|---|
| Rent to a partner | Yes: charge | Right |
| Partners' salary | No: appropriation | Right |
| Interest on capital | No: appropriation | Right |
| Interest on loan | Yes: charge | Right |

- Every card's bin is right. A wrong drop is a real mistake (the classic charge/appropriation trap; guide §7 item 3).
- The other three cards are not on the board. The "Partners' salary" card's answer is R's own claim on the question card, which Sir underlines at s02 just before the sort; but R is the statement under test, so sorting it is checking R, not copying it. Acceptable.
- Guide §4 allows, for `misconception-check`, "Or `sort` Charge / Appropriation before the checks" as the one ask. The 1-mark budget (1 ask) is met.

## 6. Problems

None that cost a mark. The copy reproduces every line of the teachers' model answer in order, the single mark sits on the answer line, and every fact is right.

Advisory notes for the content reviewer (not examiner fixes; they do not change the copy):
- a. `exam-first.md` says the final answer is always the student's. Here the student never chooses the option: Sir writes "Answer: (A)" in s04 after saying "A ya B?". The guide's alternative ("sort before the checks") permits this lesson's single ask, so I do not mark it as a fix; a reviewer who prefers the rule could turn s04's "(A) or (B)?" into the ask instead of the sort, but that would conflict with the one-ask budget.
- b. `compare.json` warns that device "why" does not usually suit a `sort` ask.
- c. 360×640 wrong-first test reports a hidden card ("Interest on capital"); this is the screen reviewer's to judge.

Examiner verdict: PASS

Fixes: none (0).
