# Final check: c12-acc-partnership-basics-03 (6 marks, Appropriation A/c and Partners' Capital Accounts)

Checked 22 Dec 2026 by a fresh agent that did not write or review this lesson. `lesson.json` is from 21 Dec 19:48. The screenshots are from 22 Dec 11:13 to 11:16, so they are newer than `lesson.json` and show it. This run made no `NN_end-answer.png`, probably because the tests ran before this morning's test change. I judged `50_end.png` and `35_end.png`.

## C. Numbers

- `validate.py`: **0 errors**, 3 warnings:
  - "16,000" was already on the board in s04 (Zoya's interest on capital, a different amount).
  - Two tiles asks in a row (s05, s07).
  - C8: 47 copy lines for 6 marks.
  - Voice 193 s of 300. 5 asks (4 or 5 allowed). First ask at 15 s. Longest talk 42 s.
- `report.json` at 360x640-wrong, 390x844 and 1280x720: finished true. Errors, overflow, hidden, sizeChanges, figure, figcut, taps and tapWarnings are all empty.
- Every amount recomputed in Python against `question.json`. All of them are right:
  - Loan interest 3,000. Net profit 3,20,000.
  - Interest on capital 48,000 + 32,000 + 16,000 = 96,000.
  - Interest on drawings 3,300 (5½ months) + 1,200 = 4,500.
  - Salary 36,000. Commission 16,000.
  - Divisible profit 1,76,500, shared 70,600 / 70,600 / 35,300.
  - Appropriation A/c 3,24,500 = 3,24,500.
  - Capital totals 7,18,600 / 5,18,600 / 2,87,300. Balances c/d 5,95,300 / 4,77,400 / 2,87,300.
  - Wrong options: s02 Nil / 6,000 / 4,000. s05 6½ / 6 / 12. s07 16,150 (5% of 3,23,000) and 9,625 (5% of 1,92,500). s12 6,01,900 / 5,98,300 / 7,15,300.
- Both accounts match the teachers' answer line by line. "To" and "By", the title and the "for the year ended" line are there. Marks ½ + ½ + 3 + 2 are on the board.

## The earlier ask review (`review/ask-review-1.md`)

1. s12 cell ask replaced: **applied**. It is now an mcq on Aarav's Balance c/d with 4 computed options. Judged fresh below, the new ask fails the outsider test (Fix 2).
2. Sort cut to 4 cards: **applied**.
3. Hook and intro no longer promise a hunt: **applied** ("The deed is silent about interest on Aarav's loan: start there.").
4. ₹ 1,92,500 row removed from the ladder: **applied**. `22_ask-s07.png` shows only 3,23,000, − 3,000 and 3,20,000, and 1,92,500 is nowhere on screen.

The writer's notes match what is on disk: s07 is now tiles, s12 is an mcq, and the tests were rerun on 22 Dec.

## A. The asks

| Scene | Kind | On the board and said before it opens | Verdict | Why |
|---|---|---|---|---|
| s02 | mcq: Nil / ₹ 6,000 / ₹ 3,000 / ₹ 4,000 | Firm figure with "Loan · 1st Oct ₹ 1,00,000"; "is silent" highlighted on the question; heading WN1 | **pass** | The 6% comes from the Act, not from the screen. Wrong options are real slips: nil, a full year, the deed's 8%. The hint names "the Act's rate", not 6%. |
| s05 | tiles: 6½ / 5½ / 6 / 12 | Timeline with only the first and last dots; "₹ 10,000 at the end of every month = ₹ 1,20,000" | **pass** | Labels 11 and 0 appear only after the answer (`12_1-1-ask.png`, `16_ask-s05.png`). The obvious lay guess is 6. 5½ needs the end-of-month rule. |
| s07 | tiles: 16,150 / 16,000 / 9,625 | Ladder: 3,23,000 given, − 3,000 loan interest (a charge), 3,20,000 after loan interest; Zoya's salary line | **pass** | This is the trap of the question. Both bases are on screen and both are called "net profit" somewhere. Choosing needs "the P&L A/c is where the charge is debited". Polish: 9,625 cannot be derived from anything on screen, so an outsider would never tap it. |
| s09 | sort, 4 cards into Dr. / Cr. / Not in this A/c | s08 said and wrote it just before: "interest on drawings add hoga: firm ki income hai"; "Divisible profit = 3,20,000 **+ 4,500 − 96,000 − 36,000 − 16,000**"; ladder parts +IoD / −IoC / −salary / −commission. s09 then says "Net profit isme aata hai: credit side" | **fail** | Sir set out each side about 15 s before asking. The divisible-profit line puts + beside interest on drawings and − beside the appropriations, and Sir has just tied the + item (net profit) to the credit side. Anyone sorts the four cards by the signs on the board. R7 says ask before the line or rule appears. |
| s12 | mcq: ₹ 6,01,900 / ₹ 5,95,300 / ₹ 5,98,300 / ₹ 7,15,300 | Capital A/c credit side complete; prompt gives the credit total ₹ 7,18,600. WN1 says "credited to Aarav's Loan A/c"; WN3 says Aarav ₹ 1,20,000 and ₹ 3,300 | **fail** | Outsider test. 7,18,600 − 5,95,300 = 1,23,300 = the two "Aarav" figures of WN3. Common sense says money taken out and interest "charged" lower a balance. The 3,000 trap is already settled on the board by WN1. The idle hint names exactly the two items to take off. No step needs the chapter. |

Wording: every nudge is 18 words or fewer and ends "phir socho". The screen is English and the voice is Hinglish. There is no confidence step.

## B. Screens

I looked at all 51 shots at 360x640-wrong (on the sheets, plus single files for every ask and the end), the three 1280x720 sheets plus `35_end.png` single, and sheet 2 at 390x844.

- No overlap or cut-off in the lesson's own content. The account blocks fit at 360. Every card shows all its options once open (`03`, `06`, `13`, `16`, `22`, `25`, `31`, `34`, `42`, `45`). `41_4-1-ask.png` hides option D only while the card is still sliding up; `42` shows all four. On wrong answers the row colour and the letter badge show right and wrong: that is this morning's player change, not a fault.
- `42_ask-s12.png`: the card covers the "By P&L Appropriation A/c" row and the credit total row. The prompt repeats the total, and the ask is being replaced anyway (Fix 2).
- End (`50_end.png`, 1280 `35_end.png`): the end copy shows the full model answer (Appropriation A/c ✓ 3, Capital Accounts ✓ 2, "Marks: 6 of 6") and the three trap points. No line is cut at the right edge. The end sheet half-covers the "XP in this question" pill, worst at 1280. That is a shared-player polish item, not this lesson.
- Figures are clean: firm, timeline, ladder and split. No clip-art, no empty boxes, no stamp over numbers. No draft tag and no Devanagari on screen.
- The question is one tap away (document icon) at every ask.

## Fixes

1. **s09 sort: ask before the divisible-profit working, not after it.**
   - Cut s08 after its first sentence ("To commission, teen lakh bees hazaar ka 5%: solah hazaar.", which writes "= ₹ 16,000").
   - Open the sort there, before Sir says "Divisible profit me interest on drawings add hoga…", before the "Divisible profit = …" line is written, and before the ladder shows `iod`, `sIoc`, `sSal`, `sCom` and `sDiv`.
   - Lead-in, one sentence: hi "Pehle decide karo: Appropriation Account me har item kis side jaayega?" en "First decide: which side of the Appropriation Account does each item go on?"
   - Keep the four cards, the three boxes, the nudges, the hint and the praise. Keep the prompt ("Put each item on its side of the Appropriation A/c").
   - After the sort, play the rest of the old s08 unchanged (divisible profit, the 2 : 2 : 1 shares, the ladder parts, the split figure) as the proof.
   - s09 then has no ask: "Ab 3 marks wala Appropriation Account. Net profit isme aata hai: credit side." Reveal a1 and cr0 as now.
   - In s10, drop its first two sentences (the sort has settled the sides). Reveal dr0–dr5 and cr1–cr3 on the sentence "Bacha ek lakh chhihattar hazaar paanch sau Capital Accounts me transfer." This keeps the talk after the sort under 45 s.

2. **s12: replace the Balance c/d ask with one where the loan trap is still open.**
   - **WN1 and s03.** The Loan A/c verdict must not be on the board before the ask.
     - s03 sentence 2 becomes hi "Isliye profit baantne se pehle hi deduct hoga." en "So it is deducted before the profit is shared."
     - The WN1 board line becomes "It is a charge against profit: deducted before the profit is shared." (drop "credited to Aarav's Loan A/c").
     - The Loan A/c fact still reaches the copy in the s13 "Checks: … Loan interest ₹ 3,000 goes to Aarav's Loan A/c, not his Capital A/c." line, which is already there.
   - **Ask at the start of s11**, after hi "Ab 2 marks wale Capital Accounts: fluctuating hain, to partner ke saare adjustments isi account me." (en "Now the Capital Accounts, worth 2 marks: they are fluctuating, so all of a partner's adjustments go here."). Ask it before any c1 row is revealed.
   - Ask sentence: hi "To Aarav ka Balance c d kitna hoga?" en "So what is Aarav's Balance c/d?"
   - mcq, prompt "Choose Aarav's Balance c/d in his Capital A/c". Options:
     - ₹ 5,95,300 (right)
     - ₹ 5,98,300 (the ₹ 3,000 loan interest credited to his Capital A/c)
     - ₹ 6,01,900 (interest on drawings credited instead of debited)
     - ₹ 5,98,600 (interest on drawings left out)
     - Check in Python: 6,00,000 + 48,000 + 70,600 − 1,20,000 − 3,300 = 5,95,300; + 3,000 = 5,98,300; + 6,600 = 6,01,900; + 3,300 = 5,98,600.
   - Praise: hi "Sahi balance! Loan ka interest Loan Account me jaata hai, capital me nahi." en "Right balance! Loan interest goes to the Loan Account, not to capital."
   - Nudges:
     - ₹ 5,98,300: hi "Isme loan ka teen hazaar jud gaya; loan capital nahi, ek liability hai, phir socho." en "The ₹ 3,000 on the loan got added; a loan is not capital but a liability, so think again."
     - ₹ 6,01,900: keep the current nudge.
     - ₹ 5,98,600: hi "Yahan interest on drawings chhoot gaya; Working Note 3 dekho, phir socho." en "Interest on drawings is left out here; see Working Note 3 and think again."
   - Hint, so it no longer names the items: hi "Har working note dekho: kaunsi amount Aarav ke capital ki hai?" en "Look through the working notes: which amounts belong in Aarav's capital?"
   - **After the ask**, reveal cr0–cr4, crtotal, dr0–dr2 and drtotal as s11–s13 do now. The s13 line "Aarav's Balance c/d = 7,18,600 − 1,20,000 − 3,300 = 5,95,300" is the proof.
   - Drop s13's last sentence ("Check: loan ka teen hazaar Loan Account me hai, Capital me nahi."): the praise and the end already say it. Keep the written Checks line. This keeps the talk after the ask under 45 s.
   - Delete the old s12 ask scene (credit total and Balance c/d).

3. **Re-run the checks, in order:**
   - `validate.py` with 0 errors and longest talk ≤ 45 s.
   - Recompute the new options in Python.
   - A fresh ask review.
   - Voice only the changed clips: s03, s08 and its new lead-in, s09, s10, s11 and the new ask's clips, s13.
   - Build, the three screen tests, then a new final check.

Polish (not blocking on its own):
- s05_ok (6.28 s), s09_ok (6.2 s) and s12_ok (6.11 s) run just over the 6 s praise limit.
- 9,625 in s07 is not derivable from the screen.
- The end sheet half-covers the XP pill (shared player).

Verdict: FIX
