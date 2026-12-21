# Review · c12-phy-moving-charges-01

## Changes made (round 1)

Reviewers: examiner (PASS, 2 fixes), content (FIX, 5 fixes), screen (FIX, 5 fixes). All edits are in `make_lesson.py`; `lesson.json` was regenerated from it. Its bank assertions still pass: every copy line matches the teachers' model answer.

**Examiner**
1. *s08/s09: a note line splits B_0 from its "=" substitution.* Applied the examiner's second option. "N turns: N × the field of one loop" is now written **above** `B_0 = {μ_{0}NI/2R}`, at the right answer, so `= {4π × 10^{−7} × 100 × 2/2 × 0.1}` and `= 4π × 10^{−4} T` follow B_0 directly, as in the teachers' line. The first option, a status line, was tried but did not work: section 5 has no figure, and the player does not show the status line there (logged under Needs in plan.md).
2. *s11: "wire to P".* The red line now reads "2R is r (dl to P), not x". The s11 praise sentence with "wire se P tak" was cut (content fix 1), and the 20 cm nudge now says "dl se P tak ki distance" (hi, dev, en).

**Content**
1. *s10: cube-root step not on the board.* Added `{R/(x^2 + R^2)^{1/2}} = {1/2}` between the ratio line and `(x^2 + R^2)^{1/2} = 2R`. Sir now says the step in two sentences: "8 hai 2 cube, aur R cube ka cube root R; to R upon root x square plus R square equal to 1 by 2." and then "Cross-multiply karo: root x square plus R square equal to 2R." Each line is written on its own words. Cut the s11 praise sentence "Ye 2R to r hai…", as suggested. To keep s10 under 85 words (validator), the sentence "One-eighth ek ratio hai…" was also cut.
2. *s09: the substitution line hangs under a sentence.* Already solved by examiner fix 1, which wins: the "=" line now sits directly under `B_0 = {μ_{0}NI/2R}`, keeping the teachers' continuous line. I did not rewrite it as `B_0 = {4π…}` without the indent. That would repeat B_0 and break the bank's "B_0 = … = …" layout.
3. *s07: direction too general.* Sir now says "Thumb B ki direction deta hai: axis ke along; is current ke liye P par loop se door." The dev and en were updated to match.
4. *"jodna" → "add".* Done in the s04 nudge `dbx` ("add hote hain"), the s04 praise ("sirf axial parts add hote hain"), s05 ("Ab sirf axial parts add karne hain…") and s06 ("ghoom kar add karna"). The optional end change was also made: "itni jaldi kam hota hai".
5. *s03: Biot–Savart line not read aloud.* Sentence 1 now reads the line: "…isliye angle 90 degree: dB equal to mu naught by 4 pi, I dl sin 90 degree upon r square, aur sin 90 degree equal to 1." The line is written at 1.4, on "dB equal to".

**Screen**
1. *Final mark line "x ≈ 17.3 cm ✓1" hidden by the end card.*
   - (a) The s11 closing lines are now written earlier, at ok:1.5, 1.85 and 2.4, instead of 2.45 to 3.85. The final line has left s11.
   - I kept "x^2 = 3R^2 ⇒ x = √{3} R" and "= 1.732 × 10 cm" as two rows, not the bank's single row. One row has three "=", which trips validate.py's one-operation-per-line rule (guide §3, exam-first). The examiner had accepted the split.
   - (b) Added scene **s12** ("The answer", one sentence: "To part (b) ka doosra answer: x approximately 17.3 centimetre."). It writes `x ≈ 17.3 cm` (green, mark 1) and shows `lab_x` with no card open. Checked in a 1x run at 390x844: the line shows card-free under "= 1.732 × 10 cm" before the end card opens.
   - (c) The end-card scroll-back is a player issue. I must not edit `pipeline/` for one lesson, so it is logged under "Needs" in plan.md for the orchestrator to add to KNOWN-ISSUES.md.
2. *Resolve dB point written under the s04 praise card and swept away.* Moved to s05, at sentence 0.3, under the figure. Sir introduces it with the sentence moved from the s04 praise: "To pehle copy me wo sentence likho jo zyada tar copies me nahi hota; ispar poora ek mark hai." The green status line stays in the s04 praise. Checked at 360, 390 and 1280: the point and "Add the axial components: from the figure," both stay above the cos θ ask card. The s05 sentence "Iske liye cos theta x aur radius R me chahiye." was cut, so the ask is still the last of four sentences.
3. *s03 ask at 360 hides the dB line.*
   - The s03 step title was removed, so the heading is just "(A) FIELD ON THE AXIS OF A LOOP", on one line.
   - That alone was not enough at 360, so the status "dl ⊥ r, so sin 90° = 1" now appears with the answer. Sir still says it in sentence 1.
   - Now `dB = {μ_{0}/4π} · {I dl sin 90°/r^2}` is fully visible above the tiles card at 360x640. The teachers' lead-in wording was not shortened.
4. *To find splits its equation.* Now "x where B = {B_0/8}". The stacked fraction keeps it on one line in the box at every size.
5. *Line stubs under the pinned figure.* A `[player]` issue; no lesson change. Logged under "Needs" in plan.md for KNOWN-ISSUES.md.

**Also changed**
- Section 3 title "(a) Which part of dB survives?" → "(a) Which part survives?". The uppercase section bar rendered "dB" as "DB", as the content and examiner notes pointed out.

**Checks after the fixes**
- validate.py: 0 errors, 1 warning. The warning is on s09 "write a fraction as {a/b}", a false positive: the line is one stacked fraction, and the check stops at the nested 10^{−7}. The examiner agreed.
- compare.py: 0 errors, 0 warnings.
- build.py: 30 clips, 0 with audio.
- test.js: PASS at 390x844, 360x640 --wrong and 1280x720. Each run had 0 errors, overflow, hidden lines or size changes.
- export_script.py: script.md rewritten.
- Main path: 992 words, about 431 s, inside 290 to 440 s.

## Round 1
- Examiner: PASS: every mark-earning line on the copy, marks add to 5, numbers right; two readability fixes (B_0 "=" line split by a note; "wire to P") (review/round-1-examiner.md)
- Content: FIX: cube-root step missing from the board (s10), s09 "=" hanging under a sentence, s07 direction too general, "jodna" for "add", s03 law not read aloud (review/round-1-content.md)
- Screens: FIX: final mark line x ≈ 17.3 cm hidden by the end card, Resolve dB point swept away on phones (s04→s05), s03 ask hid the dB line at 360, To find wrapped mid-equation, line stubs [player] (review/round-1-screen.md)
Fixes for the writer:
1. s08/s09: keep B_0 = {μ_{0}NI/2R} and its "=" lines together.
2. s11: "2R is r (dl to P), not x" (and the speech).
3. s10: write {R/(x^2 + R^2)^{1/2}} = {1/2} before (x^2 + R^2)^{1/2} = 2R.
4. s07: "is current ke liye P par loop se door".
5. s04–s06, end: "add" instead of "jodna".
6. s03: read the Biot–Savart line aloud.
7. s11/end: give x ≈ 17.3 cm ✓1 card-free screen time before the end card.
8. s04→s05: write the Resolve dB point in s05 under the figure.
9. s03: drop the heading sub-label; status line with the answer.
10. s08: To find "x where B = {B_0/8}".
Verdict: FIX

## Round 2
- Final review: PASS: every round-1 fix landed. The refusals (two-row x line; no repeated B_0) are reasoned. validate 0 errors (1 known false positive), compare 0/0. All 16 sheets are fresh and clean. x ≈ 17.3 cm ✓1 is confirmed card-free in s12 by a 1× run at 390, 360 and 1280. The copy matches the teachers' model answer line by line, with marks ½ + 1 + 1 + ½ + 1 + 1 = 5, and every number was recomputed (review/round-2-final.md)
- For KNOWN-ISSUES.md ([player], no lesson change): end-card scroll-back; line stubs under the pinned figure; validate false positive on nested 10^{−n} in a stacked fraction.
Fixes for the writer: none.
Verdict: PASS

## Colour pass
Figure `loop-axis` (fig_loop-axis.py, regenerated with --write; geometry, words, timing and every data-p / data-pick unchanged):
- the loop (near solid + far dashed half): blue s1
- r, r′ and the "r = 2R" label: orange s2 / t2
- the components dB_x, dB⊥ and dB′⊥ (lines, heads, labels): purple s5 / t5. All three are the same colour, so colour does not tell which part cancels in the pick ask
- the sum 2 dB_x and the field B on the axis: green s3 / t3 (was the hard-coded green)
- the current elements dl, dl′, the current arrow I, dB, dB′ and the cancel marks stay red; O, R, axis, x dimension, θ arcs, right-angle marks and "x = √3 R ≈ 17.3 cm" stay navy (the x label was green, now navy, so it does not clash with B)
Checks: validate PASS, build OK, test 390x844 / 360x640 --wrong / 1280x720 PASS.

## Changes made (round 1)

This is the second round 1, run after the colour pass. The reviews are `review/round-1-examiner.md` (PASS, no fixes), `round-1-content.md` (PASS, 1 fix) and `round-1-screen.md` (FIX, 4 fixes). The changes are in `fig_loop-axis.py` and `make_lesson.py`. `lesson.json` was made again from them, and the figure assertions and bank assertions still pass. No geometry, words, marks, asks or `data-p` / `data-pick` ids changed.

**Content**
1. *dB and dB′ were red, which made "everything red is cancelled" read as "the whole dB cancels".* Applied in full.
   - dB and dB′ are now teal: the lines are `ln s6` (stroke 3.2, the same weight as before), the arrowheads are `arrow t6` and the labels are `mth t6`.
   - Red is now used only for the current (I, dl, dl′) and for the cancel marks (the dashed dB⊥ and dB′⊥, the × marks, and the cancelled "dB⊥" label).
   - I also made the optional change: the O–dl–P triangle is now a soft orange `f2` fill (the colour of r) instead of the yellow `hi`. The figure now uses blue, orange, purple, teal and green, with red kept for current and the trap.
   - dB_x and dB⊥ stay purple until the s04 answer, so colour still does not give the pick away. I checked this at 390 (`19_2-0-s04`, `21_ask-s04`): the only red at the ask is the current. After the praise (`23_2-0-s04-ok`), only the crossed-out parts are red.

**Screen**
1. *A figure `show` after a board write made the board jump back up (s11, s12).* Applied.
   - s11: `show lab_r` now comes first at "ans", then the red write "2R is r (dl to P), not x". The pulse stays at ok:0.6.
   - s12: `show lab_x` is now at 0.1, and `x ≈ 17.3 cm` is still written at 0.3.
   - Checked at 360 --wrong. `63_ask-s11` → `64_after-s11` → `65_5-1-s11-ok` no longer scroll back: the red line is written in plain view above the praise card. `66_5-2-s12` shows the whole of part (b) with no card over it.
   - The end-card scroll-back is still there: in `67_5-2-end` (360) and `51_5-2-end` (390), the board goes up when the end card opens. That move is the end card's own, not the figure show's. It is logged in plan.md → Needs.
2. *The 1280x720 run tested the old build.* Fixed. All three runs were made one after another, after this build: index.html first, then 390, then 360 --wrong, then 1280. The 1280 frames show the new colours (`30_3-0-s05-ok`: teal dB and dB′, purple dB_x, green 2 dB_x, orange triangle).
3. *`[player]` `ensure()` → `edgeSnap()` ignores the pinned figure's cover.* No lesson change: I must not edit `pipeline/`. It is logged in plan.md → Needs with the code pointer and the two possible fixes, for the orchestrator to add to KNOWN-ISSUES.md. I have also noted that the end-card scroll-back has a separate cause, because it is still there after this fix.
4. *(nit) "r = 2R" was hard to read: orange `sm` on the yellow fill.* Now navy (`lb sm`). Navy on the new soft orange fill is easy to read at 360 (`65_5-1-s11-ok`). I kept `sm` so the label still fits inside the triangle and clears r and the axis (figcheck: a gap of 7.9 to the axis).

**Examiner**: no fixes. I did not change the centre label "O" (the examiner's note that it looks like a zero in the handwriting font), because it is not a numbered fix and it does not affect marking.

**Checks after the fixes**
- fig_loop-axis.py: every physics and SVG assertion passes, and figcheck finds no label within 2 units of a line and no labels touching.
- validate.py: PASS, 0 errors, 1 warning. The warning is the known false positive on s09's nested 10^{−7} inside a stacked fraction.
- compare.py: PASS, 0 errors and 0 warnings against 7 lessons.
- build.py: 30 clips, 0 with audio.
- test.js: PASS at 390x844 (5 asks), 360x640 --wrong (10 taps) and 1280x720. Each run had 0 errors, overflow, hidden lines or size changes, and all three ran on the current build.
- export_script.py: script.md rewritten.

## Round 1
- Examiner: PASS: every mark-earning line on the copy in the teachers' order, marks add to 5, every number right, the recoloured figure geometrically unchanged; no fixes (review/round-1-examiner.md)
- Content: PASS: physics, asks and Hinglish all sound; one Important fix: dB and dB′ were red, so "everything red is crossed out" read as "the whole dB cancels" (review/round-1-content.md)
- Screens: FIX: a figure `show` after a board write made the board jump back up (s11 red trap line under the praise card at 360; s12), the 1280 run tested the old build, `[player]` edgeSnap ignores the pinned figure, "r = 2R" hard to read (review/round-1-screen.md)
Fixes for the writer:
1. Figure s02–s07: dB and dB′ teal (`s6`/`t6`); red only for current and the cancel marks; dB_x and dB⊥ both purple until the s04 answer.
2. s11: `show lab_r` before the red write at "ans"; s12: `show lab_x` at 0.1, before the `x ≈ 17.3 cm` write.
3. Rerun the three tests on the current build (1280 was stale).
4. `[player]` ensure()/edgeSnap(): log for KNOWN-ISSUES.md, no lesson change.
5. (nit) `lab_r` "r = 2R" in navy.
Verdict: FIX

## Round 2
- Final review: PASS: every round-1 fix landed (teal dB/dB′, red only for current and cancel marks, no colour give-away at the pick; s11/s12 show-before-write, no scroll-back at 360 63→64→65; `x ≈ 17.3 cm ✓1` card-free in s12, confirmed by a 1× run at 360; navy "r = 2R"). validate 0 errors (1 known false positive), compare 0/0, figure assertions pass. All 16 sheets are newer than index.html and clean at 390, 360-wrong and 1280. The copy matches the teachers' model answer line by line, marks ½ + 1 + 1 + ½ + 1 + 1 = 5, every number recomputed (review/round-2-final.md)
- For KNOWN-ISSUES.md ([player], no lesson change): ensure()/edgeSnap() ignores the pinned figure's cover on a figure `show`; end-card scroll-back; validate false positive on nested 10^{−n} in a stacked fraction.
Fixes for the writer: none.
Verdict: PASS

## Visual rework
Done 2026-12-17 under `pipeline/rules/visual-first.md`. Everything is in `make_lesson.py` and the figure scripts, so the lesson can be made again.
- **Opening, its own game (two students disagree):** s01 is a 8 s story over the question card. Sir does not read the question; he highlights "Biot–Savart law", "on the axis" and "at a distance x from its centre" as he names them. In s02, Riya's and Aman's answers appear side by side (Riya `B = ∮dB`, Aman `B = ∮dB cos θ`) and the student judges them in a `two` ask (Riya / Aman / Both). The lesson then finds out why: the s05 praise says "isliye Aman ne sirf dB cos theta joda", s06 warns that copies like Riya's lose the mark, and the end card repeats "like Aman". The other Physics lessons open with given-first, so the style is now hook `two-students` and opening `wrong-answer-first`.
- **New figure `field-graph`** (`fig_field-graph.py`, which checks the curve and that it meets B₀/8 at x = √3 R; render checked): the coil of 100 turns (blue, like the loop) sitting on its axis, with a green curve of B along the axis. s09 shows it part by part (coil, axes, curve), the B₀ dot appears with the answer, s10 pulses it, and the dashed B₀/8 level and a "?" at the crossing lead into the last part. The x axis carries no numbers, so the answer 17.3 cm cannot be read off it.
- **More to see:** s04 pulses dl, x and R as the law and the question are compared. s07 pulses the loop at "closed integral". s11 pulses r at the cube-root step. The `loop-axis` figure is unchanged.
- **New quick interactions:** `two` (s02); `lightning` in s07, four true/false cards on what stays the same round the loop, which replaces Sir saying it, with "∮dl is its area" as the trap card; s09's B₀ formula is now a `tiles` ask; s10 has a new `mcq` for the decimal value of 4π × 10⁻⁴ T (1.26 × 10⁻⁴ / 1.26 × 10⁻³ / 3.14 × 10⁻⁴). The mark-earning asks are kept (r², which part cancels, cos θ, x = 17.3 cm).
- **Asks:** 5 → 8 (two, tiles, pick, mcq, lightning, tiles, mcq, tiles), with no kind twice in a row.
- **Kept:** the teachers' copy word for word, in their order, with its marks (½ + 1 + 1 + ½ + 1 + 1 = 5; the asserts in `make_lesson.py` still pass), the six parts, and every number.
- **Main path:** about 431 s before, about 375 s after (limit 440 s for 5 marks). I made room by shortening the talk in s01–s11 and the intro.
- **Checks:** validate PASS with 0 errors and 1 warning (the known false positive on s10's nested 10^{−7}). compare PASS with 0 errors; its one warning is that `two` is now in 3 of 8 Physics lessons, which this job asked for. build: 38 clips, no audio yet, so the changed clips need voice. test.js PASS at 390x844 (8 asks), at 360x640 --wrong and at 1280x720. I looked at the contact sheets: the lightning cards are plain text, because maths markup stacks inside the card's grid. export_script ran.
- Scene ids moved on by one from s02 (the opening split into s01 story + s02 ask), so the earlier review notes' s-numbers refer to the old numbering.

## Changes made (visual review)

Applied every fix of review/round-v1-visual.md in make_lesson.py (lesson.json regenerated). The teachers' copy, its marks (½ + 1 + 1 + ½ + 1 + 1 = 5) and the length band are unchanged; 8 asks, no kind repeated back to back.

1. **s01 opens on the picture.** The `loop-axis` figure is pinned small (`"size": "s"`) at 0 beside the question card; loop (0.2), axis (0.5) and P (0.7) appear as Sir says them. The question paraphrase is replaced by a story line ("Dekho, is loop me current ghoom raha hai, aur ye point P uske axis par hai: yahan field kitna hoga?") plus one short line ("Tool hai Biot-Savart law, aur P centre se x door hai.") that carries the three card marks (axis 0.75, Biot–Savart 1.3, x 1.75). In s03, loop, axis and P now `pulse` (already visible); O, R, I, xdim, dl and r still build part by part. Added for screens: s02 starts with a `heading` "Two copies", because at 360x640 the pinned figure pushed the Riya/Aman cards under the ask sheet; now both copies sit right under the figure at the ask.
2. **s10 → s11.** s10 loses the decimal mcq and its sentence that read the substitution aloud; Sir now says "4 pi lagbhag 12.56, to B naught lagbhag 1.26 into 10 ki power minus 3 tesla" as `B_0 ≈ 1.26 × 10^{−3} T` (1) is written, then the graph's B₀/8 level appears on "graph par B naught ka one-eighth wala level". s11 drops the cross-multiply sentence and gets an mcq (next-step) "8 = 2^3. Take the cube root: (x^2 + R^2)^{1/2} = …" with 2R (ok), 8R and 4R (the reviewer's nudges, ending "phir socho"); `{R/(x^2 + R^2)^{1/2}} = {1/2}` appears on "ans" and `(x^2 + R^2)^{1/2} = 2R` on the praise. s11's last sentence now ends as the question (validate asked for that). Kind order: tiles (s09) → mcq (s11) → tiles (s12).
3. **s07–s09.** s07's praise drops "Aur do powers, 1 aur half, milkar 3 by 2". s09[0] is now "Ab part (b): 100 turns ki coil."; the Given block shows the data at 0.3.
4. **s04.** The spoken "Ab is element ka field, Biot-Savart law se." is cut; the "Field of one element" point comes at 0.1 and the dl/x/R pulses and the dB line are re-timed to the remaining sentences.
5. **end** has `"figure": "field-graph"`: the wireless-charger line plays over the falling B against x curve (checked on the 390x844 end screen).

Checks: validate PASS, 0 errors, 1 warning (the known s10 nested-fraction false positive). compare PASS, 0 errors, 1 warning (`two` in 3 of 8 lessons, as before). build: 38 clips, no audio yet, so the changed clips (s01, s04, s07 praise, s09, s10, s11 and its new ask) need voice. test.js PASS at 390x844 (8 asks), 360x640 --wrong (16 taps) and 1280x720, each with 0 errors, overflow, hidden lines or size changes. export_script.py rewrote script.md.
Open for the next reviewer: at 360x640, while Sir marks the card in s01, the card's label tucks under the small pinned figure (the known ensure()/edgeSnap() player issue in KNOWN-ISSUES.md); the text stays readable. The end graph still shows the "?" at √3 R.

## Visual rework check

Fresh checker (did not write or fix this lesson). Read visual-first.md, figure-guide.md, schema.md, the physics guide, review/round-v1-visual.md and "Changes made (visual review)"; checked lesson.json against them.

- Fix 1 landed: s01 pins `loop-axis` (`size: s`) at 0, shows loop 0.2, axis 0.5, P 0.7; Sir's line is the story line over the picture, not the question read aloud; card marks kept. s03 pulses loop, axis, P and still builds O, R, I, x, dl, r part by part. On both sheets the loop and P are on screen within the first seconds, and the Riya/Aman cards sit right under the figure at the `two` ask.
- Fix 2 landed: s10 has no ask; Sir says the 12.56 step as `B_0 ≈ 1.26 × 10^{−3} T` (1) is written, then the B₀/8 level appears on the graph. s11 has the cube-root mcq (2R ok; 8R, 4R with nudges ending "phir socho"); `R/(x²+R²)^{1/2} = 1/2` appears on "ans", `= 2R` on the praise. Kind order tiles → mcq → tiles.
- Fix 3 landed: s09[0] is "Ab part (b): 100 turns ki coil." with Given at 0.3; s07 praise is two sentences.
- Fix 4 landed: s04 opens on the "Field of one element" point at 0.1; the spoken lead-in is gone.
- Fix 5 landed: `end.figure` = `field-graph`.
- Copy and marks: marks on the board are ½ (s04) + 1 (s06) + 1 (s07) + ½ (s08) + 1 (s10) + 1 (s13) = 5, same as the model answer; teacher lines unchanged; only the earlier-accepted helper lines are added. No answer given away: the "?" on the graph carries no number, 2R / 17.3 cm appear only after the asks.
- validate.py (step05): PASS, 0 errors, 1 warning (the known s10 stacked-fraction false positive). 8 asks: two, tiles, pick, mcq, lightning, tiles, mcq, tiles; no kind back to back.
- Screens: test sheets (18:48–18:54) are newer than index.html (18:47), so not rerun. 390x844, 360x640-wrong and 1280x720 reports: finished, 0 errors, 0 overflow, 0 hidden, 0 size changes. Contact sheets 390x844 sheet0/sheet3 and 360x640-wrong sheet0/sheet5: figure first, student busy every 30–45 s, wrong-answer nudges and recoveries render, fractions stacked, nothing cut off or overlapping. Only the known KNOWN-ISSUES item: at 360x640 in s01 the card label briefly tucks under the pinned figure while Sir marks it; text stays readable.
- Still open (not a FIX): the changed clips (s01, s04, s07 praise, s09, s10, s11 + its ask) need voice before video.

Verdict: PASS
