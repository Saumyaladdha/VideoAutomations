# Screen review, round 1: c12-math-integrals-01

Reviewer: screen-reviewer (fresh agent, did not write the lesson). This is the first screen review, so there are no earlier screen fixes to check.

Runs looked at: `test/360x640-wrong` (21 screens, 2 sheets), `test/390x844` (18 screens, 2 sheets), `test/1280x720` (18 screens, 2 sheets). All three `report.json` files: finished, no errors, no overflow, no hidden items, no size changes, and every ask was found. Every sheet was opened, plus these single screens: 360/00, 360/13, 360/20, 390/03, 390/16, 1280/11.

## What works

- **Long integral lines (the challenge in question.json) fit at 360x640.**
  - The stacked root fractions, the limits 2 and 8, and the tags `…(1)` and `…(2)` are drawn cleanly, with no collisions between lines.
  - Putting the reason `(∵ ∫ f(x) dx = ∫ f(a+b−x) dx)` on its own small line under (2) works: it fits on one line at 360 px.
- **The question card is 9 lines at 360x640 and fits with room to spare.** Sir does not need to mark it. The highlights (`=3`, `f(a+b−x)`) land on the right pieces.
- **No answer is shown before its ask.**
  - `2I = ∫ 1 dx` appears only after the tiles ask (s04).
  - `⇒ I = 3` and `Hence, Assertion (A) is true.` appear only after the MCQ + bet (s05).
  - `Answer : (A)` appears only in s06.
- **Cards and options:**
  - The MCQ options are short, and none wraps at 360 px.
  - The tiles ½ / 1 / 2 are clear.
  - The wrong-answer nudges fit in the bubble.
  - The answer card never covers the line being asked about: `Adding (1) and (2),` and `2I = ∫ 1 dx` stay above the card.
- **Part headings and boards:**
  - The headings (Read the claim / Test the claim / The letter) start fresh boards at sensible points.
  - The s06 board (Reason as a point, then green / blue conclusion lines) wraps cleanly at 360 and 390.
- **No Devanagari on screen.** Board, cards, options and subtitles are all English or Roman Hinglish.
- **Nothing vanishes between consecutive screens.** Earlier boards are collected under the "Earlier boards" pill.

## Problems

### 1. The MCQ opens before the working it asks about is on the board (s05; all three sizes)
- Screens:
  - `390x844/10_1-3-s05.png` → `11_1-3-ask.png` → `12_ask-s05.png`
  - `360x640-wrong/13_1-3-ask.png` → `14_ask-s05.png`
  - `1280x720/11_1-3-ask.png`
- **What happens:**
  - Sir says "To ab limits lagao: 8 minus 2, yaani 6.", but the board still ends at `2I = ∫ 1 dx`.
  - The card "Which option gets the 1 mark?" opens with `= 8−2` and `= 6` still missing.
  - Those two lines are written while the card is open, and the board scrolls under the card (11 → 12).
- **Why it matters:** the student is asked to judge (A) before `2I = … = 6` is on the board. The D-nudge ("Board par dekho, 6 kiski value hai…") depends on that 6 being visible.
- **Fix:** in s05, move the writes earlier so they finish well before sentence 2 ends:
  - `= 8−2` from `at: 0.6` to `at: 0.3`;
  - `= 6` from `at: 0.92` to `at: 0.65`.
  - Then re-run the three tests. In 11_1-3-ask, `= 6` must be visible above the card at every size.
  - Part of the lag may come from the silent test timing (at 3x, a line lasts text length ÷ 13 seconds). Even so, at 0.92 the `= 6` line arrives at the very end of the sentence that says it, so give it room.

### 2. `Answer : (A)` appears only as the end card slides up, after Sir has already said it (s06; all three sizes)
- Screens:
  - `390x844/15_2-0-s06.png` → `16_2-0-end.png`
  - `1280x720/15_2-0-s06.png` → `16_2-0-end.png`
  - `360x640-wrong/19_2-0-s06.png` → `20_end.png`
- **What happens:**
  - While Sir says "Dono true, aur R explain karta hai: Answer A, poora 1 mark.", the board still ends at "…correct explanation of Assertion (A)."
  - `Hence, both (A) and (R) are true…` and `Answer : (A) ✓1` show up only on the end screen, half under the "Lesson complete" card.
  - At 360x640 they are never seen on any screen: the end board ("Where this mark is lost", Earlier boards · 3) replaces them.
- **Why it matters:** the answer line, the one line that carries the mark in an assertion-reason question, is never seen with Sir's words.
- **Fix:** in s06, write the closing lines earlier:
  - `Hence, both (A) and (R) are true…` from `at: 2.2` to `at: 2.0`;
  - `Answer : (A)` from `at: 2.75` to `at: 2.45`, so it lands on "Answer A".
  - If it still arrives late in the tests, also split the last sentence into two ("Dono true, aur R explain karta hai." / "Answer A, poora 1 mark."). This gives the answer line its own sentence before the end card.
  - Re-test. At 360x640, a screen of s06 must show `Answer : (A) ✓1` before `20_end`.

## Minor (not blocking; shared player, so they go to KNOWN-ISSUES rather than this lesson)

- **The "Earlier boards" pill covers the first line while the board glides up.**
  - `390x844/03_1-0-s02.png`: the heading reads "READ THE CL…".
  - `390x844/16_2-0-end.png`: "Hence, Reason (R) is true." is half hidden.
  - This is a moment in the glide, not a resting state. It belongs to the player (`pipeline/player/`), not this lesson.
- **The integral limits in the question card are very small.**
  - `360x640-wrong/00_0-0-s01.png`: the 8 and 2 are about 7 CSS px, and the denominator `√x + √10−x` is about 9 px.
  - The `lim` highlight (s01, `at: 0.5`) sits on the ∫ sign and leaves the 8 and 2 outside the yellow box, though Sir is talking about "2 se 8".
  - The board copy later shows them large, so this does not block. The card's math sizing and the highlight box belong to the shared player.

Screen verdict: FIX

1. s05: move `= 8−2` to `at: 0.3` and `= 6` to `at: 0.65`. `= 6` must be on the board before the "Which option gets the 1 mark?" card opens; at present the card opens first at all three sizes.
2. s06: move `Hence, both (A) and (R)…` to `at: 2.0` and `Answer : (A)` to `at: 2.45`, splitting the last sentence if needed. `Answer : (A) ✓1` must be seen with Sir's "Answer A" before the end card at every size; at present it is never seen at 360x640.
