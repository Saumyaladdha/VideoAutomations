# Plan · c12-acc-partnership-basics-03

Accountancy, Class 12, Chapter 1 Accounting for Partnership: Basic Concepts · teachers' bank Q6 · Long answer · 6 marks (½ + ½ + 3 + 2)
Pattern `procedure-or-format` · format `table` · topic: "Appropriation Account and Capital Accounts"
Title (header, 31 characters): **Two accounts, one hidden charge**

Source for the lesson: `{"label": "Competency-based question · teachers' bank"}`, as `question.json` says and as lesson 01 writes it; no year, no paper code.

The analysis found no error in the teachers' answer, so nothing in it is changed. Its five notes are followed here: the bank's `By Balance b/d` is kept (Sir says "opening capital", never "pichhle saal ka balance"); the Capital Accounts use the bank's row wording (no "A/c" after Drawings, Salary and so on) and have no period line; the Capital Accounts are one `account` block with `"partners"`, not the two `fits_today` tables; long bank lines are cut the way the guide cuts them.

## 1. Marks table

The bank gives four marks: ½ (Working Note 1), ½ (Working Note 3), 3 (Appropriation Account), 2 (Capital Accounts). It does not split the 3 or the 2 row by row, and this plan does not either. The rows below are the decisions inside each mark.

| # | Mark step (where the mark sits) | Marks | The decision inside it | Who |
|---|---|---|---|---|
| 1 | Working Note 1: `= ₹ 3,20,000` | ½ | Is interest due when the deed is silent, and is it a charge or an appropriation? | **student** (ask 1, the special one) |
| | | | The amount: 6% p.a. for 6 months | **student** (ask 2) |
| | | | 3,23,000 − 3,000 | Sir (plain subtraction) |
| 2 | Working Note 3: `= ₹ 1,200` (the one mark of the note) | ½ | Aarav's average period for "at the end of every month" | **student** (ask 3) |
| | | | Kabir's 6 months and ₹ 1,200 | Sir (the same 1st October as the loan) |
| 3 | Profit and Loss Appropriation Account, on the `reveal` of its totals | 3 | The base of Kabir's commission | **student** (ask 4) |
| | | | Interest on drawings: added to the profit (credit side) or deducted | **student** (ask 5) |
| | | | Interest on capital, salary, the shares in 2 : 2 : 1, the rows and totals | Sir (routine, written in full) |
| 4 | Partners' Capital Accounts, on the `reveal` of their totals | 2 | The closing balance (Balance c/d): the final answer | **student** (ask 6) |
| | | | The rows of both sides, the totals | Sir |

Total 6. The student takes a decision in all four mark steps and gives the final answer. Working Notes 2 and 4 carry no marks of their own in the bank; Sir writes them in full because every row of the accounts needs them.

## 2. The copy (the board), block by block

The teachers' order, words and marks, as in `analysis.md` section 3. One place differs from the analysis, and only in a line break: its line 13 is cut at the ";" (guide, section 2: "cut at = and ;"), so that the first half can be written before ask 3 and the second half is the answer. No word or amount is dropped.

```
heading        Working Note 1: Interest on Aarav's loan
write wrap red The deed is silent, so interest is allowed @ 6% p.a. It is a charge: credited to Aarav's Loan A/c.
write          Interest = ₹ 1,00,000 × {6/100} × {6/12}
write indent   = ₹ 3,000
write          Net profit = ₹ 3,23,000 − ₹ 3,000
write indent   = ₹ 3,20,000                                              [½]
heading        Working Note 2: Interest on capital @ 8%
write          Aarav: ₹ 6,00,000 × 8% = ₹ 48,000
write          Kabir: ₹ 4,00,000 × 8% = ₹ 32,000
write          Zoya: ₹ 2,00,000 × 8% = ₹ 16,000
write          Total ₹ 96,000
heading        Working Note 3: Interest on drawings @ 6%
write wrap     Aarav: ₹ 10,000 at the end of every month = ₹ 1,20,000          (first half of the bank's line)
write          Average period = 5½ months                                      (second half; written on the answer of ask 3)
write          Interest = ₹ 1,20,000 × {6/100} × {5.5/12}
write indent   = ₹ 3,300
write wrap     Kabir: ₹ 40,000 for 6 months (1st October to 31st March).
write          Interest = ₹ 40,000 × {6/100} × {6/12}
write indent   = ₹ 1,200                                                 [½]
heading        Working Note 4: Salary, commission, divisible profit
write          Zoya's salary = ₹ 3,000 × 12 = ₹ 36,000
write          Kabir's commission = 5% of ₹ 3,20,000
write indent   = ₹ 16,000
write wrap     Divisible profit = 3,20,000 + 4,500 − 96,000 − 36,000 − 16,000 = ₹ 1,76,500
write wrap     Shared 2 : 2 : 1: Aarav ₹ 70,600; Kabir ₹ 70,600; Zoya ₹ 35,300

account  id a1, hold · title "Profit and Loss Appropriation Account" · period "for the year ended 31st March, 2025"
   dr0 ["To Interest on Capital :", ""]            cr0 ["By Profit and Loss A/c (Net Profit)", "3,20,000"]
   dr1 ["› Aarav 48,000", ""]                      cr1 ["By Interest on Drawings :", ""]
   dr2 ["› Kabir 32,000", ""]                      cr2 ["› Aarav 3,300", ""]
   dr3 ["› Zoya 16,000", "96,000"]                 cr3 ["› Kabir 1,200", "4,500"]
   dr4 ["To Zoya's Salary", "36,000"]
   dr5 ["To Kabir's Commission", "16,000"]
   dr6 ["To Profit transferred to :", ""]
   dr7 ["› Aarav's Capital A/c 70,600", ""]
   dr8 ["› Kabir's Capital A/c 70,600", ""]
   dr9 ["› Zoya's Capital A/c 35,300", "1,76,500"]
   total ["3,24,500", "3,24,500"]                                        [3] on the reveal of ["total"]

account  id c1, hold · partners ["Aarav", "Kabir", "Zoya"] · title "Partners' Capital Accounts" · no period line (bank's page)
   dr0 ["To Drawings", "1,20,000", "40,000", "–"]
   dr1 ["To Interest on Drawings", "3,300", "1,200", "–"]
   dr2 ["To Balance c/d", "5,95,300", "4,77,400", "2,87,300"]
   cr0 ["By Balance b/d", "6,00,000", "4,00,000", "2,00,000"]
   cr1 ["By Interest on Capital", "48,000", "32,000", "16,000"]
   cr2 ["By Salary", "–", "–", "36,000"]
   cr3 ["By Commission", "–", "16,000", "–"]
   cr4 ["By P&L Appropriation A/c", "70,600", "70,600", "35,300"]
   total [["7,18,600", "5,18,600", "2,87,300"], ["7,18,600", "5,18,600", "2,87,300"]]      [2] on the reveal of ["total"]

write wrap green  Checks: both accounts tally. Loan interest ₹ 3,000 goes to Aarav's Loan A/c, not his Capital A/c.
```

Marks on the copy: ½ + ½ + 3 + 2 = 6; 5 of the 6 sit on the two accounts (the subject's check 7).

Notes for the writer:

- **No `given` block** (an Accountancy format answer has none). `style.opening` stays `given-first`, the fixed value of exam-first lessons; the copy opens with the heading of Working Note 1.
- **No Loan Account is drawn**: the question does not ask for it. It lives only in the red line and the check line.
- **Pen:** blue working; red only the second line of Working Note 1 (the trap line); green the check line and, if the writer wants one more, the `= ₹ 3,20,000` line.
- **What leaves the board and is said by Sir** (analysis, note 4): "Section 13(d), Indian Partnership Act, 1932" (once, in the praise of ask 1, in exactly these words), "deducted before the Appropriation Account", "for appropriation", and the figure ₹ 3,24,500 of the check.
- **The total ₹ 4,500** of interest on drawings has no line of its own in the bank. Sir says it at the end of Working Note 3 ("teen hazaar teen sau aur barah sau, total saadhe chaar hazaar"); it is first written in the divisible-profit line.
- The heading of Working Note 4 is 52 characters (the guide's own wording). If it is cut off at 360 × 640, the screen-reviewer decides; do not shorten the working lines.
- `By Profit and Loss A/c (Net Profit)` is 35 characters and wraps to two lines in its cell, as on the bank's page. To be looked at on the 360 × 640 sheet.
- On a phone the `partners` block writes the debit side above the credit side. Sir says once (s12) that in the exam copy both sides sit side by side as one table.

**Hidden until:**

| What | Until |
|---|---|
| the red line (6%, charge, Loan A/c) | the answer of ask 1 |
| `₹ 3,000`, `₹ 3,20,000` and the two "Interest" and "Net profit" lines | the answer of ask 2 |
| "5½" anywhere (board, word cards), `₹ 3,300` | the answer of ask 3 |
| `5% of ₹ 3,20,000`, `₹ 16,000` as commission | the answer of ask 4 |
| the divisible-profit line (its "+ 4,500" shows the side), the shares, and the whole of `a1` | the answer of ask 5 |
| `To Balance c/d` (row `dr2`), the totals of `c1`, the check line | the answer of ask 6 |

## 3. Question card

`question.text` exactly as the bank prints it, clauses (i) to (v) each on its own line (`\n`), "before" in bold as the bank has it. No `question.table`, no figure.

| Key | Words | Mark | When |
|---|---|---|---|
| `fl` | "fluctuating" | underline | s01, as Sir says every item will go into one Capital Account per partner |
| `com` | "as shown by the Profit and Loss Account" | underline | s01, as Sir reaches clause (iv) |
| `ask` | "Profit and Loss Appropriation Account and the Partners' Capital Accounts" | highlight | s01, last sentence: what is asked |
| `oct1` | "1st October, 2024" (the loan) | underline | s02 |
| `sil` | "is silent" | underline | s02 |
| `eom` | "at the end of every month" | underline | s02 |
| `oct2` | "1st October, 2024" (Kabir's ₹ 40,000) | underline | s02 |
| `bef` | "before" | underline | s02, last: Sir stops on this word |

No `circle`. No `catch` ask, so the keys are only for marking. Sir marks the phrases and says they decide the answer; he does not say what each one does. That is left to the asks. The writer checks that bold inside a `[[bef|…]]` piece still shows; if it does not, the underline stands in for the bold and the text of the question stays the same.

## 4. Scenes

Six sections, fourteen scenes, six asks (two, mcq, tiles, mcq, mcq, tiles). Right option positions: 3rd, 2nd, 1st, 3rd, 2nd, 4th.

| section | scene | tell / ask | what Sir explains or demonstrates | what is written on the board | ask kind + prompt | options (✓ / mistake each one catches) | why this ask, here |
|---|---|---|---|---|---|---|---|
| 1 · Read the deed | s01 The firm and its deed | tell (3 sentences) | Three partners, capitals ₹ 6,00,000, ₹ 4,00,000, ₹ 2,00,000, capitals fluctuating: one Capital Account per partner takes every item. The deed in one sweep, not word by word: capital par 8%, drawings par 6%, Zoya ko salary, Kabir ko commission, profit 2 : 2 : 1. What is asked: two accounts. | `question` card at 0 · underline `fl` · underline `com` · highlight `ask` (each mid-sentence) | none | | A long card is read in its own scene; the card is taller than a phone, each mark moves the view |
| 1 | s02 Outside the deed | tell (4 sentences) | Four things the deed does not cover: Aarav's loan on 1st October and the deed "is silent" on its interest; Aarav's ₹ 10,000 "at the end of every month"; Kabir's ₹ 40,000, again 1st October; and the profit ₹ 3,23,000 is "before" interest on the loan. Last sentence pays off the hook: "Examiner sabse pehle yahi dekhta hai ki tumne is loan ke saath kya kiya." | underline `oct1`, `sil`, `eom`, `oct2`, `bef`, each on its words | none | | Names the trap phrases at the read step without solving them (exam-first: the trap is named early, never a fake answer) |
| 2 · The loan comes first | s03 Riya or Mohit? | **ask 1, the special one** (4 sentences) | Bridge: the deed gives a rate for capital and for drawings, but on the loan it is silent. The idea, taught before the ask: a loan is not capital, the partner has lent money to the firm like an outsider; and where the deed is silent, the Partnership Act speaks. Then two students' treatment of this interest is shown. Sir does NOT say "6%", "charge" or "before the Appropriation Account" here: those are the answer. | `heading` "Working Note 1: Interest on Aarav's loan" at 0 · `students` at 2.3: **Riya** "Deed is silent: no interest" / "Net profit = ₹ 3,23,000" · **Mohit** "Interest on loan @ 6% p.a." / "Debit of Appropriation A/c" · at `ok:1.4`: the red wrap line "The deed is silent, so interest is allowed @ 6% p.a. It is a charge: credited to Aarav's Loan A/c." | `two` · device `compare-answers` · prompt: "Who has treated the loan interest correctly?" | `Riya` (the commonest mistake, analysis mistake 1: "silent, so nothing" is the rule for interest on capital and drawings, used for a loan) · `Mohit` (mistake 2: right rate, but shown as an appropriation; the Appropriation Account only divides profit) · **`Neither` ✓** (interest is due at 6% p.a. under Section 13(d), Indian Partnership Act, 1932, and it is a charge: it comes off the profit before the Appropriation Account and is credited to the Loan A/c) | The whole answer hangs on this line: a wrong treatment runs through commission, divisible profit, three shares and three closing balances. Two wrong treatments are both common and the answer is "neither", which is what `two` is for. Mohit's copy shows no amount, so ask 2 is not given away |
| 2 | s04 Six months, not twelve | **ask 2** (3 sentences) | Bridge (bank and point ahead): "To interest dena hai, aur wo Aarav ke Loan Account me jaayega." The pieces: loan ₹ 1,00,000, 6% per annum, given on 1st October, 2024; the year ends on 31st March, 2025. | at `ans`: `Interest = ₹ 1,00,000 × {6/100} × {6/12}` · `ok:0.5`: `= ₹ 3,000` · `ok:1.5`: `Net profit = ₹ 3,23,000 − ₹ 3,000` · `ok:2.4`: `= ₹ 3,20,000` [½] | `mcq` (short options, side by side) · device `compute` · prompt: "Interest on Aarav's loan for this year?" | `₹ 6,000` (full year: mistake 3) · **`₹ 3,000` ✓** (1st October to 31st March is 6 months) · `₹ 4,000` (the deed's 8% for capital used for the loan: mistake 4) | The ½-mark line. The praise also uses the word "before": the ₹ 3,000 comes off ₹ 3,23,000, and ₹ 3,20,000 opens the Appropriation Account. The substituted line is hidden until the answer |
| 3 · Interest on capital and on drawings | s05 Interest on capital | tell (3 sentences) | Bridge (next step): "Net profit ready hai; ab deed ke clauses ek-ek karke." The deed gives 8% per annum and the capital was in the firm from 1st April, so a full year for each partner. Three lines and the total, said quickly. | `heading` "Working Note 2: Interest on capital @ 8%" · the three partner lines, each as Sir says its amount · `Total ₹ 96,000` | none | | Three multiplications and a sum: never asked (analysis, section 7) |
| 3 | s06 At the end of every month | **ask 3** (4 sentences) | Aarav took ₹ 10,000 twelve times, ₹ 1,20,000 in the year, but the whole ₹ 1,20,000 was not out for the whole year. The first ₹ 10,000 left at the end of April; the last left on 31st March, the last day of the year. Interest is charged for the average of these periods. Sir does NOT say "11" or "0". | `heading` "Working Note 3: Interest on drawings @ 6%" at 0 · at 1.3 the wrap line "Aarav: ₹ 10,000 at the end of every month = ₹ 1,20,000" · at `ans`: `Average period = 5½ months` · `ok:1.4`: `Interest = ₹ 1,20,000 × {6/100} × {5.5/12}` · `ok:2.3`: `= ₹ 3,300` | `tiles` · device `compute` · prompt: "Average period of Aarav's drawings (months)?" | **`5½` ✓** (first withdrawal out 11 months, last 0: (11 + 0) ÷ 2) · `6` (the middle-of-month period, or half of 12: gives ₹ 3,600) · `6½` (the beginning-of-month period: gives ₹ 3,900) · `12` (the whole ₹ 1,20,000 for the whole year: gives ₹ 7,200) | The half-mark of Working Note 3 is lost on this period (mistake 5). The line is cut at ";" so the given half is on the board and "5½" is not |
| 3 | s07 Kabir's one withdrawal | tell (3 sentences) | Bridge (recall): "Kabir ki date pehchani? Wahi 1st October, jo loan ki thi." One withdrawal, so no average: ₹ 40,000 for 6 months. Zoya drew nothing. Sir banks the total for later: ₹ 3,300 and ₹ 1,200, together ₹ 4,500. | the wrap line "Kabir: ₹ 40,000 for 6 months (1st October to 31st March)." · `Interest = ₹ 40,000 × {6/100} × {6/12}` · `= ₹ 1,200` [½] | none | | The 6-month decision was the student's in ask 2; asking it again would repeat an ask |
| 4 · What is left to share | s08 Commission on which profit? | **ask 4** (4 sentences) | Bridge (next step): two clauses left, salary and commission. Zoya's salary is ₹ 3,000 a month, twelve months. Kabir gets 5% of "the net profit as shown by the Profit and Loss Account": Sir reads the deed's words and says there are three profit figures a student could take. | `heading` "Working Note 4: Salary, commission, divisible profit" at 0 · `Zoya's salary = ₹ 3,000 × 12 = ₹ 36,000` at 1.5 · at `ans`: `Kabir's commission = 5% of ₹ 3,20,000` · `ok:1.4`: `= ₹ 16,000` | `mcq` · device `choose-formula` · prompt: "Kabir's 5% is taken on which profit?" | `₹ 3,23,000: the profit given` (mistake 7: the Profit and Loss Account has not yet charged the loan interest; gives ₹ 16,150) · `₹ 1,92,500: after interest, salary` (the deed does not say "after other appropriations"; gives ₹ 9,625) · **`₹ 3,20,000: after loan interest` ✓** (the Profit and Loss Account shows the profit after every charge) | The third phrase of the trap. ₹ 3,20,000 is on the board, and so is ₹ 3,23,000 on the card: the decision is which of them the deed's words mean, and students go back to the question's figure. The options are bases with their reasons, not bare amounts, because ₹ 16,000 is already on the board as Zoya's interest on capital |
| 4 | s09 Add or deduct? | **ask 5** (4 sentences) | Bridge: "Ab divisible profit, jo teeno me 2 : 2 : 1 me batega." From the net profit, interest on capital, salary and commission come off: all three are given to partners out of profit. One item is left: interest on drawings, ₹ 4,500. Sir does NOT say who pays it to whom. | at `ans`: the wrap line "Divisible profit = 3,20,000 + 4,500 − 96,000 − 36,000 − 16,000 = ₹ 1,76,500" · `ok:2.3`: "Shared 2 : 2 : 1: Aarav ₹ 70,600; Kabir ₹ 70,600; Zoya ₹ 35,300" | `mcq` (short options, side by side) · device `next-step` · prompt: "Interest on drawings ₹ 4,500: add or deduct?" | `Deduct it` (mistake 9: treated like the other three; divisible profit ₹ 1,67,500 and the item on the debit side of the account) · **`Add it` ✓** (the partners pay it to the firm: the firm's income, so it adds, and in the account it sits on the credit side) · `Leave it out` (it does go to the Capital Accounts, but the firm's gain must first reach the profit; gives ₹ 1,72,000) | The side of interest on drawings is where the 3-mark account is spoilt. It is asked on the line where the decision is first written; after that line the "+ 4,500" shows the side, so the same ask inside the account would already be answered |
| 5 · Profit and Loss Appropriation Account | s10 Rule it, fill both sides | tell (5 sentences, under 85 words) | Bridge: "Working notes poore; ab sirf likhna hai, aur 3 marks yahin hain." Sir rules the account and gives the reason for each side as he writes, never reading a whole row list aloud: net profit comes in on the credit side, "By"; what is given to partners out of profit goes on the debit side, "To" (interest on capital with the three inner figures, salary, commission); interest on drawings, as just decided, on the credit side. Caution in the last sentence: loan interest is nowhere in this account. | `account` `a1` at 0.3 (title and period) · `reveal` `cr0` at 0.7 · `dr0` to `dr3` at 1.4 · `dr4` at 2.3 · `dr5` at 2.6 · `cr1` to `cr3` at 3.4 | none | | Routine rows: every figure is from a working note |
| 5 | s11 Profit transferred, totals | tell (3 sentences) | What is left, ₹ 1,76,500, is transferred to the three Capital Accounts in 2 : 2 : 1. Both sides total ₹ 3,24,500, and Sir says the examiner's 3 marks sit on this account with its totals equal (he says "equal", not "barabar"). | `reveal` `dr6` at 0.3 · `dr7` to `dr9` at 0.7 · `total` with `"mark": "3"`, on the words where Sir says the totals | none | | The mark sits on the totals, as in the bank |
| 6 · Partners' Capital Accounts | s12 The credit side | tell (5 sentences, under 85 words) | Bridge: every debit row of the first account now becomes a credit in a partner's Capital Account. Capitals are fluctuating, so one account per partner; in the exam copy the two sides sit side by side as one table. Opening capital (the bank's "By Balance b/d"), interest on capital, salary only in Zoya's column, commission only in Kabir's, share of profit. | `account` `c1` at 0.3 · `reveal` `cr0` at 1.5 · `cr1` at 2.3 · `cr2` at 3.3 · `cr3` at 3.7 · `cr4` at 4.4 | none | | Routine rows |
| 6 | s13 Aarav's closing balance | **ask 6** (3 sentences) | Drawings and interest on drawings reduce the capital, so they sit on the debit side. The difference of the two sides is the Balance c/d, written on the debit side. Sir does NOT mention the loan here. | `reveal` `dr0` at 0.4 · `dr1` at 0.8 · at `ans`: `reveal` `dr2` (all three balances) | `tiles` (figures only, as in the account's cells; the prompt carries ₹) · device `compute` · prompt: "Aarav's Balance c/d (₹)?" | `5,98,300` (mistake 8: the ₹ 3,000 loan interest added to his capital) · `6,95,300` (the loan of ₹ 1,00,000 itself added as capital) · `6,01,900` (interest on drawings added, not deducted) · **`5,95,300` ✓** (7,18,600 − 1,20,000 − 3,300; nothing of the loan is here) | The final answer is the student's. It comes before the totals, which would give the balance away. Two of the wrong tiles are the loan again: the trap of the question bites a last time in the Capital Account |
| 6 | s14 Totals and the check | tell (3 sentences) | Kabir's and Zoya's balances the same way (said in the praise of ask 6); the totals level for each partner. The check, as the bank writes it: both accounts tally (Sir says ₹ 3,24,500), and the ₹ 3,000 is in Aarav's Loan Account, in neither account asked. | `reveal` `total` of `c1` at 0.5 with `"mark": "2"` · the green check line at 1.4 | none | | The bank's own closing line |
| End | end | tell (5 sentences) | "Dekha? 6 me se 5 marks do accounts par the, par dono ka har figure ek hi line se nikla." Then the three points in order, then the next-topic link (below). | end title "One charge decided two accounts" · the three `remember` points, each on its words (`remember_at`) · `end.card` on the link sentence (`card_at`) | none | | Ending `next-topic-link` |

**Remember** (in the order Sir says them; 40 characters each):
1. `Deed silent on a loan: 6% p.a., a charge`
2. `Charge first, then the Appropriation A/c`
3. `Loan interest: Loan A/c, not Capital A/c`

**Next-topic link (ending).** One sentence, no numbers: this Loan Account comes again when a firm is closed (dissolution); there the partner's loan is paid before any partner's capital, so "loan alag, capital alag" is the same idea. Checked in NCERT, Chapter 4 Dissolution of Partnership Firm, "Settlement of Accounts", (b) Application of Assets: "(ii) In paying each partner proportionately what is due to him/her from the firm for advances as distinguished from capital (i.e. partner' loan); (iii) In paying to each partner proportionately what is due to him on account of capital" (leac104.pdf, reprint 2026-27, the chapter's fourth page). `end.card`: "Next: a partner's loan at dissolution" (37 characters). Sir says "dissolution" with its meaning in the same breath ("jab firm band hoti hai"); no other question is mentioned.

**Hook (examiner).** Hook card: title "Class 12 · Partnership: Basic Concepts · 6 marks"; text on the lines of "The examiner gives ½ + ½ for the working notes and 5 marks for two accounts. One line of the question decides every figure in both." Intro, two sentences: the question is long, but 5 of its 6 marks sit on two accounts; and every figure in both accounts depends on what you do with one line of the question. The promise is kept at s02 (the line is found), s03 (it is decided) and s13 (it bites again in the last figure).

**Words** (cards): partnership deed · is silent ("says nothing about it"; the card must not name a rate) · fluctuating capital · charge against profit (must not name loan interest) · appropriation of profit (must not say which side) · drawings · average period (must not say 5½) · Balance c/d · p.a.

**Praise openers**, six different ones, none repeated in the lesson: for example "Dono ki galti pakdi!", "Bilkul!", "Hisaab pakka!", "Sahi base!", "Ekdum sahi!", "Bahut badhiya!". Left out: "Sahi pakda!" (the ledger's most used), and the openers the chapter's other two lessons use ("Shabaash!", "Kya baat hai!", "Perfect!", "Ye hui na baat!", "Wah!").

**Sir's words:** "account" for A/c, "per annum", "Balance c d", amounts the Indian way ("teen lakh bees hazaar", "paanch lakh pachanve hazaar teen sau"); the spoken months and amounts must be the board's. He says "add" and "deduct" only for the divisible-profit line (the bank writes it with + and −); for the accounts he says "debit side" and "credit side", never "minus" or "plus". He never says "format ratt lo".

## 5. Figures

**None.** The answer is two account blocks and the bank has no figure. The optional drawings timeline of `figure_needs` is left out, for three reasons: it would explain a ½-mark working note in a lesson whose centre is the loan; a figure stays pinned at the top of its section, and that section already holds two working notes on a phone; and ask 3 works without it (Sir names the first and the last withdrawal, the student finds the average, and the praise says "pehli 11 mahine, last 0"). The `figures` object of `lesson.json` stays empty.

## 6. Explain-before-ask

- **Ask 1 (`two`).** Sir first teaches the idea that separates the two students: a loan is not capital, it is money lent to the firm; and a silent deed means the Act's rule applies. He then shows both copies. The student applies the idea to each; the rule itself (6% p.a., a charge, Loan A/c) is written in red only on the answer.
- **Ask 2 (amount).** Sir puts the three pieces side by side (₹ 1,00,000, 6% per annum, 1st October to 31st March). The student decides the months; the substituted line appears on the answer.
- **Ask 3 (average period).** Sir explains why an average is needed (the ₹ 1,20,000 did not leave on one day) and names the dates of the first and the last withdrawal. The student works out the two periods and their average.
- **Ask 4 (commission base).** Sir reads the deed's words for the commission and says a student could take three different profits. The student chooses by those words.
- **Ask 5 (add or deduct).** Sir explains why the other three items come off: they are given to the partners out of profit. The student applies the same test to interest on drawings.
- **Ask 6 (closing balance).** Sir writes both debit rows with their reason and says what a Balance c/d is. The credit rows are on the board from s12. The student finds the balance without adding anything of the loan.

Bridges after each answer: after ask 1, "to interest dena hai, Loan Account me" (bank and point ahead); after ask 2, "net profit ready, ab deed ke clauses" (next step); after ask 3, "Kabir ki date pehchani?" (recall); after ask 4, "ab divisible profit" (next step); after ask 5, "working notes poore, 3 marks yahin hain" (next step); after ask 6, the totals and the check.

## 7. Variety

| Choice | This lesson | Why |
|---|---|---|
| hook | `examiner` | Assigned. It fits: the marks split (½ + ½ + 3 + 2, five on the accounts) is the fact that organises the lesson. The ledger (14 lessons when this was finished) shows 2 uses, a Ray Optics and an Integrals lesson; this makes 3 of 15, inside the 1-in-3 budget, and it is the first in Accountancy |
| opening | `given-first` | Fixed for exam-first lessons; here the deed is read and marked, then Working Note 1 opens the copy |
| skeleton | `exam-copy` | Fixed |
| exam | `copy-on-board` | Fixed; no separate exam sheet |
| ending | `next-topic-link` | Assigned; 0 uses in the ledger. The Loan Account returns at dissolution |
| ask 1 | `two` · `compare-answers` | the special interaction (below) |
| ask 2 | `mcq` · `compute` | staple |
| ask 3 | `tiles` · `compute` | staple |
| ask 4 | `mcq` · `choose-formula` | staple |
| ask 5 | `mcq` · `next-step` | staple |
| ask 6 | `tiles` · `compute` | staple |

- **The special interaction is `two`,** the first choice given to this lesson, and it truly fits: the two commonest mistakes of this question (analysis, mistakes 1 and 2) are two different wrong treatments of the same line, and the right answer is "neither". `examine` (a Capital Account with "By Interest on Loan 3,000" to be struck out) also fits, but later and smaller: it would test the last consequence of the trap, after ask 1 to 5 had already been worked with or without it, and its copy would show Aarav's rows before the closing-balance ask. `sort`, the kind the analysis liked best for the sides of the account, is left to the other Accountancy lessons, as are `lightning` and `estimate`. No slider: nothing here changes continuously. No `catch`: the phrases are marked by Sir in s02.
- **Budgets.** `two` is in 2 of 14 lessons and becomes 3 of 15, inside 1 in 3; `compare-answers` becomes 3 of 15, inside a half. Both earlier uses are Physics lessons. The ledger is still growing (other subjects are being written at the same moment); if `compare.py` warns later, the reason above stands (fit beats variety), and the chapter rule is met.
- **Ask kinds and positions:** scenes T T **two** **mcq** T **tiles** T **mcq** **mcq** T T T **tiles** T. No kind twice in a row except mcq. One special interaction, five plain asks: six in all, the top of the profile's 4 to 6 for 6 marks, one in every place the analysis marks as "won or lost".
- **Against the other lessons of the chapter** (both plans were read after this one was drafted; nothing had to change):
  - `c12-acc-partnership-basics-01` (1 mark, Assertion–Reason on partners' salary): hook `surprise`, ending `real-life-link`, one ask, a `sort` (Charge or Appropriation) at scene 2 of 4, praise "Shabaash!". Its topic is "Charge and appropriation": the same idea as this lesson's trap, met there as a test on four payments and here hidden inside a profit figure and carried through two accounts.
  - `c12-acc-partnership-basics-02` (4 marks, the case on interest on capital): hook `two-students` (Tanvi and Rohan), ending `what-if-challenge`, asks examine · tiles · mcq · mcq at scenes 4, 5, 7, 8 of 8, devices `be-the-examiner`, `compute`, `choose-formula`, `what-if`. It took `examine`, so `examine` here would have repeated the chapter's previous special kind; `two` does not.
  - This lesson: hook `examiner`, ending `next-topic-link`, asks two · mcq · tiles · mcq · mcq · tiles at scenes 3, 4, 6, 8, 9, 13 of 14. No hook, ending, special kind, ask position pattern or kind order is shared. Lesson 02's hook also shows two students; here the two students are an ask inside the working, on a different mistake, with other names (Riya and Mohit; lesson 02 has Tanvi and Rohan), and the hook is the marks split.
- **Check:** the run of `python3 pipeline/steps/step05_validate/compare.py` after the first draft.

## 8. Length

A 6-mark Accountancy lesson: 330 to 520 s on the main path, 4 to 6 asks (`profile.json`).

| Piece | Words (about) |
|---|---|
| intro (2 sentences) | 30 |
| s01 · s02 | 45 · 55 |
| s03 + praise | 50 + 45 |
| s04 + praise | 35 + 40 |
| s05 | 35 |
| s06 + praise | 45 + 35 |
| s07 | 35 |
| s08 + praise | 45 + 30 |
| s09 + praise | 45 + 40 |
| s10 · s11 | 65 · 35 |
| s12 | 65 |
| s13 + praise | 40 + 38 |
| s14 | 40 |
| end (5 sentences) | 60 |
| **Total** | **about 950 words, 415 s (6.9 min)** |

Inside the 520 s limit with about 100 s to spare. Where the writer must hold the line: s10 and s12 (many rows: one reason per group of rows, no row read aloud), the praise of ask 1 (two mistakes and the rule in at most four sentences), and s01 (the deed in one sweep). No scene over 85 words; every ask scene has at most four sentences and ends on the question. If the draft runs over, cut words in s01, s02 and the end, never a working line. If a reviewer finds six asks too many, the one to drop is ask 5: Sir then writes the divisible-profit line himself and gives the reason for the credit side in s10.

## 9. For the reviewers

- All figures on this plan, and every wrong option (₹ 6,000, ₹ 4,000; 6, 6½, 12 months with ₹ 3,600, ₹ 3,900, ₹ 7,200; ₹ 16,150, ₹ 9,625 on ₹ 1,92,500; ₹ 1,67,500, ₹ 1,72,000; 5,98,300, 6,95,300, 6,01,900), were recomputed in Python while planning and agree with `analysis.md` section 9.
- Every planned screen text was run against the subject's `never_on_screen` rules and the length limits: students' lines 23 to 27 characters, tiles at most 8, prompts at most 44, remember points 40, title 31, end card 37.
- Reviewer's list item 12: ask 4's right base (₹ 3,20,000) is a figure on the board by design; the ask is which of two visible profits the deed means. Ask 6's rows are on the board; its answer is not, and the totals follow it.
- Reviewer's list item 3: loan interest appears in neither account; it is in the red line and the check line only.

## Needs (from the writer)

- **Ask 6 has three tiles, not four.** Four tiles of an 8-character amount (`5,98,300`) do not fit at 390 × 844: the last digit breaks onto a second line. Four mcq options of the same amounts stack one under another and the fourth is cut off at every size. The player can show three amount tiles side by side, so `6,95,300` (the ₹ 1,00,000 loan itself added to capital) was dropped; the loan trap is still caught by `5,98,300` (loan interest added). Order now: `5,98,300` · `6,01,900` · **`5,95,300` ✓** (right answer 3rd). A wider tile, or a two-row tile grid, would let the fourth option back in.
- **Students' cards hold about 18 characters a line.** Riya's and Mohit's lines are split into four short lines each (same words as the plan) so that no line wraps inside the card.
- **A question card taller than the board cannot keep its last line in view (round 1).** When the layout changes, `ensure(…, relax)` in `pipeline/player/engine.js` sends a question card taller than the board back to its top. That undoes the `peek()` that a `mark` on the card's last sentence makes. At 360 × 640 and 1280 × 720 the highlighted "Prepare … Capital Accounts" sentence never came into view, and at 390 × 844 it stayed under Sir's bar. Workaround in this lesson: a short navy line under the card at s02 3.6 (`Asked: Appropriation A/c, Capital A/cs`). It is a normal block, so the view scrolls to it, and the highlighted sentence sits just above it at every size. Player fix: in `ensure()`, when the newest block is a tall question card that has just been marked, keep the last marked piece in view, as `peek()` does (this is close to KNOWN-ISSUES item 17).


## Reshaped for rules version 2 (21 December 2026)

The teachers' report on this lesson (Accountancy Q3): "word fumble", "not going back"; and on all of them: too long, too many easy questions. The lesson was cut to the 6-mark budget and its asks re-judged by the outsider test.

| | before | now | budget |
|---|---|---|---|
| Voice on the main path | 466 s | 212 s by words (VOICE03) | 300 s |
| Asks | 8: mcq, two, mcq, tiles, mcq, sort, cell, tiles | 5: mcq, tiles, mcq, sort, cell | 4 or 5 |
| First ask | 32 s | 18 s by words | 20 s |
| Longest talk | 84 s | 39 s by words | 45 s |

**What was cut and why**
- "Guess first" (mcq) and "Riya or Mohit" (two): warm-ups before any teaching, no mark.
- The closing-balance tiles ask: arithmetic on numbers already on the board.
- Long praise lines: now a word and the reason; one nudge per wrong answer.
- Pictures: the firm scene with three people, a house and a money bag is now `firm`, a plain diagram (the firm, three partner boxes with their capitals, the loan). `charge` has a box "Profit given" in place of the money bag. `ladder` is redrawn: the tag of the answer sits inside its own bar (it used to sit between two bars, where the highlight touched it), the fourth row has a measure line in place of an empty outline box that the four pieces were drawn over, and its three labels are 6 px apart at 360 wide. All three come from the new `fig_plain.py`; `fig_story.py` is marked partly superseded.

**The asks, by the outsider test (R7)**
1. s02, mcq: interest on Aarav's loan. Needs the chapter: the deed is silent, so the Act's 6% p.a. applies, for the 6 months from 1st October. Nil, ₹ 6,000 (a full year) and ₹ 4,000 (the deed's 8% for capital) are the real mistakes.
2. s05, tiles: the average period of drawings made at the end of every month (5 and a half; 6 and a half is the beginning, 6 the middle, 12 the whole year). Sir no longer says "the first at the end of April, the last on 31st March" before the ask.
3. s07, mcq: Kabir's commission. Before this change the options were three profits with their labels ("after loan interest"); now they are the three amounts (₹ 16,150, ₹ 16,000, ₹ 9,625), each computed from a real mistake about the base. Needs the chapter: the profit "as shown by the Profit and Loss Account" is after charges and before appropriations.
4. s09, sort: five items to Dr., Cr. or "Not in this A/c" of the Appropriation Account. Before this change Sir said the rule and it stood on the board ("Dr.: what the partners get out of profit"), so three cards could be placed by reading. The rule is now said after the answer, as the rows are written (s10).
5. s12, cell: Aarav's interest on drawings in the Partners' Capital Accounts. Before this change the ask was Kabir's commission, straight after Sir had put Zoya's salary on the credit side: the answer followed by copying the pattern. Now Sir writes the whole credit side, and the ask is the one debit students misplace: every row on the board is a credit, so copying the pattern gives the wrong side.

**Prompts now say what to do:** "Choose the interest on Aarav's loan for this year", "Tap the average period of Aarav's drawings, in months", "Choose Kabir's commission for the year", "Put each item on its side of the Appropriation A/c", "Tap the cell for Aarav's interest on drawings, ₹ 3,300".

**Warnings left (advisory)**
- C8: 46 lines on the copy for 6 marks. The teachers' model answer is four working notes and two accounts; every revealed account row counts as a line. Nothing here is outside that answer.
- "The right answer ₹ 16,000 may already be visible before the s07 ask": Zoya's interest on capital (Working Note 2) happens to be ₹ 16,000 too. It is in another section and has nothing to do with the commission.
- compare.py: sort in 2 of the chapter's 3 lessons (see lesson 01).

**Screens.** In s13 the two balance lines are written only after the account's last reveal: a reveal brings the whole account back into view and would hide lines written under it (this was the one failing test of the first reshape).
