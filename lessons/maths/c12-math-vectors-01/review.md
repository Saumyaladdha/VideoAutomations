# Review: c12-math-vectors-01

## Round 1
- Examiner: PASS, no fixes (review/round-1-examiner.md)
- Content: PASS, 2 wording fixes (review/round-1-content.md)
- Screen: FIX, 4 lesson fixes + 2 player fixes (review/round-1-screen.md)

## Changes made (round 1)

Content review:
1. s02 nudge for line 2 (Aman's copy): replaced "Ratio hamesha P ki taraf se padha jaata hai…" with the reviewer's line, in all three languages: "PQ ko 2:1 me divide karna matlab pehle PR, phir RQ, phir dekho." It no longer teaches the too-broad "always from P" rule.
2. intro[0]: replaced with the reviewer's line, in all three languages: "Drone ke route par ek checkpoint mark karna hai, aur control station ko uski exact position chahiye." It no longer adds "delivery" or "stop".

Screen review:
1. Hence line into its own scene: done. The Hence sentence is out of the s04 praise (which now has 3 sentences and writes only the `/3` line and `= 3î+3k̂`). A new scene s05 "The last line" (same `checkpoint` section, so the figure stays pinned; no ask) says "Ab Hence line: R's position vector is 3 i cap plus 3 k cap." and "Doosra mark isi line par hai.", writes the Hence line at 0.3 (mark 1) and shows the figure's `ans` at 0.85. The second sentence keeps the finished copy on screen at rest before the end card. Checked: at 360x640 and 390x844 (slow-rate run, `--rate 1 --from 1`) a single s05 screen with no card open shows `= 3î+3k̂` and the whole Hence line with its ✓1. The main path stays under the 2-mark limit (about 379 words, 165 s; validate gives no length warning).
2. Hence line on one row, no `wrap`: done, but with a shorter wording than the reviewer's. "Hence, the position vector of R is 3î+3k̂." is 41 characters, over the 40-character limit for a marked line (lesson-writer rules; validate.py warns above 40). I used "Hence, R's position vector is 3î+3k̂." (36 characters). It has the same content, the "Hence" opening and the full value. At every size the caps sit on their own row.
3. s01 "Let" line: dropped `wrap`. It fits one row at 360, and the arrows on p⃗, q⃗ and all six caps are whole (360 `06_0-0-ask`, 390 `06_1-0-s02`).
4. Question label: the reviewer's "Case-based question · teachers' bank" still clipped "2 MARKS" at 360 (I tested it). I set the question block's own `label` to "Case-based · teachers' bank". "2 MARKS" now fits inside the card at 360 and 390. The top-level `source.label` stays as question.json gives it ("Competency-based question · teachers' bank"), so no source is changed or invented.
5. [player] inline vectors breaking in the question card: nothing to change in the lesson (the teachers' wording stays). Logged under "Needs" in plan.md for KNOWN-ISSUES. The writer does not edit `pipeline/`.
6. [player] "(III) (A)" uppercase sub-part heading: nothing to change in the lesson. Logged under "Needs" in plan.md.
- Minor, figure label: done. In fig_pq.py the i under its cap in the `ans` label is now the dotless ı (U+0131), with the same advance as i. The figure's self-checks are updated and pass. There is no j under a cap in the figure.
- Minor, "Earlier boards" pill touching the end title, and the card bubbles that show only the current chunk: these are shared player behaviour, so no lesson change.

Checks after the fixes:
- validate.py: PASS, 0 errors, 0 warnings, 16 voice clips.
- compare.py: PASS, 0 errors, 0 warnings.
- build.py: built.
- test.js: PASS at 390x844, at 360x640 with wrong answers first, and at 1280x720 (0 errors, overflow, hidden or size changes).
- export_script.py: script.md written.
- Note: the extra slow-rate run (`--rate 1`) reports the known false "too wide" alarm on Aman's copy (plan.md, writer's notes). The standard runs do not report it.

## Round 1
- Examiner: PASS: the copy matches the model answer line for line, the marks are 1 + 1 = 2, and every number is right (review/round-1-examiner.md)
- Content: PASS: the maths and asks are right; there are two wording fixes, for the s02 line-2 nudge and intro[0] (review/round-1-content.md)
- Screens: FIX: the Hence line (the second mark) was never seen whole; the wrapped Hence caps hit row 1; the Let line's caps were clipped in s01; "2 MARKS" was clipped on the card; plus 2 player items (review/round-1-screen.md)
Fixes for the writer:
1. s02 nudge for line 2: use the reviewer's wording.
2. intro[0]: use the reviewer's wording.
3. Move the Hence line into its own scene s05, with no card open.
4. Write the Hence line on one row, with no `wrap`.
5. s01: write the "Let" line with no `wrap`.
6. Shorten the question block's label so "2 MARKS" fits.
Verdict: FIX

## Round 2
- Examiner: PASS: the copy matches the model answer, the marks are 1 + 1 = 2, every number was recomputed in Python, and the question card is word for word (review/round-2-final.md)
- Content: PASS: both wording fixes landed; the options, Aman's line 3 and the 1:2 clue are real and right (review/round-2-final.md)
- Screens: PASS: all four lesson fixes landed. The tests are fresh, with 0 errors, overflow or hidden items. A slow-rate run shows the Hence line whole with ✓1 at rest in s05 at 360 and 390. Player items go to KNOWN-ISSUES (review/round-2-final.md)
Fixes for the writer: none.
Verdict: PASS

## Colour pass
- Figure `pq` (fig_pq.py, regenerated with `--write`; only class names changed, every data-p and all geometry, words and timing as before).
- P with its vector p: blue (dot, letter `t1`, arrow `s1`). Q with its vector q: orange (`t2`, `s2`). R: purple (`t5`).
- Both brackets and "2 parts" / "1 part": the same teal (`s6`, `t6`), so neither bracket takes P's or Q's colour and hints which vector gets the 2 before the examine ask.
- The line PQ and the cut marks stay navy `ln`; the tags 2 and 1· and the answer 3i + 3k stay green as before.
- Checks: validate PASS; tests PASS at 390x844, 360x640 --wrong, 1280x720.

## Visual rework
- Opening (its own game, a one-tap challenge): the question card and a new colour picture `route` (fig_route.py, replaces fig_pq.py) are drawn part by part as Sir tells the story in two sentences (drone, P, route, Q, the control station O at the origin) while he underlines the two vectors, highlights what is asked and circles 2:1. Two gold flags A and B stand on the route; about 10 s after the intro the student taps the flag that is checkpoint R (`pick`, flag B). On the right tap the flags give way to the cuts, R and the brackets "2 parts" / "1 part". Sir no longer reads the question aloud.
- Visual anchors: the position vectors are drawn as arrows from the station to P (blue, p) and Q (orange, q) as the "Let" line is written; after Aman's copy the tags 2 and 1· sit on q and p; the formula line makes them glow; the column sums are a grid (2q, p, Sum under i, j, k); the Hence line brings the dashed arrow O → R with 3i + 3k.
- Interactions (4, within 2 to 4 for 2 marks): pick (which flag is R), examine (Aman's copy, kept), cell (which column sums to 0, new), mcq (the value after dividing by 3; the j-cap slip 3i+3j+3k replaces the sign slip, which the grid now covers). Pattern T A:pick T A:examine T A:cell A:mcq T. No slider, no kind twice in a row.
- Kept: the teachers' copy word for word with its marks (formula line 1, Hence line 1), the two sections, all numbers (asserted in make_lesson.py and fig_route.py).
- Main path: 165 s before, 159 s after (366 words).
- Checks: validate PASS 0/0; compare PASS 0 errors (4 variety warnings: pick, cell and the where-on-figure device are also used by the other Mathematics lessons); build; test.js PASS at 390x844, 360x640 --wrong, 1280x720; script.md exported. The figure was made 198 high (from 226) so the question card is not cut at 360x640, and the opening status line was dropped for the same reason.
- Voice: the 26 clips are new or changed and need recording.

## Changes made (visual review)
Applied review/round-v1-visual.md. Changes are in `make_lesson.py` and `fig_route.py`; `lesson.json` and `fig_route.svg` were regenerated from them.

1. **Opening game (fix 1): applied, but as `mcq` + bet instead of `two`.** The review asked for `two` because it assumed all three Mathematics lessons open with `pick`. That stopped being true while this round ran: integrals-01 was reworked to open with `two` (compare-answers), and determinants-01 now opens with `estimate`. A `two` opening here would repeat integrals-01, which visual-first.md §1 forbids. Everything else in the fix is kept:
   - Riya and Kabir disagree in the intro: "Drone ke route par checkpoint R kahan hai?" / "Riya aur Kabir me jhagda ho gaya hai: pehle tum faisla karo, phir 2 marks ki copy."
   - New hook: "Riya says flag A, Kabir says flag B. Who found checkpoint R?"
   - s02: "Who is right, Riya or Kabir?" is an mcq with `bet` (device confidence-bet). The three options are "Riya: the 2 comes first, so R is near P (flag A)", "Kabir: PR = 2 parts, RQ = 1 part (flag B)" and "Both". Each has the nudge from the review.
   - The praise is "Kabir jeet gaya!" (this clears compare.py's warning about the shared "Sahi!" opener), then the surprise line, "…par baat opposite hai!" ("ulta" was changed because validate rejects Hindi words in the dev text), then the parts reason. The `sure_say` is one sentence and names no mistake.
   - The flags are no longer tappable (`data-pick` was removed, and fig_route.py asserts this). Two new figure parts, `riya` and `kabir`, put each name under the route next to its flag's pole. They appear as Sir names them and are hidden together with the flags in the ok swap. The cuts, R and the brackets show as before.
   - I first tried a `students` board block. At 360x640 it was cut off under the subtitles and hidden behind the ask card, so I replaced it with the name tags on the figure and the reasons in the option text.
   - The end clue "flag A yaad karo" still works.
2. **Talk between the examine and cell asks (fix 2): applied.**
   - (a) In the s04 ok_say, the "Aman ne 2 ko…" sentence was dropped. w2 moved to ok:1.45, w1 to ok:1.78 and the status line to ok:1.92.
   - (b) s05 sentence 1 is now "To copy me sahi line likho."
   - (c) s05 sentence 3 is now "Ab values rakho, aur neeche 3."
   - (d) s06 sentence 1 is now "Column by column jodo."
   - The gap from the examine ask to the cell ask went from about 50 s to about 28 s (65 words).
3. **The double "ko" in s01 sentence 2 (fix 3): applied in hi, dev and en.** The cue times are unchanged.
- **Optional fix (the cell ask): not needed.** determinants-01 no longer has a cell ask, so the cell and where-in-grid warnings are gone.
- **Kept:** the teachers' copy lines word for word, the marks (1 on the formula line and 1 on the Hence line, 2 in total), 4 asks for 2 marks, and the figure's maths asserts.
- **Main path:** about 340 words, or about 148 s (before: 366 words, about 159 s; the limit is 80 to 165 s).
- **Checks:**
   - validate: PASS, 0 errors, 0 warnings, 28 clips.
   - compare: PASS, 0 errors, 2 library-budget warnings. Bet-family asks are in 3 of 3 Mathematics lessons: determinants-01's estimate, integrals-01's closing bet, and this opening. confidence-bet is in 2 of 3. These are warnings, not errors. The three openings differ (estimate, two, bet).
   - build done.
   - test.js: 390x844 PASS, 360x640 --wrong PASS, 1280x720 PASS. All three have 0 errors, overflow, hidden items or size changes. I looked at the s02 ask and s03 frames at 360x640.
   - export_script: script.md rewritten.
- **Still needed:** a fresh review round and voice (28 clips, none recorded). plan.md still describes the old pick opening.

## Visual rework check
Checker: fresh (did not write or fix the lesson). Rule: pipeline/rules/visual-first.md.
- Fixes from review/round-v1-visual.md:
  - Fix 1 (opening game) landed as an mcq + confidence bet ("Who is right, Riya or Kabir?"), not `two`. This is accepted because integrals-01 now opens with `two` and determinants-01 with `estimate`, so the three Mathematics openings differ. The Riya/Kabir name tags sit on the figure next to their flags. Both flags are the same gold and not tappable, so the answer is not given away. The new hook and intro match. The praise "Kabir wins!" carries the surprise line "Most people think like Riya". Each wrong option gets its nudge (seen at 360x640 wrong-first).
  - Fix 2 (talk between examine and cell): the cuts are in. The gap is now about 28 s.
  - Fix 3 (the double "ko"): fixed in hi, dev and en.
- validate.py: PASS, 0 errors, 0 warnings. Pattern T A:mcq T A:examine T A:cell A:mcq T. 28 clips, none voiced yet.
- Tests: the 390x844, 360x640-wrong and 1280x720 runs (18:38–18:39) are newer than index.html (18:38:24), so I did not rerun them. All three reports show 0 errors, overflow, hidden items or size changes, and every ask was found. I looked at both 390x844 sheets and 360x640-wrong sheet0.
- Opening: the colour route figure builds part by part from the first sentence. Sir tells the story and does not read the question aloud. The first ask comes about 16 s in.
- Student busy: 4 asks for 2 marks, with no long stretch of dictation left.
- Copy and marks: unchanged. The copy lines match question.json word for word. The marks are 1 on the formula line and 1 on the Hence line, 2 in total, as accepted in earlier rounds. The figure maths is right (R = 3î + 3k̂).
- Screens: nothing is cut off or overlapping on the frames I looked at.
- Open item (not a fix): plan.md still describes the old pick opening. Voice is still to be recorded.
Verdict: PASS
