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

## Re-check after the fixes

A fresh reviewer (did not write or review this lesson before). Read: `lesson.json` (22 Dec 11:31), `question.json`, `review/ask-review-1.md`, the section "Final-check fixes, 22 December" of `review/writer-notes.md`, the changed `validate.py` (11:52). The screenshots (22 Dec 11:32 to 11:34) and `index.html` (11:32) are newer than `lesson.json`, so they show the current lesson.

### The fixes

1. **Fix 1 (remove the (iv) ask): applied.** s08 has no `ask`; nothing in `lesson.json` refers to `s08_w*`, `s08_ok` or `s08_hint`. s08 says the two facts and then, as its third sentence, exactly the wording asked for: hi "Trap yahi hai: deed ka 10% dekh kar interest mat likh dena." en "The trap: do not write interest just because the deed gives 10%." (12 words, true, the trap of part (iv); reviewer's list item 6). The board keeps "Deed: interest on capital @ 10% p.a."; s09 writes the rule in blue and red and "Answer: (C) Nil" with ✓ 1, and Sir names it "option (C), Nil" (R3). Part (iv) is answered from the rule of part (i), so no ask is right (R7).
2. **Fix 2 (validator): applied, and sensible.** `validate.py` lines 407-410 now count "every ask is the same kind" only over asks without `"paper": true`, the same exclusion `rules2.py` lines 204-206 already make for the choose-one limit. It hides no real problem here: s03, s05 and s06 are the paper's own parts (i)-(iii) with the paper's options, letters and order (C3 passes), and R7 forbids adding an ask only to vary the kinds. The check still fires on a lesson with three or more asks of its own kind. Left over (warning only): the 21 Dec `compare.json` still lists the old tiles ask and warns "no signature interaction". The warning stands after a rerun, and it is acceptable: the question is four paper MCQs (R3), and the only extra ask tried failed the outsider test.
3. **s06 praise shortened: fine.** "Wah! Poora interest allowed; remaining nabbe hazaar me Babita ka one-third." / "Lovely! Full interest is allowed; of the remaining ₹ 90,000, Babita gets one-third." 11 words, a word and both steps of the reason, true.
4. **Voice.** s08 and s06_ok are recorded again (voice-meta 11:31 and 11:32, hashes current). `video/check/speech.json` (11:32): 27 clips, s08 and s06_ok heard word for word (score 1.0, no diffs). (`status.json` still shows the speech step at 21 Dec 19:39; only the record is stale.)

### Numbers

- `python3 pipeline/steps/step05_validate/validate.py c12-acc-partnership-basics-02`: PASS, **0 errors**, 1 warning (₹ 30,000 of s06 visible from s04; judged below). Pattern T A:mcq T A:mcq A:mcq T T T. 27 clips, all recorded.
- Talk: main path 99 s recorded (108 s by words), limit 210 s. First ask at 17 s. 3 asks, inside "3 or 4" for 4 marks. Longest talk is s06_ok → end: 42.6 s of speech (5.02 + 9.55 + 10.92 + 8.92 + 8.23), 44.6 s by its words, under the 45 s limit with little room: any word added to s06_ok, s07, s08, s09 or the end puts it over.
- Recomputed in Python (fractions): dues 5,00,000 × 10% = ₹ 50,000 and 10,00,000 × 10% = ₹ 1,00,000, total ₹ 1,50,000. (i) 90,000 × 50,000/1,50,000 = ₹ 30,000 (D); traps ₹ 50,000 (no limit), ₹ 1,00,000 (Babita's due), ₹ 60,000 (2 : 1). (ii) 90,000 − 90,000 = Nil (C); traps ₹ 60,000 (her interest), ₹ 30,000 (90,000 shared 2 : 1), ₹ 1,00,000 (her due). (iii) 2,40,000 − 1,50,000 = 90,000, × 1/3 = ₹ 30,000 (B); traps ₹ 80,000 (2,40,000 × 1/3), ₹ 60,000 (2/3), ₹ 1,30,000 (30,000 + 1,00,000). (iv) Nil (C); the paper's traps ₹ 50,000, ₹ 10,000, ₹ 16,667 (50,000/3 = 16,666.67). Every card's options are the paper's, in the paper's order, keyed (D), (C), (B), as the teachers' model answer; s09 says (C) Nil for (iv).
- `test/*/report.json` (360x640-wrong 31 screens, 390x844 21, 1280x720 21): finished true; errors, overflow, hidden, sizeChanges, figure, figcut, taps and tapWarnings all empty; the asks found are s03, s05, s06 only.

### Asks

| Scene | Kind | On the board and said before it opens | Verdict | Why |
|---|---|---|---|---|
| s03 (i) | mcq, paper (A)-(D) | The case card with "Full question". Figure: the due bar "Interest due ₹ 1,50,000" (Abha, Babita) and "Profit ₹ 90,000", with no limit mark. Line: "Interest due at 10%: Abha ₹ 50,000, Babita ₹ 1,00,000; total ₹ 1,50,000." Sir: the dues, then the part's question. | pass | Both chapter steps are the student's: interest only up to the profit, and the split in the ratio of interest due. An outsider picks ₹ 50,000 (on the board) or ₹ 60,000 (2 : 1). Nudges point to the board and end "phir socho". The idle hint names the ratio to look at, not the limit or the amount. |
| s05 (ii) | mcq, paper (A)-(D) | From s04: "only out of profit", "only ₹ 90,000 can be allowed", 1 : 2, the figure "Abha 30,000 · Babita 60,000 · allowed, in 1 : 2", Answer (D). Sir in s04: "the whole ₹ 90,000 goes as interest". The s05 figure shows only "Profit ₹ 90,000"; "Left to share: Nil" appears after the answer. | pass | The mark is for telling a share in profit from interest on capital. The board's "Babita 60,000" is the paper's trap (A), the outsider's pick. "Nil" is nowhere on the board before the answer. |
| s06 (iii) | mcq, paper (A)-(D) | Figure: only "Profit ₹ 2,40,000". The part's question card. ₹ 30,000 and ₹ 60,000 are higher up from part (i), labelled Abha's and Babita's interest. | pass | The student does the whole two-step working alone (full interest first, then 1/3 of what remains). The validator's warning: the earlier ₹ 30,000 is Abha's interest at a different profit and leads nowhere. The lure on the board is "Babita 60,000", which is wrong option (C). Every wrong option is a computed real mistake. |
| s08-s09 (iv) | no ask | The deed line; Sir names the trap; s09 writes the rule and Answer (C) Nil ✓ 1. | pass | Answered from the rule already taught, so Sir writes it and says why (R7). The paper's letter and words are spoken (R3). |

Praise is at most 14 words and nudges at most 18 words, all ending "phir socho". No sentence is over 16 words. The screen is English only. The ask-review-1 fixes (s02 pick gone, neutral intro and hook, the book's words "appropriation of profit" in s04) are still in place.

### Screens

I looked at all three 360x640-wrong sheets and both 1280x720 sheets. Singly: `360x640-wrong/03_ask-s03.png`, `12_ask-s05.png`, `19_ask-s06.png`, `26_3-0-s08.png`, `28_3-1-end.png`, `30_end-answer.png` and `1280x720/20_end-answer.png`.

- s08 (`26_3-0-s08.png`, `1280x720/17_3-0-s08.png`): the heading, the part (iv) card with all four options, the deed line, and the trap sentence in the bubble. No ask card, and nothing covered.
- The end (`29_end.png`, `30_end-answer.png`, `1280x720/19_end.png`, `20_end-answer.png`): the model answer per part with its letter and value and ✓ 1, Marks 4 of 4, the three remember lines and the "Try" line. Nothing is cut at the right edge. No Devanagari, no draft tag.
- No fault of this lesson. Still open from the first check, all minor:
  - Shared player, short-lived, for KNOWN-ISSUES: the pinned figure's space hides the top lines of the question card when an ask opens (`03_ask-s03.png`, `19_ask-s06.png`); the options and "Full question" stay visible. The end card slides over the last red line of s09 in `28_3-1-end.png`; the whole of s09 is readable in `27_3-1-s09.png`.
  - Polish: the figure labels "Abha 30,000", "Babita 60,000" and "shared 2 : 1 → Abha 60,000, Babita 30,000" lack "₹" (`10_0-2-ask.png`, `25_2-1-ask.png`).

### Polish (does not mislead a student; optional)

- Rerun `compare.py` for this lesson so `compare.json` no longer lists the removed tiles ask.
- If a figure is redrawn, write the labels as "Abha ₹ 30,000" and so on, keeping 6 px between labels at 360 wide.
- Keep the s06_ok → end talk under 45 s if any line there is ever edited (42.6 s now).

Verdict: PASS
