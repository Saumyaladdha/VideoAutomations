## Screen review, round 6

Reviewer: `screen-reviewer`, a fresh agent that did not build this lesson. Build: `index.html` 15:51, made after the player changes (`asks.js` 15:46, `engine.js` 15:47). Tests: 390×844 at 15:53, 360×640-wrong at 15:54, 1280×720 at 15:56.

### What I looked at

- **Contact sheets, every one:** `test/390x844/sheet0–2`, `test/360x640-wrong/sheet0–3`, `test/1280x720/sheet0–2`. The 1280 sheets are too small to read, so I also cropped all 33 1280 screenshots to the phone column and read them at full size.
- **Single screenshots:**
  - 390: `03_0-1-ask`, `11_2-0-s04-ok`, `22_3-0-s07`, `23`, `29_3-0-ask`, `32_end`, plus the card footers of `09`, `20`, `26`;
  - 360: `24_2-2-s06`, `32`, `35_3-0-ask`, `39`, plus the card footers of `18`, `27`, `36`;
  - 1280: `03_1-0-s03`, `28_3-0-s07-ok`, `29_3-0-ask`.
- **My own captures** (headless Chrome, screencast at about 60 frames a second, scripts and frames in the scratchpad only, no lesson file touched):
  - s01 → s03 at all three sizes, logging the old and new figure positions and the fading board's opacity every 40 ms;
  - s07 from the aim to s08 at all three sizes, logging the board scroll and the prism and graph positions;
  - a step-by-step aim drag at 390: 30°→45° held without letting go; released at 45° with only one side explored; 45°→60°→45° held; then released.
- **`report.json`, all three runs:** finished, no errors, no overflow, no hidden lines, no size changes. Every ask was found. The 360 run answered the sort, the mcq+bet and the tiles wrongly first.
- **Player code**, to explain what I saw: `engine.js` (`setBoard`, `carryFig`, `edgeSnap`), `asks.js` (`ASKX.aim`, `przSVG`, `przGraph`), `kit.js` (`show`), `player.css` (`.hc`, `.ghost`, `.bfit.in`).

### Round-5 fixes

1. **At 1280, the live prism is no longer hidden while the s07 praise lines are written ✓**
   - **The test frames.** In 1280 `28` and `29`, the prism, the green inside ray, the U and all three lines stay on the board. Only the "60°" apex label touches the top edge.
   - **My capture at real speed.** While the card is open and "then the ray inside is parallel to the base" is written:
     - the prism's apex is cut by about a quarter of its height (`przs` top at y 9, board top at y 68);
     - the green inside ray, both faces, the base, the U and the three lines are all visible;
     - when the card leaves, the view glides back up and the whole prism is shown again before s08.
   - This is the agreed trade-off: a cut top is better than a hidden figure.
   - **Other sizes.** 390 is unchanged (the prism stays whole). At 360 the top is cut as in round 5, and the inside ray stays in view (360 `38–39`).
2. **Aim: green only once found, a spoken "both ways" nudge, an even U ✓**
   - **Held at 45° after dragging from 30° (not let go).** The inside ray stays red and every dot stays blue (`.przl.par` = 0, `.przgd.min` = 0).
   - **Let go at 45° with only the left side explored.** Nothing turns green. Sir speaks the yellow "Hint" bubble: "Tail ko dono taraf ghuma ke dekho, aur jahan dot sabse neeche aaye, wahin tail chhod do."
   - **Dragged to 60° and back, held at 45°.** The full U is drawn and is still all blue.
   - **Let go at 45°.** Now the inside ray turns green, the three dots at 44–46° turn green, and "Haan! Yahi!…" plays.
   - **The test runs.** The sweep goes 30° → 60° → 45° and the U is even (390 `27`, 360 `37`, 1280 `27`). The left end sits slightly higher, which is correct: δ(30°) = 33.6° and δ(60°) = 32.4°.
3. **Figure carry: partly ✗**
   - **What works.**
     - The fading board now stays where the view was: "IN SYMBOLS" and its two lines do not move while they fade.
     - No blank box covers the figure.
   - **What does not.** In this lesson the prism is not carried. It blinks out and fades back in about 60 px lower, over the fading text. See A.

### New problem

**A. s02 → s03 (part 1 → part 2): the prism blinks out and reappears about 60 px lower, on top of the old "IN SYMBOLS" lines**
- **Where.** All three sizes. Each test sheet caught it in frame 03: 390 `03_0-1-ask`, 360 `03_0-1-ask`, 1280 `03_1-0-s03`.
- **What happens, frame by frame** (390 capture; 360 and 1280 are the same):
  - **Before.** At the end of s02 the prism is pinned at the top (y 69–270). "IN SYMBOLS", "A = 60° (equilateral)" and "i = e = ¾ A" are below it.
  - **The blink.** In the first frame of s03 there is no prism at all, only the old text.
  - **The fade-in.** A faint prism then fades in at y 131 (it slides from y 141, the 10 px rise of the `.bfit.in` entrance). Its base sits across the "IN SYMBOLS" rule and on "A = 60° (equilateral)" while those lines fade out under it for about 0.4 s.
  - **How far it moves.** It settles 62 px below where it was (60 px at 1280, 57 px at 360). Only then does "2 SEE IT" fade in above it.
- **Why it matters.** The one figure that continues across a part boundary in this lesson vanishes for a moment and jumps. That breaks "nothing vanishes / the figure stays pinned" (checklist: Nothing jumps or vanishes), and it is exactly what fix 3 was meant to stop. It is short, but it is in every test run and will be in the video.
- **Cause (checked in the page).**
  - s03's first board item is `{"at": 0, "type": "fig", "fig": "prism"}`. It is built as `<div class="figw hc">`, which stays `display:none` until its 0-second cue runs `show()`.
  - `setBoard()` takes `r0` from the old prism, so the old board's copy of the figure is hidden at once (`visibility:hidden` on `[data-fig], .figw`).
  - `carryFig()` then measures the new `svg` while its wrapper is still hidden. `r1` is 0×0, so `carryFig` returns false.
  - The board therefore falls back to the plain `.bfit.in` entrance, and the prism appears only when the cue reveals it.
- **The fix is confirmed.** In a scratch copy, I changed only `figw hc` → `figw on` in the s03 board before `setBoard`. `carryFig` then returned true, and the prism glided from y 69 to 131 in about 0.6 s with no blink, while the old lines faded behind it.

### Every other screen

- **s01–s03.** As in round 5, apart from A.
  - The question is marked with underlines and highlights, and the card does not reflow.
  - "In symbols" has two light lines.
  - The δ marking at i = 30°, "i = 30°: δ = 33.6°" and the green "i = e ⇒ minimum deviation" are there.
  - Nothing is crowded at any size.
- **s04 sort.**
  - The chips fit on two rows, and both boxes sit above the pause.
  - At 360, a wrong placement sends the chip back with a nudge ending "phir socho" (360 `10–11`).
  - "Answer: 45°" is struck, and "to find: only δ (45° is i, not δ)" is written in red after the answer.
  - At 390 `11`, the "3 SOLVE" heading is cut in half under the "Earlier boards · 2" pill while the sort praise plays. This is cosmetic, because the pill covers most of it (polish 4).
- **s05 mcq + bet.**
  - Options fit one line at 360.
  - The sure-and-wrong line, then the option's own nudge, then "Phir socho" (360 `19–21`).
  - "δ = i + e − A" is written only after the right answer.
- **s06 tiles.**
  - The tiles are 30°, 90° and 150°.
  - At 360 the wrong 90° fades and its nudge is shown in red (360 `28–29`).
  - "δ = 45° + 45° − 60°" and the green "δ = 30°" are written only on the right answer.
- **s07 aim.**
  - The grip ring is inside the figure and the readouts are large.
  - At rest during the ask (my measurement 2.5 s after the card opens), the prism and graph are whole at every size:
    - at 360, the "check:" line has glided fully out above the board (360 `35` caught it mid-glide);
    - at 360 and 1280, the "graph: one dot…" line sits under the card, which is fine because it was read before the ask.
  - The card's slide-away after the ok (390 `29`, 1280 `29`, readouts clipped) is a transition.
- **s08 exam sheet and end.**
  - The three rows come in order with ✓ ½, ✓ ½ and ✓ 1, and row 3 fits at 360 (360 `41`).
  - The end card reads "You didn't stop at 45°!" and shows Sir's words.

### Answers visible before their ask

- **s04.** Only the question text, which the sort needs. The highlight on "the angle of deviation" comes after the answer.
- **s05.** "δ = i + e − A" appears only on the right answer.
- **s06.** No δ = 30° anywhere before the tiles.
  - The only earlier "30°" is s03's "i = 30°: δ = 33.6°", an angle of incidence.
  - "check: is δ = 30°…" comes only in s07.
- **s07.** The live ray starts at 30°, and nothing turns green before the finishing release (fix 2).

### Jumps, cut-offs, language, subtitles, icons

- **Jumps.** `sizeChanges` is empty, and the board only grows and glides, except for A. Frames caught mid-glide are not defects:
  - the "Earlier boards" pill over an old heading (390 `06`, `22`; 360 `32`);
  - a card sliding in or out (390 `14`, `17`; 360 `24`, `26`);
  - the Sir bar fading back in (390 `22`).
- **Cut-offs.** None at rest, apart from the agreed s07 apex cut at 1280 and 360 (fix 1) and the optional notes below.
- **Language.** There is no Devanagari on any screen. The `.dev` voice text in `lesson.json` is never read by the player. The board, cards, chips, bet buttons, readouts and graph labels are English, and the subtitles and bubbles are Sir's roman Hinglish.
- **Subtitles.** They use the UI font (`.ct`, Outfit) at every size, not the handwriting font.
- **Card icons.** The keyboard, mic and pause icons in the tiles card, and the lone pause in the sort, mcq and aim cards, are clean at 390 and 360. At 1280 they look the same in the screenshots.

### Fixes

1. **[player, `engine.js` `setBoard()` / `carryFig()`] Carry a figure that the next board shows at 0 s (A).**
   - When `r0` is set and the new board's figure wrapper is still hidden (`.figw.hc` holding `[data-fig]`), reveal it before `carryFig` measures it: remove `hc` and add `on`, as `show()` would. The 0-second cue then finds it already shown.
   - Hide the fading board's figure only if `carryFig` actually returned true. If the carry ever fails, the old figure then fades out where it was instead of blinking.
   - There is no clean lesson-side workaround: the `at: 0` fig item is how a section declares its figure.
   - Re-test, then look at frame 03 at each size: the prism should be pinned at the top or gliding, never missing or faint.

### Optional polish (not blocking)

2. **[player] Aim: a release that reads the same δ as the goal is ignored with no response.**
   - At 43° and 47° the readout already shows δ = 30.0°, the same as at 45° (δ = 30.04°), but the goal tolerance is 1.5°. A student who lets go at 47° gets no answer until the 15-second idle hint plays.
   - Either accept a release whose δ matches the minimum to one decimal and snap to 45°, or speak a short nudge on any release off the goal.
3. **[player] Carried from round 5, still open.**
   - The header loses the step count at 360 and 1280 ("Equilateral prism · Step ...", "Three exam lines · Ste...").
   - The aim label still says "Drag the ray's tail both ways" after the goal.
   - The readouts mix 45° with 45.0°.
   - The grip appears only when the card opens, so "Yahan ray ki tail pakad ke…" (390 `23`) points at nothing.
   - The tall sort card hides the top of the question card (360 `12`, 1280 `09`).
4. **[player] 390 `11`.** While the sort praise plays, the "3 SOLVE" heading stays half cut under the "Earlier boards" pill. `edgeSnap` could hide it fully when the board cannot scroll further.
5. **[lesson] Carried from round 3.** Change the `fig_prism.py` viewBox to `0 12 400 206` so the s01–s03 labels grow (the "A = 60°" label is about 10 px at 360 and 1280).

Screen verdict: FIX

1. [player] At s02 → s03 the prism is not carried. `carryFig()` measures the new figure while its `.figw.hc` wrapper is still hidden (the s03 fig is cued at 0 s), so it gets a 0×0 box and returns false, but the fading board's copy has already been hidden. The prism blinks out, then fades back in about 60 px lower over the fading "IN SYMBOLS" lines (all three sizes; test frame 03 at each size). Fix in `setBoard()`: reveal the new figure wrapper (`hc` → `on`) before `carryFig` measures it, and hide the fading board's figure only when the carry succeeds. I confirmed in a scratch copy that the prism then glides from y 69 to y 131 with no blink.
