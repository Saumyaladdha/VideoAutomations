# Round 5 · screen review · c10-electricity-parallel-01

Reviewer: screen-reviewer (fresh; did not build the lesson).

How I looked:
- I opened all 13 contact sheets: 390x844 sheet0–3, 360x640-wrong sheet0–4, 1280x720 sheet0–3.
- The desktop sheets are too small to read, so I cropped every 1280x720 screenshot to the player and made my own sheets of them.
- I zoomed into single screenshots wherever a sheet was unclear (top edges, footers, circuit labels, the s07 and s10 boards).
- The test shots miss some moments (the s07→s08 part change, the circuit's mixed and open states, the s10 "sample split" line). So I replayed the built lesson in headless Chrome at 360, 390 and 1280. I recorded every frame around each answer and part change, and tapped the circuit through 9 states, including "all not used". All replay files are in my scratch folder. No lesson or player file was changed.

## Runs

| Run | Sheets | Screens | Finished | Errors | Overflow | Hidden | Size changes |
|---|---|---|---|---|---|---|---|
| 390x844 (right answers) | sheet0–3 | 45 | yes | 0 | 0 | 0 | 0 |
| 360x640-wrong (wrong answer first) | sheet0–4 | 60 | yes | 0 | 0 | 0 | 0 |
| 1280x720 (desktop) | sheet0–3 | 44 | yes | 0 | 0 | 0 | 0 |

All three runs are newer than the build (index.html 14:12).

## Round-4 fixes: did they land?

1. **Circuit drawing (s09): landed.**
   - **The ammeter sits on the bottom wire next to the battery, before any junction**, in every state:
     - the test's series start and its all-side-by-side finish (390 `30`, `35`; 360 `42`, `47`; 1280 `29`, `34`);
     - my 9 replay states: 4 Ω side by side with 6 + 12 in a line, 4‖6 with 12 in a line, 6 alone, 6‖12, 12 alone, 4 alone, 4 + 6, and all three in a line.
     - Every reading is right: 0.27, 0.42, 0.33, 1.5, 0.5, 1.5, 0.6 and 0.27 A.
   - **No label touches a box.** With all three side by side, "4 Ω" and "6 Ω" end about 5 css px before the next box at 360, and a little more at 390 and 1280. That is tight, but clear.
   - **"Open circuit" is drawn broken.** With all three "not used", the top wire has a gap with two terminal dots and the label "open circuit". No current flows in the picture.
2. **Nothing half cut at the top (edgeSnap): landed for every resting screen.**
   - s10: the set-up line "marks for every step…" is now hidden whole while the card is up. At 360 the sheet starts the view (`52`–`57`), and at 1280 too (`40`, `41`).
   - s06 praise: the "SOLVE (A) · 1/R" heading is hidden whole, no longer half under the tab (1280 `15`).
   - s07 at 360: "RIYA VS AMAN" is hidden whole under the figure, and both boxes and both names stay whole (`32`).
   - The only half-cut items I found are frames caught mid-glide. Examples: the "3" badge sliver at 360 `22`, and "RIYA VS AMAN" at 360 `33`. They last a fraction of a second; the 360 `33` case is part of fix 1 below.
3. **Order card says it is done: landed.** After the last line, the card shows "Done" and "✓ All 4 lines are in the copy" (390 `41`/`42`, 360 `56`/`57`, 1280 `40`/`41`). It keeps its height, so nothing jumps. The empty lower half is acceptable.
4. **Order lines neither in order nor reversed: landed.** The cards read "(a) R = 2 Ω", then the formula, then "(b) I = …", then the values line. That is positions 3, 1, 4, 2 of the right order, at all sizes (390 `40`, 360 `52`, 1280 `39`).
5. **s07 one line "R = 2 Ω (< 4 Ω ✓)": landed** (390 `23`, 360 `31`/`32`, 1280 `22`).
   - The recap "1/R = 1/2" was kept (round-4 fix 4a was not taken), but the part now fits at every size:
     - at 360, the heading goes fully under the figure and the boxes stay whole;
     - at 390 and 1280, the whole part (heading, recap, both boxes, the answer line) sits under the pinned figure with nothing hidden.
6. **s10 line moved into the sheet title: landed.**
   - The sheet is titled "Same order as we solved · units on answers" at all sizes.
   - The "sample split: ½ + 1 + ½ + 1 = 3 marks" line is written fully visible above the card while Sir says "teen marks". In the replay:
     - 360: line at about 243 css, card top at 273;
     - 390: about 372, card top 400;
     - 1280: about 279, card top 308.

## New in this round

### Part change s07 → s08: the old board jumps back and the figure blinks out (all sizes)

- **What you see:**
  - the s07 praise ends and the card slides away;
  - for about 0.3–0.4 s, the board shows the *top* of the old Solve (a) board instead of what was on screen;
  - the figure's place is a blank box;
  - the 1/R working that had gone under the figure (1/R = 1/R₁ + …, the LCM line, 1/R = 6/12 = 1/2) reappears;
  - "R = 2 Ω (< 4 Ω ✓)" drops out of view;
  - then everything cross-fades into the Solve (b) board.
- **Where:**
  - the 1280 test caught it: `23_2-2-ask`, with the header already "Solve (b)" and "3 SOLVE (A) · TWO ANSWERS" at the top over an empty figure area;
  - my replay shows the same frames at 390 and 360.
- **Why (pipeline/player/engine.js, `setBoard`, carried-figure branch):**
  - `g.style.top = elFit.offsetTop`, but `LIVEY` is reset to 0. So the fading ghost is drawn from its top, not at the old scroll offset `oy`.
  - The ghost only hides `[data-fig]`. Its `.figw` wrapper (sticky, z-index 3, opaque `#FEFEFC` background) stays, and it covers the carried figure underneath until the ghost has faded.
- **The same blank box shows at the s02 → s03 change** (390 `03_0-1-ask`, 1280 `03_1-0-s03`):
  - the figure's old place under the question card is empty;
  - the carried figure glides up *behind* the ghost's question card. You can see it faintly through the card at 1280.
  - Here the old board was not scrolled, so nothing else jumps.
- **At 360 only:** in the last instant before this change, the card closes and the board starts gliding back down. This shows "RIYA VS AMAN" half under the figure (`33_2-2-ask`), and then the jump above follows.

### Small things (not blocking)

- **s10 praise at 360 and 1280:** to fit the sample-split line, the board glides until the sheet's top border and padding go a few px under the top edge. The title "Same order as we solved…" stays whole and readable (replay; same as 360 `52`–`57`).
- **1280 `15_2-1-s06-ok`:** the "Earlier boards · 2" tab sits about 1 css px above the figure caption "same 6 V across each branch". They touch but do not overlap.
- **Unchanged from earlier rounds (all in KNOWN-ISSUES or noted before):**
  - the 360 three-line s06 nudge touches its bubble (`19_2-1-ask`);
  - the sheet's subscripts sit on the row rules;
  - the "Earlier boards" tab overlaps the sheet title for about 0.2 s as the board slides into the end (390 `43`, 360 `58`, 1280 `42`).

## Fresh look: everything else

- **No answer before its ask:**
  - s04: "1.5 A" comes after the tap;
  - s06: only 1/4 + 1/6 + 1/12 is on the board before "1/R = ?";
  - s07: R = 2 Ω only in the praise;
  - s08: "I = ?" on the figure, and the board stops at "V = 6 V, R = 2 Ω";
  - s09: starts in series at 0.27 A;
  - s10: shuffled cards.
- **No card covers the thing it asks about.** The figure stays visible above the s04 "Tap it on the figure" card, and the circuit above the s09 card.
- **English only on screen.** The board, cards, options, the exam sheet and the end card are English, and Sir's bubbles are romanised. No Devanagari anywhere.
- **No option wraps badly.** The fraction tiles, "1/3 A", "Riya / Aman / Neither" and the "4 Ω / side by side" cards all fit at 360.
- **Footer icons are drawn correctly:**
  - keyboard, mic and pause on the pick, tiles, two and mcq cards;
  - pause only on the circuit and order cards;
  - restart, pause, forward, CC and volume on the player bar;
  - the end card's check mark, "Back to the question →" and "↻ Watch the lesson again".
- **No figure size changes** in any run. Frames where cards are mid-slide (390 `13`, `24`; 360 `16`, `33`; 1280 `18`) are motion, not cut-offs.
- **The end board is clean at all sizes:** "You solved this yourself!", the points, and the XP chip. The slide from the exam sheet into the end board is smooth.

## Verdict

Screen verdict: FIX

The lesson itself needs no change. Every round-4 fix landed. One shared-player bug remains: a visible jump, with the figure vanishing, at a part change where the figure is carried.

1. **[player] Carried-figure part change: keep the old view and the figure in place** (pipeline/player/engine.js, `setBoard`).
   - (a) Draw the fading ghost where the old view was, not from its top. Since `LIVEY` is reset to 0, set `g.style.top = (elFit.offsetTop - oy) + "px"`, using the `oy` already computed.
   - (b) When the figure is carried (`r0`), hide the ghost's whole figure block, not just `[data-fig]`. For example, use `g.querySelectorAll(".figw, .tank, [data-fig]")` and set visibility to hidden, so its opaque sticky wrapper no longer paints a blank box over the live figure. Alternatively, raise the live figure above the ghost for the 420 ms.
   - Check with s07 → s08 at 360, 390 and 1280: the figure stays on screen the whole time, and nothing from the Solve (a) working reappears. Also check s02 → s03: the figure no longer passes behind the question card.
   - If this fix is deferred, add it to pipeline/KNOWN-ISSUES.md. Nothing else on these screens would hold the lesson back.
