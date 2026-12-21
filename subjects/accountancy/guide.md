# Accountancy: guide for the lesson agents

CBSE Class 12 (055). "Bank" = the teachers' question bank (`data/sme-cbq/`: 6 questions, chapter 1 only; its page images are the truth for tables). "PYQ" = the 2,177 past-year questions in `data/pyq-bank`.

## 1. Who Sir is here

- A commerce tuition teacher. He rules the format first, then fills it row by row, and gives the reason for each side as he writes: "salary appropriation hai, isliye Appropriation Account ke debit me."
- He says "debit", "credit", "account" for A/c, "per annum", and amounts the Indian way ("teen lakh bees hazaar"). He names a working note before he writes it.
- He never says "format ratt lo", never skips a working note, never dictates a narration word by word, never reads a whole table aloud, and never calls debit "minus" or credit "plus".

## 2. How a full-marks answer looks

**The format is the answer.** In the bank 5 of 6 marks (Q6), 2½ of 4 (Q4) and 2 of 3 (Q3) sit on the journal, account or statement. Working notes come first; they earn ½ or nothing, but a wrong note spoils the format. There is no Given / To find block.

| Bank type | Marks | The copy, in order | `format` |
|---|---|---|---|
| MCQ (Q1) | 1 | rule; period; formula; why the other options fail; answer | mcq |
| Assertion–Reason (Q2) | 1 | Check A; Check R; Link; Answer | assertion-reason |
| Journal entry (Q3) | 3 = ½+½+1+1 | Step 1 interest per partner; Step 2 statement of net effect; Step 3 entry; conclusion | table |
| One account (Q4) | 4 = ½+1+2½ | Working Notes 1, 2; the account; check | table |
| Case-based (Q5) | 4 = 1×4 | per part: reasoning lines; "Answer: (D) ₹ 30,000" | case |
| Two accounts (Q6) | 6 = ½+½+3+2 | Working Notes 1 to 4; Appropriation A/c; Capital A/cs; checks | table |

The six bank answers follow as board items, one per row. `[½]` is the item's `"mark"`, "wrap" is `"wrap": true`, "indent" is `"indent": 1`. Long bank sentences are cut at "=" and ";" to fit a line; no amount is dropped.

**Q1 · MCQ · 1 mark**
```
write wrap   Rate: the agreement fixes 10% p.a., so it prevails. 6% p.a. applies only when there is no agreement.
write        Period: 1st October to 31st March = 6 months
write        Interest = ₹ 2,00,000 × {10/100} × {6/12}
write indent = ₹ 10,000
write wrap   (red) ₹ 20,000 takes a full year; ₹ 12,000 is 6% for a full year; ₹ 6,000 is 6% for 6 months.
write        (green) Answer: (B) ₹ 10,000                          [1]
```

**Q2 · Assertion–Reason · 1 mark**
```
point  head "Check A: correct"    text "Salary to a partner is allowed only out of profits, so it is shown on the debit side of the Profit and Loss Appropriation Account, not in the Profit and Loss Account."
point  head "Check R: correct"    text "An appropriation is a division of profit among the owners; a charge (like rent or interest on a partner's loan) must be paid whether there is profit or not. Partners' salary is an appropriation."
point  head "Link: R explains A"  text "Salary goes to the Appropriation Account **because** it is an appropriation."
write wrap   (green) Answer: (A) Both A and R are correct and R is the correct explanation of A.    [1]
```
The bank writes only "Answer: (A)"; the board adds the option's words.

**Q3 · Journal entry · 3 marks**
```
heading      Step 1: Interest on drawings
write wrap   Mala: ₹ 10,000 at the beginning of each quarter = ₹ 40,000 in the year. Average period = 7½ months.
write        Interest = ₹ 40,000 × {6/100} × {7.5/12}
write indent = ₹ 1,500                                             [½]
write wrap   Vaibhav: ₹ 10,000 at the end of each half year = ₹ 20,000 in the year. Average period = 3 months.
write        Interest = ₹ 20,000 × {6/100} × {3/12}
write indent = ₹ 300                                               [½]
write        Total omitted = ₹ 1,500 + ₹ 300 = ₹ 1,800
write wrap   Divisible profit would be ₹ 1,800 higher, shared 3 : 2 (Mala ₹ 1,080, Vaibhav ₹ 720).
heading      Step 2: Statement showing the net effect
table        id t1, hold; cols: Particulars | Mala (₹) | Vaibhav (₹) | Firm (₹)
               Interest on drawings to be charged | 1,500 Dr. | 300 Dr. | 1,800 Cr.
               Profit to be credited (3 : 2)      | 1,080 Cr. | 720 Cr. | 1,800 Dr.
               {total} Net effect                 | 420 Dr.   | 420 Cr. | Nil
reveal       t1 [0]; reveal t1 [1]; reveal t1 [2]                [1]
heading      Step 3: Adjusting entry
journal      date "2025 Mar. 31"; {t "Mala's Capital A/c", dr "420"}; {t "Vaibhav's Capital A/c", cr "420"}; narration "Being interest on drawings omitted, now adjusted"    [1]
write wrap   (green) Mala's capital falls by ₹ 420 and Vaibhav's rises by ₹ 420.
```

**Q4 · One account · 4 marks**
```
heading      Working Note 1: New profit sharing ratio
write wrap   Agarwal gets {1/5}. The remaining {4/5} is shared by Jain and Gupta in their old ratio 3 : 1.
write        Jain = {4/5} × {3/4} = {3/5}
write        Gupta = {4/5} × {1/4} = {1/5}
write        New ratio = 3 : 1 : 1                                 [½]
heading      Working Note 2: Deficiency of Agarwal
write        Agarwal's share = ₹ 3,00,000 × {1/5}
write indent = ₹ 60,000 (guaranteed ₹ 75,000)
write        Deficiency = ₹ 75,000 − ₹ 60,000 = ₹ 15,000
write wrap   (red) borne by Jain and Gupta in 1 : 3 (not their profit ratio)
write        Jain = ₹ 15,000 × {1/4} = ₹ 3,750
write        Gupta = ₹ 15,000 × {3/4} = ₹ 11,250                   [1]
account      id a1, hold; title "Profit and Loss Appropriation Account"; period "for the year ended 31st March, 2025"
               dr: ["To Profit transferred to :", ""], ["› Jain's Capital A/c (1,80,000 − 3,750)", "1,76,250"],
                   ["› Gupta's Capital A/c (60,000 − 11,250)", "48,750"], ["› Agarwal's Capital A/c (60,000 + 15,000)", "75,000"]
               cr: ["By Profit and Loss A/c (Net Profit)", "3,00,000"]; total ["3,00,000", "3,00,000"]
reveal       a1 ["cr0"]; ["dr0","dr1"]; ["dr2"]; ["dr3"]; ["total"]    [2½]
write wrap   (green) Check: 1,76,250 + 48,750 + 75,000 = 3,00,000 = net profit.
```

**Q5 · Case-based · 4 marks**
```
heading      (i) Interest on capital allowed to Abha
write        Abha: ₹ 5,00,000 × 10% = ₹ 50,000
write        Babita: ₹ 10,00,000 × 10% = ₹ 1,00,000
write wrap   Total due ₹ 1,50,000, but the profit is only ₹ 90,000. Interest on capital cannot exceed the profit.
write        Ratio of interest due = 1 : 2
write        Abha = ₹ 90,000 × {1/3} = ₹ 30,000
write        (green) Answer: (D) ₹ 30,000                          [1]
heading      (ii) Babita's share in profit
write wrap   The entire ₹ 90,000 goes as interest on capital (Abha ₹ 30,000, Babita ₹ 60,000). Nothing is left to share.
write        (green) Answer: (C) Nil                               [1]
heading      (iii) If the profit had been ₹ 2,40,000
write        Remaining = ₹ 2,40,000 − ₹ 1,50,000
write indent = ₹ 90,000
write        Babita = ₹ 90,000 × {1/3} = ₹ 30,000
write        (green) Answer: (B) ₹ 30,000                          [1]
heading      (iv) If the firm had a loss of ₹ 30,000
write wrap   Interest on capital is allowed only out of profits. In a year of loss none is allowed.
write        (green) Answer: (C) Nil                               [1]
```

**Q6 · Two accounts · 6 marks**
```
heading      Working Note 1: Interest on Aarav's loan
write wrap   The deed is silent, so interest is allowed @ 6% p.a. It is a charge: credited to Aarav's Loan A/c.
write        Interest = ₹ 1,00,000 × {6/100} × {6/12}
write indent = ₹ 3,000
write        Net profit = ₹ 3,23,000 − ₹ 3,000
write indent = ₹ 3,20,000                                          [½]
heading      Working Note 2: Interest on capital @ 8%
write        Aarav: ₹ 6,00,000 × 8% = ₹ 48,000          (Kabir ₹ 32,000 and Zoya ₹ 16,000 the same way, then "Total ₹ 96,000")
heading      Working Note 3: Interest on drawings @ 6%
write wrap   Aarav: ₹ 10,000 at the end of every month = ₹ 1,20,000; average period = 5½ months.
write        Interest = ₹ 1,20,000 × {6/100} × {5.5/12}
write indent = ₹ 3,300
write        Kabir: ₹ 40,000 for 6 months
write        Interest = ₹ 40,000 × {6/100} × {6/12}
write indent = ₹ 1,200                                             [½]
heading      Working Note 4: Salary, commission, divisible profit
write        Zoya's salary = ₹ 3,000 × 12 = ₹ 36,000
write        Kabir's commission = 5% of ₹ 3,20,000
write indent = ₹ 16,000
write wrap   Divisible profit = 3,20,000 + 4,500 − 96,000 − 36,000 − 16,000 = ₹ 1,76,500
write        Aarav, Kabir ₹ 70,600 each; Zoya ₹ 35,300
account      id a1, hold; title and period as in Q4
               dr: ["To Interest on Capital :", ""], ["› Aarav 48,000", ""], ["› Kabir 32,000", ""], ["› Zoya 16,000", "96,000"],
                   ["To Zoya's Salary", "36,000"], ["To Kabir's Commission", "16,000"], ["To Profit transferred to :", ""],
                   ["› Aarav's Capital A/c 70,600", ""], ["› Kabir's Capital A/c 70,600", ""], ["› Zoya's Capital A/c 35,300", "1,76,500"]
               cr: ["By Profit and Loss A/c (Net Profit)", "3,20,000"], ["By Interest on Drawings :", ""], ["› Aarav 3,300", ""], ["› Kabir 1,200", "4,500"]
               total ["3,24,500", "3,24,500"]; last reveal ["total"]     [3]
account      hold; partners ["Aarav", "Kabir", "Zoya"]; title "Partners' Capital Accounts"; period "for the year ended 31st March, 2025"
               dr: ["To Drawings A/c", "1,20,000", "40,000", "–"], ["To Interest on Drawings A/c", "3,300", "1,200", "–"], ["To Balance c/d", "5,95,300", "4,77,400", "2,87,300"]
               cr: ["By Balance b/d", "6,00,000", "4,00,000", "2,00,000"], ["By Interest on Capital A/c", "48,000", "32,000", "16,000"], ["By Salary A/c", "–", "–", "36,000"],
                   ["By Commission A/c", "–", "16,000", "–"], ["By P&L Appropriation A/c", "70,600", "70,600", "35,300"]
               total [["7,18,600", "5,18,600", "2,87,300"], ["7,18,600", "5,18,600", "2,87,300"]]; reveal the credit rows, then the debit rows, last ["total"]    [2]
write wrap   (green) Checks: both accounts tally. Loan interest ₹ 3,000 goes to Aarav's Loan A/c, not his Capital A/c.
```
The bank draws the Capital Accounts as ONE table of 8 columns. The `account` block with `"partners"` shows it: on a phone the debit side is written above the credit side, on a wide screen they sit side by side. Sir says once that in the exam copy both sides sit side by side.

## 3. Screen rules

| Thing | Rule | Block or markup |
|---|---|---|
| Money | `₹ 2,00,000`: sign, space, Indian commas. Never "Rs." or "200,000" | text; amount cells hold figures only |
| Ratio | `3 : 2`, `2 : 2 : 1`, spaces around the colon | text |
| Fraction | stacked only in braces; `A/c`, `c/d`, `b/d` stay as typed (`auto_fractions` is false) | `₹ 40,000 × {6/100} × {7.5/12}` |
| Time, rate, date | `7½ months` in words, `{7.5/12}` in the formula; `@ 6% p.a.`; `31st March, 2025`; journal date `2025 Mar. 31` | text |
| Signs | `×` and `−`; never x, * or a hyphen. Empty amount cell `–`; nothing left `Nil` | text |
| Names | as the question spells them: `Mala's Capital A/c`, never "M's Cap.". "Account" in a title, `A/c` inside; `Dr.`, `Cr.` with the stop | `account.title`, rows |
| Headings | `Working Note 1: New profit sharing ratio`, `Step 2: …`, `(i) …` | `heading` |
| Deed, case, law | deciding words are underlined on the question card, not retyped. A Section number only as the bank writes it: `Section 13(d), Indian Partnership Act, 1932` | `mark` with `"style": "underline"`; `point.quote` in theory |
| Journal | `date`, lines `{t, dr}` or `{t, cr}`, `narration` starting "Being". The block adds "To", "Dr.", the brackets and L.F. | `journal` |
| Account | debit rows start "To", credit rows "By". A sub-line starts `›`; inner figures are typed in the sub-lines and the outer figure sits on the last | `account` with `"hold": true`, then `reveal` `"cr0"`, `"dr0"`, `"total"` |
| Statement with sides | each cell carries its side: `1,500 Dr.` | `table` |
| Balance Sheet | firm: Liabilities, Amount (₹), Assets, Amount (₹). Company: Particulars, Note No., Amount (₹) | `table` with a total row |
| "Distinguish between" | Basis, then one column per thing | `table` with `"kind": "compare"` |
| Marks | on the line holding the result; for a format, on the `reveal` of its totals | `"mark": "2½"` |
| Pen | blue working, red the trap line, green the answer and the check | `"color"` |
| Limits | 5 columns and 28 characters a cell; a line 44 (40 with a mark); a wrapped line 110 | split, never shrink |

No `\mat`, `\to`, subscripts or superscripts are needed here.

## 4. Pattern by pattern

Shares are of the 2,177 PYQs. Twelve of the 16 patterns occur (no derivation, diagram, source-analysis or opinion). A 1-mark question with options is written as `mcq` whatever its pattern.

| Pattern: share | Format | The student does (ask kind → line) | Usual trap | Cut |
|---|---|---|---|---|
| `procedure-or-format`: 42.0% (349 at 6 marks, 338 at 3) | table | `sort` items into Debit / Credit or Charge / Appropriation before the format opens; `tiles` for the average period; `mcq` for the ratio or base; `examine` a wrong entry; the closing figure. Sir writes title, routine rows, totals | right figure, wrong side; wrong ratio (old, new, sacrificing, gaining) | accounts not asked (Loan A/c); asks on addition |
| `multi-step-numerical`: 22.4% (207 at 1 mark) | numerical | `catch` the phrase that sets the rule ("is silent", "beginning of each quarter", "before"); `mcq` on base or months; `tiles` for the last value | the step before the formula: which profit, which capital, how many months | a Given block |
| `formula-numerical`: 9.1% (169 at 1 mark) | numerical | one ask: the missing piece of the formula, or `estimate` the value first | a full year for part of a year; the ratio's unit (times, %, 2 : 1) | all but formula, substitution, answer |
| `direct-fact`: 9.0% | mcq | one ask on the deciding rule; Sir writes the option | deed against Act; the Schedule III head | history of the rule |
| `definition-or-statement`: 4.7% (61 at 3 marks) | points | the keyword of a point (`mcq`), or `sort` statements | meaning without the feature's name | extra examples |
| `misconception-check`: 3.8% (78 at 1 mark) | assertion-reason | one ask: does R explain A? Or `sort` Charge / Appropriation before the checks | both true, R not the reason | drawing the account |
| `situation-application`: 2.7% | case | `catch` the deciding words of the case; one ask per part | a figure the story gives but the answer never uses (₹ 3,00,000 in Q3) | retelling the story |
| `conceptual-reasoning`: 2.1% | points | verdict first; `mcq` with device "why" | the rule without the figure that proves it | general theory |
| `what-if-prediction`: 1.8% (33 of 40 in Ratios) | points | `mcq` Increase / Decrease / No change with `"bet": true`; a `slider` over profit states | ratios above 1 and below 1 move opposite ways | recomputing what did not change |
| `compare-or-differentiate`: 1.2% | table (compare) | `sort` cards into the two columns | no "Basis" column | more bases than marks |
| `identify-from-case`: 0.6% | case | `catch` the quoted words, then name the feature | near twins: mutual agency, sharing of profit | other features |
| `graph-or-data-interpretation`: 0.4% (6 at 6 marks) | case | the given entry or extract sits in `question.table`; `mcq` to read it, `tiles` for the missing figure | reading an entry backwards | re-deriving given data |

## 5. Chapter by chapter

Chapter numbers follow NCERT and `data/pyq-bank` (`pick.py --chapter n`); goodwill and change in ratio sit inside chapter 2. CBSE marks: Partnership 36 (ch 1 to 4), Companies 24 (ch 5, 6), Analysis 12 (ch 7 to 9), Cash Flow 8 (ch 10). Computerised Accounting (optional Part B) is in neither bank: no lessons.

| Ch · PYQs | Ideas asked | Usual trap | Board needs | Hook |
|---|---|---|---|---|
| 1 Partnership: Basic Concepts · 241 | no-deed rules, Appropriation A/c, interest on capital and drawings, guarantee, past adjustments | charge or appropriation; average period (6½, 6, 5½ monthly; 7½, 6, 4½ quarterly); interest on capital only out of profit | `account`, `journal`, net-effect `table`; timeline figure | the deed settles the argument |
| 2 Admission, goodwill, change in ratio · 363 | sacrificing and new ratio; goodwill by average profit, super profit, capitalisation; revaluation, reserves, capital adjustment | premium shared in the old ratio, not the sacrificing ratio; abnormal items left in profit | stacked fractions, `journal`, Revaluation `account`, columnar capitals, Balance Sheet `table` | a newcomer buys a seat |
| 3 Retirement/Death · 302 | gaining ratio, goodwill, amount due, loan with interest, profit till death, executor's account | gaining ratio taken as new ratio; months counted from the wrong date | `journal`; `account` with dates typed in the particulars | settle the leaver's bill |
| 4 Dissolution · 186 (92 at 6 marks) | Realisation A/c, entries for assets, creditors, expenses, unrecorded items; order of payment | cash or partner's loan sent to Realisation; "no entry" cases; value not given: tangible at book value, intangible nil | long `account` revealed in groups, `journal` of 4 to 6 entries, compare `table` | a closing-down sale, paid in order |
| 5 Share Capital · 253 | issue, pro-rata, calls in arrears, forfeiture, reissue, Balance Sheet disclosure, terms (ESOP, sweat equity) | premium debited on forfeiture only if not received; capital reserve only for shares reissued | long `journal` in parts, working notes, Notes `table` | follow one share from application to reissue |
| 6 Debentures · 234 | issue at par, premium, discount; redeemable at premium; for assets; collateral; interest; loss on issue written off | loss on issue includes premium on redemption; number = consideration ÷ issue price. TDS is out of the syllabus | `journal`, one working note | six issue cases, one grid |
| 7 Financial Statements · 117 (78 at 3 marks) | Schedule III heads and sub-heads | loose tools, calls in arrears, current maturities under the wrong head | `table` Item, Head, Sub-head; a `sort` ask | every item has one address |
| 8 Analysis · 139 | comparative and common-size statements; objectives, tools, limitations | % on the wrong base (previous year; revenue from operations = 100) | 5-column `table` (drop Note No.); `point`s | two years side by side |
| 9 Ratios · 152 | liquidity, solvency, activity, profitability; effect of a transaction | quick assets; long-term debt only; average inventory; the unit | `{Current Assets/Current Liabilities}`, one component per line; effect `table` | up, down or no change? |
| 10 Cash Flow · 190 (61 at 6 marks) | operating (indirect), investing, financing; cash equivalents | depreciation and loss on sale hidden in the asset account; last year's proposed dividend; tax paid | `table` Particulars, Details (₹), Amount (₹), one activity at a time; asset `account` as a note | profit is not cash |

## 6. Figures

Most lessons need none: a journal, account or statement is a block, never a drawing. Three figures help, each an SVG computed in Python (`figure-guide.md`):

- **Drawings timeline** (average period): a 12-month strip, x = 20 + 30 × month; a tick per withdrawal and a bar for the months it stays out. The script asserts the average (7½, 5½, 3). Parts `m1` … `m12` appear as Sir counts.
- **Profit bar** (interest on capital against profit, Q5): one bar per state, to scale (`st0` ₹ 90,000, `st1` ₹ 2,40,000, `st2` loss); it drives a `slider`.
- **Ratio bars** (sacrifice and gain): old and new shares to scale, in two rows.

Cannot be shown well yet:
- an inner amount column in `account`: the figures are typed in the sub-lines;
- a date column in a ledger account (loan, executor): the date goes in the particulars;
- (now possible) a case whose parts each have options: use `question.subs` (each sub-question with its own options) and, in each part's section, a small card `{"type": "question", "only": n}`;
- a full Cash Flow Statement or Realisation Account is taller than a phone: reveal it in groups under `heading`s.

## 7. Reviewer's list

1. Every account tallies with level totals; every entry has Dr. = Cr. Recompute them.
2. "To" on debit rows, "By" on credit rows; the title and the "for the year ended …" line are there.
3. A charge inside the Appropriation Account (interest on a partner's loan, rent), or loan interest credited to the Capital Account.
4. 6% used where the deed gives a rate; interest on capital, salary or interest on drawings allowed where the deed is silent.
5. A wrong average period; Sir's spoken months differ from the board's.
6. Interest on capital above the profit, or allowed in a loss.
7. Commission on the wrong base; a guarantee deficiency borne in the profit ratio when the question gives another.
8. A past adjustment with debit and credit swapped: the partner who got too much is debited.
9. Narration missing or not starting "Being"; "A/c" missing; an amount without Indian commas; "3:2".
10. Marks add up and sit where the bank puts them: most on the format.
11. A working line that never reaches the format, or a format figure with no working line.
12. An ask whose answer is already on the board: in a case the same amount comes twice (₹ 30,000 and Nil in Q5), and totals give away closing balances.
13. An ask on plain addition, on the narration, or on something the question never asked.
14. A table wider than 5 columns, or an account cut off at 360 × 640.
15. A spoken side or amount ("pachattar hazaar") that differs from the board; an invented year or paper code.

## From the teachers' review (21 December 2026)

Subject teachers reviewed the first lessons. Their comments are rules now: `pipeline/rules/teacher-review.md` (rules version 2), with the full analysis in `docs/teacher-review-2026-12.md`. Every new lesson declares `"rules": 2`.

For every subject:
- **Length follows the marks.** 1 mark: at most 75 s of voice and 1 or 2 asks. 6 marks: at most 300 s and 4 or 5 asks. The first ask comes within 20 s.
- **Every ask earns a mark** or is the trap of the question. No warm-up asks. At most one ask in three is choose-one.
- **Short feedback.** After a right answer: one word and the reason, 6 s at most. After a wrong answer: one nudge of 7 s at most that points to a place on the board.
- **Everything Sir works out is written.** Each part ends with its exam answer in points, with the marks.
- **The paper's own options and letters** when a part is an MCQ. Sir names an option by its words and its letter.
- **Class 12 register.** The student is 17, a few weeks from the board exam. No childish stories; the book's term first, in the book's words.
- **A clean screen:** the figure, the lines being written, one card.

What the Accountancy teacher said, and what it means here:
- "Too lengthy; too many questions placed in between" (a 1-mark Assertion and Reason had 3 asks). One or two asks for 1 mark: the ask that decides the answer, nothing else.
- "Over-simplifying the explanation caused confusion." **The book's term first, in the book's words** (charge against profit, appropriation of profit, interest on capital, guarantee of profit), then one example with figures. Never an everyday paraphrase in place of the term.
- "The tap feature is not working" (tap on the bar figure). Tap spots are large and marked; the card names the choices.
- "Word fumble", "not playing properly". Clips are checked for a sentence in the wrong clip and for silences inside a line.
- "It is not going back." The player has a previous-step control; part headings jump to a part.
