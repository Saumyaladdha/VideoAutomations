# Round 6 · screen review · c10-electricity-parallel-01

Reviewer: screen-reviewer (fresh; did not build the lesson).

How I looked:
- I opened all 13 contact sheets: 390x844 sheet0–3, 360x640-wrong sheet0–4, 1280x720 sheet0–3. The desktop sheets are too small to read, so I cropped every 1280 screenshot to the player and made my own sheets of them.
- I replayed the built lesson in headless Chrome at 390x844, 1280x720 and 360x640 (RATE 3, as test.js sets it). I recorded every painted frame with the Chrome screencast and kept one every ~60 ms. I also logged each animation frame: the scene, the scroll position, the fading old board ("ghost") and the figure's position on screen. I recorded three changes: s02→s03, s04→s05 and s07→s08.
- To find out why the figure is not carried, I wrapped `carryFig` in the page and logged what it measures. I then tried the fix below on the running page (in memory only). All scripts and frames are in my scratch folder. No lesson or player file was changed.

## Runs

| Run | Sheets | Screens | Finished | Errors | Overflow | Hidden | Size changes |
|---|---|---|---|---|---|---|---|
| 390x844 (right answers) | sheet0–3 | 45 | yes | 0 | 0 | 0 | 0 |
| 360x640-wrong (wrong answer first) | sheet0–4 | 59 | yes | 0 | 0 | 0 | 0 |
| 1280x720 (desktop) | sheet0–3 | 44 | yes | 0 | 0 | 0 | 0 |

- The build is newer than engine.js (15:56 against 15:47), and the build has the round-5 change.
- All three runs are newer than the build (15:57–16:02).

## Round-5 fix: did it land?

**(a) The fading board is placed where the view was: landed.**
- When s07 changes to s08, the ghost's top is at −168 px at 390, −165 at 1280 and −160 at 360. That is the old scroll position, not the top of the old board.
- The Riya/Aman boxes and "R = 2 Ω (< 4 Ω ✓)" stay where they were while they fade (1280 `22` → `23`). The old board no longer jumps back to its top.

**(b) No blank box over the figure: not fixed. The figure still leaves the screen, and the change now shows something new and wrong.**
- Hiding the ghost's `.figw` removed the blank box. But that wrapper was also covering the 1/R working that had scrolled under the pinned figure, and now that working shows.
- The real cause is older: **the figure is never carried, in this lesson or any other.**
  - runtime.js:29 writes every figure as `<div class="figw hc">`, and `.hc{display:none!important}` (player.css:531).
  - setBoard (engine.js:286–288) calls `carryFig(r0)` straight after it writes the new board, before the figure's cue has shown it.
  - So the new svg measures 0×0. My probe at s03 and at s08 logged `r1 = {0,0,0,0}` and `carryFig → false`.
  - With `carried` false, the whole new board fades in (`.bfit.in`, 0.45 s), while the ghost's figure is hidden. For a moment there is no figure on screen.

## What the student sees now

### 1. s07 → s08 (Solve (a) → Solve (b)), all sizes: about 0.25 s of jumble

- About 30–250 ms after the change:
  - the pinned figure disappears from the top;
  - the old working that was under it comes back in its place: "1/R = 1/4 + 1/6 + 1/12", "= 3/12 + 2/12 + 1/12" and "1/R = 6/12 = 1/2";
  - the new figure fades in about 60–70 px lower, over the ghost's "RIYA VS AMAN" and "1/R = 1/2";
  - the "Earlier boards" tab sits on top of the working.
- Then everything settles on the Solve (b) board.
- Where the figure is before and after (css px from the top):

  | Size | Before the change | New figure fades in at |
  |---|---|---|
  | 390 | 69–222 | 141–294 |
  | 1280 | 72–205 | 132–265 |
  | 360 | 60–178 | 117–235 |

- **The 1280 test caught it: `23_3-0-s08`.** The header already says "Solve (b)", the working is at the top, and a faint circuit sits across "RIYA VS AMAN".
- In my replays: 390 frames at 56–190 ms, 1280 at 31–164 ms, 360 at 47–247 ms.
- At 360, just before this change, the card closes and the board glides back down. For under 0.1 s, "RIYA VS AMAN" sits half under the figure (360 `32_2-2-ask`). This is unchanged from round 5, and fix 1 does not touch it.

### 2. s02 → s03 (Read → Think), all sizes: the figure vanishes

- At 15 ms and 82 ms after the change, the fading question card and the Given/Asked boxes are on screen with **empty space where the figure was**. The ghost hides its figure, and the new one has not appeared yet.
- From about 150 ms, the new figure fades in 164 px higher (from 305–458 to 141–294 at 390), behind the fading question card.
- The tests caught it at all three sizes: 390 `03_1-0-s03`, 360 `03_1-0-s03` and 1280 `03_1-0-s03`. In each, the figure is missing under the card; at 1280 a faint circuit shows through the card text.

### 3. s04 → s05 (Think → Solve (a)): the figure flickers

- This is a third change with the same figure. Round 5 did not list it.
- The figure stays in the same place (131–284 at 390) but goes pale and comes back, from about 60 to 200 ms after the change.
- It is mild, but it breaks "the figure never leaves".

## The fix, tried on the running page

I patched `setBoard` in memory with three small changes and replayed all three changes:

1. **Show the carried figure before measuring it.**
   - Right after `elBin.innerHTML = sectionHead() + html;` (engine.js:286), and only when `r0` is set: walk up from the new `[data-fig]` to `elBin`.
   - On every ancestor that has class `hc` or `h`, remove those classes and add `on`.
   - Walk all the way up. The nearest `.figw, .tank` match is the inner `.tank`; the `hc` is on the outer `.figw`.
   - When the figure's cue fires later, it does nothing: kit.js:26 skips elements that are already `on`.
2. **The ghost hides only the figure itself**: `g.querySelectorAll("[data-fig]")` at engine.js:283, not `.figw`.
   - Its sticky wrapper then keeps covering the working under it, as it did on screen.
   - Safer still: do this hiding after `carried` is known, and only if `carried` is true.
3. **While the figure is carried (420 ms), make the live `.figw` background transparent.** Then its opaque box does not blank the ghost's lines.
   - Without this, at s02→s03 the question card's text vanished at once and left an empty card outline.
   - At s07→s08, "1/R = 1/2" was half covered for 0.2 s.

**Result with all three changes:**
- s07→s08: at the moment of the change the figure is exactly where it was (390: 69–222). It glides 62 px down into its place under "4 SOLVE (B)" (131–284). The same happens at 1280 (72–205 → 132–265) and at 360 (60–178 → 117–235).
- s02→s03: the figure glides up from under the question card (305–458 → 131–284) over the fading card.
- s04→s05: the figure does not move or flicker.
- In none of these does the old working come back, a blank box appear, or the figure vanish.
- The only overlap left is the old lines fading under the moving figure for about 0.3 s. That reads as the figure moving across the board, which is fine.

## Fresh look: every screen

- **Nothing cut off or overlapping on any resting screen.**
  - The s07 part fits under the pinned figure at all sizes.
  - The s09 circuit labels are clear of the boxes.
  - The s10 sheet title is whole.
  - The end board is clean.
- **Frames caught mid-glide or mid-slide** are motion, not faults:
  - 390 `24`, `26`, `37`;
  - 360 `15`, `32`, `34`, `43`, `48`, `57`;
  - 1280 `36`, `42`.
- **No answer before its ask.**
  - s04: "1.5 A" appears only after the tap.
  - s06: only 1/4 + 1/6 + 1/12 is on the board before "1/R = ?".
  - s07: "R = 2 Ω (< 4 Ω ✓)" appears only in the praise.
  - s08: the figure shows "I = ?" and the board stops at "V = 6 V, R = 2 Ω".
  - s09: the circuit starts in series at 0.27 A.
  - s10: the line cards are shuffled (3, 1, 4, 2).
- **No card covers what it asks about.** The figure stays visible above the s04 card, and the circuit stays visible above the s09 card.
- **English only on screen.** The board, cards, options, exam sheet and end card are English. Sir's bubbles are romanised. No Devanagari anywhere.
- **No option wraps badly at 360:**
  - the fraction tiles;
  - "1/3 A";
  - "Riya / Aman / Neither";
  - the "4 Ω / side by side" cards.
- **Card icons are drawn correctly:**
  - keyboard, mic and pause on the pick, tiles, two and mcq cards;
  - pause only on the circuit and order cards;
  - restart, pause, forward, CC and volume on the player bar;
  - on the end card: "Lesson complete" with its check mark, "Back to the question →" and "↻ Watch the lesson again".
- **The figure never changes size** in any run.
- **Unchanged small items (known, not blocking):**
  - the 360 three-line s06 nudge touches its bubble (`18_2-1-ask`);
  - the "Earlier boards" tab crosses the sheet for about 0.2 s as the board slides into the end (390 `43`, 360 `57`, 1280 `42`);
  - the s10 sheet's top border sits a few px under the top edge while the card is up.

## Verdict

Screen verdict: FIX

The lesson itself needs no change. Round-5 fix (a) landed. Fix (b) did not stop the figure leaving the screen: the figure was never carried, because it is measured while still hidden. The s07→s08 change now shows the old working in the figure's place, and the 1280 test screenshot `23_3-0-s08` shows it.

1. **[player] Carry the figure for real** (pipeline/player/engine.js, `setBoard`), as tried above:
   - (a) When `r0` is set, show the new board's figure block before `carryFig` measures it. Remove `hc`/`h` and add `on` on every ancestor of `[data-fig]` up to `elBin`.
   - (b) In the ghost, hide only `[data-fig]`, and only when `carried` is true; keep its `.figw`.
   - (c) For the 420 ms of the carry, give the live `.figw`/`.tank` a transparent background.
   - Check s02→s03, s04→s05 and s07→s08 at 360, 390 and 1280: the figure must stay on screen and glide, with no blank box and none of the Solve (a) working reappearing.
   - The player is shared, so re-run the tests of every built lesson. If this is deferred, add it to pipeline/KNOWN-ISSUES.md: every lesson whose figure is carried shows this blink.
