# Analysis · c12-acc-partnership-basics-03

Accountancy · Class 12 · Chapter 1 Accounting for Partnership: Basic Concepts · 6 marks · Long answer · teachers' bank Q6 (pages 4 to 6).

## At the top: what the check of the teachers' answer found

**No error. Every figure, side, rule and mark of the teachers' answer is correct.** All four working notes, both accounts (all 14 rows, the inner columns, the totals, the three closing balances) and the marks (½ + ½ + 3 + 2 = 6) were recomputed in Python and agree with the bank (section 9). The rules were checked against the NCERT chapter. The question is clear, complete and inside the syllabus. The lesson can go ahead.

Nothing in the answer is changed. Five things are reported so that nothing is decided silently:

| # | Where | What was found | What to do |
|---|---|---|---|
| 1 | Capital Accounts, first credit row: `By Balance b/d` | The firm "started … on 1st April, 2024", so the capitals are brought in that day; there is no balance from an earlier year. NCERT's proforma (Fig. 1.2) has two different rows: "Balance b/d (opening balance)" and "Bank (fresh capital introduced)". The stricter wording here would be `By Bank A/c`. The amounts and the side are right, so no figure changes. | **Keep the bank's `By Balance b/d`** (answer of record). It is a point for the teachers to decide, not for the lesson. Sir must not say "pichhle saal ka balance"; he can say "opening capital". |
| 2 | Capital Accounts, wording of rows and the period line | The guide's copy of Q6 (section 2) and the block test write `To Drawings A/c`, `To Interest on Drawings A/c`, `By Interest on Capital A/c`, `By Salary A/c`, `By Commission A/c`, and add the line "for the year ended 31st March, 2025". The bank's page (p005.png) writes `To Drawings`, `To Interest on Drawings`, `By Interest on Capital`, `By Salary`, `By Commission`, and has **no** period line under "Partners' Capital Accounts". NCERT's proforma also writes these rows without "A/c". | Use the **bank's** wording: the guide itself says the page images are the truth for tables. `checks.py` does not ask for "A/c" in account rows (only in a journal), and asks for the period line only on the Appropriation Account. |
| 3 | `question.json` → `challenge`, and the note and `fits_today` in `answer_tables[1]` | They say no block can show the 8-column Capital Accounts. That is out of date: the `account` block with `"partners"` now exists (`subjects/accountancy/blocks.js`, item `c1` of `pipeline/tests/all-blocks`). These notes are the intake's, not the teachers'. | Use `account` with `"partners": ["Aarav", "Kabir", "Zoya"]` (section 8). Do **not** use the two `fits_today` tables. |
| 4 | Working lines longer than a board line | Some bank lines do not fit 44 characters (or 110 wrapped): the first sentence of Working Note 1, "Net profit for appropriation = …", the headings of Working Notes 1 and 4, and the Checks line. They are cut the way the guide's copy of Q6 cuts them. No amount is dropped. Each cut is marked in section 3. What leaves the board: "(Section 13(d), Indian Partnership Act, 1932)", "deducted before the Appropriation Account", "for appropriation" in "Net profit for appropriation", and the long form of the Checks line. Sir says these aloud. | As in section 3. |
| 5 | "Section 13(d), Indian Partnership Act, 1932" | The **rule** (6% p.a. on a partner's loan when there is no agreement) is confirmed in NCERT, page 4. NCERT gives no Section number. Section 13(d) is the right clause of the Act as I know its text ("a partner making … any payment or advance beyond the amount of capital he has agreed to subscribe, is entitled to interest thereon at the rate of six per cent per annum"), but I could not open the Act on India Code to read it (the page needs a browser). | The guide's board line leaves the Section out, so nothing on screen depends on it. If Sir names it, he says it exactly as the bank writes it. |

One small point on the marks: the ½ of Working Note 3 sits on Kabir's result line, but it is the one mark for the whole note (both partners' interest on drawings). The bank does not split the 3 of the Appropriation Account or the 2 of the Capital Accounts row by row; the lesson must not invent a split.

## 1. Pattern and format

- **Pattern:** `procedure-or-format` (Routine working group). The question says "Prepare the Profit and Loss Appropriation Account and the Partners' Capital Accounts": a fixed procedure that ends in two accounts in a fixed format. This is the most common Accountancy pattern in the past-year papers (42.0%; 349 questions at 6 marks).
- **Format:** `table`. The copy is: Working Notes 1 to 4 as lines → the Appropriation Account → the Capital Accounts → a check line. This is the guide's row "Two accounts (Q6) · 6 = ½ + ½ + 3 + 2". 5 of the 6 marks sit on the two accounts. There is no Given / To find block.
- **What is competency-based here, said plainly:** the format itself is routine and can be learnt by heart. The competency is in the **four decisions before the format**, none of which the question hands over:
  1. The profit given is not the profit to be appropriated. The student must read "**before** interest on Aarav's loan" and see that one more charge has to come off first.
  2. The deed gives a rate for capital (8%) and for drawings (6%) but "is silent" on loans. The student must use the Act's rule (6% p.a.), not the deed's 8%, and not "silent, so nothing".
  3. Two things begin on 1st October (Aarav's loan and Kabir's withdrawal): both run 6 months, but one is a charge credited to a Loan Account and the other is drawings with interest in the Capital Account. A third pattern, "at the end of every month", needs the average period of 5½ months.
  4. Kabir's commission is "5% of the net profit as shown by the Profit and Loss Account": the base depends on decision 1 (₹ 3,20,000, not ₹ 3,23,000).
  One wrong decision at the top runs through commission, divisible profit, all three shares and all three closing balances. The concept used: **charge against profit versus appropriation of profit**, in a situation where the question hides the charge inside the profit figure.

## 2. Answer

- **Profit and Loss Appropriation Account** for the year ended 31st March, 2025: net profit brought in ₹ 3,20,000 (after ₹ 3,000 interest on Aarav's loan); both sides total **₹ 3,24,500**; profit transferred: **Aarav ₹ 70,600, Kabir ₹ 70,600, Zoya ₹ 35,300** (₹ 1,76,500 in 2 : 2 : 1).
- **Partners' Capital Accounts:** Balance c/d **Aarav ₹ 5,95,300, Kabir ₹ 4,77,400, Zoya ₹ 2,87,300** (totals ₹ 7,18,600, ₹ 5,18,600, ₹ 2,87,300).
- Aarav's loan interest of ₹ 3,000 is credited to his **Loan** A/c; it appears in neither account asked.

## 3. The copy, line by line

The teachers' order, wording and marks, laid out as the guide's copy of Q6. "Bank" = the bank's own line. "Bank, cut" = the bank's line shortened to fit; what was cut is named. Lengths were checked the way `validate.py` counts them (section 9, part D): no line is over its limit.

**Working notes (½ + ½)**

| # | Block | Text | Mark | Note |
|---|---|---|---|---|
| 1 | `heading` | Working Note 1: Interest on Aarav's loan | | bank, cut: "(a charge, not an appropriation)" moves into line 2 |
| 2 | `write wrap` (red: the trap line) | The deed is silent, so interest is allowed @ 6% p.a. It is a charge: credited to Aarav's Loan A/c. | | bank, cut (the bank's sentence is 237 characters): see row 4 of the table at the top |
| 3 | `write` | `Interest = ₹ 1,00,000 × {6/100} × {6/12}` | | bank |
| 4 | `write` indent | `= ₹ 3,000` | | bank |
| 5 | `write` | `Net profit = ₹ 3,23,000 − ₹ 3,000` | | bank, cut: "for appropriation" (51 characters with it) |
| 6 | `write` indent | `= ₹ 3,20,000` | **½** | bank |
| 7 | `heading` | Working Note 2: Interest on capital @ 8% | | bank |
| 8 | `write` | `Aarav: ₹ 6,00,000 × 8% = ₹ 48,000` | | bank, one line cut at ";" into three |
| 9 | `write` | `Kabir: ₹ 4,00,000 × 8% = ₹ 32,000` | | bank |
| 10 | `write` | `Zoya: ₹ 2,00,000 × 8% = ₹ 16,000` | | bank |
| 11 | `write` | `Total ₹ 96,000` | | bank; no mark |
| 12 | `heading` | Working Note 3: Interest on drawings @ 6% | | bank |
| 13 | `write wrap` | Aarav: ₹ 10,000 at the end of every month = ₹ 1,20,000; average period = 5½ months. | | bank |
| 14 | `write` | `Interest = ₹ 1,20,000 × {6/100} × {5.5/12}` | | bank |
| 15 | `write` indent | `= ₹ 3,300` | | bank |
| 16 | `write wrap` | Kabir: ₹ 40,000 for 6 months (1st October to 31st March). | | bank, whole (57 characters, so it wraps). The guide's short form "Kabir: ₹ 40,000 for 6 months" also fits one line if room is short |
| 17 | `write` | `Interest = ₹ 40,000 × {6/100} × {6/12}` | | bank |
| 18 | `write` indent | `= ₹ 1,200` | **½** | bank; the one mark of Working Note 3 |
| 19 | `heading` | Working Note 4: Salary, commission, divisible profit | | bank, "and" cut as in the guide |
| 20 | `write` | `Zoya's salary = ₹ 3,000 × 12 = ₹ 36,000` | | bank |
| 21 | `write` | `Kabir's commission = 5% of ₹ 3,20,000` | | bank |
| 22 | `write` indent | `= ₹ 16,000` | | bank |
| 23 | `write wrap` | Divisible profit = 3,20,000 + 4,500 − 96,000 − 36,000 − 16,000 = ₹ 1,76,500 | | bank; no mark |
| 24 | `write wrap` | Shared 2 : 2 : 1: Aarav ₹ 70,600; Kabir ₹ 70,600; Zoya ₹ 35,300 | | bank, whole (63 characters, wraps). The guide's short form "Aarav, Kabir ₹ 70,600 each; Zoya ₹ 35,300" drops the ratio; prefer the bank's line |

**Profit and Loss Appropriation Account (3)**: `account`, `"id": "a1"`, `"hold": true`

```
title  "Profit and Loss Appropriation Account"      period "for the year ended 31st March, 2025"
dr  0 ["To Interest on Capital :", ""]               cr  0 ["By Profit and Loss A/c (Net Profit)", "3,20,000"]
    1 ["› Aarav 48,000", ""]                             1 ["By Interest on Drawings :", ""]
    2 ["› Kabir 32,000", ""]                             2 ["› Aarav 3,300", ""]
    3 ["› Zoya 16,000", "96,000"]                        3 ["› Kabir 1,200", "4,500"]
    4 ["To Zoya's Salary", "36,000"]
    5 ["To Kabir's Commission", "16,000"]
    6 ["To Profit transferred to :", ""]
    7 ["› Aarav's Capital A/c 70,600", ""]
    8 ["› Kabir's Capital A/c 70,600", ""]
    9 ["› Zoya's Capital A/c 35,300", "1,76,500"]
total ["3,24,500", "3,24,500"]                       mark "3" on the last reveal, ["total"]
```

Exactly the bank's rows (page p005.png). The bank's inner column is typed in the sub-lines, the outer figure on the last sub-line (guide, section 6).

**Partners' Capital Accounts (2)**: `account` with `"partners": ["Aarav", "Kabir", "Zoya"]`, `"hold": true`

```
title  "Partners' Capital Accounts"                  (no period line on the bank's page)
dr  0 ["To Drawings", "1,20,000", "40,000", "–"]
    1 ["To Interest on Drawings", "3,300", "1,200", "–"]
    2 ["To Balance c/d", "5,95,300", "4,77,400", "2,87,300"]
cr  0 ["By Balance b/d", "6,00,000", "4,00,000", "2,00,000"]
    1 ["By Interest on Capital", "48,000", "32,000", "16,000"]
    2 ["By Salary", "–", "–", "36,000"]
    3 ["By Commission", "–", "16,000", "–"]
    4 ["By P&L Appropriation A/c", "70,600", "70,600", "35,300"]
total [["7,18,600", "5,18,600", "2,87,300"], ["7,18,600", "5,18,600", "2,87,300"]]      mark "2" on the last reveal, ["total"]
```

The bank's wording (see row 2 of the table at the top). Reveal the credit rows, then the debit rows, `To Balance c/d` last before the totals.

**Check line**

| # | Block | Text | Mark | Note |
|---|---|---|---|---|
| 25 | `write wrap` (green) | Checks: both accounts tally. Loan interest ₹ 3,000 goes to Aarav's Loan A/c, not his Capital A/c. | | bank, cut (the bank's line is 192 characters). Sir says the figure ₹ 3,24,500 |

**Marks: ½ (line 6) + ½ (line 18) + 3 (Appropriation Account) + 2 (Capital Accounts) = 6.**

Length: 6 marks → 330 to 520 s of main path, 4 to 6 asks (`profile.json`). The copy is long (24 working lines and two accounts), so lines 8 to 11, 20 and 23 to 24 are Sir's, written quickly. The Loan Account is not asked and is not drawn.

## 4. Concepts

1. **Charge against profit versus appropriation of profit.** Interest on a partner's loan is a charge: it is owed whether or not there is profit, it is deducted in the Profit and Loss Account, and it is credited to the partner's Loan A/c. Interest on capital, salary and commission to partners are appropriations: they are given out of profit, on the debit side of the Profit and Loss Appropriation Account, and (capitals fluctuating) credited to the Capital Accounts. Interest on drawings is the firm's gain: credit side of the Appropriation Account, debit side of the Capital Account.
2. **Deed first, Act when the deed is silent.** The deed gives interest on capital, interest on drawings, salary and commission, so all four are allowed at the deed's terms. On loans the deed is silent, so the Act's 6% p.a. applies.

The student must already know: the T-shape of an account ("To" on the debit side, "By" on the credit side, level totals); simple interest for part of a year (months ÷ 12); the average period for drawings made every month (6½ at the beginning, 6 in the middle, 5½ at the end); that "fluctuating" means one Capital Account per partner which takes every item; and that Balance c/d is the balancing figure on the debit side.

## 5. The trap

The profit in the question is **not** the figure that opens the Appropriation Account. Three phrases, read together:

- "The deed is **silent** about interest on partners' loans." → interest is still due, at 6% p.a.
- "The net profit …, **before** interest on Aarav's loan, was ₹ 3,23,000." → ₹ 3,000 comes off first; the Appropriation Account opens with ₹ 3,20,000.
- "a commission of 5% of the net profit **as shown by the Profit and Loss Account**" → 5% of ₹ 3,20,000 = ₹ 16,000, not 5% of ₹ 3,23,000 = ₹ 16,150.

A second, smaller trap sits in "Aarav withdrew ₹ 10,000 **at the end of every month**": 5½ months, not 6 or 6½. And "On **1st October, 2024**" comes twice (the loan, and Kabir's ₹ 40,000): both run 6 months, not a year.

## 6. Real mistakes

Each wrong result below was computed (section 9, part C). "Shares" are Aarav / Kabir / Zoya.

| # | The mistake | What the student writes | Wrong result |
|---|---|---|---|
| 1 | "The deed is silent, so no interest on the loan" (the rule for capital and drawings, used for a loan) | Appropriation A/c opens with ₹ 3,23,000 | commission ₹ 16,150; divisible profit ₹ 1,79,350; shares ₹ 71,740 / ₹ 71,740 / ₹ 35,870 |
| 2 | Loan interest treated as an appropriation | "To Interest on Aarav's Loan 3,000" on the debit of the Appropriation A/c, opened with ₹ 3,23,000; commission on ₹ 3,23,000; ₹ 3,000 credited to Aarav's Capital A/c | commission ₹ 16,150; divisible ₹ 1,76,350; shares ₹ 70,540 / ₹ 70,540 / ₹ 35,270; Aarav's Balance c/d ₹ 5,98,240 |
| 3 | Loan interest for the full year (the loan was given on 1st October) | 1,00,000 × 6% = ₹ 6,000 | net profit ₹ 3,17,000; commission ₹ 15,850; divisible ₹ 1,73,650; shares ₹ 69,460 / ₹ 69,460 / ₹ 34,730 |
| 4 | The deed's 8% used for the loan | 1,00,000 × 8% × 6/12 = ₹ 4,000 | net profit ₹ 3,19,000; commission ₹ 15,950; divisible ₹ 1,75,550; shares ₹ 70,220 / ₹ 70,220 / ₹ 35,110 |
| 5 | Wrong average period for Aarav | 6½ months (beginning of the month) → ₹ 3,900; 6 months (middle) → ₹ 3,600; 12 months → ₹ 7,200 | divisible ₹ 1,77,100, ₹ 1,76,800 or ₹ 1,80,400 in place of ₹ 1,76,500 |
| 6 | Kabir's ₹ 40,000 charged for the full year | 40,000 × 6% = ₹ 2,400 | interest on drawings ₹ 5,700; divisible ₹ 1,77,700; shares ₹ 71,080 / ₹ 71,080 / ₹ 35,540 |
| 7 | Commission on the wrong base | 5% of ₹ 3,23,000 = ₹ 16,150; or 5% of the profit left after interest and salary (₹ 1,92,500) = ₹ 9,625 | divisible ₹ 1,76,350 or ₹ 1,82,875 |
| 8 | Right working, but the loan put into the Capital Account | "By Interest on Loan 3,000", or the loan of ₹ 1,00,000 itself, on the credit of Aarav's Capital A/c | Aarav's Balance c/d ₹ 5,98,300, ₹ 6,95,300 or ₹ 6,98,300 in place of ₹ 5,95,300 |
| 9 | Interest on drawings on the wrong side | "To Interest on Drawings 4,500" on the debit of the Appropriation A/c | divisible ₹ 1,67,500; shares ₹ 67,000 / ₹ 67,000 / ₹ 33,500 |

Mistakes 1, 2, 3, 5 and 7 are the commonest and give clean rupee figures for options. Do not use "profit shared in the capital ratio 3 : 2 : 1" as an option: it gives ₹ 58,833.33, which no student would write and which gives itself away. Do not use "5/105" (commission after charging such commission): the deed does not say it and it gives ₹ 15,238.10.

## 7. Where marks are won or lost

The lines that carry marks and need a decision, in the order of the copy. The profile allows 4 to 6 asks; five are worth the time, the sixth is spare. The planner chooses the kinds (lesson 01 of this chapter is the Assertion–Reason on salary as an appropriation, lesson 02 is the case on interest on capital against profit: check `lessons/VARIETY.md` so that the devices differ).

| Line | Mark it protects | The decision | Fitting ask, with the wrong options from section 6 |
|---|---|---|---|
| 2 to 6 (Working Note 1) | ½, and everything after it | Is interest due when the deed is silent? At what rate, for how many months, and where does it go? | First a `catch` on the question card: the word that says ₹ 3,23,000 is not final ("before"), or the phrase that sets the rate ("is silent"). Then the amount: ₹ 3,000 (right) · ₹ 6,000 (full year) · ₹ 4,000 (8%) · Nil ("silent") |
| 13 to 15 (Working Note 3) | ½ | The average period for "at the end of every month" | `tiles` or `mcq`: 5½ (right) · 6 · 6½ · 12 months; the interest that follows: ₹ 3,300 · ₹ 3,600 · ₹ 3,900 · ₹ 7,200 |
| 21 to 22 (commission) | part of the 3 | The base: "as shown by the Profit and Loss Account" | `mcq`: ₹ 16,000 (right) · ₹ 16,150 (on ₹ 3,23,000) · ₹ 9,625 (on ₹ 1,92,500). Ask it only if Working Note 1 was an ask on the rule, not on the figure, or the answer is already on the board |
| before account `a1` opens | the 3 | Which side each item goes on, and what does not belong | A `sort` (the signature interaction this question suits best): cards "Interest on capital", "Zoya's salary", "Kabir's commission", "Interest on drawings", "Net profit ₹ 3,20,000", "Interest on Aarav's loan", "Aarav's drawings" into Debit side · Credit side · Not in this account. Right: first three Debit; drawings interest and net profit Credit; loan interest (Loan A/c) and drawings (Capital A/c) not here |
| Capital Accounts, before `To Balance c/d` and the totals are revealed | the 2; this is the final answer | The closing balance of one partner, or what must not be in the account | Aarav's Balance c/d: ₹ 5,95,300 (right) · ₹ 5,98,300 (loan interest credited) · ₹ 6,95,300 (the loan credited as capital) · ₹ 6,01,900 (interest on drawings added). Or an `examine`: a Capital Account with "By Interest on Loan 3,000" in Aarav's column, to be found and struck out |
| spare | | Kabir's months | "1st October to 31st March": 6 months, not 12 (₹ 1,200, not ₹ 2,400) |

Never ask: lines 8 to 11 (three multiplications and a sum), line 20 (3,000 × 12), line 23 (plain addition), the totals of either account, the title or the period line. The closing-balance ask must come before the totals: the totals give the balances away (reviewer's list, item 12). At least two of the four mark-carrying places, and the closing balance, should be the student's.

## 8. Figures and tables

**Figure: none is needed, and the bank has none.** The answer is two account blocks.

Optional (from `figure_needs`, not in the bank): a **drawings timeline** for Working Note 3, an SVG computed in Python as the guide's section 6 describes.
- A 12-month strip, x = 20 + 30 × month, month 0 = 1st April, 2024 (x = 20), month 12 = 31st March, 2025 (x = 380).
- Aarav: a tick at the end of each month, months 1 to 12 (x = 50, 80, … 380), parts `m1` … `m12`; each has a bar from its tick to x = 380, so the bars are 11, 10, … 1, 0 months long. The script must assert that their mean is 5.5.
- Kabir: one tick at month 6 (1st October, 2024, x = 200) with a bar of 6 months to x = 380.
- Hidden until the average-period ask is answered: the label "5½ months" and the mean; the month counts appear as Sir counts.
- Cost: a figure stays pinned at the top of the board for the whole lesson, and this lesson already has two tall accounts on a phone. Use it only if the average-period ask is kept and the screens still pass at 360 × 640. Otherwise Sir says "pehli drawing 11 mahine, aakhri 0: average saadhe paanch" and the board keeps line 13 as it is.

**Question card.** The question is long (a deed of five clauses and four more sentences). Keep clauses (i) to (v) on their own lines, as the bank prints them. Underline the deciding words: "fluctuating"; "is silent"; "at the end of every month"; "1st October, 2024" (both times); "before"; "as shown by the Profit and Loss Account". Highlight what is asked: "Profit and Loss Appropriation Account and the Partners' Capital Accounts". Do not use `circle`. No `question.table` is needed.

**Tables.** Both accounts are board blocks, with the exact rows of section 3; the source is the bank's page p005.png and p006.png (read and compared row by row).
- `account` `a1`: 10 debit rows against 4 credit rows, so the credit side ends early; that is how the bank's page looks too. "By Profit and Loss A/c (Net Profit)" is 35 characters, over the 28 of a cell: it wraps to two lines, as on the bank's page ("By Profit and Loss A/c" / "(Net Profit)"). The screen-reviewer should look at this cell at 360 × 640. A sensible reveal order: `cr0` → `dr0` to `dr3` → `dr4` → `dr5` → `cr1` to `cr3` → `dr6` to `dr9` → `total` (mark 3).
- Capital Accounts: the `account` block with `"partners"`. On a phone the debit side is written above the credit side; on a wide screen they sit side by side. Sir says once that in the exam copy both sides sit side by side, as one table.

**What must stay hidden, and until when:**
- ₹ 3,000 and ₹ 3,20,000 (lines 4 and 6): until the loan-interest ask.
- "5½ months" and ₹ 3,300 (lines 13 to 15): until the average-period ask. Line 13 holds both the given and the answer, so it is written only after the ask.
- ₹ 16,000 (line 22, row `dr5`): until the commission ask, if there is one.
- The whole of `a1`: until the sort is done (the account shows every side).
- `To Balance c/d` (row `dr2`) and the totals of the Capital Accounts: until the closing-balance ask. The check line (line 25) comes last.

## 9. Checks

**Numbers.** Every figure of the answer, the bank's two tables as stored in `question.json`, every wrong answer of section 6 and section 7, and the length of every board line. The script below is complete (standard library only); it was run from the project root with `lessons/accountancy/c12-acc-partnership-basics-03/question.json` as its one argument.

```python
# Re-verification of teachers' bank Accountancy Q6 (c12-acc-partnership-basics-03). Standard library only.
import json, re, sys
from fractions import Fraction as F

def inr(n):
    n = F(n)
    if n.denominator != 1: return f"{float(n):,.2f} (not a whole rupee)"
    n = int(n); s = str(abs(n)); h, t = s[:-3], s[-3:]
    while h: t = h[-2:] + "," + t; h = h[:-2]
    return ("-" if n < 0 else "") + t
num = lambda x: int(str(x).replace(",", "").replace("–", "0") or 0)

Q = json.load(open(sys.argv[1]))
CAP = {"Aarav": 600000, "Kabir": 400000, "Zoya": 200000}
RATIO = {"Aarav": 2, "Kabir": 2, "Zoya": 1}
DRAW = {"Aarav": 120000, "Kabir": 40000, "Zoya": 0}

print("A. THE ANSWER, RECOMPUTED")
loan = F(100000) * F(6, 100) * F(6, 12)                 # deed silent: 6% p.a.; 1 Oct 2024 to 31 Mar 2025 = 6 months
np_app = 323000 - loan
print(" WN1 loan interest =", inr(loan), "| net profit for appropriation =", inr(np_app))
ioc = {k: F(v) * F(8, 100) for k, v in CAP.items()}
print(" WN2 interest on capital:", {k: inr(v) for k, v in ioc.items()}, "| total", inr(sum(ioc.values())))
months = list(range(11, -1, -1))                        # ₹ 10,000 on the last day of Apr … Mar stays out 11, 10, … 0 months
assert F(sum(months), 12) == F(11 + 0, 2) == F(11, 2)
by_product = sum(F(10000) * F(6, 100) * F(m, 12) for m in months)
iod_a = F(120000) * F(6, 100) * F(11, 2) / 12
assert by_product == iod_a
iod_k = F(40000) * F(6, 100) * F(6, 12)                 # 1 Oct to 31 Mar = 6 months
iod = {"Aarav": iod_a, "Kabir": iod_k, "Zoya": F(0)}
print(" WN3 months out:", months, "sum", sum(months), "average", float(F(sum(months), 12)),
      "| Aarav", inr(iod_a), "(month-by-month:", inr(by_product) + ")", "| Kabir", inr(iod_k), "| total", inr(sum(iod.values())))
sal = F(3000 * 12); comm = F(5, 100) * np_app
div = np_app + sum(iod.values()) - sum(ioc.values()) - sal - comm
share = {k: div * F(r, 5) for k, r in RATIO.items()}
print(" WN4 salary", inr(sal), "| commission 5% of", inr(np_app), "=", inr(comm), "| divisible profit", inr(div),
      "| shares", {k: inr(v) for k, v in share.items()})
assert sum(ioc.values()) + sal + comm < np_app + sum(iod.values())      # enough profit for every appropriation
dr_total = sum(ioc.values()) + sal + comm + div; cr_total = np_app + sum(iod.values())
print(" Appropriation A/c: Dr", inr(dr_total), "Cr", inr(cr_total), "tally", dr_total == cr_total)
close = {}
for k in CAP:
    cr = CAP[k] + ioc[k] + (sal if k == "Zoya" else 0) + (comm if k == "Kabir" else 0) + share[k]
    close[k] = cr - DRAW[k] - iod[k]
    print(f" Capital A/c {k}: Cr total {inr(cr)} | Dr before balance {inr(DRAW[k] + iod[k])} | Balance c/d {inr(close[k])}")
print(" cross-check: closing capitals", inr(sum(close.values())), "= opening 12,00,000 + net profit 3,20,000 − drawings 1,60,000 =",
      inr(1200000 + np_app - 160000))

print("\nB. THE BANK'S TABLES (question.json answer_tables) AGAINST THE RECOMPUTED FIGURES")
T0, T1 = Q["answer_tables"]
def side(rows):
    tot, inner = 0, []
    for p, a in rows:
        m = re.search(r"(\d[\d,]*)\s*$", p) if p.startswith("›") else None
        if m: inner.append(num(m.group(1)))
        if a:
            if inner: assert sum(inner) == num(a), (p, inner, a)
            tot += num(a); inner = []
    return tot
d, c = side(T0["dr"]), side(T0["cr"])
print(" Appropriation A/c rows: Dr adds to", inr(d), "Cr adds to", inr(c), "printed totals", T0["total"],
      "| inner columns agree with outer | OK" if d == c == num(T0["total"][0]) == num(T0["total"][1]) == dr_total else "| MISMATCH")
rows = [r for r in T1["rows"] if isinstance(r, list)]; tot = [r for r in T1["rows"] if isinstance(r, dict)][0]["cells"]
for j, k in enumerate(CAP):
    dsum = sum(num(r[1 + j]) for r in rows); csum = sum(num(r[5 + j]) for r in rows)
    ok = dsum == csum == num(tot[1 + j]) == num(tot[5 + j]) and num(rows[2][1 + j]) == close[k]
    print(f" Capital A/c {k}: Dr column {inr(dsum)} Cr column {inr(csum)} printed totals {tot[1 + j]} / {tot[5 + j]} c/d {rows[2][1 + j]} |", "OK" if ok else "MISMATCH")
marks = [m["mark"] for m in Q["model_answer"] if "mark" in m]
print(" marks on the bank's lines:", marks, "=", sum({"½": .5}.get(m, None) or float(m) for m in marks), "of", Q["marks"])

print("\nC. THE WRONG ANSWERS REAL MISTAKES GIVE (for the options)")
def solve(np_=F(320000), comm_base=None, ia=F(3300), ik=F(1200), extra_dr=F(0), iod_side=+1, ratio=(2, 2, 1), cap_extra_aarav=F(0)):
    cm = F(5, 100) * (np_ if comm_base is None else comm_base)
    dv = np_ + iod_side * (ia + ik) - 96000 - 36000 - cm - extra_dr
    sh = [dv * F(r, sum(ratio)) for r in ratio]
    cl = [600000 + 48000 + sh[0] - 120000 - ia + cap_extra_aarav, 400000 + 32000 + cm + sh[1] - 40000 - ik, 200000 + 16000 + 36000 + sh[2]]
    return cm, dv, sh, cl
def show(tag, **kw):
    cm, dv, sh, cl = solve(**kw)
    print(f" {tag}\n     commission {inr(cm)} | divisible {inr(dv)} | shares {' / '.join(inr(x) for x in sh)} | closing {' / '.join(inr(x) for x in cl)}")
show("correct", )
show("M1 loan interest left out ('deed is silent, so no interest'): net profit 3,23,000", np_=F(323000))
show("M2 loan interest ₹ 3,000 written on the debit of the Appropriation A/c, net profit 3,23,000, commission on 3,23,000, credited to Aarav's Capital",
     np_=F(323000), extra_dr=F(3000), cap_extra_aarav=F(3000))
show("M2b only the last slip: everything right but ₹ 3,000 also credited to Aarav's Capital A/c", cap_extra_aarav=F(3000))
show("M3 loan interest for the full year: 1,00,000 × 6% = 6,000, net profit 3,17,000", np_=F(317000))
show("M4 loan interest @ 8% (the deed's rate for capital) for 6 months = 4,000, net profit 3,19,000", np_=F(319000))
show("M5 Aarav's average period 6½ months (as if at the beginning of every month): 3,900", ia=F(120000) * 6 / 100 * F(13, 2) / 12)
show("M6 Aarav's average period 6 months (as if in the middle of every month): 3,600", ia=F(120000) * 6 / 100 * 6 / 12)
show("M7 Aarav: ₹ 1,20,000 for the full year: 7,200", ia=F(7200))
show("M8 Kabir: ₹ 40,000 for the full year: 2,400", ik=F(2400))
show("M9 commission on 3,23,000 (profit before loan interest), rest right", comm_base=F(323000))
show("M10 commission on the profit left after interest and salary: 5% of 1,92,500", comm_base=F(320000 + 4500 - 96000 - 36000))
show("M11 interest on drawings on the debit side of the Appropriation A/c", iod_side=-1)
show("M12 profit shared in the capital ratio 3 : 2 : 1", ratio=(3, 2, 1))
print(" M13 commission 'after charging such commission' 5/105 of 3,20,000 =", inr(F(5, 105) * 320000), "(the deed does not say this)")
print(" M14 average period pieces: (11 + 0)/2 =", (11 + 0) / 2, "| (12 + 1)/2 =", (12 + 1) / 2, "| (11.5 + 0.5)/2 =", (11.5 + 0.5) / 2)

print(" M15 Aarav's Balance c/d, slips in the Capital A/c alone: loan interest credited", inr(close["Aarav"] + 3000),
      "| loan ₹ 1,00,000 credited as capital", inr(close["Aarav"] + 100000), "| both", inr(close["Aarav"] + 103000),
      "| interest on drawings added, not deducted", inr(600000 + 48000 + 70600 - 120000 + 3300),
      "| drawings taken as ₹ 10,000", inr(600000 + 48000 + 70600 - 10000 - 3300), "| the total, not the balance", inr(718600))
print(" M16 NCERT Illustration 4 (loan without agreement): 22,250 − 5,000 − 50,000 × 6% =", inr(22250 - 5000 - F(50000) * 6 / 100), "(NCERT prints 14,250)")

print("\nD. BOARD LINES: LENGTH AS validate.py COUNTS IT (line ≤ 44, ≤ 40 with a mark; wrapped ≤ 110)")
def plain(t):
    for _ in range(3): t = re.sub(r"\{([^{}/]+)/([^{}]+)\}", lambda m: max(m.group(1), m.group(2), key=len), t)
    return re.sub(r"[_^{}]", "", re.sub(r"\*\*|__", "", t))
LINES = [("w", "The deed is silent, so interest is allowed @ 6% p.a. It is a charge: credited to Aarav's Loan A/c."),
 ("", "Interest = ₹ 1,00,000 × {6/100} × {6/12}"), ("", "= ₹ 3,000"), ("", "Net profit = ₹ 3,23,000 − ₹ 3,000"), ("m", "= ₹ 3,20,000"),
 ("", "Aarav: ₹ 6,00,000 × 8% = ₹ 48,000"), ("", "Kabir: ₹ 4,00,000 × 8% = ₹ 32,000"), ("", "Zoya: ₹ 2,00,000 × 8% = ₹ 16,000"), ("", "Total ₹ 96,000"),
 ("w", "Aarav: ₹ 10,000 at the end of every month = ₹ 1,20,000; average period = 5½ months."),
 ("", "Interest = ₹ 1,20,000 × {6/100} × {5.5/12}"), ("", "= ₹ 3,300"), ("w", "Kabir: ₹ 40,000 for 6 months (1st October to 31st March)."),
 ("", "Interest = ₹ 40,000 × {6/100} × {6/12}"), ("m", "= ₹ 1,200"),
 ("", "Zoya's salary = ₹ 3,000 × 12 = ₹ 36,000"), ("", "Kabir's commission = 5% of ₹ 3,20,000"), ("", "= ₹ 16,000"),
 ("w", "Divisible profit = 3,20,000 + 4,500 − 96,000 − 36,000 − 16,000 = ₹ 1,76,500"),
 ("w", "Shared 2 : 2 : 1: Aarav ₹ 70,600; Kabir ₹ 70,600; Zoya ₹ 35,300"),
 ("w", "Checks: both accounts tally. Loan interest ₹ 3,000 goes to Aarav's Loan A/c, not his Capital A/c.")]
bad = 0
for kind, t in LINES:
    n = len(plain(t)); lim = 110 if kind == "w" else 40 if kind == "m" else 44
    bad += n > lim
    print(f"  {n:3d}/{lim:<3d} {'wrap ' if kind == 'w' else 'mark ' if kind == 'm' else '     '}{t}")
cells = [p for p, _ in T0["dr"] + T0["cr"]] + [r[0] for r in T1["fits_today"][0]["rows"] + T1["fits_today"][1]["rows"] if isinstance(r, list)]
long = [(len(c), c) for c in cells if len(c) > 28]
print(" lines over their limit:", bad, "| account particulars over 28 characters:", long or "none")
```

Output:

```
A. THE ANSWER, RECOMPUTED
 WN1 loan interest = 3,000 | net profit for appropriation = 3,20,000
 WN2 interest on capital: {'Aarav': '48,000', 'Kabir': '32,000', 'Zoya': '16,000'} | total 96,000
 WN3 months out: [11, 10, 9, 8, 7, 6, 5, 4, 3, 2, 1, 0] sum 66 average 5.5 | Aarav 3,300 (month-by-month: 3,300) | Kabir 1,200 | total 4,500
 WN4 salary 36,000 | commission 5% of 3,20,000 = 16,000 | divisible profit 1,76,500 | shares {'Aarav': '70,600', 'Kabir': '70,600', 'Zoya': '35,300'}
 Appropriation A/c: Dr 3,24,500 Cr 3,24,500 tally True
 Capital A/c Aarav: Cr total 7,18,600 | Dr before balance 1,23,300 | Balance c/d 5,95,300
 Capital A/c Kabir: Cr total 5,18,600 | Dr before balance 41,200 | Balance c/d 4,77,400
 Capital A/c Zoya: Cr total 2,87,300 | Dr before balance 0 | Balance c/d 2,87,300
 cross-check: closing capitals 13,60,000 = opening 12,00,000 + net profit 3,20,000 − drawings 1,60,000 = 13,60,000

B. THE BANK'S TABLES (question.json answer_tables) AGAINST THE RECOMPUTED FIGURES
 Appropriation A/c rows: Dr adds to 3,24,500 Cr adds to 3,24,500 printed totals ['3,24,500', '3,24,500'] | inner columns agree with outer | OK
 Capital A/c Aarav: Dr column 7,18,600 Cr column 7,18,600 printed totals 7,18,600 / 7,18,600 c/d 5,95,300 | OK
 Capital A/c Kabir: Dr column 5,18,600 Cr column 5,18,600 printed totals 5,18,600 / 5,18,600 c/d 4,77,400 | OK
 Capital A/c Zoya: Dr column 2,87,300 Cr column 2,87,300 printed totals 2,87,300 / 2,87,300 c/d 2,87,300 | OK
 marks on the bank's lines: ['½', '½', '3', '2'] = 6.0 of 6

C. THE WRONG ANSWERS REAL MISTAKES GIVE (for the options)
 correct
     commission 16,000 | divisible 1,76,500 | shares 70,600 / 70,600 / 35,300 | closing 5,95,300 / 4,77,400 / 2,87,300
 M1 loan interest left out ('deed is silent, so no interest'): net profit 3,23,000
     commission 16,150 | divisible 1,79,350 | shares 71,740 / 71,740 / 35,870 | closing 5,96,440 / 4,78,690 / 2,87,870
 M2 loan interest ₹ 3,000 written on the debit of the Appropriation A/c, net profit 3,23,000, commission on 3,23,000, credited to Aarav's Capital
     commission 16,150 | divisible 1,76,350 | shares 70,540 / 70,540 / 35,270 | closing 5,98,240 / 4,77,490 / 2,87,270
 M2b only the last slip: everything right but ₹ 3,000 also credited to Aarav's Capital A/c
     commission 16,000 | divisible 1,76,500 | shares 70,600 / 70,600 / 35,300 | closing 5,98,300 / 4,77,400 / 2,87,300
 M3 loan interest for the full year: 1,00,000 × 6% = 6,000, net profit 3,17,000
     commission 15,850 | divisible 1,73,650 | shares 69,460 / 69,460 / 34,730 | closing 5,94,160 / 4,76,110 / 2,86,730
 M4 loan interest @ 8% (the deed's rate for capital) for 6 months = 4,000, net profit 3,19,000
     commission 15,950 | divisible 1,75,550 | shares 70,220 / 70,220 / 35,110 | closing 5,94,920 / 4,76,970 / 2,87,110
 M5 Aarav's average period 6½ months (as if at the beginning of every month): 3,900
     commission 16,000 | divisible 1,77,100 | shares 70,840 / 70,840 / 35,420 | closing 5,94,940 / 4,77,640 / 2,87,420
 M6 Aarav's average period 6 months (as if in the middle of every month): 3,600
     commission 16,000 | divisible 1,76,800 | shares 70,720 / 70,720 / 35,360 | closing 5,95,120 / 4,77,520 / 2,87,360
 M7 Aarav: ₹ 1,20,000 for the full year: 7,200
     commission 16,000 | divisible 1,80,400 | shares 72,160 / 72,160 / 36,080 | closing 5,92,960 / 4,78,960 / 2,88,080
 M8 Kabir: ₹ 40,000 for the full year: 2,400
     commission 16,000 | divisible 1,77,700 | shares 71,080 / 71,080 / 35,540 | closing 5,95,780 / 4,76,680 / 2,87,540
 M9 commission on 3,23,000 (profit before loan interest), rest right
     commission 16,150 | divisible 1,76,350 | shares 70,540 / 70,540 / 35,270 | closing 5,95,240 / 4,77,490 / 2,87,270
 M10 commission on the profit left after interest and salary: 5% of 1,92,500
     commission 9,625 | divisible 1,82,875 | shares 73,150 / 73,150 / 36,575 | closing 5,97,850 / 4,73,575 / 2,88,575
 M11 interest on drawings on the debit side of the Appropriation A/c
     commission 16,000 | divisible 1,67,500 | shares 67,000 / 67,000 / 33,500 | closing 5,91,700 / 4,73,800 / 2,85,500
 M12 profit shared in the capital ratio 3 : 2 : 1
     commission 16,000 | divisible 1,76,500 | shares 88,250 / 58,833.33 (not a whole rupee) / 29,416.67 (not a whole rupee) | closing 6,12,950 / 465,633.33 (not a whole rupee) / 281,416.67 (not a whole rupee)
 M13 commission 'after charging such commission' 5/105 of 3,20,000 = 15,238.10 (not a whole rupee) (the deed does not say this)
 M14 average period pieces: (11 + 0)/2 = 5.5 | (12 + 1)/2 = 6.5 | (11.5 + 0.5)/2 = 6.0
 M15 Aarav's Balance c/d, slips in the Capital A/c alone: loan interest credited 5,98,300 | loan ₹ 1,00,000 credited as capital 6,95,300 | both 6,98,300 | interest on drawings added, not deducted 6,01,900 | drawings taken as ₹ 10,000 7,05,300 | the total, not the balance 7,18,600
 M16 NCERT Illustration 4 (loan without agreement): 22,250 − 5,000 − 50,000 × 6% = 14,250 (NCERT prints 14,250)

D. BOARD LINES: LENGTH AS validate.py COUNTS IT (line ≤ 44, ≤ 40 with a mark; wrapped ≤ 110)
   98/110 wrap The deed is silent, so interest is allowed @ 6% p.a. It is a charge: credited to Aarav's Loan A/c.
   32/44       Interest = ₹ 1,00,000 × {6/100} × {6/12}
    9/44       = ₹ 3,000
   33/44       Net profit = ₹ 3,23,000 − ₹ 3,000
   12/40  mark = ₹ 3,20,000
   33/44       Aarav: ₹ 6,00,000 × 8% = ₹ 48,000
   33/44       Kabir: ₹ 4,00,000 × 8% = ₹ 32,000
   32/44       Zoya: ₹ 2,00,000 × 8% = ₹ 16,000
   14/44       Total ₹ 96,000
   83/110 wrap Aarav: ₹ 10,000 at the end of every month = ₹ 1,20,000; average period = 5½ months.
   33/44       Interest = ₹ 1,20,000 × {6/100} × {5.5/12}
    9/44       = ₹ 3,300
   57/110 wrap Kabir: ₹ 40,000 for 6 months (1st October to 31st March).
   30/44       Interest = ₹ 40,000 × {6/100} × {6/12}
    9/40  mark = ₹ 1,200
   39/44       Zoya's salary = ₹ 3,000 × 12 = ₹ 36,000
   37/44       Kabir's commission = 5% of ₹ 3,20,000
   10/44       = ₹ 16,000
   75/110 wrap Divisible profit = 3,20,000 + 4,500 − 96,000 − 36,000 − 16,000 = ₹ 1,76,500
   63/110 wrap Shared 2 : 2 : 1: Aarav ₹ 70,600; Kabir ₹ 70,600; Zoya ₹ 35,300
   97/110 wrap Checks: both accounts tally. Loan interest ₹ 3,000 goes to Aarav's Loan A/c, not his Capital A/c.
 lines over their limit: 0 | account particulars over 28 characters: [(35, 'By Profit and Loss A/c (Net Profit)')]
```

**Tables against the page images.** `answer_tables` in `question.json` was compared with p005.png and p006.png: every row, every figure, the order of rows, the inner columns and the totals are the same. The Capital Accounts' last credit row and the totals are on p006.png.

**Facts, against NCERT.** `pipeline/tools/ncert.py` holds only Physics, Chemistry and Biology, so the official chapter was read from ncert.nic.in: NCERT *Accountancy – Partnership Accounts*, Class 12, Chapter 1 "Accounting for Partnership: Basic Concepts" (file leac101.pdf, reprint 2026-27; page numbers are the printed ones).

| Line of the answer | NCERT | Result |
|---|---|---|
| Deed silent → interest on a partner's loan @ 6% p.a. | p. 4: "(d) Interest on Loan: If any partner has advanced loan to the firm for the purpose of business, he/she shall be entitled to get an interest on the loan amount at the rate of 6 per cent per annum." Summary, p. 35: "if any partner has given some loan to the firm, he is entitled to interest on such amount @ 6% per annum." | agrees |
| Loan interest is deducted before the Appropriation Account and is not in the Capital Account | Illustration 4, pp. 13 to 14: a loan of Rs. 50,000 "without any agreement", profit Rs. 22,250; the Appropriation Account opens with Rs. 14,250 = 22,250 − 5,000 (manager's commission) − 3,000 (6% on the loan); the Capital Accounts show no loan interest. (The chapter shows it by this example; it does not use the words "charge against profit".) | agrees |
| Interest on capital, interest on drawings, salary, commission are allowed because the deed provides them | p. 4, (b), (c), (e): none is allowed when the deed is silent | agrees: here the deed provides all four |
| "at the end of every month" → average period 5½ months | p. 20: "if withdrawn at the end at every month, it will be calculated for 5½ months"; p. 21: average period = (11 + 0) ÷ 2 = 5½ months | agrees |
| Sides in the Appropriation Account | Fig. 1.3, p. 9: debit: Interest on Capital, Salary to Partner, Commission to Partner, Partners' Capital Accounts (distribution of profit); credit: Profit and Loss (if there is profit), Interest on Drawings | agrees |
| Sides in the Capital Account, capitals fluctuating | Fig. 1.2, p. 7: debit: Drawings, Interest on drawings, Balance c/d; credit: Balance b/d, Bank (fresh capital introduced), Salaries, Interest on capital, Profit and Loss Appropriation (share of profit) | agrees; see row 1 of the table at the top for "Balance b/d" against "Bank" |
| "Their capitals are fluctuating" → one account per partner takes every item | p. 6: "only one account, i.e. capital account is maintained for each partner. All the adjustments such as share of profit and loss, interest on capital, drawings, interest on drawings, salary or commission to partners, etc are recorded directly in the capital accounts" | agrees |
| Section 13(d), Indian Partnership Act, 1932 | not cited by number in the NCERT chapter | rule confirmed; the Section number not checked against a copy of the Act (row 5 of the table at the top) |

Dates: the firm starts on 1st April, 2024 and the year ends on 31st March, 2025, a full 12 months, so interest on capital is for the whole year and Aarav makes 12 withdrawals. 1st October, 2024 to 31st March, 2025 is 6 months (loan, and Kabir's drawing). The appropriations (₹ 96,000 + ₹ 36,000 + ₹ 16,000 = ₹ 1,48,000) are well inside the profit available (₹ 3,24,500), so the "interest on capital only out of profit" limit does not bite.

## 10. Words a student may not know

- **Partnership deed:** the written agreement between the partners. What it says is followed; where it says nothing ("is silent"), the Indian Partnership Act, 1932 decides.
- **Charge against profit:** an expense the firm must pay whether it earns a profit or not (interest on a partner's loan, rent to a partner). It is deducted before the profit is divided.
- **Appropriation of profit:** a division of the profit among the partners (interest on capital, salary, commission, share of profit). It is made only out of profit.
- **Profit and Loss Appropriation Account:** the account that shows how the net profit is divided among the partners.
- **Fluctuating capital:** one Capital Account per partner; every item (drawings, interest, salary, share of profit) goes into it, so its balance changes every year. (Fixed capital would need a separate Current Account.)
- **Drawings:** money a partner takes out of the firm for personal use.
- **Average period:** for equal withdrawals at equal gaps, the one period for which interest is charged on the total: (months the first withdrawal stays out + months the last stays out) ÷ 2.
- **Divisible profit:** what is left of the profit after all appropriations; it is shared in the profit-sharing ratio.
- **Partner's Loan Account:** a liability of the firm to the partner, kept apart from the capital. Interest on the loan is credited here.
- **Balance c/d and Balance b/d:** "carried down" is the closing balance written to make the two sides equal; "brought down" is the same figure opening the next period.
- **p.a.:** per annum, for one full year; for part of a year multiply by months ÷ 12.
- **Commission "as shown by the Profit and Loss Account":** a percentage of the net profit after every charge, before any appropriation.
