# Analysis: c12-acc-partnership-basics-02

Accountancy, Class 12, Chapter 1 (Accounting for Partnership: Basic Concepts). Teachers' bank Q5, case-based study, 4 marks (1 × 4).

**Verdict on the teachers' answer: no error found.** All four keys are right: (i) (D) ₹ 30,000, (ii) (C) Nil, (iii) (B) ₹ 30,000, (iv) (C) Nil. Every amount was recomputed in Python, each of the 16 printed options was traced to the working that produces it, the three rules were checked against NCERT, and the marks add up to 4. The question is clear and inside the syllabus. The text in `question.json` matches the bank's page images (`p003.png`, `p004.png`) word for word.

Four notes for the planner, the writer and the reviewers. None is a correction.

1. **Part (ii) is the one a sharp student will argue with.** NCERT says that when profit is short, "the profit will be effectively distributed in the ratio of interest on capital", which makes option (A) ₹ 60,000 sound like Babita's "share in profit". The answer of record is Nil: the ₹ 60,000 reaches her as interest on capital, and "share in profit" means her share of what is left after appropriations, which is nothing. The bank says this in a bracket: "(₹ 60,000 is her interest on capital, not her share of profit.)" The guide's board layout drops that bracket, so Sir must say it, in one sentence, when the answer is written.
2. **"Interest on capital is an appropriation"** (the bank's reason in part (i)) holds because the deed only "provides for interest on capital @ 10% p.a." and does not call it a charge. Do not bring in the "treated as a charge" case: the question does not ask it.
3. **The card.** The field `challenge` in `question.json` says the options must be typed inside the parts. That is no longer so: the guide (section 6) and `schema.md` give `question.subs` (each sub-question with its own four options) and a small card `{"type": "question", "only": n}` in each part's section. Use them. The wording of the case, the four stems and the 16 options stay exactly as the bank prints them.
4. **Source.** `question.json` gives "Competency-based question · teachers' bank", and the bank's file carries no year for Q5. The past-year bank holds the same case with parts (i) and (ii) as two 1-mark MCQs (`accountancy-ch01-q049`, `accountancy-ch01-q050`), with the same keys (D) and (C). Parts (iii) and (iv) are the teachers' own extensions. I have not added a year anywhere; use only what `question.json` says.

## 1. Pattern and format

- **Pattern: `situation-application`.** One firm is described once, then seen in three profit states: a profit of ₹ 90,000 (less than the interest due), a profit of ₹ 2,40,000 (more than the interest due) and a loss of ₹ 30,000. In each state the student must see which rule on interest on capital applies. Parts (iii) and (iv) are small what-ifs inside the case; the question as a whole stays `situation-application` (guide section 2, row "Case-based (Q5)"; section 4 gives this pattern 2.7% of the 2,177 past-year questions).
- **Format: `case`.** The copy is four sub-parts. Each has its label as a heading, one to five reasoning lines, and a green answer line "Answer: (D) ₹ 30,000" that carries the part's 1 mark. No Given / To find block (guide section 2). No journal, account or table: the bank's answer has none.
- **Why it is competency-based:** the textbook teaches "interest on capital = capital × rate" as a formula, and the rule "only out of profits" as a sentence. Here the formula gives ₹ 50,000 for Abha, and that is the wrong answer to part (i). The student must compare the interest due (₹ 1,50,000) with the profit and decide, three times, what is actually allowed: a part of it, all of it, or none of it. The profit sharing ratio 2 : 1 is given in the first sentence and is the wrong ratio to use in part (i).
- **Length for 4 marks:** main path 200 to 320 s, 3 to 4 asks (`formats.md`; the subject's `profile.json` changes only the 6-mark row). That is about a minute a part. Part (i) needs the most time, part (iv) the least.

## 2. Answer

| Part | Answer | In one line |
|---|---|---|
| (i) | **(D) ₹ 30,000** | Interest due is ₹ 1,50,000 but the profit is only ₹ 90,000, so the whole profit is given as interest in the ratio of interest due 1 : 2; Abha = ₹ 90,000 × 1/3. |
| (ii) | **(C) Nil** | The entire ₹ 90,000 is used up as interest on capital; nothing is left to share. |
| (iii) | **(B) ₹ 30,000** | Full interest ₹ 1,50,000 is allowed; remaining ₹ 90,000 is shared 2 : 1; Babita = ₹ 90,000 × 1/3. |
| (iv) | **(C) Nil** | Interest on capital is allowed only out of profits; in a year of loss none is allowed. |

1 mark each, 4 marks in all.

## 3. The copy, line by line

This is the teachers' `model_answer`, re-verified, in their order, laid out exactly as the guide lays out Q5 (section 2). "wrap" is `"wrap": true`, "indent" is `"indent": 1`. Blue working, green answer lines.

| # | Block | Content | Mark |
|---|---|---|---|
| 1 | `heading` | (i) Interest on capital allowed to Abha | |
| 2 | `write` | Abha: ₹ 5,00,000 × 10% = ₹ 50,000 | |
| 3 | `write` | Babita: ₹ 10,00,000 × 10% = ₹ 1,00,000 | |
| 4 | `write` wrap | Total due ₹ 1,50,000, but the profit is only ₹ 90,000. Interest on capital cannot exceed the profit. | |
| 5 | `write` | Ratio of interest due = 1 : 2 | |
| 6 | `write` | Abha = ₹ 90,000 × {1/3} = ₹ 30,000 | |
| 7 | `write` green | Answer: (D) ₹ 30,000 | 1 |
| 8 | `heading` | (ii) Babita's share in profit | |
| 9 | `write` wrap | The entire ₹ 90,000 goes as interest on capital (Abha ₹ 30,000, Babita ₹ 60,000). Nothing is left to share. | |
| 10 | `write` green | Answer: (C) Nil | 1 |
| 11 | `heading` | (iii) If the profit had been ₹ 2,40,000 | |
| 12 | `write` | Remaining = ₹ 2,40,000 − ₹ 1,50,000 | |
| 13 | `write` indent | = ₹ 90,000 | |
| 14 | `write` | Babita = ₹ 90,000 × {1/3} = ₹ 30,000 | |
| 15 | `write` green | Answer: (B) ₹ 30,000 | 1 |
| 16 | `heading` | (iv) If the firm had a loss of ₹ 30,000 | |
| 17 | `write` wrap | Interest on capital is allowed only out of profits. In a year of loss none is allowed. | |
| 18 | `write` green | Answer: (C) Nil | 1 |

Marks: 1 + 1 + 1 + 1 = 4.

Notes on the copy:
- **Lengths** (section 9): every plain line is 44 characters or less (the longest is 38), every marked line 40 or less (20 and 15), every wrapped line 110 or less (100, 107, 86). No line breaks a rule of `profile.json` → `never_on_screen`.
- **Line count.** The copy has 14 written lines and 4 headings. `exam-first.md` suggests 8 to 12 lines for 4 marks; the guide's own layout for this question has 14, and the guide is the subject's rule. Do not add lines. The limit that matters is the time: 320 s.
- **What the guide's layout leaves to Sir's voice.** These sentences are in the bank's answer but not on the board. Sir says each in one sentence; none carries a mark.
  - (i) "Interest on capital is an appropriation, so it cannot exceed the profit." The board keeps the second half. Also "50,000 : 1,00,000 = 1 : 2": the board writes only "Ratio of interest due = 1 : 2", so Sir says where 1 : 2 comes from (lines 2 and 3).
  - (ii) "(₹ 60,000 is her interest on capital, not her share of profit.)" See note 1 at the top: this sentence must be spoken.
  - (iii) "Profit ₹ 2,40,000 is more than the full interest of ₹ 1,50,000, so full interest is allowed." This is the decision of part (iii); the board goes straight to the subtraction, so Sir says it before line 12.
  - (iv) "even if the deed provides for it. The loss is simply shared 2 : 1." Spoken only; do not write Abha ₹ 20,000 and Babita ₹ 10,000 (not asked).
- **Fractions.** `{1/3}` is stacked. It appears twice and means two different things: in line 6 it is Abha's part of the ratio of interest due 1 : 2; in line 14 it is Babita's part of the profit sharing ratio 2 : 1. Sir must say which ratio each time.
- **Ratios** are written with spaces: `1 : 2`, `2 : 1`. Amounts have the rupee sign, a space and Indian commas. The minus in line 12 is `−`, not a hyphen.
- **Answer lines** carry the option's letter and its full text, as the bank writes them.

## 4. Concepts

1. **Interest on capital is an appropriation of profit.** It is allowed only when the deed provides for it, and only out of profit. Three cases follow, and the question has one of each:
   - profit is equal to or more than the interest due: full interest, and the rest is shared in the profit sharing ratio (part (iii));
   - profit is less than the interest due: the interest is restricted to the profit, which is given in the ratio of interest due (parts (i) and (ii));
   - loss: no interest on capital; the loss is shared in the profit sharing ratio (part (iv)).
2. **Two ratios, two jobs.** The ratio of interest due (here 1 : 2, the same as the capital ratio because the rate and the period are the same) divides a short profit. The profit sharing ratio (2 : 1) divides only what remains after the appropriations.

What the student must already know: interest on capital = opening capital × rate for a full year; how to turn a ratio into fractions (1 : 2 gives 1/3 and 2/3); that a deed's clause on interest on capital is followed, but within the profit.

## 5. The trap

- **"The firm earned a profit of ₹ 90,000 during the year."** This one figure decides parts (i) and (ii). It is smaller than the interest due of ₹ 1,50,000, which the question never prints: the student has to work it out and compare. A student who goes straight to capital × rate writes ₹ 50,000.
- **"sharing profits in the ratio of 2 : 1"**: the story gives this ratio first, and part (i) never uses it. A student who knows the profit is short but divides it 2 : 1 gives Abha ₹ 60,000, which is option (C). (Guide section 4: "a figure the story gives but the answer never uses".)
- **"interest on capital allowed"** (parts (i) and (iv)): allowed, not due. ₹ 50,000 is due; ₹ 30,000 is allowed; in the loss year nothing is allowed.
- **"Babita's share in profit"** (part (ii)): share in profit, not what Babita receives. She receives ₹ 60,000, all of it as interest on capital.
- **"Babita's share in the remaining profit (after interest on capital)"** (part (iii)): remaining profit, so ₹ 1,50,000 comes off first; and Babita is the "1" of 2 : 1, not the "2".
- **"suffered a loss of ₹ 30,000"** (part (iv)): "The partnership deed provides for interest on capital" tempts the student to allow it anyway.

## 6. Real mistakes

Each mistake below is one students of this chapter make, with the wrong answer it produces. Every wrong option the bank prints comes from one of them (traced in section 9), so the wrong options for the asks are ready.

| # | The mistake | The wrong answer it produces | Why it fails |
|---|---|---|---|
| 1 | Applies capital × rate and stops: never compares the interest due with the profit | (i) ₹ 50,000, option (A) | Interest on capital cannot exceed the profit. ₹ 1,50,000 due against ₹ 90,000 earned. |
| 2 | Sees the profit is short, but divides ₹ 90,000 in the profit sharing ratio 2 : 1 | (i) Abha = ₹ 90,000 × 2/3 = ₹ 60,000, option (C) | A short profit is given in the ratio of interest due, 1 : 2. The profit sharing ratio is for what remains after interest. |
| 3 | Takes the wrong partner's figure: capitals are given "respectively" and Babita's is the larger | (i) ₹ 1,00,000, option (B); (ii) ₹ 1,00,000, option (D) | ₹ 1,00,000 is Babita's interest due: not Abha's, not allowed in full, and not a share of profit. |
| 4 | Calls the interest Babita receives her share of profit | (ii) ₹ 60,000, option (A) | ₹ 60,000 is her interest on capital. After it, the profit left is nil. |
| 5 | Shares the profit 2 : 1 without first giving interest on capital | (ii) ₹ 90,000 × 1/3 = ₹ 30,000, option (B); (iii) ₹ 2,40,000 × 1/3 = ₹ 80,000, option (A) | The deed provides for interest on capital, so it is appropriated first. |
| 6 | Swaps the partners in 2 : 1 | (iii) ₹ 90,000 × 2/3 = ₹ 60,000, option (C) | 2/3 is Abha's share. Babita's is 1/3. |
| 7 | Gives everything Babita gets, not her share in the remaining profit | (iii) ₹ 1,00,000 + ₹ 30,000 = ₹ 1,30,000, option (D) | The question asks only for her share "in the remaining profit (after interest on capital)". |
| 8 | Allows interest on capital in a loss year because the deed provides for it | (iv) ₹ 50,000, option (A) | Interest on capital is allowed only out of profits. That would be right only if the deed made it a charge, and it does not. |
| 9 | Repeats the method of part (i) on the loss, or scales the interest down | (iv) ₹ 30,000 × 1/3 = ₹ 10,000, option (B); ₹ 50,000 × 1/3 = ₹ 16,667, option (D) | There is no profit to give. The answer is Nil, not a smaller amount. |

Two more wrong answers that are not among the printed options, usable in an ask on the deciding idea: "₹ 45,000" (₹ 90,000 shared equally) in part (i), and "₹ 20,000" (Abha's share of the loss, ₹ 30,000 × 2/3) in part (iv): that amount is debited to her as loss; it is not interest.

## 7. Where marks are won or lost

All four marks sit on the four answer lines. Each needs one decision, and the four decisions are different:

| Part | The decision | Suggested ask | Wrong options from |
|---|---|---|---|
| (i) | After lines 2 to 4 (interest due ₹ 1,50,000, profit ₹ 90,000): in which ratio is the ₹ 90,000 given? | `mcq` on the deciding idea, or a `catch` on the card for the words that decide it ("earned a profit of ₹ 90,000") before line 4 is written. Sir then writes lines 5 to 7. | mistake 1 (full ₹ 50,000 anyway), mistake 2 (2 : 1, Abha ₹ 60,000), equally (₹ 45,000) |
| (ii) | How much of the ₹ 90,000 is left to share? | The part's own question with its printed options, asked right after heading 8 and before line 9 is written. Fits a bet. | mistake 4 (₹ 60,000), mistake 5 (₹ 30,000), mistake 3 (₹ 1,00,000) |
| (iii) | Is full interest allowed now, and what is Babita's fraction of the remainder? | After lines 12 and 13: which working gives Babita's share. Right: ₹ 90,000 × {1/3}. | mistake 5 (₹ 2,40,000 × {1/3} = ₹ 80,000), mistake 6 (₹ 90,000 × {2/3} = ₹ 60,000), mistake 7 (₹ 1,00,000 + ₹ 30,000) |
| (iv) | Deed says 10%, the year shows a loss: is interest on capital allowed? | A two-way decision (allowed / not allowed), or the place for the lesson's one special interaction. | mistake 8 (₹ 50,000), mistake 9 (₹ 10,000, ₹ 16,667), ₹ 20,000 |

- **The answers repeat, and this is the main risk of the lesson** (guide section 7, item 12). "₹ 30,000" is on the board from line 6 and is the answer of part (iii). "Nil" is on the board from line 10 and is the answer of part (iv). "₹ 90,000" is the profit of part (i) and the remaining profit of part (iii). So:
  - in part (iii) do not ask for the final value or for the remaining profit: ask for the working or the fraction;
  - in part (iv) do not ask an `mcq` whose right option is the word "Nil": ask the decision (allowed or not allowed, and why);
  - in part (ii) the ask must come before line 9, because "Nothing is left to share" gives the answer away, and "Nil" must not be visible anywhere earlier.
- **One ask per part at most** (`formats.md`, case), 3 to 4 asks in all. If time allows only three, keep (i), (ii) and (iv): they are the three rules. Part (iii) is then Sir's, written in full; it is routine once the student has seen in part (i) why ₹ 1,50,000 matters.
- Half the mark lines must be the student's (`exam-first.md`): with asks on (i), (ii) and (iv), three of the four answer lines follow from the student's decision.
- **Sir writes without asking:** lines 2 and 3 (capital × 10%), the total ₹ 1,50,000, the subtraction in line 12. Never ask on plain multiplication or subtraction (guide section 7, item 13).
- **Never ask** about a story detail (the clay toys, the date) or about the journal entry or the account: the question asks for neither.
- **A special interaction that fits:** the three profit states against the fixed interest due (the profit bar of guide section 6, driving a `slider`), or an `examine` of a wrong copy of part (i) ("Abha = ₹ 90,000 × {2/3} = ₹ 60,000": find the wrong line). The planner chooses by `lessons/VARIETY.md` and by what the sibling lessons `c12-acc-partnership-basics-01` and `-03` use.

## 8. Figures and tables

- **The answer needs no figure and no table** (`answer_tables` is empty; the bank's solution is lines only). Do not add an Appropriation Account or a summary table: neither is asked.
- **The question card:**
  - `question.source.text`: the case, 58 words, 316 characters, unchanged.
  - `question.text`: "Read the following hypothetical situation and answer the questions that follow." The bank prints this line above the case; the card shows the case box above it (noted in `question.json`).
  - `question.subs`: four entries, each with the stem as `text` and its four options, exactly as printed. In each part's section a small card `{"type": "question", "only": n}` (n = 0 to 3) keeps that part's stem and options in view.
- **Pieces to mark on the card** (`underline` for givens, `highlight` for what is asked, never `circle`). Each occurs exactly once (section 9):

| Key | Words | Where | Used in |
|---|---|---|---|
| `ratio` | sharing profits in the ratio of 2 : 1 | case | (iii), and the trap of (i) |
| `capA` | ₹ 5,00,000 | case | (i) |
| `capB` | ₹ 10,00,000 | case | (i) |
| `rate` | interest on capital @ 10% p.a. | case | (i) |
| `profit` | earned a profit of ₹ 90,000 | case | (i), (ii): the deciding words |
| | share in profit | stem (ii) | (ii) |
| | remaining profit (after interest on capital) | stem (iii) | (iii) |
| | ₹ 2,40,000 | stem (iii) | (iii) |
| | loss of ₹ 30,000 | stem (iv) | (iv) |

- **Optional figure, not in the bank: the profit bar** (guide section 6). An SVG computed in Python, to scale, with a fixed marker at the interest due ₹ 1,50,000 and one bar per state:

| Part | State | Profit | Against the interest due | Interest allowed (Abha, Babita) | Left to share (Abha, Babita) |
|---|---|---|---|---|---|
| `st0` | as given | ₹ 90,000 | 0.60 of it | ₹ 30,000, ₹ 60,000 | Nil |
| `st1` | part (iii) | ₹ 2,40,000 | 1.60 of it | ₹ 50,000, ₹ 1,00,000 | ₹ 90,000: ₹ 60,000, ₹ 30,000 |
| `st2` | part (iv) | loss of ₹ 30,000 | below zero (−0.20) | Nil, Nil | loss: ₹ 20,000, ₹ 10,000 |

  The script must assert these values (they are computed in section 9). The loss bar goes to the other side of zero, in red. If the figure is used, it is the lesson's one special interaction; if not, the lesson has no figure.
- **What must stay hidden:**
  - ₹ 1,50,000 (total due) is not on the card; it appears only when Sir writes line 4. If part (i) uses a `catch` for the deciding words, it comes after lines 2 and 3 and before line 4.
  - The split ₹ 30,000 and ₹ 60,000 must not appear (on the board, in a figure label or in a word card) before the ask of part (i).
  - "Nil" and "Nothing is left" must not appear before the ask of part (ii).
  - In the profit bar, no state label may show an answer (₹ 30,000, Nil) before the ask it belongs to: `validate.py` fails a right answer that is visible in a slider state or a word card.
  - The small card of a part shows that part's four options from the start; that is the exam paper, and it is fine. The ask on the deciding idea still comes before the option is written.

## 9. Checks

**Rules against NCERT** (Accountancy, Partnership Accounts, Class 12, Chapter 1 "Accounting for Partnership: Basic Concepts", Reprint 2026-27; text taken from the official PDF `https://ncert.nic.in/textbook/pdf/leac101.pdf`, since `pipeline/tools/ncert.py` holds only Physics, Chemistry and Biology):

| Line of the teachers' answer | NCERT's words | Result |
|---|---|---|
| (i) "it cannot exceed the profit. The whole profit is given as interest in the ratio of interest due" | Section 1.5.2, page 18: "if in a year, the profit of the firm is less than the amount due to the partners as interest on capital, the payment of interest will be restricted to the amount of profits. In that case, the profit will be effectively distributed in the ratio of interest on capital of each partner." Illustration 7 (d), page 19: profit Rs. 14,000 against interest due Rs. 28,000 (Rs. 12,000 and Rs. 16,000): "credited with Rs. 6,000 and Rs. 8,000 ... sharing the firm's profit in the ratio of interest on capital, i.e., 3:4." | matches; same method |
| (iii) "Profit ... is more than the full interest ..., so full interest is allowed. Remaining profit ... Babita's share = ₹ 90,000 × 1/3" | Illustration 7 (c), page 19: "As the profit is sufficient to pay interest at agreed rate, the whole amount of interest on capital shall be allowed and the remaining profit ... shall be shared by the partners in their profit sharing ratio." | matches |
| (iv) "In a year of loss no interest on capital is allowed, even if the deed provides for it. The loss is simply shared 2 : 1." | Page 18: "the interest on capital is allowed only when the firm has earned profit during the accounting year. Hence, no interest will be allowed during the year the firm has incurred net loss". Illustration 7 (b), page 19: "no interest on capital will be allowed to any partner. The firm's loss will however be shared by the partners in their profit sharing ratio." Note on page 9: "In case firm suffers a loss, no interest on capital, salary, remuneration is to be allowed to partners." | matches |
| (ii) "Nothing is left to share in the profit sharing ratio, so Babita's share in profit is nil." | Follows from the first row: the whole profit goes as interest. NCERT has no separate sentence for it; see note 1 at the top. | consistent |

**The same case in the past-year bank** (`data/pyq-bank/out/accountancy.json`): `accountancy-ch01-q049` is part (i), answer "(D) ₹30,000", worked the same way (1 : 2, Abha ₹ 30,000, Babita ₹ 60,000); `accountancy-ch01-q050` is part (ii), answer "(C) Nil" ("No profit is left, so Babita's share in profit = Nil"). No conflict with the teachers' answer.

**The bank's pages:** `data/sme-cbq/pages/accountancy/p003.png` and `p004.png` read against `question.json`: case, four stems, 16 options, solution lines and the four [1] marks all agree.

**Python** (every amount, every option, the marks, the board lines, the card pieces, the optional figure). Run from the project root:

```python
import json, re
from fractions import Fraction as F
q = json.load(open('lessons/accountancy/c12-acc-partnership-basics-02/question.json'))
case = q['question']['source']['text']

def ind(n):                      # Indian commas
    n = int(n); s = str(abs(n))
    if len(s) > 3:
        h, t = s[:-3], s[-3:]
        h = re.sub(r'(?<=\d)(?=(\d\d)+$)', ',', h); s = h + ',' + t
    return ('-' if n < 0 else '') + '₹ ' + s

capA, capB, rate = 500000, 1000000, F(10, 100)
psA, psB = F(2, 3), F(1, 3)      # profit sharing ratio 2 : 1
dueA, dueB = capA * rate, capB * rate
due = dueA + dueB
print('due:', ind(dueA), ind(dueB), 'total', ind(due), '| ratio of interest due', F(dueA, dueB))

def appropriate(profit):
    """interest allowed to A, B; share of remaining profit (or loss) of A, B"""
    if profit <= 0:   iA = iB = 0
    elif profit < due: iA, iB = profit * dueA / due, profit * dueB / due
    else:             iA, iB = dueA, dueB
    rest = profit - iA - iB
    return iA, iB, rest * psA, rest * psB

for name, p in (('(i),(ii) profit 90,000', 90000), ('(iii) profit 2,40,000', 240000), ('(iv) loss 30,000', -30000)):
    iA, iB, sA, sB = appropriate(p)
    assert iA + iB + sA + sB == p
    print(f'{name}: interest A {ind(iA)}, B {ind(iB)} | share A {ind(sA)}, B {ind(sB)} | adds to {ind(iA+iB+sA+sB)}')

right = {'(i)': appropriate(90000)[0], '(ii)': appropriate(90000)[3], '(iii)': appropriate(240000)[3], '(iv)': appropriate(-30000)[0]}
key = {'(i)': 'D', '(ii)': 'C', '(iii)': 'B', '(iv)': 'C'}
print('\noptions: the printed value, and the working that produces it')
how = {
 '(i)':  {'A': ('full interest, profit ignored', dueA), 'B': ("Babita's full interest", dueB),
          'C': ('90,000 in the profit sharing ratio 2 : 1 (also Babita\'s 90,000 x 2/3)', 90000 * psA), 'D': ('90,000 x 1/3', 90000 * dueA / due)},
 '(ii)': {'A': ("her interest on capital, 90,000 x 2/3", 90000 * dueB / due), 'B': ('90,000 x 1/3, no interest deducted', 90000 * psB),
          'C': ('90,000 - 90,000 = 0 left', 0), 'D': ('her full interest due', dueB)},
 '(iii)':{'A': ('2,40,000 x 1/3, interest not deducted', 240000 * psB), 'B': ('(2,40,000 - 1,50,000) x 1/3', (240000 - due) * psB),
          'C': ("90,000 x 2/3, Abha's share", (240000 - due) * psA), 'D': ('interest 1,00,000 + share 30,000', dueB + (240000 - due) * psB)},
 '(iv)': {'A': ('full interest in a loss year', dueA), 'B': ('30,000 x 1/3, the loss split like part (i)', 30000 * dueA / due),
          'C': ('loss: none allowed', 0), 'D': ('50,000 x 1/3', round(dueA / 3))},
}
for i, part in enumerate(q['question']['parts']):
    lab = part.split(' ')[0]
    opts = dict(re.findall(r'\(([A-D])\) (₹ [\d,]+|Nil)', part))
    for L, txt in opts.items():
        val = 0 if txt == 'Nil' else int(txt.replace('₹ ', '').replace(',', ''))
        why, calc = how[lab][L]
        assert val == calc, (lab, L, val, calc)
        tag = 'RIGHT' if L == key[lab] else ''
        if L == key[lab]: assert calc == right[lab]
        print(f'  {lab} ({L}) {txt:<11} = {why} {tag}')
print('  not printed: Abha\'s share of the loss in (iv) =', ind(30000 * psA), '| 90,000 shared equally in (i) =', ind(45000), '| 50,000/3 =', float(dueA / 3))

# the teachers' answer lines against the key
ans = [l['line'] for l in q['model_answer'] if 'mark' in l]
marks = [int(l['mark']) for l in q['model_answer'] if 'mark' in l]
print('\nmodel answers:', ans); print('marks:', marks, 'sum', sum(marks), '== question marks', q['marks'], sum(marks) == q['marks'])
for a, (lab, L) in zip(ans, key.items()): assert f'({L})' in a, (a, lab)

# the board copy (guide section 2, Q5): line lengths and screen rules
copy = [
 ('heading', '(i) Interest on capital allowed to Abha', 0),
 ('write', 'Abha: ₹ 5,00,000 × 10% = ₹ 50,000', 0),
 ('write', 'Babita: ₹ 10,00,000 × 10% = ₹ 1,00,000', 0),
 ('wrap', 'Total due ₹ 1,50,000, but the profit is only ₹ 90,000. Interest on capital cannot exceed the profit.', 0),
 ('write', 'Ratio of interest due = 1 : 2', 0),
 ('write', 'Abha = ₹ 90,000 × {1/3} = ₹ 30,000', 0),
 ('write', 'Answer: (D) ₹ 30,000', 1),
 ('heading', "(ii) Babita's share in profit", 0),
 ('wrap', 'The entire ₹ 90,000 goes as interest on capital (Abha ₹ 30,000, Babita ₹ 60,000). Nothing is left to share.', 0),
 ('write', 'Answer: (C) Nil', 1),
 ('heading', '(iii) If the profit had been ₹ 2,40,000', 0),
 ('write', 'Remaining = ₹ 2,40,000 − ₹ 1,50,000', 0),
 ('indent', '= ₹ 90,000', 0),
 ('write', 'Babita = ₹ 90,000 × {1/3} = ₹ 30,000', 0),
 ('write', 'Answer: (B) ₹ 30,000', 1),
 ('heading', '(iv) If the firm had a loss of ₹ 30,000', 0),
 ('wrap', 'Interest on capital is allowed only out of profits. In a year of loss none is allowed.', 0),
 ('write', 'Answer: (C) Nil', 1),
]
prof = json.load(open('subjects/accountancy/profile.json'))
print('\nboard copy:')
for kind, t, m in copy:
    lim = 110 if kind == 'wrap' else (40 if m else 44)
    bad = [msg for rx, msg in prof['never_on_screen'] if re.search(rx, t)]
    print(f'  {len(t):>3}/{lim:<3} {"OK " if len(t) <= lim and not bad else "BAD"} [{m or " "}] {kind:<7} {t}', bad or '')
print('  written lines:', sum(k != 'heading' for k, _, _ in copy), '| headings:', sum(k == 'heading' for k, _, _ in copy), '| marks:', sum(m for _, _, m in copy))

# pieces of the case that can be underlined: each must occur exactly once
for k, w in (('ratio', 'sharing profits in the ratio of 2 : 1'), ('capA', '₹ 5,00,000'), ('capB', '₹ 10,00,000'),
             ('rate', 'interest on capital @ 10% p.a.'), ('profit', 'earned a profit of ₹ 90,000')):
    print(f'  card piece {k}: "{w}" occurs {case.count(w)} time(s)')
for i, w in ((1, 'share in profit'), (2, '₹ 2,40,000'), (2, 'remaining profit (after interest on capital)'), (3, 'loss of ₹ 30,000')):
    print(f'  sub {i} piece: "{w}" occurs {q["question"]["parts"][i].split(chr(10))[0].count(w)} time(s)')
print('case: words', len(case.split()), 'chars', len(case))

# optional profit bar: each state as a fraction of the interest due
for n, p in (('st0', 90000), ('st1', 240000), ('st2', -30000)):
    print(f'  {n}: {ind(p)} = {float(F(p, due)):.2f} of the interest due; at 1 px per ₹ 1,000: {p/1000:g} px (due line at {due/1000:g} px)')
```

Output:

```
due: ₹ 50,000 ₹ 1,00,000 total ₹ 1,50,000 | ratio of interest due 1/2
(i),(ii) profit 90,000: interest A ₹ 30,000, B ₹ 60,000 | share A ₹ 0, B ₹ 0 | adds to ₹ 90,000
(iii) profit 2,40,000: interest A ₹ 50,000, B ₹ 1,00,000 | share A ₹ 60,000, B ₹ 30,000 | adds to ₹ 2,40,000
(iv) loss 30,000: interest A ₹ 0, B ₹ 0 | share A -₹ 20,000, B -₹ 10,000 | adds to -₹ 30,000

options: the printed value, and the working that produces it
  (i) (A) ₹ 50,000    = full interest, profit ignored 
  (i) (B) ₹ 1,00,000  = Babita's full interest 
  (i) (C) ₹ 60,000    = 90,000 in the profit sharing ratio 2 : 1 (also Babita's 90,000 x 2/3) 
  (i) (D) ₹ 30,000    = 90,000 x 1/3 RIGHT
  (ii) (A) ₹ 60,000    = her interest on capital, 90,000 x 2/3 
  (ii) (B) ₹ 30,000    = 90,000 x 1/3, no interest deducted 
  (ii) (C) Nil         = 90,000 - 90,000 = 0 left RIGHT
  (ii) (D) ₹ 1,00,000  = her full interest due 
  (iii) (A) ₹ 80,000    = 2,40,000 x 1/3, interest not deducted 
  (iii) (B) ₹ 30,000    = (2,40,000 - 1,50,000) x 1/3 RIGHT
  (iii) (C) ₹ 60,000    = 90,000 x 2/3, Abha's share 
  (iii) (D) ₹ 1,30,000  = interest 1,00,000 + share 30,000 
  (iv) (A) ₹ 50,000    = full interest in a loss year 
  (iv) (B) ₹ 10,000    = 30,000 x 1/3, the loss split like part (i) 
  (iv) (C) Nil         = loss: none allowed RIGHT
  (iv) (D) ₹ 16,667    = 50,000 x 1/3 
  not printed: Abha's share of the loss in (iv) = ₹ 20,000 | 90,000 shared equally in (i) = ₹ 45,000 | 50,000/3 = 16666.666666666668

model answers: ['**Answer:** (D) ₹ 30,000', '**Answer:** (C) Nil', '**Answer:** (B) ₹ 30,000', '**Answer:** (C) Nil']
marks: [1, 1, 1, 1] sum 4 == question marks 4 True

board copy:
   39/44  OK  [ ] heading (i) Interest on capital allowed to Abha 
   33/44  OK  [ ] write   Abha: ₹ 5,00,000 × 10% = ₹ 50,000 
   38/44  OK  [ ] write   Babita: ₹ 10,00,000 × 10% = ₹ 1,00,000 
  100/110 OK  [ ] wrap    Total due ₹ 1,50,000, but the profit is only ₹ 90,000. Interest on capital cannot exceed the profit. 
   29/44  OK  [ ] write   Ratio of interest due = 1 : 2 
   34/44  OK  [ ] write   Abha = ₹ 90,000 × {1/3} = ₹ 30,000 
   20/40  OK  [1] write   Answer: (D) ₹ 30,000 
   29/44  OK  [ ] heading (ii) Babita's share in profit 
  107/110 OK  [ ] wrap    The entire ₹ 90,000 goes as interest on capital (Abha ₹ 30,000, Babita ₹ 60,000). Nothing is left to share. 
   15/40  OK  [1] write   Answer: (C) Nil 
   39/44  OK  [ ] heading (iii) If the profit had been ₹ 2,40,000 
   35/44  OK  [ ] write   Remaining = ₹ 2,40,000 − ₹ 1,50,000 
   10/44  OK  [ ] indent  = ₹ 90,000 
   36/44  OK  [ ] write   Babita = ₹ 90,000 × {1/3} = ₹ 30,000 
   20/40  OK  [1] write   Answer: (B) ₹ 30,000 
   39/44  OK  [ ] heading (iv) If the firm had a loss of ₹ 30,000 
   86/110 OK  [ ] wrap    Interest on capital is allowed only out of profits. In a year of loss none is allowed. 
   15/40  OK  [1] write   Answer: (C) Nil 
  written lines: 14 | headings: 4 | marks: 4
  card piece ratio: "sharing profits in the ratio of 2 : 1" occurs 1 time(s)
  card piece capA: "₹ 5,00,000" occurs 1 time(s)
  card piece capB: "₹ 10,00,000" occurs 1 time(s)
  card piece rate: "interest on capital @ 10% p.a." occurs 1 time(s)
  card piece profit: "earned a profit of ₹ 90,000" occurs 1 time(s)
  sub 1 piece: "share in profit" occurs 1 time(s)
  sub 2 piece: "₹ 2,40,000" occurs 1 time(s)
  sub 2 piece: "remaining profit (after interest on capital)" occurs 1 time(s)
  sub 3 piece: "loss of ₹ 30,000" occurs 1 time(s)
case: words 58 chars 316
  st0: ₹ 90,000 = 0.60 of the interest due; at 1 px per ₹ 1,000: 90 px (due line at 150 px)
  st1: ₹ 2,40,000 = 1.60 of the interest due; at 1 px per ₹ 1,000: 240 px (due line at 150 px)
  st2: -₹ 30,000 = -0.20 of the interest due; at 1 px per ₹ 1,000: -30 px (due line at 150 px)
```

Result: all assertions pass. The four keys of the teachers' answer are right, each of the 12 wrong options is the result of a named mistake, the marks add up to 4, and every board line is inside its limit.

## 10. Words a student may not know

| Word | Meaning for the word card |
|---|---|
| Partnership deed | The written agreement among the partners. What it says is followed; where it is silent, the Indian Partnership Act, 1932 applies. |
| Interest on capital | A return a partner gets on the money kept in the firm, at the rate the deed gives. Allowed only if the deed provides for it. |
| p.a. (per annum) | For one full year. |
| Appropriation | A division of the profit among the partners (interest on capital, salary, commission, share of profit). It can be made only when there is profit, and only up to the profit. |
| Charge (against profit) | An expense that must be paid whether there is profit or not, such as rent or interest on a partner's loan. Interest on capital is not a charge unless the deed says so. |
| Interest due / interest allowed | Due: capital × rate. Allowed: what the profit actually permits. The question asks for "allowed". |
| Profit sharing ratio | The ratio in which partners share what is left after the appropriations, and in which they share a loss. Here 2 : 1. |
| Ratio of interest due | The interest due to each partner set side by side: ₹ 50,000 : ₹ 1,00,000 = 1 : 2. A short profit is given in this ratio. |
| Remaining profit (divisible profit) | Profit less interest on capital and other appropriations. Only this is shared in the profit sharing ratio. |
| Nil | Nothing; zero. Written as a word in the answer. |
| Respectively | In the same order: ₹ 5,00,000 is Abha's capital and ₹ 10,00,000 is Babita's. |
| Hypothetical situation | A made-up case, used to test the rule. |
