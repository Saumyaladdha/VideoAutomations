# Screen review, round 1: c12-chem-solutions-01

I checked every contact sheet: `test/360x640-wrong/sheet0-3`, `test/390x844/sheet0-2` and `test/1280x720/sheet0-2`. Where a sheet was unclear, I opened the single screenshot. All three runs finish with no errors, overflow, hidden or size-change entries in `report.json`. All 4 asks were found. This is the first review round: there is no `review.md` and no earlier `review/` file to check against.

Tags:
- `[lesson]` = the lesson-writer fixes it in `lesson.json`.
- `[player]` = a fix in the shared player (`pipeline/player/`). Not for one lesson: the orchestrator fixes the player or logs the item in KNOWN-ISSUES.md.

## What works

- **No answer is shown before its ask.**
  - s03: the board shows only "–COOH : one O–H and one C=O" and "Benzene : non-polar, no O–H"; the dimer is drawn only after the answer.
  - s05: only the Given box is on the board.
  - s07: the board stops at C and "0.082 × 298 ≈ 24"; π is written only after the guess.
  - s10: the board stops at M_2 = 256 g mol^{−1}; x and S_8 come only after the answer.
- **The math renders cleanly at all three sizes, with no collisions:**
  - stacked fractions (2.32 × 10^{−2}/174, K_f × w_2 × 1000/ΔT_f × w_1, 256/32 inside the options);
  - powers of ten;
  - SO_4^{2−};
  - the reaction arrow;
  - the ½ and 1 marks, aligned at the right edge.
- **The question card is handled well.** The long 3-part card is shown whole only in s01. From s02 on, the lesson shows one part at a time (`only`), and Sir underlines that part's data.
- **The dimer figure is chemically right.** In each molecule, C=O faces the O–H of the other molecule, with two dotted H-bonds. It goes from apart to joined by states, with no jump.
- **Text and options:** there is no Devanagari on screen. No option wraps badly, and the tile and MCQ cards fit at 360.

## Problems

### 1. [lesson] BLOCKING: at 360x640 the pinned dimer figure covers the head and the ✓1 of the part (i) point
- **Where:** sheet1 of 360x640-wrong, `15_1-1-s03-ok.png` (scene s03, after the answer).
- **What is wrong:** the board above the open answer card has room for only about 210 CSS px. The pinned dimer figure takes about 110 px of that. The point's head "Ethanoic acid forms dimers in benzene" and its red ✓ 1 are hidden under the figure: only a sliver of the head shows below the figure's bottom edge. This is the line that carries the only mark of part (i). At 390x844 it is visible (`10_after-s03.png`, `11_1-1-s03-ok.png`).
- **Fix:** do not write the point while the answer card is open. Move the `point` out of s03's `ok:` timings into a short new teaching scene right after s03, before the part (ii) section. For example, s03b, one line: "Copy me (i) ka answer aise likho: ...". With the card closed, the head, the text and ✓1 all fit under the figure. Then check `NN_1-1-*.png` at 360x640: the head line and ✓1 must be fully visible below the figure.

### 2. [player] BLOCKING: the estimate ask shows "Correct!" on a far guess
- **Where:** sheet2 of 360x640-wrong, `31_after-s07.png`, `32_2-3-s07-far.png` and `33_2-3-ask.png` (scene s07).
- **What is wrong:** the student guessed 2 × 10^{−3} atm, and the answer is 4.89 × 10^{−3}. The green bubble is headed "Correct!" while it plays the `far_say` lines ("Guess door tha to i, C aur kelvin check karo").
- **Cause:** `runAsk` in `pipeline/player/runtime.js` always calls `say(fin, { tone:"ok" })`, even when `ASKX.estimate` returns the `<id>_far` clip.
- **Fix:** use `tone: /_far$/.test(fin) ? "no" : "ok"`. The far clip then gets the neutral "No problem!" header. The lesson's own `far_say` is fine and needs no change.

### 3. [player] BLOCKING at 360x640: the "Lock my guess" button is off the card
- **Where:** sheet2 of 360x640-wrong, `30_ask-s07.png` (scene s07).
- **What is wrong:** the card shows the prompt, the guess, the slider, the ticks and the pause button. The only button that finishes the ask, "Lock my guess", is below the card's fold, behind the fade. At 390x844 it is visible (`22_ask-s07.png`). After locking, the tick labels (0, 3, 6, 9, 12) are cut by the fade too (`31_after-s07.png`).
- **Fix:** in `ASKX.estimate`, call `setSheet` with `sz:"l"`, or make the body more compact (for example, put "Your guess" and the ticks on one row). The lock button must be visible without scrolling at 360x640.

### 4. [player] The "Earlier boards · N" tab covers the top line of the board
- **Where:**
  - 360x640-wrong `17_2-0-s04.png`: it covers the question card text "0.082 L atm K^{−1} ... of K_2SO_4".
  - 360x640-wrong `35_3-0-s08.png`: the heading reads "(III) MOLECULAR ··· UR".
  - 390x844 `24_2-3-ask.png`: it sits on the Given/To find boxes.
  - 1280x720 `29_3-2-end.png`: it covers the numerator "5.12 × 25.6 × 1000".
- **Fix:** while the tab is shown, give the board view a top inset equal to the tab's height. A smaller or semi-transparent tab would also work. No lesson change is needed.

### 5. [player] The question card in s01 at small sizes: late card, cut-off marks chip, clipped label
- **Where:** sheet0 of 360x640-wrong, `00`–`04_0-0-s01.png`; 390x844 `00_0-0-s01.png`.
- **What is wrong:**
  - At 360x640 the question card does not appear during Sir's whole first sentence. Screens 00–03 show an empty board under "Three parts, one habit" while he says "Ye question 5 marks ka hai...". The accountancy lesson `c12-acc-partnership-basics-01` shows the same at 360, so the cause is shared, not this lesson.
  - When the card does appear (`04`), its label chip is clipped by the top edge, and the section heading is scrolled away.
  - The chip next to the label ("5 marks") is pushed off the card: at 390 it reads "5 M" at the right border, and at 360 it is gone.
- **Fix:**
  - Let `.qch` wrap (`flex-wrap: wrap`), or shorten the bank source label for every bank lesson (for example, "CBQ · Teachers' bank").
  - Find why the card reveal at `at: 0.1` is late at 360x640.
  - For this lesson only, an optional stopgap: set `"label": "CBQ · Teachers' bank"` on the s01 `question` item, so "5 marks" fits.

### 6. [lesson] Minor: the unit of R splits across two lines in the Given box
- **Where:** 360x640 `18_2-1-s05.png` to `27`, 390x844 `13_2-0-s04.png` to `20`, and 1280 (scene s04, the Given box).
- **What is wrong:** "R = 0.082 L atm K^{−1}" / "mol^{−1}": the unit breaks in the middle.
- **Fix:** put non-breaking spaces (U+00A0) inside the unit, so the only break is after "0.082": "R = 0.082" / "L atm K^{−1} mol^{−1}". Check that the second line fits the half-width box at 360.

### 7. [lesson] Minor: the s10 underline and nudge point at a question card that is off screen
- **Where:** 360x640 `41_after-s10.png`, `42_3-2-ask.png` and 1280 `28_after-s10.png` (scene s10).
- **What is wrong:**
  - The `mark` on `am` (atomic mass, `ok:0.3`) underlines the part (iii) question card. That card was moved above the view by the s08 heading, so the underline is never seen at any size.
  - The wrong-answer nudge "Question card par ek atom ka mass dhoondo" sends the student to the same card, which is not visible with the answer card open.
- **Fix:**
  - Drop the off-screen `mark`, or write a short blue line in its place: "Atomic mass of S = 32 g mol^{−1}", placed before "For S_x : 32 × x = 256" in the ok timings.
  - Reword the nudge so it does not depend on the card, for example: "16 sulphur ka atomic number hai; question me atomic mass diya hai, phir socho".

## Not verified (no screenshot)

- At 360x640 and 390x844, no screenshot falls between the s10 answer card and the end board. So the last lines of part (iii) ("For S_x : 32 × x = 256", "x = 256/32 = 8", "∴ Molecular formula of sulphur = S_8 ✓1") are seen only at 1280 (`29_3-2-end.png`), where they are clear. After fix 1, the writer should take a 360 screenshot at `ok:2.6` of s10 to confirm that the ∴ S_8 line is visible above the open card.
- Note, not a fix: each part has both a section slab and a board heading that say almost the same thing ("(ii) Osmotic pressure" / "(ii) Osmotic pressure of the solution"). This is the library's normal pattern, so I left it.

Screen verdict: FIX

1. [lesson] s03: write the part (i) point (head "Ethanoic acid forms dimers in benzene" with ✓1) in a short scene after the answer card closes, not under the open card. At 360x640 the pinned dimer figure hides the head and its mark (`15_1-1-s03-ok.png`).
2. [player] `runtime.js` `runAsk`: the estimate far clip must not get the "Correct!" header. Use `tone: /_far$/.test(fin) ? "no" : "ok"` (`31_after-s07.png`).
3. [player] `asks.js` `ASKX.estimate`: make "Lock my guess" and the ticks visible at 360x640 (`sz:"l"` or a more compact body) (`30_ask-s07.png`).
4. [player] Inset the board below the "Earlier boards · N" tab, so it stops covering headings and lines (`17_2-0-s04.png`, `35_3-0-s08.png`, 1280 `29_3-2-end.png`).
5. [player] Question card header: let the chip row wrap, so "5 marks" is not cut, and find why the s01 card appears late at 360x640 (screens 00–03 empty). Optional lesson stopgap: a shorter `label` on the s01 question item.
6. [lesson] s04 Given box: non-breaking spaces inside "L atm K^{−1} mol^{−1}", so the unit stays on one line.
7. [lesson] s10: replace the off-screen `mark` on `am` with a visible board line, and reword the wrong-answer nudge so it does not send the student to the hidden question card.
