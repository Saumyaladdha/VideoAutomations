# Screen review, round 1: c12-acc-partnership-basics-02

Reviewer: screen-reviewer (fresh agent; I did not write this lesson). This is the first round, so there are no earlier fixes to check.

## What I looked at

- **Contact sheets:** every sheet of the three runs.
  - `test/360x640-wrong/sheet0-3` (48 screens, wrong answer first)
  - `test/390x844/sheet0-2` (34 screens)
  - `test/1280x720/sheet0-3` (38 screens)
- **Single screenshots:** 360 `07`, 390 `22`, 1280 `37_end`.
- **Data:** `report.json` ×3, `lesson.json`, `question.json`, `subjects/accountancy/guide.md` (Q5 case layout).

**All three runs reached the end.**
- `finished: true` in every run.
- No `errors`, `overflow`, `hidden` or `sizeChanges` in any run.
- Every ask was found: 4 at 390 and at 1280; 8 taps at 360 (wrong, then right).

## What is fine

- **Question card.** At every size, each part card (i) to (iv) shows the stem and a 2×2 options grid.
  - No option wraps.
  - The part card stays in view above every ask sheet, so no answer card covers what is asked (360 `22`, `32`, `41`; 390 `18`, `24`, `30`).
- **Examine sheet (s04).** Rohan's three lines fit on one row each at 360, including `Abha = ₹ 90,000 × 2/3 = ₹ 60,000` with its stacked fraction. The ✓/✗ boxes line up (360 `15`–`18`; 390 `13`–`15`).
- **Tiles and MCQs.**
  - The s05 tiles (`₹ 60,000 · Nil · ₹ 30,000`) fit.
  - The s07 options `(₹ 2,40,000 − ₹ 1,50,000) × 2/3` fit on one line at 360, fraction included.
  - The s08 option "Full ₹ 50,000: the deed provides it" fits.
- **No answer visible before its ask.**
  - The repeated answers (₹ 30,000 in (i) and (iii), Nil in (ii) and (iv)) never show early. Each part starts on a fresh board, and the earlier boards fold into the "Earlier boards" pill.
  - Every `Answer:` line and every working line after the ask is timed `ok:`.
  - The s07 options are workings, not amounts, so the ₹ 30,000 option on the card gives nothing away.
- **Green answer lines** with `✓ 1` at the right edge are level at every size.
- **No Devanagari on screen.** Nudge and praise cards are Roman Hinglish, as in the other lessons.
- **Part headings.** Each part starts a fresh, light screen. Nothing is crowded under a card.

## Problems

### 1. s06: the board stays unchanged for three sentences, and the first line of part (iii) is missing (important)

- **Where:**
  - 360 `30_3-0-s06.png`, `31_3-1-s07.png`
  - 390 `22_3-0-s06.png`, `23_3-1-s07.png`
  - 1280 `25_3-0-s06.png`
- **What I see:** under the (iii) card the board is blank while Sir says:
  - "Interest due wahi dedh lakh hai, aur is baar profit usse zyada hai."
  - "To poora interest allowed hoga: Abha ko pachaas hazaar, Babita ko ek lakh."
- **Why it matters:**
  - That second sentence is the teachers' first model-answer line for (iii): "Profit ₹ 2,40,000 is more than the full interest of ₹ 1,50,000, so full interest is allowed." It never reaches the exam copy.
  - In s07, `Remaining = ₹ 2,40,000 − ₹ 1,50,000` then appears with ₹ 1,50,000 nowhere on the current board. The "Total due ₹ 1,50,000" line is folded away in Earlier boards.
- **Fix:** in s06, add after the `p3` mark:
  `{"type":"write","wrap":true,"color":"blue","at":1.3,"text":"Profit ₹ 2,40,000 is more than the interest due of ₹ 1,50,000, so full interest is allowed."}`
  - Optionally add `Abha ₹ 50,000, Babita ₹ 1,00,000` (indent) at about 2.4.
  - This gives nothing away for the s07 ask, which turns on "remaining" and 1/3 against 2/3, and Sir says it aloud anyway.
  - Check at 360 that the wrapped line plus the s07 lines still fit above the MCQ sheet.

### 2. The "4 marks" badge on the question card is cut off or hidden (all sizes)

- **Where:**
  - At 390 and 1280 the chip line reads "COMPETENCY-BASED QUESTION · TEACHERS' BANK", and the badge is cut to `4 M` past the card edge (390 `22`, and every card screen).
  - At 360 the badge is pushed off completely (`07`, `12`, `21`, `30`, `40`).
- **Why it matters:** each part card also shows "4 marks", but each part is 1 mark.
- **Fix:** on every `question` board item, set a short `label`, e.g. `"label": "CBQ · Teachers' bank"`.
  - On the four part cards (`"only": 0` to `3`, scenes s02, s05, s06, s08), also set `"sub": "1 mark"`.
  - Keep `"sub"` empty or "4 marks" on the s01 full case card.
  - Lesson -01 got the same fix in its round 1.

### 3. ₹ is split from its amount at the end of a line (360 and 390)

- **Where:**
  - **Case card, 360 `00`–`07`:** "balances of ₹ / 5,00,000". The `capA` wavy underline is broken into a lone squiggle under the ₹ (`06`, `07`).
  - **(iv) card, 390 `29`–`32`:** "a loss of ₹ / 30,000", with the `p4` underline split the same way.
  - **s03 board line, all phone runs (360 `10`, `11`; 390 `09`–`11`):** "but the profit is only ₹ / 90,000".
- **Fix:**
  - **[lesson]** In `lesson.json`, change the space after ₹ to U+00A0 (no-break space). Do it in every board `write`, the examine lines and the options. The wording does not change.
  - Do the same in the `question` text if `validate.py` accepts it. If it does not, leave the question text as it is and rely on the player fix below.
  - **[player]** Better for every Accountancy and Economics lesson: `MX()` should join `₹` to the following digit with a no-break space. Add this to `pipeline/KNOWN-ISSUES.md`; do not edit the player for this lesson.

### 4. s05: Sir's first sentence is not written (minor)

- **Where:** 360 `21_2-0-s05.png`; 390 `16`, `17`; 1280 `18`, `19`.
- **What I see:** Sir says "nabbe hazaar me se tees hazaar Abha ko gaye, to baaki saath hazaar Babita ka interest hai", and the board shows only the heading and the (ii) card.
- **Fix (optional):** write `Babita's interest = ₹ 90,000 − ₹ 30,000 = ₹ 60,000` at about 0.8.
  - It names the ₹ 60,000 as interest, exactly as Sir does, so it does not give away "Nil".
  - The `ok:` line "The entire ₹ 90,000 goes as interest …" can then be shortened to "Nothing is left to share in 2 : 1."

## For the shared player, not this lesson (already known, or for `pipeline/KNOWN-ISSUES.md`)

- **P1. The "Earlier boards · n" pill covers board text during the glide.**
  - 360 `29` covers the "(II) BABITA'S SHARE…" heading.
  - 360 `39` covers "interest on ca…" on the (iii) card.
  - 390 `16` covers "₹ 5,00,000 × 10% = ₹ 50,000".
  - This is the same as P3 in the -01 review.
- **P2. The case box is drawn above the instruction line.** The card reads the case first, then "Read the following hypothetical situation…". The bank prints the instruction first. The wording is unchanged, but the order differs from the paper. The analysis already notes this; it is a `qHTML` layout choice.
- **P3. The end card opens while the remember points are still being written.** 1280 `37`, 390 `33` and 360 `47` show "2. Short p…" mid-stroke under the Lesson complete sheet.
  - This is the silent 3× test timing. The points are timed to Sir's end lines, so it should be checked in the video, not here.
  - The "Try: if the profit is exactly ₹ 1,50,000?" card (card_at 3.3) is never seen in any run for the same reason.
- **P4. Opening card at 360.** The full case card shows only parts (i) and (ii) above the subtitle bar while Sir says "chaar small questions hain" (`07`).
  - This is acceptable: each part card comes back in full at its own part.
  - It is noted only so nobody adds more lines to s01.

Screen verdict: FIX

1. **s06:** write the full-interest line ("Profit ₹ 2,40,000 is more than the interest due of ₹ 1,50,000, so full interest is allowed.") at about 1.3. The board is no longer unchanged for three sentences, the (iii) exam copy gets its first model-answer line, and s07's ₹ 1,50,000 has a source on screen.
2. **Question chip:** set `"label": "CBQ · Teachers' bank"` on every `question` item, and `"sub": "1 mark"` on the four part cards, so the marks badge shows and is right. It is now cut to "4 M" at 390 and 1280 and hidden at 360.
3. **₹ wrap:** use a no-break space after ₹ in every board line, option and examine line (and in the question text if validate allows), so ₹ never ends a line apart from its amount. Log the player-level fix in KNOWN-ISSUES.
4. **(Optional) s05:** write "Babita's interest = ₹ 90,000 − ₹ 30,000 = ₹ 60,000" at about 0.8, so Sir's first sentence is on the board.

After the fixes, re-run `build.py` and the three `test.js` runs. Check at 360 that s06 and s07 fit above the MCQ sheet and that no line ends in a bare ₹.
