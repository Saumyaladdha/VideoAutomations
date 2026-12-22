# Ask review 1: c12-acc-partnership-basics-03 (6 marks, Appropriation A/c and Capital Accounts)

Reviewed: lesson.json as on disk 21 Dec 2026, 17:21. Rules version 2. Reviewer did not write the lesson.

## Every ask

| Scene | Kind | Prompt | Outsider test |
|---|---|---|---|
| s02 | mcq (4) | "Choose the interest on Aarav's loan for this year" (Nil / ₹ 6,000 / ₹ 3,000 / ₹ 4,000) | **PASS.** Needs "deed silent, so 6% p.a." and the 6 months; nothing on the board gives the rate. Wrong options are real mistakes (nil, full year, the deed's 8%). |
| s05 | tiles (4) | "Tap the average period of Aarav's drawings, in months" (6½ / 5½ / 6 / 12) | **PASS.** Only the two dots on the timeline are shown; 11 and 0 appear after the answer. Wrong tiles are the beginning, middle and whole-year cases. |
| s07 | mcq (3) | "Choose Kabir's commission for the year" (₹ 16,150 / ₹ 16,000 / ₹ 9,625) | **PASS.** The trap of the question: which profit "as shown by the Profit and Loss Account" means. Each wrong option is 5% of a wrong base. |
| s09 | sort (5 cards, 3 boxes) | "Put each item on its side of the Appropriation A/c" (Dr. / Cr. / Not in this A/c) | **PASS.** Dr. or Cr. needs the chapter. But 5 cards, and Salary, Commission and Interest on capital are the same decision three times. |
| s12 | cell (2 × 3 grid) | "Tap the cell for Aarav's interest on drawings, ₹ 3,300" | **FAIL in part.** The prompt says "Aarav's", so the column is read off the card; 4 of the 6 cells are dead choices. Only Dr. or Cr. is a decision. |

Amounts verified in Python: loan interest 3,000; net profit 3,20,000; interest on capital 48,000 + 32,000 + 16,000 = 96,000; interest on drawings 3,300 and 1,200; commission 16,000 (16,150 and 9,625 are 5% of 3,23,000 and 1,92,500); divisible profit 1,76,500; shares 70,600, 70,600, 35,300; Appropriation A/c totals 3,24,500 both sides; Capital totals 7,18,600, 5,18,600, 2,87,300; balances c/d 5,95,300, 4,77,400, 2,87,300. Both accounts are in the board's format and equal the teachers' answer line by line. Every spoken calculation is written; marks ½ + ½ + 3 + 2 are on the board. Nudges are true, 16 words or fewer, end "phir socho"; no sentence over 16 words. First ask at about 18 s; main path about 212 s.

## Fixes

1. **s12, replace the cell ask.** Six cells, the column is given by the prompt, and it is a second new panel in a row after the sort. Ask the step that earns the Capital Account marks and uses the lesson's own trap: Sir writes the credit total of Aarav's column (₹ 7,18,600) and the student produces **Aarav's Balance c/d** (tiles, ₹): 5,95,300 (right) / 6,01,900 (interest on drawings credited: 7,18,600 − 1,20,000 + 3,300) / 5,98,300 (loan interest ₹ 3,000 put in the Capital A/c) / 7,15,300 (drawings left out). Nudges name each slip. If the cell ask is kept instead, make it a 2-cell choice (Dr. or Cr. of Aarav's column) and say so on the card.
2. **s09, cut the sort to 4 cards.** Drop "Commission" (same reason as Salary). Keep Salary, Interest on capital, Interest on drawings, Loan interest.
3. **Hook and intro promise a hunt that does not happen.** "One line of the question hides a charge: find it first" and "pehle ek charge pakadna hai", but Sir points to the loan himself in s01. Either reword ("Deed loan ke interest par silent hai: pehle wahi") or leave the hook and let s02's prompt carry it; do not promise a search.
4. **s07 figure (ladder), row "₹ 1,92,500 after other appropriations".** This figure is shown before it has been worked out (R9). Caption it with its sum ("3,20,000 + 4,500 − 96,000 − 36,000") or show the amount only as the wrong option's nudge.

Verdict: FIX
