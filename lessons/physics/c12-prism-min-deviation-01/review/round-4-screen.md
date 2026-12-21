## Screen review, round 4

Reviewer: `screen-reviewer`, a fresh agent that did not build this lesson. Build: `index.html` 13:44, tests 13:45–13:48 (after the voice for the signature-interaction changes).

### What I looked at

- **Contact sheets, every one:** `test/390x844/sheet0–2`, `test/360x640-wrong/sheet0–3`, `test/1280x720/sheet0–2`.
- **Single screenshots:** 390 `03_0-1-ask`, `20_ask-s06`, `24_3-0-s07`, `26_ask-s07`, `27_after-s07`, `28_3-0-s07-ok`; 360 `10_after-s04`, `12_ask-s04`, `13_after-s04`, `34_3-0-ask`, `35_ask-s07`, `36_after-s07`, `37_3-0-s07-ok`, `38_4-0-s08`; 1280 `03_1-0-s03`, `09_ask-s04`, `11_2-0-s04-ok`, `26_ask-s07`, `28_3-0-s07-ok`.
- **My own captures** (headless Chrome, scratchpad only, no lesson file touched), because the tests never show them:
  - the s05 bet row at all three sizes: wrong pick, then "Think so", then the right pick and "Guessing";
  - s02 "In symbols" at 1280×720 and 360×640 (the 1280 test caught only the page change).
- **Player code**, to explain what I saw: `asks.js` (sort, bet, aim, prism graph), `engine.js` (card footer), `player.css`.
- **`report.json`, all three runs:** finished, no errors, no overflow, no hidden lines, no size changes. Every ask was found. The 360 run answered sort, mcq+bet and tiles wrongly first. The aim has no wrong plan.

### Earlier rounds

- Round-3 optional fix 1 has landed. The s01 mark on "3/4 of the angle of the prism" is now an underline, and the question card no longer reflows (360 `01`→`02_0-0-s01`).
- Round-3 optional fix 2 (`fig_prism.py` viewBox `0 12 400 206`) was not done. The s01/s03 labels are still about 10 px at 360. This is still optional.
- The round-3 player notes have landed:
  - the end card shows Sir's words;
  - no catch strike stays on the question (s04 is now a sort).

### The new screens

**s02 "In symbols"** (390 `03_0-1-ask`, my 1280 and 360 captures)
- The figure stays at the top. Under the "IN SYMBOLS" heading are two lines: "A = 60° (equilateral)" and "i = e = ¾ A".
- Nothing is crowded, and nothing sits under the subtitles at any size.
- There is no "Given" label and no "to find", so nothing gives away the s04 sort.

**s04 sort**
- **The card at 360 px** (360 `12_ask-s04`, `10_after-s04`, `13_after-s04`):
  - the four chips sit on two rows with no wrap;
  - both boxes are fully above the pause bar;
  - when every chip is placed, the Given box holds three chips and the To find box one, with room to spare;
  - the question text, "i = ¾ × 60° = 45°" and the "Answer: 45°" decoy all stay visible above the card.
- **Wrong placement** (360 `10`): the chip goes back to the pool and the hint shows in red. The card does not change size.
- **After the right answer:**
  - the decoy is struck;
  - "the angle of deviation" is highlighted only now, on "ok:1.75";
  - the red line "to find: only δ (45° is i, not δ)" is written above the card at every size (360 `14`, 390 `11`, 1280 `11`).
- **Small cut at the top edge.** At 360 the "PRACTICE QUESTION · 2 MARKS" tag, and at 1280×720 the first question line ("A ray of light passes through an"), sit half under the board's top edge while the tall card is open (360 `12_ask-s04`, 1280 `09_ask-s04`). The words the student sorts are all visible. Optional polish 4.

**s05 bet row** (my captures)
- **When it appears.** The row appears only after an option is tapped. The label changes from "Choose an answer" to "How sure are you?". The picked option turns light blue.
- **The three buttons.** "Sure / Think so / Guessing" fit one line each at 360. They sit in room the card already keeps, so the card does not grow and nothing jumps.
- **After "Think so" on δ = i + e.** That option turns red with its own nudge ("Kya prism ka angle deviation par asar nahi daalega?"), and the row goes away.
- **After the right answer.** "δ = i + e − A" turns green, and the board writes "δ = i + e − A" only then (390 `16`, 360 `22`).
- **Fine at every size.**

**s07 aim: the live prism** (390 `24–28`, 360 `31–38`, 1280 `22–28`)
- **The grip:**
  - it is visible as soon as the card opens: a cyan ring at the ray's tail, fully inside the figure at every size (390 `26`, 360 `35`, 1280 `26`);
  - I checked the code's tail limits for i = 28…75°: the ring stays inside the 340×236 viewBox (x ≥ 3, y ≤ 233).
- **Rays and normals.** Both normals are dashed, square to their faces, and cross the face at the entry and exit points.
  - At i = 30° the ray comes in level and bends down twice.
  - At 45° the ray inside is level with the base and turns green, and e = 45° is symmetric.
  - These match the readouts (30° / 63.6° / 33.6° and 45° / 45.0° / 30.0°).
- **The readouts** are in the card, large and clear at every size.
- **At 360 the board glides when the card opens.** It moves so the prism and graph sit just above the card. The "i →" label clears the card top by about 8 px (360 `34`→`35`). This is a glide, not a jump.
- **The graph is legible but does not show a minimum.** This is fix 2 below.
- **Top edge at 360 after the answer.** While the two green lines are written, the prism apex and "60°" glide under the top edge (360 `37`, `38`). The ray inside, the normals and the graph stay in view. This is acceptable, like the round-3 CHECK heading.

### Every other screen

- **s01 and s03.** These are as in round 3 and correct. The δ marking at i = 30° and the "i = e ⇒ minimum deviation" line are in green.
- **s05 and s06.** These are light pages of at most 6 short lines. Every option and tile fits one line at 360.
- **s06 tiles, card footer.** The footer icons are broken. This is fix 1 below.
- **s08 exam sheet and end.** These are as in round 3: rows in order, each with its marks. The end card shows "You didn't stop at 45°!" and Sir's words.
  - Row 3 is half-written in the sheets. That is only the known 3× pen-speed effect of `test.js`.

### Answers visible before their ask

None.
- **s04.** "angle of deviation" appears only in the question text, which a sort needs. The highlight on it comes after the answer.
- **s05.** "δ = i + e − A" is written only on "ans".
- **s06.** 30° appears nowhere before the tiles.
  - The only earlier "30" is s03's "i = 30°: δ = 33.6°", an angle of incidence, and it sits on an earlier page.
  - The static figure's "i = 45°" and "e = 45°" labels are never shown now.
  - The substitution and "δ = 30°" come only on "ans" and "ok".
- **s07.** The live ray starts at 30°, not at 45°. "i = e = 45°" is on an earlier page.

### Jumps, cut-offs, Devanagari

- **Jumps and size changes.** None: `sizeChanges` is empty, and the board only grows and glides.
- **Frames caught mid-glide.** These are not defects:
  - the "Earlier boards" pill over the old heading (390 `22_3-0-s07`, 360 `31_3-0-s07`);
  - the page change (1280 `03_1-0-s03`);
  - cards sliding away (390 `17_2-2-s06`, 360 `23_2-2-s06`).
- **Cut-offs.** Nothing is cut off under the card or the subtitles, apart from the top-edge notes above.
- **Language.** There is no Devanagari anywhere. The board, cards, chips, bet buttons, readouts and graph labels are English. The subtitles and praise bubbles are Sir's roman Hinglish, as the rules allow.

### Fixes

1. **[shared player fix, `pipeline/player/`] The card footer icons are broken in every card (blocking).**
   - **What is wrong.** The circuit's "current flow" rule `.cf{fill:none;stroke:#26C6DA;stroke-width:2.4;stroke-dasharray:3 13;…}` (`player.css` line 1004) uses the same class as the card footer (`engine.js` ~line 308: `elCf.className = "cf"`).
   - **Why it breaks the icons.** Stroke and dash are inherited, so the footer's icons pick them up.
     - In the s06 tiles card, the keyboard and mic buttons show as scattered dashes: 390 `19/20/21`, 360 `25–30`, 1280 `19–21`.
     - The pause icon in every card gets cyan dashed tips: sort, bet, aim and tiles.
   - **Checked in Chrome.** The computed `stroke-dasharray` of the footer and of the mic's rect is "3px, 13px".
   - **Scope.** This came with the new circuit styles, so it hits every lesson.
   - **Fix:**
     - rename the circuit class: `class="cf"` → `class="cirf"` in `cirSVG` (`asks.js` ~line 37), and `.cf` / `@keyframes cfl` → `.cirf` in `player.css` lines 1004–1005;
     - or scope the rule as `.cirs .cf{…}`.
   - Then rebuild and re-test.
2. **[shared player fix, `pipeline/player/asks.js`] The aim's graph never shows that 30° is the smallest δ (390 `27_after-s07`, 360 `36_after-s07`, 1280 `27_after-s07`).**
   - **(a) The ask ends the moment the ray comes within 1.5° of 45°** (`ASKX.aim` → `draw`).
     - Any drag from the start at 30° reaches 44° first and stops, so the student never sees δ rise again past 45°.
     - The graph shows only a falling row of dots ending in a green dot, but the board then writes "smallest δ = 30° when i = e = 45° ✓".
     - The hint ("dots kahan sabse neeche aate hain") cannot work either.
   - **(b) The y-scale is fixed at δ 28–54°** (`przGraph`: `Y = 80 − (v − 28)/26·72`).
     - This prism's δ over 28–75° is only 30.0–39.3°, so the whole curve sits in the bottom third.
     - The fall from 33.6° to 30° is about 10 CSS px at 390 and 9 px at 360.
   - **Fix:**
     - scale Y to this prism's δ over `A.range` (min − 1 … max + 1);
     - on reaching the goal, quickly plot the rest of the range (faint dots), so the U and its green lowest dot are on screen when Sir says "sabse kam";
     - better still, count the goal only on release (`pointerup`) within the tolerance, and colour the dot and the inside ray green only after that, so passing through 45° is not the answer.
   - **No lesson change is needed.**

### Optional polish (not blocking)

3. **[shared player] The aim card after the goal.**
   - The label still says "Drag the ray's tail" though dragging is off. Set it to "" or "i = e: smallest δ".
   - The readouts mix "45°" with "45.0°" and "30.0°". Give i one decimal as well, or drop it from e and δ when they are whole.
   - The grip shows only when the card opens, so Sir's "ray ki tail pakad ke…" (s07 sentence 2, 390 `23/24_3-0-s07`) has nothing to point at. The grip could fade in on that sentence.
4. **[shared player] The tall sort card.**
   - At 1280×720 (`09_ask-s04`) and 360 (`12_ask-s04`), the top of the question card sits under the board edge.
   - The "l" card size (`.frame.asking[data-sz="l"] .low`) keeps about 55 CSS px empty below the boxes. For four short chips, a smaller basis (or the default size) would let the whole question show.
5. **[lesson] Round-3 polish 2, still open.** Change the `fig_prism.py` viewBox to `0 12 400 206` so the s01/s03 labels grow about 15% at 360.

### Notes for the orchestrator (content, not screen)

- **A "Sure" bet replaces the option's own nudge.** On a wrong option, "Sure" plays `s05_sure` instead of that option's nudge (`asks.js` line 207). So a student sure of "δ = i + e" hears the generic "Itne sure the… ray ke dono bends yaad karo", never "Isme prism ka angle A aaya hi nahi". This is worth a look by the content reviewer.

Screen verdict: FIX

1. [shared player fix] Rename the circuit "current flow" class `.cf` (`player.css` 1004–1005, `asks.js` `cirSVG`) so it no longer styles the card footer `.cf`. The keyboard and mic icons are broken in the s06 tiles card, and every card's pause icon has cyan dashes.
2. [shared player fix] Make the aim's δ graph show the minimum:
   - fit the y-scale to the prism's δ range;
   - after the goal, plot the rest of the range so the U shows;
   - preferably count the goal only on release, with the green shown only after.
