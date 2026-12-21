# Review: c12-math-determinants-01 "Three bills, one matrix"

Round 1 reviews: `review/round-1-examiner.md` (PASS), `review/round-1-content.md` (PASS, 3 fixes), `review/round-1-screen.md` (FIX, 4 fixes).

## Changes made (round 1)

Examiner
1. [player] Part labels in capitals: not a `lesson.json` change, and the writer does not edit `pipeline/`. Logged under "Needs" in `plan.md` for the orchestrator (fix `.slab` in the shared player or add to KNOWN-ISSUES.md). The optional split of the A, X, B line was not needed: the screen reviewer found it fits at every size.

Content
1. s08, trap shown in red: added `{"at": "ok:3.3", "type": "stamp", "text": "Not moved = not adj A", "tone": "red"}` on the adj figure; the green status is unchanged; nothing added to the copy. The stamp first covered the "adj A" title of the right grid, so `fig_adj.py` now leaves 30 units of room at the top (viewBox 400 × 216; grids, titles and index labels moved down 30; all maths asserts and the figure checks pass) and the stamp sits clear of the titles (360 screen 37).
2. End, sentence 4: replaced with the reviewer's `hi` / `dev` / `en` ("…kisi bhi shop ke bills ke prices aise hi nikalte hain."); `card_at` still on this sentence.
3. `parts[2].say` (carry line of (iii) (a)): "डिटरमिनेंट" → "डिटर्मिनेंट", the same spelling as everywhere else.

Screen
1. s09 in its own section: new section `inv` "The inverse and the sign of |A|" (part iiia) with no figure; the `adj A = \mat{…}` write [½] moved from the end of s08 to the top of s09 (`at` 0.1); the adj section is renamed "Cofactors to adj A". The four lines (adj A, ∴ A^{−1}, the −{1/22} line, the final {1/22} line) are in full view at rest, and at the start of the end the final answer is still whole on 360 (screen 45) and all four lines on 390 (screen 36). The section title is plain text ("A^{−1}" in a section title would show its markup, since titles are escaped, not typeset). [player] half-row glide logged under "Needs" in `plan.md`.
2. s03: sentence 2 no longer recites Gautam's row; it is now "Har bill me pens, bags aur boxes teeno hain, aur pens ke numbers teeno bills me alag-alag hain." (the 5, 2, 1 trap keeps its reason). While sentence 1 plays (`at` 0.3) the board shows "A holds the numbers that multiply x, y and z." as a sticky `note` titled "Matrix A", not a `write (sm)`: the line explains, it is not a line a student writes in the exam, and the examiner found the copy matches the teachers' model answer line for line, so I kept it off the copy. "According to the given information," now appears at 1.3, so the board fills through the scene; `5x+3y+z = 160` stays at `ok:1.35`.
3. Question card label: the reviewer's "Case-based question · teachers' bank" still clipped "4 MARKS" at 360, so the card's `label` is "Case-based · teachers' bank"; "4 marks" now fits inside the card at 360 and 390 (screens 00). `source.label` is unchanged (exactly `question.json` → `source_text`). [player] QHEAD wrap logged under "Needs" in `plan.md`.
4. [player] Part labels lowercase: shared player, not changed here; logged under "Needs" in `plan.md` (same item as the examiner's).

Checks after the changes
- `validate.py`: PASS, 0 errors, 4 warnings (the same "three = on one line" warnings for the A, X, B line and the three cofactor lines: the bank's own grouping, justified in `plan.md`); 7.4 min of speech in total, 30 voice clips.
- `compare.py`: PASS, 0 errors, 0 warnings.
- `build.py`: built, 30 clips, no audio yet.
- `test.js`: 390x844 PASS (38 screens), 360x640 --wrong PASS (47 screens, 8 asks), 1280x720 PASS (39 screens); 0 errors, 0 overflow, 0 hidden, 0 size changes. Changed screens looked at: question card (360, 390), s03, s08 stamp, s09, the end.
- `export_script.py`: `script.md` rewritten.

## Round 1
- Examiner: PASS: the copy matches the teachers' model answer line for line, marks ½+½ | ½+½ | 1+½+½ = 4, every number right; one [player] note (part labels in capitals) (review/round-1-examiner.md)
- Content: PASS: re-solved and every number, voice line and option checked; 3 non-blocking fixes (red trap stamp in s08, end sentence 4 reworded, "डिटर्मिनेंट" spelling) (review/round-1-content.md)
- Screens: FIX: the s09 working slid under the pinned adj figure and the final line vanished (360) or left a fragment (390); s03 board empty and row 1 said in voice before the ask; "4 marks" clipped on the question card; part labels in capitals [player] (review/round-1-screen.md)
Fixes for the writer:
1. s09 in its own section without the adj figure, with the adj A line moved to its start.
2. s03: write a line while sentence 1 plays and drop "Gautam ke bill me 5, 3, 1 hain" from sentence 2.
3. Shorten the question card's label so "4 marks" fits at 360 and 390.
4. s08: red stamp "Not moved = not adj A" at ok:3.3.
5. End, sentence 4: the reviewer's hi / dev / en.
6. parts[2].say: "डिटरमिनेंट" → "डिटर्मिनेंट".
7. [player] part labels in capitals: shared player, log in KNOWN-ISSUES.md.
Verdict: FIX

## Round 2
- Final review: PASS: every round-1 lesson fix landed (s09 own section, s03 note and sentence 2, card label, red stamp, end sentence 4, spelling); the player item was refused for the lesson with a good reason (shared `.slab`). validate.py PASS (0 errors, 4 justified warnings), compare.py PASS (0/0); all three test runs are newer than index.html, finished, 0 errors/overflow/hidden/size changes; all 12 contact sheets looked at; the copy matches the model answer line for line, marks add to 4 (1 + 1 + 2), every number recomputed in Python (|A| = −22, cofactors, adj A, 22·A^{−1}, A·A^{−1} = I, X = (10, 20, 50)) (review/round-2-final.md)
Notes for the orchestrator (not lesson fixes): add to pipeline/KNOWN-ISSUES.md the [player] items still logged only in plan.md: part labels in capitals, QHEAD not wrapping, the half-row glide, and the desktop end card covering rows 2–3 of the final matrix (1280/37).
Fixes for the writer: none.
Verdict: PASS

## Colour pass
Figure `adj` (fig_adj.py, regenerated with --write; geometry, words, timing and every data-p / data-pick / data-on unchanged):
- Cofactor grid (`cof`): blue (brackets s1, title and the nine values t1).
- adj A grid (`adj`): orange (brackets s2, title t2); the last three values (`rest`) orange t2.
- Diagonal that stays in place (`diag`): purple t5.
- Swapped corner pair (`corn`): teal t6.
- Answer A12 at (2,1) (`v21`): keeps the green of a right answer, shown only after the ask. The three dashed tap outlines (`q`) stay navy, so no colour hints at the answer cell. Cell lines, index labels and the yellow highlight `h12` unchanged.
Checks: validate PASS, build OK, test.js PASS at 390x844, 360x640 --wrong, 1280x720.

## Visual rework
Opening (visual-first.md 1, draw-first): Sir no longer reads the question. Section 1 pins a new colour picture `shop` (fig_scene.py), drawn part by part while Sir tells the story in three short sentences: the shelf, then Gautam, Vikram and Ankur each with his bill (counts coloured pen blue, bag orange, box purple), the shelf items, the totals glowing, then "₹ ?" price tags. As he names each buyer the bill phrase is underlined on the card; the three asked parts are highlighted as he names them. `style.opening` is now `draw-first` (the other two Maths lessons open differently).

Pictures added (all from `fig_scene.py`, every number computed from the bills; `--write` puts them into lesson.json):
- `shop` (opening): the situation; tappable shelf items; tags `₹ ?` turn into `₹ x / ₹ y / ₹ z`.
- `bills` (part (i)): the three bills stacked into rows, x y z over the columns, row 1 glows after the ask, then the brackets A and B close round the counts and the totals: bills → AX = B as a before/after.
- `expand` (part (ii)): |A| with + − + over row 1; each element's row and column struck out in turn, its 2 × 2 minor and "4 − 6", "8 − 3", "4 − 1" written on the right.
- `minor` (cofactors): the sign pattern filled row by row beside A, with each cofactor's row and column struck out as Sir computes A21 … A33.
- `adj` (unchanged).

Interactions: 6 asks (was 4): new `pick` on the shop picture ("Which item costs ₹ z?": respectively, before the Let line is written, which now appears on the right answer) and new `cell` in its own short scene s07 ("Row 2 of the signs: which cell is +?"), replacing Sir's spoken "minus, plus, minus". Kept: s03 mcq (row 1 of A), s05 tiles (|A|), s09 pick (adj A), s10 mcq (sign of |A|). Order pick, mcq, tiles, cell, pick, mcq: no kind twice in a row. Scenes renumbered after s06 (old s07 → s08, s08 → s09, s09 → s10); no voice yet, so no clips lost.

Kept word for word: every copy line and its mark (½ + ½ | ½ + ½ | 1 + ½ + ½ = 4). Talk cut to make room: intro to one sentence, s01 story (20 s, was 24 s of reading), s04 lost the coefficient-1 sentence, s07's sign sentence went into the cell ask, the end is three sentences (the last two merged; remember_at / card_at retimed). Words card "respectively" no longer names the answer.

Main path: 316 s before, 314 s after (limit 320 s for 4 marks).
Checks: validate PASS (0 errors, the 4 known "three = on one line" warnings of the bank's grouping); compare PASS (0 errors; warnings: pick, cell and their devices are now also used by another reworked Maths lesson); build OK (39 clips, no audio yet); test.js 390x844 PASS (41 screens; first run flagged the card cut off under the taller first shop drawing, fixed by making `shop` 178 high), 360x640 --wrong PASS (59 screens, 12 asks), 1280x720 PASS (42 screens); 390 contact sheets looked at; script.md exported.

## Changes made (visual review)

Applied from `review/round-v1-visual.md`:
1. s02 guess-first: the scene `pick` ("which item costs ₹ z") is now an `estimate` (`device` estimate-first, "Guess: what does one instrument box cost?", 0 to 100 step 5, answer 50, close 10). Sir sets it up from Ankur's bill (4 boxes, only ₹ 250 in all). `ok_say` and `far_say` (the reviewer's sentence) both end with the same sentence naming pen x, bag y and box z, respectively. The `tx ty tz` tags replace "₹ ?" at ok:1.2 and the Let line is written at ok:1.55, so the board is the same whether the guess was near or far. The figure's `data-pick` areas are kept (harmless). End: sentence 3 is cut to "the sign of |A| reaches every entry", and a new sentence 4 pays off the guess ("X = A inverse B: pen ₹ 10, bag ₹ 20, box ₹ 50; tumhara guess kitna paas tha?"). The end card is now "X = A^{−1}B: pen ₹ 10, bag ₹ 20, box ₹ 50" (41 characters) at card_at 3.4, not on the copy. Checked: A·(10, 20, 50) = (160, 190, 250). `style.hook` is now `real-life`, because `predict` is already used by vectors-01. The hook text now asks for the guess. Deviation: `unit` is "rupees", not "₹", because the player prints the unit after the number ("50 ₹" reads wrong).
2. s07 cell sign-tap dropped. Cofactors are now s07 "Row 2 of cofactors" (sr2 with one spoken line, A21 with its `sm` working line, A22, then the ask) and s08 "Row 3 of cofactors". The ask is an `mcq`, `device` units-or-sign, "A_{23} = ?": −7 (ok), 7 (the sign of the place was lost), −13 (the wrong row and column were struck out). Each wrong option has a "phir socho" nudge. The A23 strike-out appears only at "ans", and its working line appears at ok:0.5, so nothing gives the answer away. The copy line `A_{21} = −10, A_{22} = 19, A_{23} = −7` is written at the end of ok, unchanged. Deviation: `"bet": true` was added at first and then removed. compare.py warned that a bet would then be in 3 of 3 Maths lessons (budget 1 in 3). It is a plain mcq, and the asks are still 6: estimate, mcq, tiles, mcq, pick, mcq. No kind repeats in a row.
3. Figure `minor` (fig_scene.py, rerun with `--write`): new parts `c21`…`c33`, one working line under the two grids in the colour of its sign (A21 = −(12 − 2) = −10 … A33 = +(5 − 6) = −1). Each value is asserted against the cofactor matrix (COF == the model answer), and H = 204. The board swaps h/x/c together. s07/s08 speech now says only the results ("A 2 2: 20 minus 1, 19."). In s06, sentences 3 and 4 are merged into one sentence ("…signs plus, minus, plus, to minus 2, minus 5 aur 3"), sr1 is shown at 2.45 and the row-1 copy line is written at 2.8.
4. s09 stamp: "Unmoved = no marks" (18 characters). At 360 the stamp is whole and clear of the "adj A" title (checked in a scratch build with the stamp moved earlier, because the silent run's screens end before ok:3.3).
5. words → "instrument box": the third field is now "One of the three items on every bill." (no "₹ z").
6. s01 sentence 3: "…phir determinant A, aur teesre part me A inverse." (hi, dev and en as given).

The teachers' copy lines, their order and the marks (½ + ½ | ½ + ½ | 1 + ½ + ½ = 4) are unchanged. Main path about 309 s (limit 320).

Checks after the changes
- `validate.py`: PASS, 0 errors, 4 warnings (the same "three = on one line" lines that follow the bank's grouping). About 8.0 min of speech, 37 clips.
- `compare.py`: PASS, 0 errors, 0 warnings (the pick / cell / where-in-grid / where-on-figure warnings are cleared).
- `build.py`: built, 37 clips, no audio yet.
- `test.js`: 390x844 PASS (43 screens), 360x640 --wrong PASS (59 screens, 11 asks), 1280x720 PASS (41 screens). All three runs: 0 errors, 0 overflow, 0 hidden, 0 size changes. Screens looked at: the s02 estimate and the far path, the s07 ask with the A23 line, the s09 stamp at 360, and the end.
- `export_script.py`: `script.md` rewritten.

## Visual rework check
Final checker (did not write or fix the lesson). lesson.json not edited.

What I checked
- Read visual-first.md, figure-guide.md, schema.md, the Maths guide, review/round-v1-visual.md and "Changes made (visual review)".
- `validate.py`: PASS, 0 errors, 4 warnings (the known "three = on one line" lines of the bank's grouping). Pattern T estimate, mcq, tiles, mcq, pick, mcq; about 8.0 min of speech, 37 clips.
- Tests: all three runs (first screen 18:39:26) are newer than index.html and lesson.json (18:39:10), so not rerun. 390x844: finished, 43 screens, 0 errors / overflow / hidden / size changes. 360x640 --wrong: finished, 59 screens, 11 asks, all zeros. Looked at all 390 sheets (0–3) and 360 sheets 0, 3, 4.
- Fix 1 (guess-first estimate in s02): landed. The shop picture draws part by part from 0.1 s while Sir tells the story; the tags turn into ₹ x / ₹ y / ₹ z and the Let line is written on both the near and the far path. The end line "X = A^{−1}B: pen ₹ 10, bag ₹ 20, box ₹ 50" pays off the guess, kept off the copy. A·(10, 20, 50) = (160, 190, 250) checked.
- Fix 2 (s07 cell dropped, A23 computed by the student as an mcq): landed. −7 / 7 / −13 with "phir socho" nudges; the A23 strike-out and working line appear only after the answer; copy line A21 = −10, A22 = 19, A23 = −7 is unchanged.
- Fix 3 (arithmetic on the minor figure): landed. A22 = +(20 − 1) = 19, A23 = −(10 − 3) = −7, A33 = +(5 − 6) = −1 are shown in the sign's colour under the grids; all are correct.
- Fix 4 (stamp "Unmoved = no marks"): landed. It is whole at 390 (36_4-0-ask) and clear of the adj A title. At 360 it shows only clipped for one frame while the board glides to part 6 (49_5-0-s10). That is a passing frame, not a resting screen.
- Fix 5 (words card has no "₹ z"), fix 6 (s01 part names): landed (s01 subtitle "then |A|, and in part three A inverse").
- Copy and marks: the teachers' lines appear in their order, with ½ + ½ | ½ + ½ | 1 + ½ + ½ = 4 ticks on the board. |A| = −22, cofactors, adj A and (1/22)·[2 10 −8; 5 −19 13; −3 7 1] all agree with the model answer.
- Picture first and no reading aloud: yes. Student busy: yes (6 asks, the longest talk stretch is now about 35 s).

Remaining fix
1. s02 estimate gives the answer away. The ask has no `start`, so the player (asks.js, ASKX.estimate) puts the slider at the middle of 0–100, which is 50, the answer. The sheet opens with "Your guess 50 rupees" (390 07_0-1-ask, 360 07_0-1-ask). A student who just taps "Lock my guess" gets "Very close, the box costs ₹ 50" and full XP without guessing at all. Fix: add `"start": 0` (or any value outside 40–60, e.g. 0) to the s02 estimate, then rebuild and rerun the 390x844 and 360x640 --wrong tests.

Verdict: FIX

## Visual rework check: the one remaining fix applied (2026-12-17)
- The s02 estimate now has "start": 0, so the slider no longer opens on the answer (₹ 50). `validate.py` now reports this as an error in any lesson.
- Rebuilt; `test.js` passed at 390×844 and at 360×640 with wrong answers first.
Verdict: PASS
