# Screen review, round 1: c12-acc-partnership-basics-03

Reviewer: screen-reviewer (fresh agent, not the writer).

Looked at: every contact sheet of `test/360x640-wrong` (sheet0 to sheet6, 80 screens, wrong option first), `test/390x844` (sheet0 to sheet4, 59 screens) and `test/1280x720` (sheet0 to sheet4, 55 screens). I opened single screenshots where the sheet was unclear: 360 `07`, `09`, `29`, `41`, `42`, `64`, `79`; 1280 `43`, `52`.

The three `report.json` files: finished, no errors, no overflow, no hidden items, no size changes. All 6 asks were found in every run, and the wrong-first run reached the right option every time.

Earlier rounds: none. There is no `review.md` and this is the first file in `review/`.

## What is fine

- **Both accounts tally with level totals at all three sizes.**
  - Appropriation A/c: 3,24,500 on each side, on one line (360 `64`, 1280 `43`).
  - Capital A/cs: 7,18,600 / 5,18,600 / 2,87,300 on the Dr. half and on the Cr. half (360 `78`, 1280 `52`).
  - No amount wraps. The 5-column partner table fits at 360 with room to spare.
  - On every size, including 1280, the player shows the debit half above the credit half. Sir says once, in s12, that the exam copy puts the two sides side by side.
- **The long cells read well.** `By Profit and Loss A/c (Net Profit)` wraps to 3 lines in its cell, which is readable and as on the bank's page. The Working Note 4 heading, "Working Note 4: Salary, commission, divisible profit", wraps to two lines at 360 and 390 without being cut. My decision on the plan's open point: keep it as it is.
- **No ask shows its answer early.**
  - s03: Riya's and Mohit's copies, with no red line yet.
  - s04: ₹ 3,000 is not on the board.
  - s06: 5½ is not on the board.
  - s08: the ₹ 3,20,000 of Working Note 1 is off screen, and the ask is about the base, not the figure.
  - s09: the divisible-profit line is written only after the answer.
  - s13: Balance c/d and the totals stay hidden until after the answer, so guide check 12 is satisfied.
- **The ask cards fit.** Every option and tile fits on one line at 360: "Leave it out", "₹ 3,20,000: after loan interest", and the three amount tiles `5,98,300 · 6,01,900 · 5,95,300`. No card covers the thing being asked about. Wrong-option nudges and praise cards read cleanly.
- **Nothing on screen is in Devanagari.**
- **The red trap line and the green check line are fine.** The red line appears only after ask 1, and both wrap cleanly at 360.

## Problems

### 1. Working Note 2 is never seen whole, at any size (s05 into s06). Blocking: a vanished line between screens.

- **Where:**
  - 360: `sheet2` `28_2-0-s05.png` and `29_2-1-s06.png`
  - 390: `sheet1` `21_2-0-s05.png` and `22_2-1-s06.png`
  - 1280: `sheet1` `19_2-0-s05.png` and `20_2-1-s06.png`
- **What I see:**
  - The three partner lines are timed at 2.2, 2.5 and 2.8, all inside one sentence, so three pens write at once (360 `29`: Kabir, Zoya and Total are all half-written).
  - `Total ₹ 96,000` is still being written when s06 opens with the Working Note 3 `heading` at 0. A sub-heading glides the board so that it starts at the top, which pushes Working Note 2 off mid-stroke.
  - On the next screen (360 `30`, 390 `23`, 1280 `21`) only Working Note 3 is left. No screenshot in any of the three runs shows the four lines of Working Note 2 complete. This is the ₹ 96,000 the student must carry into both accounts.
- **Fix (s05 and s06):**
  - Give each partner his own moment. Split s05 sentence 3 into "Aarav ka adtaalis hazaar." and "Kabir ka battis hazaar, aur Zoya ka solah hazaar.". Write Aarav at about 2.3, Kabir at 3.2, Zoya at 3.7 and `Total ₹ 96,000` at the start of "Teeno milake chhiyaanve hazaar" (about 4.1).
  - If the sentences cannot change, at least spread the writes to 2.05, 2.4 and 2.75, and bring Total forward to 3.05.
  - In s06, move the Working Note 3 `heading` from 0 to about 0.15, so it lands on "drawings" and not on the scene boundary.
  - Re-run the tests and check that each size has a screen with Working Note 2 complete before the glide.

### 2. "What is asked" is never in view at 360 when Sir says it, and the card's view goes down and back up (s01, s02). Blocking: a long question card pushes the ask off screen.

- **Where:**
  - 360: `sheet0` `06_0-0-s01.png` to `09_1-0-s03.png`
  - 390: `sheet0` `06_0-0-s01.png` to `08_0-1-s02.png`
- **What I see:**
  - The `ask` highlight (`Prepare the Profit and Loss Appropriation Account and the Partners' Capital Accounts …`) is fired at s01 2.5. It sits at the very end of a card that is taller than the screen.
  - At 360 the view stays at the top of the card while Sir says "Aur poocha hai do accounts …" (`06`). The s02 marks (`oct1`, `sil`, …) then pull the view back up into the middle of the card.
  - The highlighted line shows only as a cut first line on the bottom edge (`08`, `09`), and the scene ends.
  - At 390 the highlight is visible only during s02 (`07`, `08`), with its last line under Sir's subtitle.
- **Fix:**
  - Move s01 sentence 3 ("Aur poocha hai do accounts: …") and the `ask` highlight mark to the end of s02, after the `bef` mark. Either put them just before "Examiner sabse pehle yahi dekhta hai …", or make them the last sentence.
  - Then every mark on the card runs top to bottom: `fl`, `com`, `oct1`, `sil`, `eom`, `oct2`, `bef`, `ask`. The view ends on the whole "Prepare … 31st March, 2025." sentence just before the part heading of "The loan comes first".
  - Check 360: the whole highlighted sentence must sit above Sir's subtitle on at least one screen.

### 3. The board is empty while Sir talks at the start of s03. Important, not blocking.

- **Where:**
  - 360: `sheet0` `10_1-0-s03.png`
  - 390: `sheet0` `09_1-0-s03.png` and `10_1-0-s03.png`
- **What I see:** for three sentences (about 40 words: loan is not capital, outsider, "Partnership Act bolta hai") the board holds only the heading "Working Note 1: Interest on Aarav's loan". The two copies arrive at 3.25.
- **Fix:** write one neutral line at about 1.3 that gives nothing away, for example `Loan ₹ 1,00,000 from Aarav on 1st October: not capital`. Do not write 6% or "charge": those are the answer of ask 1.

## For the shared player, not this lesson (add to `pipeline/KNOWN-ISSUES.md`)

- **P1. Account rows are paired across the two sides.** Each Dr. row takes the height of the Cr. row opposite it. In the Appropriation A/c this leaves a gap between "To Interest on Capital :" and "Aarav 48,000", and another between "Aarav 48,000" and "Kabir 32,000" (opposite the 3-line "By Profit and Loss A/c (Net Profit)" and the 2-line "By Interest on Drawings :"). The partner sub-lines then look like a broken list. Seen at all sizes: 360 `63`/`64`, 390 `45`, 1280 `43`. The totals are still level, so it is not blocking. Stack each side on its own and align only the total row.
- **P2. A part heading is cut at the top for a whole scene on a phone.** At 360, "4 · What is left to share" is half cut at the top edge for all of s08 (`42` to `48`, seven screens). The Working Note 4 sub-heading under it pulled the view to the top. This is KNOWN-ISSUES item 7 (desktop, about 1 s), but here it is a phone and a whole scene.
- **P3. The "Earlier boards · n" pill covers board text.** At 360 it covers the question-card line "₹ 4,00,000 and ₹ 2,00,000" (`09`) and the Working Note 3 heading (`41`). The pill could sit in the header strip, or fade over text.
- **P4. A praise card briefly covers the last credit row.** At 360 the s13 praise card covers the last credit row "By P&L Appropriation A/c" while the debit Balance c/d appears (`74`, `75`). It lasts a moment and is not the thing asked about, so it is minor.

Screen verdict: FIX

1. **Working Note 2 never seen whole (s05 into s06):**
   - spread the three partner writes (split the sentence so each partner gets his own moment) and bring `Total ₹ 96,000` forward;
   - delay the Working Note 3 `heading` in s06 to about 0.15;
   - re-test until each size has a screen with Working Note 2 complete.
2. **"What is asked" never in view at 360 (s01, s02):** move "Aur poocha hai do accounts …" and the `ask` highlight from s01 to the end of s02, after `bef`. The card marks then run top to bottom and the view ends on the whole "Prepare … 2025." sentence. Check it at 360.
3. **Empty board at the start of s03:** add one neutral line at about 1.3, for example `Loan ₹ 1,00,000 from Aarav on 1st October: not capital`, so the board is not empty for three sentences. It must not show 6% or "charge".
