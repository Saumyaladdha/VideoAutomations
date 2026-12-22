# Final check: c12-acc-partnership-basics-02 (4 marks, case with four paper MCQ parts)

The reviewer did not write or review this lesson before. Read: `lesson.json` (21 Dec 19:39), `question.json`, `review/ask-review-1.md`, `review/writer-notes.md`.
The screenshots are from 22 Dec 11:10 to 11:12, newer than `lesson.json`, so they show the current lesson.

## Numbers

- `validate.py`: PASS, 0 errors, 2 warnings. The two warnings matter: (iii)'s answer "₹ 30,000" is already on the board from s04, and (iv)'s answer "Nil" is already on the board from s05. See ask s08 below.
- `test/*/report.json` (360x640-wrong, 390x844, 1280x720): finished true. errors, overflow, hidden, sizeChanges, figure, figcut, taps and tapWarnings are all empty.
- I recomputed every amount in Python. Dues are ₹ 50,000 and ₹ 1,00,000 (₹ 1,50,000 in all). (i) ₹ 90,000 × 1/3 = ₹ 30,000, and the profit-sharing trap 2/3 gives ₹ 60,000. (ii) 90,000 − 30,000 − 60,000 = Nil. (iii) 2,40,000 − 1,50,000 = 90,000 and × 1/3 = ₹ 30,000; the traps are ₹ 80,000 (no interest taken out), ₹ 60,000 (Abha's 2/3) and ₹ 1,30,000 (her interest added). (iv) the traps are ₹ 10,000 (30,000/3) and ₹ 16,667 (50,000/3). All correct. The keyed letters (D), (C), (B), (C) match the teachers' model answer.
- Every nudge is 18 words or fewer and ends "phir socho". Praise is 15 words or fewer. No sentence is over 16 words. Praise clips are 5.2 to 5.9 s, nudges at most 6.9 s and the end 9.0 s. The main path is about 125 s, under the 210 s limit. The first ask comes at about 19 s.

## Asks

| Scene | Kind | On the board and said before it opens | Verdict | Why |
|---|---|---|---|---|
| s03 (i) | mcq, paper (A)-(D) | The case card. The figure shows the due bar (Abha, Babita, ₹ 1,50,000) and the profit bar ₹ 90,000. Board line: "Interest due at 10%: Abha ₹ 50,000, Babita ₹ 1,00,000; total ₹ 1,50,000." Sir has given neither the limit nor the ratio. | pass | The student does both chapter steps: interest is limited to the profit, and it is split in the ratio of interest due. An outsider picks ₹ 50,000, which is on the board, or ₹ 60,000 (2 : 1). |
| s05 (ii) | mcq, paper (A)-(D) | From s04: the rule, "only ₹ 90,000 can be allowed", the 1 : 2 working and Answer (D). Part note: "Allowed: Abha ₹ 30,000, Babita ₹ 60,000". Sir: "the whole ₹ 90,000 went as interest". | pass | The mark is for telling a share in profit from interest on capital. The paper's trap (A) ₹ 60,000 sits on the part note and is what an outsider picks. "Nil" is not on the board yet. |
| s06 (iii) | mcq, paper (A)-(D) | The figure shows only "Profit ₹ 2,40,000". Part note: "Due: Abha ₹ 50,000 + Babita ₹ 1,00,000". ₹ 30,000 is on the board, but as Abha's interest in (i). | pass | The student works out the whole two-step result alone: full interest first, then 1/3 of what remains. Each wrong option is a real mistake. The earlier ₹ 30,000 belongs to Abha, so it does not lead to Babita's answer. |
| s08 (iv) | tiles: ₹ 50,000 / ₹ 10,000 / Nil / ₹ 16,667 | s04, in red: "Interest on capital is an appropriation of profit: it is allowed only out of profit." s05: "Answer: (C) Nil". s08: "Deed: interest on capital @ 10% p.a." | **fail** | (1) The rule that decides (iv) is written and spoken before the ask. Someone who never studied reads "only out of profit", sees "loss" and taps Nil. (2) "Nil" is already on the board as (ii)'s answer, the repeat the guide warns about (reviewer's list 12). (3) This part is a paper MCQ, but the tiles drop the paper's letters (A)-(D) (R3), while Sir then says "option (C)". The writer added this ask only to get past a validate.py rule (writer-notes), not because it earns the mark from the student. |

### Fixes from `ask-review-1.md`

1. The s02 pick is removed, and the red limit line and "To poora nabbe hazaar…" moved to s04. **Applied:** the board before the s03 ask holds only the dues line and the figure facts.
2. A neutral intro. **Applied:** the intro is "Deed 10% interest on capital deti hai."; s01 and s03 state the facts with no "par" and no "kam". The hook card is neutral too.
3. The book's term in s04. **Applied:** s04 writes "Interest on capital is an appropriation of profit: it is allowed only out of profit." This correct fix is now what gives away the new s08 ask, which was not there at review 1.
4. Not needed, because the pick was removed.

## Screen faults

- `360x640-wrong/27_ask-s08.png`, `30_ask-s08.png`, `29_3-0-ask.png` (and `390x844/18_ask-s08.png`): the (iv) answer tiles have no (A)-(D) letters for a paper MCQ part. At 360 the "₹" sits alone on a line above each amount. Fix 1 removes both.
- Not a fault of this lesson (shared player, short-lived; reported for KNOWN-ISSUES): the "Earlier boards · N" chip briefly covers the figure label "Profit ₹ 90,000" (`360x640-wrong/17_2-0-s06.png`) and a line of the (iv) question text (`33_3-1-end.png`). When an ask opens, the pinned figure's reserved space covers the top lines of the question card (`03_ask-s03.png`, `19_ask-s06.png`). The options and the "Full question" or header question icon stay visible.
- Polish, not misleading: the figure labels "Abha 30,000", "Babita 60,000" and "shared 2 : 1 → Abha 60,000, Babita 30,000" have no ₹ (`10_0-2-ask.png`, `25_2-1-ask.png`). The guide writes money as "₹ 30,000". If they are changed, keep 6 px between labels at 360 wide.
- I checked and found clean: every other 360x640-wrong screen. Option cards show all four options. The question card or its "Full question" stays on screen at each ask. There is no Devanagari and no draft tag. Part answers carry marks (Answer (D), (C), (B), (C), each ✓ 1). The end screens (`360x640-wrong/34_end.png`, `1280x720/22_end.png`) show the model answer per part with its letter and value, Marks 4 of 4, and the three remember lines, with nothing cut at the right edge. Neither size has an `NN_end-answer.png`, because there is no Sir line after the end card.

## Fixes

1. **s08: remove the (iv) ask.** Delete the `ask` object from s08 and its clips `s08_w0`, `s08_w1`, `s08_ok`, `s08_w3` and `s08_hint`. Part (iv) is answered straight from the rule written in part (i), so Sir writes it and says why it earns the mark (R7). Keep s08's first two sentences and its board line "Deed: interest on capital @ 10% p.a.". Replace the third sentence ("To is saal Abha ko kitna interest on capital allowed hoga?") with:
   - hi: "Trap yahi hai: deed ka 10% dekh kar interest mat likh dena."
   - en: "The trap: do not write interest just because the deed gives 10%."

   Leave s09 as it is: the rule, "In a year of loss none is allowed, even if the deed provides for it." in red, and "Answer: (C) Nil" with [1]. Record only `s08` again. The lesson then has 3 asks (s03, s05, s06). That is inside "3 or 4" for 4 marks.
2. **The validator after fix 1.** Three paper MCQs set off `validate.py` line 401, "every ask is the same kind". Do not add or disguise an ask to silence it: no paper MCQ turned into letter-less tiles, which breaks R3. The coordinator must decide, because `validate.py` is shared. Make line 401 count kinds only over asks without `"paper": true`. rules2.py lines 204-206 already leave paper MCQs out of the choose-one budget. R7 says an ask that fails the outsider test is removed even if fewer asks remain. Then rerun `validate.py`, `build.py` and the three screen tests.

Verdict: FIX
