# Review: c12-chem-carbonyl-01

Round 1 reports: review/round-1-examiner.md (PASS, 0 fixes), review/round-1-content.md (FIX, 5 fixes), review/round-1-screen.md (FIX, 2 fixes).

## Changes made (round 1)

Edits are in `make_lesson.py` (which writes `lesson.json`), `fig_r1.sh`, `fig_r2.sh`, `fig_r3.sh` and the new lesson-local `fig_post.py`. Nothing in `pipeline/` or `subjects/` was touched.

### Content fixes
1. **s03: CHI_3 atom count and the CH_3I nudge (Blocking).** Done, with one change to the reviewer's wording.
   - say[1] is now "CH_3 ke teeno hydrogen atoms pehle iodine se replace hote hain, phir wo carbon ring wale part se alag ho jaata hai." (`dev` and `en` match.)
   - Praise say[1] is now "Teen iodine atoms wala wo carbon ring se alag hote hi ek hydrogen le leta hai: CHI_3, yaani iodoform, …".
   - CH_3I nudge say[0] is now "CH_3I me us carbon par sirf ek iodine atom hai, aur teeno hydrogen atoms waise hi bache hain."
   - Wording change: nudge say[1] reads "Maine bataya tha, …" instead of "Sir ne bataya tha, …", because Sir is the one speaking. It still ends "phir socho." and does not name CHI_3.
   - The board line `CH_3 : all 3 H → I, then it leaves the ring` is a `write` (blue, `sm`, no mark) at 1.45. It is not a `status`: a status is the line under a figure (schema.md), and section 1 has no figure. I tried it as a status first, and it did not appear on screen (390 test, s03). As a write it shows at 1.45, sits between the A and B lines as working, and carries no mark. Line 2 (`B = CHI_3 (Iodoform)`) stays at ok:1.85.
2. **s06: 3I_2 said but not written (Important).** Done. The status now reads `3I_2 + ?NaOH → C_6H_5COONa + CHI_3 + 3NaI`. Its `at` moved from 1.55 to 1.7, so it appears as Sir reaches "isliye 3I_2 chahiye". 4 is still not shown before the ask. The green `Na : 1 + 3 = 4, so 4NaOH` still comes in the praise.
3. **s07: bridge (Important).** Done. The scene now starts "Ab last reaction: …" (`dev` "अब लास्ट रिएक्शन, …", `en` "Now the last reaction: …").
4. **s01: teacher's Hinglish (Important).** Done.
   - say[0] is now "Pehle question dekhte hain: A ka formula C_8H_8O hai, …".
   - say[2] now says "A, B, C identify karo aur reactions likho".
   - Underline timings re-checked against the new sentence: formula 0.42 → 0.5, dnp 0.8 → 0.82.
5. **Word card "2,4-DNP test" (Minor).** Done. It now reads "2,4-Dinitrophenylhydrazine gives a precipitate with an aldehyde or a ketone (their C=O group)." The s02 note is unchanged.

### Screen fixes
1. **Figure text unreadable on a phone (s05 r1, s06 r2, s07 r3).** Done in the lesson's own figure scripts. Each `fig_rN.sh` now runs `fig_post.py` after `smiles.py`. That script:
   - crops the empty space inside the structure boxes (the viewBox is now 477×153, 437×121 and 427×120, down from 529×250, 529×250 and 512×233);
   - sets the names to font 20, placed just under the structures (the gap is gone);
   - splits the r1 product name into "Acetophenone" / "2,4-dinitrophenylhydrazone";
   - sets the arrow conditions to font 17, with subscripts at 12;
   - lengthens each arrow to fit its conditions. r3 now has "drastic" and "oxidation" on two lines under the arrow.
   - The parts m1, a1, m2, n1, n2 are kept.
   - Result: at 360 the names now render at about 11 to 12 CSS px, and the structures are also larger, so the atom labels are easier to read. I checked each figure with render_svg.js and on the 360 and 390 screens; nothing is clipped or touches a bond.
   - Examiner note N1 is applied too: the r1 arrow now shows "2,4-DNP" with "H^{+}" under it, both above the arrow, matching the typed line.
2. **Finish each ½ line before the scene moves on.** Done.
   - s02: A line moved from ok:2.8 to ok:2.2.
   - s05: hydrazone line moved from 2.45 to 2.0 (the reviewer suggested about 2.1; at 2.1 the 3x test still showed it unfinished on the last s05 screen).
   - s07: KMnO_4 line moved from 2.3 to 2.0.
   - I also moved the s06 products line from ok:2.35 to ok:2.1, because at 360 it was half-written when s07 began.
   - Re-checked: 390 `15_0-2-s03-ok` (A line complete), `25_2-0-s06-ok` / `26_3-0-s07` (s06 complete), 360 `23_1-0-s05`.

### Examiner notes
- N1: applied (see screen fix 1).
- N2: the single validate warning, s05 board[4] "leave a space between a number and its unit", is the shared validator's known false positive on `C_6H_3(NO_2)_2` (chemistry guide §3). The line stays as it is.
- N3: the "Earlier boards" chip over the part heading is a shared player issue. It is not changed for this lesson.

### Checks after the changes
- validate.py: PASS (0 errors, 1 warning: N2 above).
- compare.py: PASS (0 errors, 0 warnings).
- build.py: done (21 clips).
- test.js: PASS at 390x844, 360x640 --wrong and 1280x720 (finished, 0 errors, 0 overflow, 0 hidden, 0 size changes).
- export_script.py: script.md written.

### Voice
Audio was recorded before this round. These clips now have changed words and will be recorded again by `voice.py` (hash mismatch):
- s01
- s03
- s03_ok
- s03_w1
- s07 (no audio yet)

Until then, the build plays the old takes for the first four of these.

## Round 1
- Examiner: PASS: copy matches the model answer line for line, 6 × ½ = 3, both equations balanced; notes N1–N3 only (review/round-1-examiner.md)
- Content: FIX: s03 CHI_3/CH_3I atom count misstated and not taught before the ask; 3I_2 said but not written; s07 bridge; s01 Hinglish; DNP word card (review/round-1-content.md)
- Screens: FIX: figure names and conditions about 6–7 px on phones; ½ lines still being written when the next scene starts (review/round-1-screen.md)
Fixes for the writer:
1. s03: teach "all 3 H → I, then the carbon leaves the ring", correct the praise and the CH_3I nudge.
2. s06: write 3I_2 when Sir says it (status `3I_2 + ?NaOH → …`).
3. s07: open with a bridge "Ab last reaction: …".
4. s01: "Pehle question dekhte hain", "identify karo".
5. Word card 2,4-DNP: aldehyde or ketone C=O.
6. Figures r1, r2 and r3: readable names and conditions at 360.
7. s02, s05 and s07: finish each ½ line before the scene moves on.
Verdict: FIX

## Round 2
- Final review: PASS: all 7 round-1 fixes landed (the s03 working line is a `write`, not a `status`, for a good reason). validate PASS (1 known false positive), compare PASS. All three test runs are fresh, finished and clean, and all 10 contact sheets are clear. The copy matches the model answer, 3 marks. Reactions 1 and 2 balance; 3I_2 and 4NaOH, the formulas and the 8 → 7 carbon count check out (review/round-2-final.md)
Fixes for the writer: none.
Notes, not fixes: (N1) the s07 KMnO_4 line is mid-write on the last test screen at 3x, so confirm it completes in the video; (N2) record voice again for s01, s03, s03_ok and s03_w1, and record s07 for the first time, before the video.
Verdict: PASS

## Colour pass
Only colours changed. Geometry, words, timing, marks and every data-p are the same as before; the reviewed SVGs were coloured in place.
- Acetophenone (A, part m1, name n1): blue (s1/t1) in r1, r2 and r3, so it is the same colour in every figure.
- Acetophenone 2,4-dinitrophenylhydrazone (r1 m2/n2): purple (5). Sodium benzoate (r2 m2/n2): green (3); its Na is green too. Benzoic acid (r3 m2/n2): orange (2).
- Hetero-atoms, the same in every figure: O crimson (4) in place of RDKit's pure red; N teal (6) in place of its pure blue (pure blue would clash with acetophenone's blue).
- The reaction arrow a1 stays navy. Reagents and conditions (2,4-DNP, H+, NaOH + I2, KMnO4, drastic oxidation) are pink (8) in place of the trap red.
- No answer is given away. The B ask and the NaOH-count ask are text options, and iodoform is not drawn in any figure.
- Script: the new `fig_colour.py` runs after `fig_post.py` (a last line in each `fig_rN.sh`). It adds palette classes and keeps the hex fill/stroke as a fallback. Note: running `fig_rN.sh` again today gives slightly different geometry from the reviewed SVGs (the smiles.py output has changed since round 1). So the lesson keeps the reviewed geometry, coloured with `fig_colour.py` alone.
- Checked: render_svg (shown and --hide), validate PASS (the same 1 known warning), build, and test.js at 390x844, 360x640 --wrong and 1280x720, all PASS. The 390 contact sheets were looked at.

## Visual rework
Rule: `pipeline/rules/visual-first.md`. Made again from `make_lesson.py` (new figure scripts `fig_clues.py`, `fig_b1.sh`). The teachers' copy, its six ½ marks and the four sections are unchanged; scenes s05 to s07 (the three reactions) are untouched.
- **Opening, its own game:** Sir no longer reads the question. s01 tells it as a story in two short sentences ("a bottle marked only A… four tests were run") while the formula, the four tests and the task are marked on the card. Then s01a: a true/false blitz (`lightning`, 4 cards, 20 s) on the claims of the card (Tollens', yellow B, 8 C vs 7 C, carboxylic acid). Its praise writes "A : 8 C → C : 7 C (one C lost)" and circles C_7H_6O_2. (The other two Chemistry lessons open on a picture.)
- **Picture of the situation:** `fig_clues` (new, pinned in section 1): four test tubes, one per clue, drawn part by part as Sir names them: tube, the question each test asks (C=O ? · –CHO ? · CH_3CO– ? · 8 C → 7 C), then what is seen (orange ppt ✓, no mirror ✗, yellow ppt B ✓, acid C). It replaces the text note "Each test asks one question". Riya and Aman are now judged "against every tube".
- **B anchor:** `fig_b1` (new, a `draw` in the copy): acetophenone → the CI_3 ketone, "3 H → 3 I", before the B ask. Iodoform itself is not drawn, so the B ask is not given away.
- **C as a tap:** s04 is now a `pick` on the tubes: "Tap the other tube where A lost a carbon" → NaOH + I_2 (the same CH_3 carbon leaves as CHI_3 there and in the oxidation); the C ½ line is written in the praise.
- Asks 3 → 5: lightning, two, mcq, pick, tiles (no kind twice in a row). The mark-earning asks (A, B, 4NaOH) are kept.
- Main path (speech, validator estimate): **217 s before, 239 s after** (limit 255 s for 3 marks).
- Voice: record again s01, s02, s04 (new words) and s03, s03_w1, s03_ok (pending since round 1; s03 words are unchanged here); record for the first time s01a, s02a and their option clips, and s07 as before. s05 and s06 keep their takes.
- Checks: validate PASS (the same 1 known warning), compare PASS (2 variety warnings: pick and where-on-figure are now in 2 of 3 Chemistry lessons), build, test.js 390x844, 360x640 --wrong and 1280x720 all PASS; the 390 contact sheets were looked at.

## Changes made (visual review)

Fixes from `review/round-v1-visual.md`, all applied in `make_lesson.py` and the figure scripts (the teachers' copy lines and the 6 × ½ = 3 marks are unchanged):

1. **First action within ~10 s.** s01 is one sentence ("Lab me ek bottle par sirf A likha hai, formula C_8H_8O, aur uspar chaar tests hue."), with the underline marks re-timed to it; s01a is one sentence ("Pehle quick round: card ke ye claims sach hain ya galat?").
2. **Asks spread over the reactions half.** The s04 `pick` is removed; s04 is a short told scene (pulse t4, q4, then r3 at "iodoform tube me bhi wahi CH_3 wala carbon gaya tha", a question-card underline on "carboxylic acid ‘C’", and the `C = C_6H_5–COOH (Benzoic acid)` [½] line at "benzoic acid"). s05 now sets up the reactants and asks a quick `order` (3 lines on a `slots` board "How the C=N forms": C=O meets the –NH_2 end → H_2O leaves → C=N–NH forms), with a nudge for each line tapped too early, a hint, and a short ok_say (praise + reason, then the "H^{+} on the arrow, + H_2O" exam tip); m2 appears and pulses on the ok, then the product line [½] is written. Device: `order-the-copy` (`predict-then-see` raised a compare.py "does not suit order" warning). Ask pattern: lightning, two, mcq, order, tiles (5, no kind twice in a row). compare.py: 0 warnings (the pick / where-on-figure warnings are gone).
3. **s07 has something to see.** New `fig_cut.py` (run from `fig_r3.sh`) adds two r3 parts on the C(=O)–CH_3 bond of acetophenone: `cut` (a crimson double-stroke break mark) and `cutg` (a soft `glow` on the bond). Both show at "…bond tod deta hai"; `cutg` hides when m2 (benzoic acid) appears. say[3] "Bas, isi line par last half mark milta hai." is deleted.
4. **b1 visible during the B ask at 360x640.** b1 is now 407 × 90 (was 141 high): no names under the structures, "3 H → 3 I" under the arrow beside "I_2, NaOH" (`fig_b1.sh`; `fig_post.py` drops the empty name row when no names are given). Cropping alone left the top of b1 under the pinned tubes (the blue note line below it pushed it up), so b1 is now the last item before the ask: the blue note is written earlier, as Sir says sentence 0, and reads "NaOH + I_2 : CH_3CO– → two products" ("then it leaves the ring" is still said by Sir); an r3 pulse at the question keeps the board moving. In the new 360 shots `21_ask-s03` / `24_ask-s03`, both structures of b1 and the arrow with its conditions are visible above the ask card.
5. **KMnO_4 tube no longer purple.** `fig_clues.py`: tube 4 holds a pale, almost colourless liquid with "C", and only a thin purple band at the top (reagent being added); "KMnO_4" stays pink. Other tubes unchanged.

Checks rerun: validate.py PASS (0 errors, 1 warning: the known `C_6H_3(NO_2)_2` false positive); compare.py PASS (0 warnings); build.py OK; test.js 390x844 PASS, 360x640 --wrong PASS, 1280x720 PASS (all: finished, 0 errors, 0 overflow, 0 hidden, 0 size changes); export_script.py wrote script.md. Main path is shorter than the 239 s before (s01, s01a, s04, s07 cut; s05 about the same), so it is still inside 165–255 s for 3 marks.

Voice needed again for the changed clips: s01, s01a, s03, s04, s05 (and its new order nudges, ok and hint clips), s07 (build: 20 clips have no audio yet and play as subtitles).

## Visual rework check

Fresh checker (did not write or fix the lesson). Read round-v1-visual.md and "Changes made (visual review)".

- **Freshness:** index.html 18:43; test sheets 360x640-wrong 18:44, 390x844 18:46, 1280x720 18:47, so no rerun needed. All three reports: finished, 0 errors, 0 overflow, 0 hidden, 0 size changes; every ask found, wrong-first branches work.
- **validate.py (rerun):** PASS, 0 errors, 1 warning (the known `C6H3(NO2)2` false positive). Pattern T A:lightning T A:two A:mcq T A:order A:tiles T. compare.json: 0 warnings.
- **Fix 1 (first action ~10 s):** landed. s01 is one telling sentence ("In the lab a bottle is marked only A…"); s01a one sentence; lightning cards come up at shot 03. Sir does not read the question aloud.
- **Fix 2 (asks spread):** landed. s04 pick gone; s04 is a short told scene with the C line [½]; s05 has an `order` ask (C=O meets –NH2 end → H2O leaves → C=N–NH forms) with nudges; m2 and the product line [½] follow. 5 asks, no kind twice in a row.
- **Fix 3 (s07 something to see):** landed. Crimson cut mark on the C(=O)–CH3 bond shows at "KMnO4 breaks the bond…" (390 shot 33, 360 shot 47); "Bas, isi line par…" removed.
- **Fix 4 (b1 at 360 during the B ask):** landed. In 360 shots 21 and 24 (ask-s03), both structures of b1, the arrow, "I2, NaOH" and "3 H → 3 I" sit above the ask card.
- **Fix 5 (KMnO4 tube):** landed. Tube 4 is pale with "C" and a thin purple band at the top; "KMnO4" label pink.
- **Copy and marks:** A, B, C lines, "Reactions :" and the three equations match question.json; 6 × ½ = 3 marks in lesson.json. Iodoform equation still 3I2 + 4NaOH → C6H5COONa + CHI3 + 3NaI + 3H2O (balanced). No picture gives an answer away before its ask.
- **Student busy:** a picture (tubes built part by part, b1, r1–r3 drawn with each name) or a playable moment in each section; the reactions half now has the order and tiles asks.
- **Nit (not blocking):** at 360x640, during the s05 order ask (shots 30–33), the slot board heading and slot 1 sit under the pinned acetophenone figure; slots 2–3 show and the cards are fully tappable, and the whole board is visible right after (shot 34). At 390x844 it is fully visible. Could move the slots up or drop the pin for that ask in a later pass.
- **Still open (not a visual fix):** voice for the changed clips (s01, s01a, s03, s04, s05 and its order clips, s07); build reports 20 clips without audio.

Verdict: PASS

## Figure polish

Asked for: figures that look real and natural, with more colour. Each of the five figures was rendered at phone width (366 px) and looked at. No sentence, copy line or mark was changed; no new voice is needed (`build.py`: 28 clips, 28 with audio).

- **clues** (the four test tubes, section s02; also on screen in s02a, s03 and s04): **redrawn** (`fig_clues.py`). Before: four flat U outlines with a block of colour, on a blank board. Now:
  - real glass tubes: a see-through body, a shine down the left wall, a round bottom, a lip seen a little from above;
  - liquid with a curved surface and darker walls, so each tube reads as round: amber for 2,4-DNP, colourless for Tollens', pale straw for NaOH + I_2;
  - the precipitates as lumpy heaps with grains, and particles still settling: orange (2,4-DNP), lemon yellow (iodoform);
  - the KMnO_4 tube keeps the earlier decision (pale liquid, a thin purple band at the top), now with wisps spreading down, and a few white crystals under the letter C (benzoic acid is a white crystalline solid);
  - the Tollens' tube stays clear: a dashed outline along the inside wall where a mirror would have formed, and the cross;
  - a wooden rack with grain (each tube passes through a hole in the upper plank and stands in a cup on the lower one), on a stone bench in front of a tiled lab wall;
  - the tick and the cross on small white tags beside the mouth of each tube.
  - Kept exactly: the parts `t1`–`t4`, `q1`–`q4`, `r1`–`r4` with the same meaning, the `data-pick` values `dnp`, `tol`, `iodo`, `kmn`, the viewBox 400 × 216, every label and its colour (reagents pink, orange ppt orange, yellow ppt B gold, no mirror teal), label size 15. New parts, there from the start: `bg` (wall, bench, back of the rack) and `rack` (its front plank; taps pass through it). The section now opens on the empty rack; no result is seen before its tube is named.
- **b1** (acetophenone → the CI_3 ketone): **kept**. A chemical structure row from `smiles.py`, already in the lesson's colours.
- **r1** (acetophenone → its 2,4-dinitrophenylhydrazone): **kept**. A chemical structure row; it is the drawn reaction of the model answer.
- **r2** (acetophenone → sodium benzoate): **kept**. A chemical structure row.
- **r3** (acetophenone → benzoic acid, with the break mark on the C–CH_3 bond): **kept**. A chemical structure row.

Checks after the change: `check_figures.js` no figure past its edge · `validate.py` PASS (0 errors; the 1 warning was there before) · `compare.py` PASS · `build.py` 28 clips, 28 with audio · `test.js` PASS at 390x844, 360x640 `--wrong` and 1280x720 (0 errors, 0 overflow, 0 size changes). The 390x844 contact sheets were opened and the new figure looked at on screen.

Note: `video/` was recorded before this change, so the video still shows the old tubes until it is recorded again.
