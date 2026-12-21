# Screen review, round 1: c12-hist-peasants-zamindars-01

History, Class 12, Ch 8, Assertion–Reason (1 mark, teachers' bank Q1). Format `assertion-reason`.

**What I looked at:**
- every contact sheet of the three runs: `test/360x640-wrong` (sheet0 to sheet2, 25 screens), `test/390x844` (sheet0 and sheet1, 17 screens) and `test/1280x720` (sheet0 and sheet1, 17 screens);
- the single screenshots 360 `09_ask-s02`, `16_0-2-s03`, `23_0-2-end`, 390 `00_0-0-s01` and 1280 `00_0-0-s01`;
- the three `report.json` files: all finished, with no errors, no overflow, no hidden items and no size changes. The wrong-first run at 360 found and handled both asks.

This is the first round, so there are no earlier fixes to check.

## What works

- **Question card at 360 (00 to 05):** the instruction, (A), (R) and the four long options fit without scrolling, with the Sir bar below. Options A and B wrap at a clean break ("…(R) is the / correct explanation of (A)."). Sir's underlines on "Deserting the village", "Uncultivated land was relatively easy to get" and "competition over labour resources" sit on the right words and do not touch the option lines.
- **Points:** the "Check (R): true", "Check (A): false" and "Link" points wrap inside the board at every size. The heads are short, nothing runs past the edge, and each point stays inside its rule.
- **Nothing is given away early:**
  - "Check (A): false" is written only on the right answer (`at: ans`, 360 `14`).
  - The highlight on "ineffective" comes only during the praise (360 `17`).
  - "Link" and the line "Ans. D. (A) is false, but (R) is true. ✓1" come only after the s03 ask (360 `22` to `23`).
  - Before the s03 ask the board shows only the two checks the student has already made, which is the design.
- **Ask cards:** the option labels of both asks are one line each at 360 ("It worked, but (A) denies it: false", "(A) false, (R) true"), with no bad wraps. The wrong-answer cards (360 `10`, `11`, `12`, `19`, `20`) and the praise cards read cleanly.
- **Screen rules:**
  - No Devanagari anywhere on screen.
  - No vanished line or jump between screens: the board only grows, and the question card scrolls up smoothly.
  - 360 `16_0-2-s03` is a frame caught mid-glide (the praise card sliding away, the Sir bar fading in); `17` is clean.
- **End card:** "A true Reason, a false Assertion" with its two remember lines fits at 360 and 390 (360 `24`, 390 `16`; both caught while the pen is still writing).

## Problems

### 1. s02 ask: the Assertion is off screen while the card asks "Is (A) true?" (360 and 390). Blocking.

- **360 `sheet0 / 09_ask-s02.png` (also `13_ask-s02.png`):**
  - When the ask card opens, the board glides up to keep "Check (R): true" above the card.
  - All that is left of the question card is options C and D. The Assertion line, with the one word that decides the ask ("ineffective"), has scrolled off the top.
- **390 `sheet0 / 08_ask-s02.png`:** the same. Only options A to D and Check (R) are visible, and the Assertion is gone.
- **Why it matters:**
  - The ask is "Did leaving the village work? Is (A) true?", and the wrong-answer nudges say "Assertion ko word by word padho".
  - The student is told to read a statement that the card has pushed off screen. That is the "answer card covering the thing being asked about" case.
- **Fix [lesson], scene s02:**
  - Let the card itself carry the Assertion's claim, so the student can judge it without scrolling. For example, `"prompt": "(A) calls desertion “ineffective”. Did it work? Is (A) true?"`.
  - The prompt is still one short line, and Sir already reads the word "ineffective" aloud in s01, so it gives nothing away.
  - Leave the `ok:1.5` highlight on "ineff" as it is, so that the highlight still comes only after the right answer.

### 2. Question card: the marks are pushed out of the card by the long source tag (360, 390 and 1280). Should fix.

- **390 `sheet0 / 00` to `07`:** a clipped "1 M" sticks out to the right of "COMPETENCY-BASED QUESTION · TEACHERS' BANK", on and past the card's border (390 `00_0-0-s01.png`).
- **360 `sheet0 / 00` to `07`:** the marks are not visible at all, so the 1-mark question shows no marks.
- **1280 `00_0-0-s01.png`:** the dark tag runs past the card's right border, and the marks are hidden.
- This is the same defect that earlier round-1 reviews found in c12-math-determinants-01, c12-bst-nature-of-mgmt-03 and the biology lessons.
- **Fix [lesson], scene s01:** give the `question` board item a shorter header that is still true to the source. For example, `{"type": "question", "at": 0, "label": "Assertion–Reason · teachers' bank"}`. Leave `source.label` unchanged, and make sure "1 mark" then fits inside the card at 360.
- **[player]:** the question-card head should wrap the marks under the tag instead of overflowing. If this is not already in `pipeline/KNOWN-ISSUES.md`, add it there, because every teachers' bank lesson uses the same long tag.

### 3. The "Earlier boards · 1" pill sits on the head "Check (A): false" (360 `sheet1 / 23_0-2-end.png`; 390 `sheet1 / 15_0-2-end.png` sits on the text of Check (R)). Not blocking.

This is shared pill placement in the player, already noted in other lessons' reviews. It shows only on the end frame, while the lesson-complete card is open. Nothing to change in this lesson.

## Fixes

1. [lesson] s02: put the Assertion's claim into the ask card. For example, `"prompt": "(A) calls desertion “ineffective”. Did it work? Is (A) true?"`. At 360 (`09`, `13`) and 390 (`08`) the card pushes the Assertion off screen while asking about it.
2. [lesson] s01: shorten the question card's tag, for example `"label": "Assertion–Reason · teachers' bank"` on the `question` item, so that "1 mark" fits inside the card at 360, 390 and 1280. [player] Make the card head wrap its marks, and log this in KNOWN-ISSUES.

Screen verdict: FIX
