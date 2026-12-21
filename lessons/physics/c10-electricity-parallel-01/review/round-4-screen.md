# Round 4 · screen review · c10-electricity-parallel-01

Reviewer: screen-reviewer (fresh; did not build the lesson).

How I looked:
- I opened all 13 contact sheets: 390x844 sheet0–3, 360x640-wrong sheet0–4, 1280x720 sheet0–3.
- The desktop sheets are too small to read, so I cropped every 1280x720 screenshot to the player and opened them.
- I opened single phone screenshots wherever a sheet was unclear.
- The tests do not show every state of the new asks, so I replayed them myself in headless Chrome. The test shots are taken before some lines are written, and the circuit ask has no wrong plan. I replayed:
  - s07 at 360, 390 and 1280;
  - s09 at 360 and 1280: the hint, then 18 taps through in a line / side by side / not used, including "open circuit";
  - s10 and the end at 360, 390 and 1280: a wrong tap, the right order, the praise, and the what-if card.
- To check my proposed lesson fixes, I patched scratch copies of `index.html` (outside the lesson folder) and replayed them. No lesson file was changed.

## Runs

| Run | Sheets | Screens | Finished | Errors | Overflow | Hidden | Size changes |
|---|---|---|---|---|---|---|---|
| 390x844 (right answers) | sheet0–3 | 45 | yes | 0 | 0 | 0 | 0 |
| 360x640-wrong (wrong answer first) | sheet0–4 | 60 | yes | 0 | 0 | 0 | 0 |
| 1280x720 (desktop) | sheet0–3 | 44 | yes | 0 | 0 | 0 | 0 |

- In the wrong-first run, s04, s06, s07 (Riya), s08 and s10 each get a wrong answer first.
- s09 does not: `ASKPLAN('wrong')` returns `[]` for `circuit`, so no test run ever shows a mixed circuit. My replay covers this gap.

## Earlier rounds: still holding

- **s02.** The Given box and the circles are fine at all sizes (390 `03_0-1-ask`, 360 `03_0-1-ask`).
- **End card at 360.** "Watch the lesson again" is now in view (360 `59_end`).
- **Known player notes, unchanged:**
  - At 360, the three-line s06 nudge still touches its bubble (`19_2-1-ask`).
  - The "SOLVE (A) · 1/R" heading is still half under the "Earlier boards" tab during the s06 praise: 1280 `15_2-1-s06-ok`, and now also 360 `22_2-1-s06-ok`. Fix 3 removes it at the root.

## New screens

### s07 "two" (Riya / Aman / Neither)

What is fine:
- **The two answer cards are readable at 360** (`26_ask-s07`):
  - Riya: "R = 4 + 6 + 12", "R = 22 Ω";
  - Aman: "1/R = 1/2", "so R = 1/2 Ω".
  - The names are clear, nothing wraps, and the three one-word options fit.
- **No answer before the ask.** "R = 2 Ω" appears only in the praise.
- **The wrong path works.** Riya turns red, and the nudge ends "phir socho" (360 `28_2-2-s07-w0`).
- **The check line is seen at phone sizes.** The test shots are taken before it is written. In my replay it is written above the card:
  - at 360: 341–362 css, with the card top at 380;
  - at 390: 510–532 css, with the card top at 559.

What is broken:
- **The part is taller than the space above the card,** so the board glides and leaves items half under the pinned figure until s08 starts:
  - **1280:** "RIYA VS AMAN" is first half cut (`21_2-2-s07-ok`). From "R = 2 Ω" on, the recap "1/R = 1/2" is half under the figure (`22_2-2-s07-ok`, `23_2-2-ask`).
  - **360:** as the check line comes in, the tops of the two boxes slide under the figure. The names "Riya" and "Aman" are cut in half (replay).
- **Fix 4** below. My scratch replay of that fix shows nothing half hidden at 360 or 1280: the boxes stay whole, and the heading goes fully under the figure.

### s09 circuit (in a line / side by side / not used)

What is fine:
- **The series start is clean at all sizes.** The labels sit above the boxes, and "I = 0.27 A" is clear of the wires (360 `45_ask-s09`, 1280 `29_4-0-s09`).
- **The hint bubble fits at 360.** The cards ("4 Ω / in a line") fit, and the readings are right:
  - 0.27 A for 22 Ω;
  - 0.42 A for 12 + 4‖6;
  - 0.75 A for 4 + 6‖12;
  - 1.5 A for 6‖12;
  - 3 A for 2 Ω.
- **The praise lines are visible above the card.** "side by side: R = 2 Ω, so I = 3 A" and "in a line: R = 22 Ω, so I ≈ 0.27 A" show at 360 (`47`/`48`) and 1280 (`36_4-0-ask`).

What is broken (all in the shared drawing `cirSVG`, pipeline/player/asks.js):
- **a. The ammeter is in the wrong place.**
  - It is fixed at x = 170. With two or more resistors side by side, it lands on the bottom wire between the rungs, or on the last rung's corner.
  - With all three side by side, the 6 Ω branch wire runs straight into the circle (390 `34_after-s09`/`35`, 360 `47_4-0-s09-ok`, 1280 `33_after-s09`/`36_4-0-ask`).
  - With 4 Ω "not used" or "in a line", the 12 Ω wire enters the circle at the corner (replay: 360 `006`, 1280 `016`).
  - At those spots only part of the current flows, yet the ammeter shows the total, "I = 3 A". So the success screen of this ask is physically wrong.
- **b. The labels run into the boxes.**
  - The labels sit 15 units right of each rung, and the rungs are 52 apart. "4 Ω" runs into the 6 Ω box and "6 Ω" into the 12 Ω box; the Ω is half hidden.
  - This happens at every size, in the final state and in every mixed state (same screens as above; replay 360 `004`).
- **c. "open circuit" looks like a short circuit.** With all three "not used", the picture is the battery and a closed bare wire loop, labelled "open circuit" (replay 1280 `011`).

### s10 order + exam sheet

What is fine:
- **The order card is readable at 360,** including "1/R = 1/4 + 1/6 + 1/12 = 1/2" (`52_ask-s10`).
- **A wrong tap** shakes the card and gives a nudge ending "phir socho" (`53_after-s10`).
- **The lines go into the numbered rows,** and the filled sheet is readable at all sizes. "R₃" just sits on the row-1 rule, which is cosmetic.
- **The "sample split ½ + 1 + ½ + 1 = 3 marks" line is visible above the card while Sir says it.** Replay:
  - 360: 251–272 css, card top at 274;
  - 390: 363–385 css, card top at 401;
  - 1280: 274–296 css, card top at 308.

What is broken:
- **The answer is given away by the card order.**
  - The four cards are listed in exactly the reverse of the right order at every size: I = …, R = 2 Ω, the values line, the formula (390 `40_ask-s10`, 360 `52_ask-s10`, 1280 `39_ask-s10`).
  - Tapping bottom-to-top wins without thinking.
  - The cause is the player's default shuffle `(i·7+3) mod n`. It gives exactly the reverse order for n = 4, and the right order itself for n = 3.
- **A line is cut in half at the top for the whole ask at 360.**
  - "in the order we solved, units on answers" is cut at the board's top edge from `52_ask-s10` to `57_5-0-s10-ok` (replay `001`).
  - At 1280 the same line is cut once the rows fill with fractions (`40_after-s10`, `41_5-0-s10-ok`).
  - The cause is `ensure()` in engine.js. It glides only as far as the newest block needs, so anything straddling the top edge stays half visible.
  - Merging the two set-up lines into one does not cure it at 360. I checked this in a scratch replay: the single line is still clipped.
- **After the last line, the big card stays large and empty,** still saying "Tap the next line" (390 `41`/`42`, 360 `56`/`57`, 1280 `40`/`41`).

### End (what-if)

- The board is clean at all sizes: "You solved this yourself!", points 1–3, and the XP chip.
- In my replay, the what-if card "Try it: remove the 12 Ω. What current flows now?" fits at 360, 390 and 1280. The answer (2.5 A) is not shown anywhere.

## Fresh look: everything else

- **No Devanagari on screen.** The board, cards, options, the exam sheet and the end card are English. Sir's bubbles are romanised.
- **No answer before its ask** in s04, s06 and s08 (unchanged since round 3). s07 is fine, as above. s10 is the exception (fix 2).
- **No figure size changes** in any run. The figure keeps its size when cards open.
- **Short transitions, not counted:**
  - the "Earlier boards" tab overlaps the top line for a moment while the board glides into the end (390 `43_5-0-end`, 360 `58_5-0-end`);
  - the faded previous board shows briefly at the s08 section start (360 `33_3-0-s08`).

## Notes (not blocking)

- [player] On the end card, the what-if text sits under the label "QUESTION COMPLETE", right below "Lesson complete". A label like "Try it" would read better.
- [content] The board title "You solved this yourself!" also shows after wrong answers and a hint. This is for the content reviewer.

## Verdict

Screen verdict: FIX

Fixes, most important first ([lesson] = lesson-writer, [player] = shared player in pipeline/player/):

1. **[player] Circuit drawing, `cirSVG` in pipeline/player/asks.js.** This blocks the lesson: the s09 success screen is physically wrong, and labels sit on the boxes.
   - (a) Put the ammeter in the main line. For example, put it on the bottom wire between the battery and the first rung (cx = (xl + first rung x)/2 when there are rungs), or on the battery's side wire. It must never sit on or between rungs. Keep "I = … A" next to it.
   - (b) Make the rung spacing wide enough for the labels, for example a step of 64–66 viewBox units when it fits (three rungs at 120/186/252). Otherwise put the value under the box or use a smaller label. No label may touch a box.
   - (c) With no resistor in use, draw a gap in the top wire, so the picture matches "open circuit".
   - (d) Optional: give `circuit` a wrong plan in `ASKPLAN('wrong')`, for example one tap that leaves a mixed circuit, so the 360-wrong test shows mixed states.
2. **[lesson] s10 shuffle.**
   - Add `"shuffle": [2, 0, 3, 1]` to the s10 ask. The cards then read: R = 2 Ω, the formula, I = …, the values line. I checked this in a scratch replay at 360.
   - [player] Also change the default shuffle in `ASKX.order` so that it is never the identity or the reverse (today: reverse for n = 4, identity for n = 3).
3. **[player] Glide leaves lines half cut at the top.**
   - In `ensure()` (pipeline/player/engine.js), after computing `y`: if a written item straddles the top of the view (the board top, or the bottom of a pinned figure), move `y` on to that item's bottom so it is hidden whole. Alternatively, add a short fade under the top edge.
   - This fixes the s10 set-up line at 360 (whole ask) and at 1280. It also fixes the known "SOLVE (A)" heading half under the tab in the s06 praise (360 `22`, 1280 `15`).
   - Lesson-side merging does not cure it (scratch replay).
4. **[lesson] s07: make the part fit.**
   - (a) Delete the recap item `{"at": 0.34, "type": "write", "text": "{1/R} = {1/2}", …}`. Aman's box already shows "1/R = 1/2".
   - (b) Fold the check into the answer line. The `ok:2.78` line becomes "R = 2 Ω  (< 4 Ω ✓)", and the separate `ok:3.58` "check: 2 Ω is less than the smallest (4 Ω) ✓" line is deleted.
   - My scratch replay with (a) and (b): nothing is half hidden at 360 (the boxes stay at 196 css, fully visible) or at 1280. With (a) alone, the 360 names are still cut.
5. **[player] Order card after the last line (`ASKX.order`).** Clear the "Tap the next line" label (or say "Done") and drop the empty body, so the card is not a big blank box while Sir gives the marks.
