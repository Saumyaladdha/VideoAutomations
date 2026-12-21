# Screen review, round 1: c12-bio-molecular-basis-01

Reviewer: screen-reviewer (fresh; did not write the lesson). No earlier rounds (`review.md` and `review/` were empty), so there are no earlier fixes to check.

Runs looked at: `test/360x640-wrong/` (24 screens, wrong answer first), `test/390x844/` (18 screens), `test/1280x720/` (18 screens). All three `report.json`: finished, 0 errors, 0 overflow, 0 hidden, 0 size changes. Both asks were found and tapped in every run.

## What is fine

- **Question card (s01).** The long A–R card with all four full options fits one screen at 360x640, above Sir's subtitle bar (00–04). The underlines on "one of the… discontinuous" and the highlights on "only" and "3′→5′ direction" sit on the right words and do not collide with the next line.
- **Fork figure (s02–s05).** It is physically right:
  - left template 5′ at the top, 3′ at the bottom; the new strand on it is continuous and anti-parallel (5′ at the bottom, 3′ at the top), with its arrow towards the fork;
  - right template 3′ at the top, 5′ at the bottom; its new strand is in pieces, each arrow pointing away from the fork;
  - the DNA ligase marks sit at the joins.
  The figure keeps its size when a card opens (no `sizeChanges`), and no line vanishes between screens.
- **No answer shown before its ask.**
  - s03: the new strand's end labels (eL) and the "grows 5′→3′" status line appear only on the right answer.
  - s04: "R: False" and "R has the direction reversed" appear only on the answer.
- **Asks.** Tiles (3′→5′ / 5′→3′ / Both) and the four short MCQ options fit on one line each at 360. The wrong-answer state (red tile, red option with ✗) and the nudge cards read cleanly.
- **Language and labels.** No Devanagari on screen. The new prime labels are not drawn on top of figure lines.

## Problems

### 1. The answer line is never readable before the end card covers it. BLOCKING
- **Where:** scene s05, the `write` "Correct option: (C) Assertion (A) is true, but Reason (R) is false." (mark 1), and point p3 "DNA ligase".
- **360x640** (`360x640-wrong/22_2-0-end.png`, `23_end.png`):
  - the board stops at the end of point p2 ("…5′→3′ polarity."), and the "Lesson complete" card starts right under it;
  - point p3 and the Correct option line are both under the card;
  - no screen of the run ever shows them;
  - the "Earlier boards · 3" pill also covers the top 5′/3′ labels of the templates.
- **390x844** (`390x844/16_2-0-end.png`): only the first wrapped half, "Correct option: (C) Assertion (A) is true,", is visible. "but Reason (R) is false." is under the card.
- **1280x720** (`1280x720/16_2-0-end.png`):
  - the p2 heading has slid under the pinned figure, and its first line is cut ("Because of this…" is clipped at the top);
  - p3's text is cut by the end card;
  - the Correct option line is not visible.
- **Why:** the answer line is written at sentence 2.7, the last words of the last sentence, and the end card follows at once. Under the pinned fork, part 3 carries p2 (3 lines), p3 (2 lines) and the wrapped answer (2 lines). That is too much for a 360 screen.
- **Fix:** split part 3.
  - s05 keeps the figure, the pulses, ahR/eR, lig, p2 and p3.
  - A new short scene s06 with its own part heading, e.g. "Write the answer", without the figure, writes the exam lines the guide gives for an A–R question:
    - `row A True`
    - `row R False`
    - the `write` "Correct option: (C) …" (wrap, green, mark 1)
  - Move Sir's "Ab poora option likho, option C." into s06 and add one short closing sentence after the write, so the board glides the whole line into view before the end card.
  - Check `22_2-0-end.png` at 360: the full answer line must sit above the card.

### 2. The A and R verdict rows are never on screen together, and row R is half-hidden under the figure. BLOCKING
- **Where:** rowA is written in s02 and rowR in s04, each under the pinned fork and its status line.
- **360x640:**
  - `360x640-wrong/19_after-s04.png`: row A is already under the figure frame (only a sliver of "True" shows), and the answer card covers the rest.
  - `360x640-wrong/20_1-2-ask.png`: row R is half under the pinned figure. "R" and "False" show as clipped, faded text between "R has the direction reversed" and point p1.
- **390x844 and 1280x720** (`390x844/14_1-2-ask.png`, `1280x720/14_1-2-ask.png`): row R is visible, but row A has gone under the figure.
- **Result:** on no screen does the student see "A True / R False", the two lines the mark rests on.
- **Fix:** fix 1 covers this. Rewriting both rows in the new s06, away from the pinned figure, puts the verdicts on the final copy. In s04, keep the "R: False" row, or replace it with the status line alone, so that no row sits half under the figure.

### 3. On the small phone, the s04 status line touches the ask card. Minor
- **Where:** `360x640-wrong/14_1-2-ask.png`, scene s04.
- **What:** the amber status line "New strand: 5′→3′ · R says: 3′→5′" sits right on the top edge of the ask card. Its descenders are clipped, so "says" reads as "saus".
- **Lesson fix:** shorten it to "New strand 5′→3′ · R: 3′→5′" (no descender in the middle word), or hold the ask a beat longer so the glide finishes.
- **Player:** if a 360 run still clips it, add "status line can sit 2 px under the ask card at 360x640" to `pipeline/KNOWN-ISSUES.md`. That is a fix for the shared player, not this lesson.

### 4. The "Continuous / Discontinuous synthesis" tags are small at 360. Minor
- **Where:** s02 onward; `360x640-wrong/14_1-2-ask.png` and `22_2-0-end.png`.
- **What:** tagC and tagD are about 9 px high on a 360 screen. `question.json` asks for our own labels written large over NCERT's small printed ones. They only grow while pulsed (s05, `21_2-0-s05.png`).
- **Fix:** draw tagC and tagD about 1.4× larger. Both sides of the fork have room for it, and they do not reach the template lines.

Screen verdict: FIX

1. s05: move the Correct option line (and rows A, R) into a new short scene s06 with its own part heading and no figure, plus one closing sentence after the write. At 360 the answer line is currently hidden under the end card, and at 390 half of it is.
2. The A/R verdict rows are never visible together. Row R is half under the pinned fork at 360 (`20_1-2-ask.png`), and row A is under it at every size. Fix 1 rewrites both rows in s06 to solve this.
3. s04 status line clipped by the ask card at 360 (`14_1-2-ask.png`): shorten it to "New strand 5′→3′ · R: 3′→5′", or note the glide margin in KNOWN-ISSUES.
4. Enlarge tagC/tagD about 1.4× so the continuous/discontinuous tags are clearly readable at 360.
