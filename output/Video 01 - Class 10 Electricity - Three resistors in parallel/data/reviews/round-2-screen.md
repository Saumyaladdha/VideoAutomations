# Round 2 · screen review · c10-electricity-parallel-01

Reviewer: screen-reviewer (fresh; did not build the lesson).

I looked at every screen on every contact sheet, and opened single screenshots where the sheet was unclear.

## Runs

| Run | Sheets | Screens | Finished | Errors | Overflow | Size changes |
|---|---|---|---|---|---|---|
| 390x844 (right answers) | sheet0–2 | 29 | yes | 0 | 0 | 0 |
| 360x640-wrong (wrong answer first) | sheet0–3 | 42 | yes | 0 | 0 | 0 |
| 1280x720 (desktop) | sheet0–2 | 29 | yes | 0 | 0 | 0 |

Round 1 had no screen review, so there are no earlier screen fixes to check. These round-1 content fixes are visible on screen:
- "PRACTICE QUESTION" label;
- the s03 line "but the current is different in each branch";
- the s06 working written during the praise;
- the s07 option "No, R = 2 Ω" and the red/green lines;
- the s08 lines;
- exam rows "(a) R = 2 Ω" and "(b) I = V/R = 6/2 = 3 A".

## What is fine

- **No Devanagari on screen.** Board, card prompts, options and end card are English. Sir's caption bubbles are romanised Hinglish (his own words).
- **No answer before its ask:**
  - s04: the branch arrows are all the same size, and "1.5 A" appears only after the answer.
  - s06: only "1/R = 1/4 + 1/6 + 1/12" is on the board.
  - s07: "R = 2 Ω" is not shown before the answer.
  - s08: only "V = 6 V, R = 2 Ω" and the 1.5 A label are shown; 1 A, 0.5 A and I = 3 A appear after the answer.
- **The card never covers what is asked.** The figure stays above the s04 pick card at all sizes. The 1/R lines stay above the s06 card. "1/R = 6/12 = 1/2" and "R = 1/2 Ω" stay above the s07 card, even at 360x640 (24_ask-s07.png).
- **Options fit on one line**, including "Yes, R = ½ Ω" and "No, R = 12 Ω" at 360 px. The last one is tight but whole.
- **The figure is right:**
  - current leaves the + plate along the top wire and goes down through each branch;
  - the labels (6 V, 4/6/12 Ω, I = ?, I = 3 A, 1.5/1/0.5 A, "same 6 V across each branch") sit off the wires (checked zoomed at 390, 25_3-0-s08-ok.png);
  - the figure size is constant when the card opens and closes.
- **The board fills as Sir talks.** No long stretch of talk with an empty board. Every board line fits the width; the 43-character s03 line and the s07 check line fit at 360 px.
- **Wrong-answer screens:**
  - the 6 Ω branch greys on the figure (s04);
  - the wrong tile or option turns red, and the nudge bubble fits.
- **s09 exam sheet:** the rows and marks split read cleanly at all sizes. The end card is fine.

## Problems

### 1. s02: the Given box wraps mid-equation, and at 360x640 its last line is cut off

- **Bad wrap at all three sizes.** The Given line "R_1 = 4 Ω,  R_2 = 6 Ω,  R_3 = 12 Ω" is too long for the half-width Given box:
  - 360x640-wrong, sheet0, `03_1-0-s03.png`: breaks as "R₁ = 4 Ω, R₂ = 6 Ω, R₃ / = 12 Ω".
  - 1280x720, sheet0, `03_1-0-s03.png`: same break.
  - 390x844, sheet0, `03_0-1-ask.png`: breaks as "R₁ = 4 Ω, R₂ = 6 Ω, R₃ = / 12 Ω".
- **Cut off at 360x640.** The box is three lines tall, so it runs under Sir's caption bar:
  - "parallel, V = 6 V" is half hidden and the box has no bottom border (visible in `03_1-0-s03.png`).
  - The automatic run takes no screenshot at the end of s02, so I played s02 at 360x640 myself. I measured the box bottom at 516 px against a board bottom of 502 px, while Sir says "…aur battery se nikalne wala total current".

**Fix (lesson.json, s02 `given` item):**
- Make it two short lines that never wrap: `"given": ["4 Ω, 6 Ω, 12 Ω", "parallel,  V = 6 V"]`.
- If the R₁/R₂/R₃ names must stay, use `["R_1 = 4 Ω,  R_2 = 6 Ω", "R_3 = 12 Ω,  V = 6 V"]` and rely on the underlined "parallel" in the question.
- Also give the s02 figure `"size": "s"` (as s05 and s08 already do), so the box clears Sir's bar at 360x640.
- After the rebuild, check at 360x640 that the box's bottom border is fully visible at the end of s02.

### 2. s07: the "Solve (a)" section is crowded, and older lines slide under the figure half-cut

By the end of s07, the Solve (a) section has eight lines under the pinned figure:
- the formula;
- the values;
- "= 3/12 + 2/12 + 1/12";
- "1/R = 6/12 = 1/2";
- "R = 1/2 Ω" (struck);
- the red flip line;
- "R = 2 Ω";
- the check line.

When the card opens, the board scrolls. The heading leaves, the figure moves up, and old lines are cut in half under the figure:
- 390x844, sheet1:
  - `18_after-s07.png` → `19_2-2-s07-ok.png`: the heading scrolls away and the figure moves up.
  - `20_2-2-ask.png`: only the denominators "R  R₁  R₂  R₃" of the formula line show under the figure.
- 360x640-wrong, sheet2:
  - `24_ask-s07.png` to `28_after-s07.png`: the same "R  R₁  R₂  R₃" fragment.
  - `29_2-2-s07-ok.png`: "= __/12 + __/12 + __/12" with the numerators hidden.
  - sheet1, `21_after-s06.png` → `22_2-1-s06-ok.png` → `23_2-2-s07.png`: the figure moves up, then back down.
- 1280x720, sheet1, `20_2-2-ask.png`: the first two lines are gone and the numerators of "= 3/12…" fade under the figure.
- 360x640-wrong, sheet2, `30_3-0-s08.png`: when the board moves on to Solve (b), the old board shows from its top. The green "R = 2 Ω" (the part (a) answer) and the check line are below Sir's bar.

lesson-rules §2 calls this kind of screen "too much": everything is piled under the figure.

**Fix (lesson.json, s07 board):** start the check as a fresh part.
- Add `{"at": 0, "type": "heading", "text": "Check Sir's answer"}` as the first s07 item.
- Then add a recap `{"at": 0.2, "type": "write", "text": "{1/R} = {1/2}", "color": "blue", "eq": true}` before the existing `"R = {1/2} Ω"` (id `wrong`) at 0.4.

The part then starts right under the figure with five lines:
- 1/R = 1/2;
- R = 1/2 Ω (struck);
- the flip line;
- R = 2 Ω;
- the check line.

The wrong-answer nudge ("left side me 1 by R likha hai") still points at a visible line, and the s05/s06 working stays above if the student scrolls up. Re-test, and confirm:
- no half-cut fragments in s07 at 390x844;
- "R = 2 Ω" is on screen when the s07 card closes at 360x640.

## Notes on the shared player (not for this lesson's writer)

- **Circle marks cut the first digit.** In s02 the circle marks are drawn tight: the left edge of the ellipse crosses the "4" of "4 Ω" and the "6" of "6 V". The right edge crosses the last "Ω" and the "y" of "battery" (390x844 `03_0-1-ask.png`, all sizes). Both numbers stay readable. This is in the player's mark drawing, so it is for `/audit-pipeline`.
- **Section crossfades.** Section changes are caught mid-crossfade, with two headings on top of each other and the new figure ghosted over the old board:
  - 360 `03_1-0-s03.png`, `13_2-0-s05.png`, `30_3-0-s08.png`;
  - 1280 `03_1-0-s03.png`.

  This is a short player transition, not a lesson defect.
- **Remember card spacing.** The end card's "Parallel: 1/R = 1/R₁ + 1/R₂ + …" is spaced very wide (390 `28_end.png`). It is readable.

Screen verdict: FIX

1. s02 (390x844 sheet0 `03_0-1-ask.png`; 360x640-wrong sheet0 `03_1-0-s03.png`; 1280x720 sheet0 `03_1-0-s03.png`). The Given box wraps mid-equation ("R₃ / = 12 Ω"), and at 360x640 its last line is cut off under Sir's bar.
   - Change the `given` list to two short lines: `["4 Ω, 6 Ω, 12 Ω", "parallel,  V = 6 V"]`, or `["R_1 = 4 Ω,  R_2 = 6 Ω", "R_3 = 12 Ω,  V = 6 V"]`.
   - Set the s02 `fig` to `"size": "s"`.
   - Re-check the end of s02 at 360x640.
2. s07 (390x844 sheet1 `19_2-2-s07-ok.png`, `20_2-2-ask.png`; 360x640-wrong sheet2 `24_ask-s07.png`–`29_2-2-s07-ok.png`, `30_3-0-s08.png`; 1280x720 sheet1 `20_2-2-ask.png`). The Solve (a) section piles eight lines under the figure: old lines slide under it half-cut, and "R = 2 Ω" ends up below Sir's bar.
   - Add `{"at": 0, "type": "heading", "text": "Check Sir's answer"}` at the start of s07.
   - Add a recap write `"{1/R} = {1/2}"` (blue, eq) at 0.2, before "R = {1/2} Ω".
