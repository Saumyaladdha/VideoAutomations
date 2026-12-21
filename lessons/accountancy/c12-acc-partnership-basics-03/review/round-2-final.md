# Round 2 · final review: c12-acc-partnership-basics-03

Reviewer: a fresh final reviewer, who did not write or fix this lesson. It covers the examiner, content and screen checks in one pass.

Read: step09 README, the examiner, content-reviewer and screen-reviewer agent files, `subjects/accountancy/guide.md` §2, §3 and §7, `question.json` (model answer, answer_tables), `lesson.json`, `script.md`, `review/round-1-*.md`, `review.md` (Changes made, round 1).

## 1. Round-1 fixes: did each one land?

| Round-1 fix | Where | In lesson.json / script now? |
|---|---|---|
| Examiner 1: period on Partners' Capital Accounts | s12 `c1` | ✓ `"period": "for the year ended 31st March, 2025"`. It shows under the title at 360, 390 and 1280. |
| Examiner 2: "every figure" claim | hook, intro 2, end 1 | ✓ All three now say "net profit, commission and every share", and `hi`, `dev` and `en` match. |
| Examiner 3: s08 distractor label | s08 | ✓ "₹ 1,92,500: after other appropriations" (3,20,000 + 4,500 − 96,000 − 36,000 = 1,92,500). |
| Examiner 4: check line names the total | s14 | ✓ "Checks: both accounts tally (Appropriation A/c ₹ 3,24,500). Loan interest ₹ 3,000 is in Aarav's Loan A/c." (green, wrap) |
| Content 1: s08 nudge gave the answer | s08 "given" | ✓ "…par wo kis account ka figure hai?" |
| Content 2: s09 nudge gave the answer | s09 "out" | ✓ It is now one sentence ending "expense hai ya income, phir socho". |
| Content 3: "every figure" | the same 3 places | ✓ Covered by examiner fix 2. |
| Content 4: ₹ 1,92,500 → ₹ 1,88,000 | s08 | Refused, and the reason is good. It conflicts with examiner fix 3, and the examiner wins. The label no longer says what is added, so it does not settle s09 in advance. |
| Content 5: write the IoD total | s07 | ✓ `Total = ₹ 3,300 + ₹ 1,200 = ₹ 4,500` is written. **But see problem 1: it is never seen complete.** |
| Content 6: "ab" twice | s05 sentence 0 | ✓ |
| Screen 1: Working Note 2 never seen whole | s05/s06 | ✓ Writes at 2.2, 3.05, 3.5 and 4.0, and the WN3 heading at 0.3. Complete at 390 (`25_2-1-s06`); at 360 (`31`) and 1280 the last digit of the Total is just finishing. Accepted. |
| Screen 2: "What is asked" out of view | s02 | ✓ The highlight is at 3.3, plus the navy line "Asked: Appropriation A/c, Capital A/cs". The whole highlighted sentence is in view at 360 (`09`, `10`), 390 (`09`, `10`) and 1280. |
| Screen 3: empty board at the start of s03 | s03 | ✓ "Loan ₹ 1,00,000 (1st October): not capital" at 1.3. It gives away neither 6% nor "charge". |

## 2. Checks run

- `validate.py`: PASS, 0 errors, 0 warnings, 41 voice clips.
- `compare.py`: PASS, 0 errors, 0 warnings (2 peers in the chapter).
- Test folders: exactly the three runs (390x844, 360x640-wrong, 1280x720). Sheets are dated 18:45, after `index.html` (18:42), so no rebuild was needed. Each `report.json`: finished, no errors, no overflow, no hidden items, no size changes, all 6 asks found. The wrong-first run took every wrong option and then the right one.
- I looked at every sheet: 360 sheet0 to sheet6, 390 sheet0 to sheet5, and 1280 sheet0 to sheet5. Where needed I opened single screens: 360 `43`, `44`; 1280 `34`.

## 3. The copy against the teachers' model answer

The board copy, in order: WN1 (heading; navy "not capital" line; red rule line; Interest = ₹ 1,00,000 × 6/100 × 6/12 = ₹ 3,000; Net profit = ₹ 3,23,000 − ₹ 3,000 = ₹ 3,20,000 [½]) → WN2 (48,000 / 32,000 / 16,000; Total ₹ 96,000) → WN3 (Aarav ₹ 1,20,000; 5½ months; ₹ 3,300; Kabir 6 months; ₹ 1,200 [½]; Total ₹ 4,500) → WN4 (salary ₹ 36,000; commission 5% of ₹ 3,20,000 = ₹ 16,000; divisible profit ₹ 1,76,500; shared 2 : 2 : 1 as 70,600 / 70,600 / 35,300) → P&L Appropriation A/c with title, period, all 10 Dr. and 4 Cr. rows of answer_tables[0], totals 3,24,500 = 3,24,500 [3] → Partners' Capital Accounts with title, period, 3 Dr. and 5 Cr. rows × 3 partners as answer_tables[1], totals 7,18,600 / 5,18,600 / 2,87,300 on both sides [2] → green check line.

- Every mark-earning line of the model answer is on the copy, in the bank's order, with the bank's names and figures.
- Marks: ½ + ½ + 3 + 2 = 6, in the bank's places.
- Nothing on the copy goes beyond what was asked. The navy "Asked" and "not capital" lines are reading aids, not part of the answer.
- Format (guide §3, §7): ₹ with a space and Indian commas; "2 : 2 : 1"; × and −; braces for fractions; "To" on debit rows and "By" on credit rows; title and period on both accounts.
  - The loan interest is in neither account.
  - 6% applies only to the loan, where the deed is silent.
  - Commission is on ₹ 3,20,000.
  - The 5½ months is spoken and written alike.
  - Every working figure reaches an account.
- The asks (s03, s04, s06, s08, s09, s13): each right option is right, each wrong option is a real mistake, and none is answered on the board before it is asked. Balance c/d and the totals are held until after s13.

### Numbers recomputed (Python, exact fractions)

| Item | Value |
|---|---|
| Loan interest | 1,00,000 × 6/100 × 6/12 = 3,000 |
| Net profit | 3,20,000 |
| Interest on capital | 48,000 + 32,000 + 16,000 = 96,000 |
| Average period | (11 + 0)/2 = 5½ months |
| Interest on drawings | Aarav 3,300; Kabir 1,200; total 4,500 |
| Salary; commission | 36,000; 16,000 |
| Divisible profit | 1,76,500 |
| Shares | 70,600 / 70,600 / 35,300 |
| Appropriation A/c | Dr 3,24,500 = Cr 3,24,500 |
| Capital credit totals | 7,18,600 / 5,18,600 / 2,87,300 |
| Balance c/d | 5,95,300 / 4,77,400 / 2,87,300 |

Distractors:

| Ask | Wrong option | How it is made |
|---|---|---|
| s04 | 6,000 | full year |
| s04 | 4,000 | 8% for 6 months |
| s06 | 6 / 6½ / 12 | interest 3,600 / 3,900 / 7,200 |
| s08 | 3,23,000 | interest not deducted (commission would be 16,150) |
| s08 | 1,92,500 | 3,20,000 + 4,500 − 96,000 − 36,000 |
| s13 | 5,98,300 | loan interest put in capital |
| s13 | 6,01,900 | interest on drawings added |

**All correct.** The spoken amounts in `dev` match the board.

## 4. Remaining problem

### Problem 1 · s07 · the new Total line is cut off mid-write at every size (cut-off screen)

- **What happens:** `Total = ₹ 3,300 + ₹ 1,200 = ₹ 4,500` starts at 2.75, near the very end of s07. s07 ends part 3, and s08 opens part 4 with a part heading, which moves the board on to a fresh area.
- **What the tests show:** the last screen of s07 shows the line half-written, with the pen still on it:
  - 360 `43_2-2-ask.png`: "Total = ₹ 3,3";
  - 390 `34_2-2-ask.png`: "Total = ₹ 3,3";
  - 1280 `34_2-2-ask.png`: "Total = ₹ 3,30".

  The next screen in every run (360 `44`, 390 `35`, 1280 `35`) is the fresh part-4 board. No screen in any run shows the ₹ 4,500 line complete, yet s09 and account a1 carry this figure.
- **Why it matters:** this is the same "line gone mid-stroke between screens" that round 1 treated as blocking for Working Note 2. The pen runs at a fixed 36 ms per character and does not speed up with the 3× test rate, so at 1× it may just finish. Even then, it finishes only as Sir ends the scene, and the board moves at once.
- **Exact fix:** in `sections[2].scenes[1].board`, the s07 write `Total = ₹ 3,300 + ₹ 1,200 = ₹ 4,500`, change `"at": 2.75` to `"at": 2.35`. That puts it on "teen hazaar teen sau aur barah sau", so the pen writes the two figures as Sir says them, and the result lands on "total saadhe chaar hazaar". No words change. Rebuild and rerun the three tests, and check that each size has a screen with the line complete before part 4 opens.

### Player items (no lesson fix; already handed to the orchestrator for `pipeline/KNOWN-ISSUES.md`)

- P2 still shows. At 360 and 390 the part heading "4 · What is left to share" is half cut at the top edge through s08 (360 `44` to `50`), because the Working Note 4 sub-heading pulls the view up.
- P1 (row pairing in the Appropriation A/c) is unchanged. The totals are level, so it is not blocking.

## Final verdict: FIX

1. s07: move the write `Total = ₹ 3,300 + ₹ 1,200 = ₹ 4,500` from `"at": 2.75` to `"at": 2.35`. Rebuild, rerun the three tests, and confirm the line is seen complete at each size before the part-4 board.
