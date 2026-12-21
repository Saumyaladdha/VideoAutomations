## Screen review, round 5

Reviewer: `screen-reviewer`, a fresh agent that did not build this lesson. Build: `index.html` 14:08 (after the player changes at 14:05–14:06). Tests: 390×844 at 14:09, 360×640-wrong at 14:11, 1280×720 at 14:12.

### What I looked at

- **Contact sheets, every one:** `test/390x844/sheet0–2`, `test/360x640-wrong/sheet0–3`, `test/1280x720/sheet0–2`.
- **Single screenshots:**
  - 390: `20_ask-s06`, `24_3-0-s07`, `26_ask-s07`, `27_after-s07`, `28_3-0-s07-ok`, `29_3-0-ask`;
  - 360: `37_after-s07`, `41_4-0-end`;
  - 1280: `02_0-0-s01`, `09_ask-s04`, `20_ask-s06`, `27_after-s07`, `28_3-0-s07-ok`, `29_3-0-ask`, `30_4-0-s08`.
- **My own captures** (headless Chrome, scratchpad only, no lesson file touched):
  - s07 from the aim to s08 at all three sizes, logging the board's scroll and the prism's position every ~0.4 s;
  - a drag of the live ray from 30° to 45°, stopped without letting go (390).
- **`report.json`, all three runs:** finished, no errors, no overflow, no hidden lines, no size changes. Every ask was found. The 360 run answered the sort, the mcq+bet and the tiles wrongly first.
- **Player code**, to explain what I saw: `asks.js` (`ASKX.aim`, `przSVG`, `przGraph`, `przScale`), `engine.js` (`ensure`, `edgeSnap`), `player.css` (`.cf`, `.ct`, `capin`).

### Round-4 fixes

1. **Card footer icons: fixed ✓**
   - The keyboard, the mic and the pause icons in the s06 tiles card are clean at every size (390 `19–21`, 360 `26–31`, 1280 `19–21`).
   - The pause icon in the sort, bet and aim cards has no cyan dashes (390 `09`, `15`, `26`; 1280 `09`, `26`).
   - In the code, the circuit now uses `cirw` / `cirf`, and `.cf` styles only the card footer.
2. **δ graph axis fitted to this prism ✓**
   - `przScale` takes δ over the aim's range of 28–75°, giving an axis of 29–41° (this prism's δ runs 30.0–39.3°).
   - The fall from 33.6° to 30° is now about 21 CSS px at 390, where it was about 10. It is legible at every size (390 `27`, 360 `37`, 1280 `27`).
3. **Aim finishes only after both sides of 45° ✓**
   - In every run, the dots fall from i ≈ 28°, turn green at 44–46° and rise again to about 57°. The U is on screen when Sir says "dono taraf deviation increase hota hai" (390 `27`, 360 `37`, 1280 `27`).
   - The code finishes only on release within 1.5° of 45°, and only once there are dots at ≤ 42° and ≥ 48°.
   - One gap is left: the green shows during the drag (fix 2).
4. **Parts renamed ✓**
   - The headings read "1 EQUILATERAL PRISM" (390 `00–03`) and "5 THREE EXAM LINES" (390 `30–31`, 360 `40`, 1280 `30`).
   - The header shows "Equilateral prism · Step 1/5" and "Three exam lines · Step 5/5" at 390.
   - At 360 and 1280 the longer names push the step count into an ellipsis: "Equilateral prism · Step ..." (360 `00–03`, 1280 `02`) and "Three exam lines · Ste..." (360 `39–40`, 1280 `30`). See optional polish 3.

### New problems

**A. s07 at 1280×720: the live prism and its graph glide fully off the board while Sir talks about them** (1280 `28` → `29`, and my capture)
- **When.** On "ok:2.4" the board starts writing the second green line, "then the ray inside is parallel to the base".
- **What happens.** The view glides down by 295 px (board scroll 123 → 418). The prism moves from y 43–265 to y −252 to −30, above the board's top at y 68, and the δ graph goes with it.
- **What is left.** For the whole sentence "Aur tab andar wali ray base ke parallel chalti hai" and until s08 starts, the board shows only three text lines over about 275 CSS px of empty board. The green inside ray that Sir is describing cannot be seen, and neither can the U.
- **The test frame.** The test's `29_3-0-ask` caught this mid-glide, with the graph half in view. My capture shows where it ends: no prism and no graph.
- **Other sizes.**
  - At 390 the prism stays whole (scroll 0 → 90).
  - At 360 the prism's top is cut, but the green inside ray, the graph and both green lines stay in view.
- **Likely cause.** In `engine.js`, `ensure()` → `edgeSnap()` sees the aim block (prism and graph) cut by the top edge. It cannot show it whole, so it takes the "move it fully out of sight" branch.
- **Why it matters.** It hides the very figure the sentence is about, at a tested size.

**B. s07 aim: the answer turns green during the drag, before the student has explored or let go** (my capture, 390)
- **What happens.** With the ray dragged from 30° to 45° and not released, and no dot yet past 45°:
  - the inside ray is already green (`przSVG`: `done` is true for any i within 1.5° of 45°);
  - the dots at 44–45° are green (`przGraph` marks `min` for any dot near the goal).
- **Why it matters.** The student can simply stop where things turn green, without reading the lowest dot. That defeats "the minimum is found, not told", and fix 1 of round 4 was meant to prevent exactly that.
- **The tests do not show it.** They drag in one go and screenshot after the goal.

### Every other screen

- **s01–s03.** These are as in round 4.
  - The question is marked with underlines and highlights, and the card does not reflow.
  - "In symbols" has two light lines.
  - The δ marking at i = 30° and the green line "i = e ⇒ minimum deviation" are there.
  - Nothing is crowded at any size.
- **s04 sort.**
  - The chips fit on two rows. Both boxes are above the pause.
  - At 360, a wrong placement sends the chip back, and the hint ends "phir socho" (360 `10–11`).
  - The decoy is struck, and the red line "to find: only δ (45° is i, not δ)" is written after the answer.
  - The top of the question card still sits under the board edge while the card is open (360 `12`, 1280 `09`). This is optional polish, carried from round 4.
- **s05 mcq + bet.**
  - Options fit one line at 360.
  - At 360, sure-and-wrong plays the short sure line ("Itne sure the…"), then the option's own nudge ("Isme prism ka angle A aaya hi nahi"), then "Phir socho" (360 `19–21`).
  - "δ = i + e − A" is written only after the right answer.
- **s06 tiles.**
  - The tiles are 30°, 90° and 150°, and the footer is clean.
  - At 360 the wrong 90° is faded and its nudge is in red (360 `28–29`).
  - "δ = 30°" is written in green only on ok.
- **s07, apart from A and B.**
  - The grip ring is fully inside the figure, and the readouts are large.
  - At 360 the board glides so that the prism and graph sit above the card, with the "i →" label about 8 px clear.
  - The card's slide-away after the ok (390 `29`, 1280 `29`, readouts clipped) is a transition, not a defect.
- **s08 exam sheet and end.**
  - The rows come in order, each with its marks. Row 3 fits at 360 (360 `41`).
  - The end card shows "You didn't stop at 45°!" and Sir's words.
  - At 360, the end text starts under the exam sheet, then glides to the top (360 `41` → `42`). This is a glide, not a jump.

### Answers visible before their ask

- **s04.** Only the question text, which a sort needs. The highlight on "the angle of deviation" comes after the answer.
- **s05.** "δ = i + e − A" appears only on "ans".
- **s06.** No 30° (as a deviation) appears anywhere before the tiles.
  - The only earlier 30 is s03's "i = 30°: δ = 33.6°", an angle of incidence on an earlier page.
  - The static figure's "i = 45°" / "e = 45°" labels are never shown.
  - "check: is δ = 30°…" comes only in s07, after the tiles.
- **s07.** The live ray starts at 30°, not 45°, but the green cue during the drag gives the answer away (B).

### Jumps, cut-offs, language, subtitles

- **Jumps.** `sizeChanges` is empty, and the board only grows and glides. Frames caught mid-glide are not defects:
  - the "Earlier boards" pill over the old heading (390 `22`, 360 `32`, 360 `41`);
  - the old card sliding out (360 `32`).
- **Cut-offs.** None, apart from A and the optional top-edge notes.
- **Language.** There is no Devanagari anywhere. The board, cards, chips, bet buttons, readouts and graph labels are English. The subtitles and praise bubbles are Sir's roman Hinglish.
- **Subtitles.** They are in the normal UI font (`.ct` inherits `--ui`), not the handwriting font, at every size.
  - A few frames show a subtitle in light grey (390 `24`, 360 `01`, `33`). That is the 0.28 s `capin` fade-in caught at 3×, not a style.

### Fixes

1. **[player, `engine.js` `ensure()` / `edgeSnap()`] Keep the live aim figure on screen at 1280×720 while its ok lines are written (A).**
   - The block holding the scene's live figure (the `.prz` prism and graph) should never be moved fully out of sight. When the newest line does not fit, cut its top instead, as already happens at 360.
   - **Lesson fallback** if the player is not changed: in s07, drop the board item at "ok:2.4" ("then the ray inside is parallel to the base"). The green inside ray in the figure already shows it. With one green line the 1280 view stays at scroll 123: the prism's apex is cut by about 25 px, but the inside ray and the U stay in view.
   - Then re-test 1280×720 and look at the frame after "ok:2.4".
2. **[player, `asks.js` `ASKX.aim`] Show the green only after the goal is reached (B).**
   - In `draw()`, pass `goal` to `przSVG` and `przGraph` only once `reached` is true (for example, `const g = reached ? goal : null`). Then the inside ray and the dots stay blue during the drag and turn green on the finishing release.
   - The test and video frames after the goal look the same as now.

### Optional polish (not blocking)

3. **[player] The header meta line loses the step count at 360 and 1280** with the new part names ("Equilateral prism · Step ...", "Three exam lines · Ste..."). Keep "Step n/5" in its own non-shrinking span and truncate the part name instead.
4. **[player] Carried from round 4.**
   - After the goal, the aim label still says "Drag the ray's tail both ways" (390 `27–29`).
   - The readouts mix "45°" with "45.0°".
   - The grip appears only when the card opens, so s07's "Yahan ray ki tail pakad ke…" (sentence 2, 390 `23`) still points at nothing. The grip could fade in on that sentence.
5. **[player] Carried from round 4.** The tall sort card hides the top of the question card (360 `12`, 1280 `09`). Use a smaller card basis for four short chips.
6. **[lesson] Carried from round 3.** Change the `fig_prism.py` viewBox to `0 12 400 206` so the s01–s03 labels grow (the "A = 60°" label is about 10 px at 360 and 1280).

Screen verdict: FIX

1. [player] At 1280×720 in s07, `ensure()`/`edgeSnap()` glides the live prism and its δ graph fully off the board when "then the ray inside is parallel to the base" is written (ok:2.4). Sir's last sentence about the inside ray plays over an empty board. Keep the live `.prz` block on screen (cut its top rather than hide it); or, as a lesson fallback, drop that board line.
2. [player] Aim: the inside ray and the dots near 45° turn green during the drag, before the release and before the far side is explored, so the answer is shown before the student finds it. Pass `goal` to `przSVG`/`przGraph` only after `reached`.
