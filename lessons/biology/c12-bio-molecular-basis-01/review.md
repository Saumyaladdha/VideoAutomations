## Changes made (round 1)

Writer: lesson-writer. Reviews applied: `review/round-1-examiner.md` (PASS, no fixes), `review/round-1-content.md` (6 fixes), `review/round-1-screen.md` (4 fixes).

**Screen review**
1. *Answer line hidden under the end card.* New section 4 "Write the answer", scene s06, with no figure. It writes row A · True (0.42), row R · False (0.62) and the green wrapped "Correct option: (C) Assertion (A) is true, but Reason (R) is false." with mark 1 (0.85). Sir then says a closing sentence while the line is in view. s05's write and its "Ab poora option likho" sentence were removed. Timed screenshots at 360x640, 390x844 and 1280x720 at speed 1 show the whole line, with ✓ 1, for about 3 s before the end card.
2. *Rows A and R never visible together.* Both rows are now written only in s06, together and away from the pinned fork, so the copy does not repeat them. In s02, row A became a green status line "A: True". In s04, row R was removed and the red status "R has the direction reversed" stays.
3. *s04 status line clipped by the ask card at 360.* The status is now "R says: only 3′→5′" (content fix 2), which is shorter. At 360x640 (`360x640-wrong/14_1-2-ask.png`) it sits fully above the card and its descenders show. No KNOWN-ISSUES entry is needed.
4. *Tags small at 360.* In `fig_fork.py`, FS_TAG went from 24 to 34 (1.4×), and the two lines moved to y 384/420. The figure was rebuilt with `--write`. The tags stay clear of the template lines and inside the figure.

**Content review**
1. *Mark line has no time on screen.* Done through screen fix 1. Sir's option sentence now reads the option: s06 is "To copy me likho, A true, R false, option C." followed by "Assertion true, Reason false, isi line par mark hai.", and the line stays in view for the whole of the second sentence. To keep the main path inside 100 s, the option sentence was split across two short sentences instead of the suggested single longer one.
2. *s04: let the student compare.* Status changed to "R says: only 3′→5′" (amber). Prompt changed to "Which option do you mark?". Hint changed to "Figure par naye strand ke green ends dekho, aur unhe Reason ki direction se milao." (dev/en kept in step).
3. *Add the bet.* Ask 2 has `"bet": true`, device `confidence-bet` and sure_say "Itne sure the, par ek baar ruk kar dekho.", which names no mistake. The "no signature interaction" warning has cleared. compare.py now warns that bet and confidence-bet are in 2 of 3 Biology lessons. That is justified in plan.md §7: there are only three Biology lessons so far, in different chapters; the library total is bet 8 of 34; and fit beats variety.
4. *Anti-parallel fact on the board.* s03 has a blue status "New strand is anti-parallel to its template" at 0.4, before ahL. The green "New strand grows 5′→3′" replaces it at ok:1.65. It does not contain 5′→3′.
5. *Language.*
   - s05 now says "DNA ligase inhe baad me join karta hai".
   - s01 sentence 1 now says "Reason kehta hai, DNA polymerases sirf three prime to five prime direction me polymerisation karte hain.", with the highlights retimed to 1.33 (only) and 1.4 (direction).
   - The tile now reads "Both ways".
6. *Intro sentence 1.* Now "Ghabrao mat, do statements hain, saath me check karte hain.", which is no longer a reordering of the History lesson's opening.

**Examiner (optional note, no fix):** I did not add "neeche se fork ki taraf padho" to s05. The main path was already at its limit, and s05 sentence 0 was shortened, not reopened for wording.

**Length trims, to stay inside 1-mark time:** with s06 added, the main path was 259 words (113 s, over the 112 s fail line). I trimmed it to 229 words (about 100 s) without touching any board text:
- intro sentence 2;
- s02 sentences 0 and 1;
- s03 sentences 0 and 1;
- ask 2's praise ("R me direction opposite hai.");
- s05 sentences 0 and 1;
- end sentence 0 (dropped one "aur").

**Checks after the changes**
- validate.py: PASS, 0 errors, 0 warnings, 18 voice clips.
- compare.py: PASS, 0 errors, 2 warnings (bet budget within Biology, justified in plan.md §7).
- build.py: built.
- test.js 390x844: PASS (2 asks, 0 errors, 0 overflow, 0 hidden, 0 size changes).
- test.js --wrong 360x640: PASS (4 asks, 0 errors, 0 overflow, 0 hidden, 0 size changes).
- test.js 1280x720: PASS (2 asks, 0 errors, 0 overflow, 0 hidden, 0 size changes).
- export_script.py: done.
- Contact sheets and timed s06 screenshots checked by eye.

## Round 1
- Examiner: PASS: every model-answer line on the copy word for word, mark 1 on the answer line, facts and figure match NCERT 5.8 (review/round-1-examiner.md)
- Content: FIX: answer line never readable; s04 comparison done by Sir; no signature interaction; anti-parallel fact only spoken; three language slips; intro copied another lesson's opening (review/round-1-content.md)
- Screens: FIX: answer line under the end card; rows A and R never on screen together; s04 status clipped at 360; fork tags small at 360 (review/round-1-screen.md)
Fixes for the writer:
1. s05: move the "Correct option" line, with rows A and R, into a new scene s06 with its own heading and no figure, plus a closing sentence, so the whole line is readable before the end card.
2. s02/s04: no verdict row half under the pinned fork; both rows written together in s06.
3. s04: status "R says: only 3′→5′", prompt "Which option do you mark?", hint to compare the green ends with R.
4. s04: add the bet (confidence-bet) with a sure_say that names no mistake.
5. s03: write "New strand is anti-parallel to its template" as Sir says it.
6. Language: "join karta hai", s01 Reason sentence, tile "Both ways"; new intro sentence 1.
7. fig_fork: tags C/D about 1.4× larger.
Verdict: FIX

## Round 2
- Examiner: PASS: copy marked again; all four model-answer lines present word for word, mark 1 = question marks, option logic and facts rechecked in Python (review/round-2-final.md)
- Content: PASS: all six round-1 content fixes landed; bet warning justified in plan.md §7; main path 229 words ≈ 100 s (review/round-2-final.md)
- Screens: PASS: all sheets newer than index.html, 0 errors / overflow / hidden in the three runs; 1× capture shows the full answer line with ✓ 1 for about 3–4 s at all three sizes (review/round-2-final.md)
Fixes for the writer: none. (Note only: the A/R rows now sit after the fact points, next to the answer line; no mark is lost.)
Verdict: PASS

## Colour pass
- fig_fork (only figure): template ends blue t1 (as NCERT's blue templates); new strands and arrowheads crimson s4/t4 with the dep shadow; new strands' ends stay green t3 (the s04 hint names "the green ends"); both synthesis tags purple t5; DNA ligase teal (s6/f6 dots with glow, t6 pointer and label). Five colours, no black or hard-coded hex left in our layers; NCERT's picture untouched.
- No flow lines on the strands: moving dashes would make the continuous strand look broken. No colour hints the s03 answer (eL/eR stay hidden until it is answered).
- Words, geometry, timing and parts unchanged (data-p/data-on identical; rest of lesson.json identical). validate PASS; build done; test.js 390x844, 360x640 --wrong, 1280x720 all PASS; 390x844 sheets checked by eye.

## Visual rework
- Opening (visual-first §1, two students disagree): s01 no longer reads A and R aloud. Sir tells it as a short story ("Riya aur Aman ke answers alag hain…") and underlines/highlights "one of the template strands", "discontinuous", "only", "3′→5′" on the card as he says them. A `students` block shows Riya ("R: True · Polymerase works one way only") against Aman ("R: False · One way, yes, but not that way") about 2 s after the intro. New scene s02: `two` ask (device compare-answers) "Who is right about R?", answered before any teaching, then the fork finds out why. Style is now hook `two-students`, opening `predict-first`. Hook card and intro rewritten to match. No other Biology lesson opens with `two`.
- Pictures: fig_fork.py has three new parts in the empty paper above the arms: `rOK` "Built: 5′→3′" (green, shown once the tiles ask is right), `rR` "R says: 3′→5′" (red, shown as the option ask starts) and `rX`, a red pen stroke through R's claim (drawn when the student marks (C)). The found direction and R's claim now sit side by side on the picture, struck out when the student marks (C). The duplicate amber status line was removed. NCERT picture and masks unchanged, render checked at 300 px.
- Interactions: 3 asks (two → tiles → mcq+bet), all different kinds, one roughly every 25 to 30 s. Mark decisions unchanged: the direction (tiles) and the option (mcq+bet). The `two` ask's praise ("Chalo, fork par proof dhundhte hain") and the option praise ("Aman sahi tha…") close the story.
- Kept: the teachers' copy word for word (points p1–p3, rows A/R, answer line with mark 1), the part structure (4 sections), and the facts. The scenes were renumbered s01–s07 (old s02–s06 are now s03–s07).
- Main path: 229 words ≈ 99.6 s before → 227 words ≈ 98.7 s after (limit 100 s). Talk cut in s01, s03, s07 and the intro.
- Checks: validate PASS (0 errors; 1 warning: 3 asks for 1 mark, where the profile expects 1–2 but visual-first.md §3 sets 2–3 and wins). compare PASS (0 errors, the 2 old bet warnings). build done. test.js 390x844 PASS, 360x640 --wrong PASS, 1280x720 PASS (0 errors/overflow/hidden/size changes). I looked at the 390x844 sheets by eye. Voice must be recorded again (22 clips, new and renumbered).

## Changes made (visual review)
Review applied: `review/round-v1-visual.md` (5 fixes).

1. **s01/s02: no verdict before the proof.** The Riya/Aman `students` block stays in s01 as the hook. The s02 `two` ask is now a `catch` (device `trap-word`) on the question card: "Tap the words Riya and Aman disagree about". The right target is `dir` ("3′→5′ direction"), and the wrong targets are `only`, `one` and `dis`, each with its own "phir socho" nudge. The "only" nudge is the reviewer's line. s02's two pre-lit highlights were removed, and `dir` is highlighted at `ok:0.3`. The old s02 line "…sirf three prime to five prime?" named the target, so it is now "Dono cards padho, jhagda asal me kis par hai?". The praise is "Yahi direction test karni hai. Fork par dekhte hain." "Sahi vote!" was deleted, so "Aman sahi tha" now comes only in the s05 praise. `style.opening` changed from predict-first to read-and-mark, the least-used opening. The hook stays two-students, and its card text now reads "Riya and Aman agree on one word and fight over another. Find it, then let the fork decide."
2. **s04/s05: comparison stays on screen.** The s04 status at `ok:1.65`, "New strand grows 5′→3′", was deleted. That alone was not enough: `rR` and `rOK` were still cut off at 360x640 and 1280x720. So in `fig_fork.py` both were moved to two lines each under the two synthesis tags (y 455/489), out of the top strip. The `rX` strike now crosses R's "3′→5′". Checked by eye: both labels are fully visible in `ask-s05` at 360x640 (`19_ask-s05`), 390x844 (`11_ask-s05`) and 1280x720 (`12_ask-s05`).
3. **No trap red before the ask.** `rR` is now `lb t2` (orange). The red strike `rX`, drawn when (C) is marked, is the verdict. The figure was rebuilt with `--write`.
4. **s04 sentence 0 says which strand.** It is now "Proof, left ka naya strand template se anti-parallel hai, fork ki taraf grow karta hai." The reviewer's suggested trim ("discontinuous" → "pieces me") would have added a word, not removed one. So "Ab" was dropped here, and "To" was dropped from s07 sentence 0 ("Copy me likho, A true, R false, option C."). The main path is still 227 words (about 99 s, limit 100 s).
5. **Ligase label.** `FS_LIG` went from 24 to 30, and the pointers to both gaps are unchanged. "DNA ligase" is readable at 360x640 (`26_3-0-s07`).

Not a lesson fix: the "Earlier boards" pill over a heading is already in `pipeline/KNOWN-ISSUES.md`.

The teachers' copy (p1–p3, rows A/R, the answer line with mark 1) is unchanged.

**Checks**
- validate: PASS, 0 errors, 1 warning (3 asks for 1 mark, which visual-first §3 allows). 24 clips.
- compare: PASS, 0 errors, 2 warnings (the old bet warnings).
- build: done.
- test.js: 390x844 PASS, 360x640 --wrong PASS, 1280x720 PASS. All three had 0 errors, 0 overflow, 0 hidden and 0 size changes.
- export_script: done.

The voice must be recorded again for s02, s04 and s07.

## Visual rework check
Fresh checker (did not write or fix this lesson). Read review/round-v1-visual.md and "Changes made (visual review)"; checked lesson.json, fig_fork.py/svg, and the test frames.
- validate.py rerun: PASS, 0 errors, 1 warning (3 asks for 1 mark, allowed by visual-first §3). Pattern T A:catch T A:tiles A:mcq T T.
- Test sheets (390x844 18:32, 360x640-wrong 18:33, 1280x720 18:34) are newer than index.html (18:31), so no rerun needed.
- Fix 1 landed: s02 is a `catch` (trap-word) on the question card, with no pre-lit marks. `dir` is highlighted only at ok:0.3. "Sahi vote!" is gone (0 hits), and "Aman sahi tha" now comes only in the s05 praise. style.opening is read-and-mark.
- Fix 2 landed: the "New strand grows 5′→3′" status is gone. At 360x640 `19_ask-s05`, "R says: 3′→5′" and "Built: 5′→3′" both show in full above the option sheet, and they also show at 390x844 `11_1-2-ask`.
- Fix 3 landed: rR is `lb t2` (orange) in the svg. The red strike rX appears only after (C) is marked (`25_2-0-s06`).
- Fix 4 landed: "Proof, left ka naya strand … fork ki taraf grow karta hai."
- Fix 5 landed: FS_LIG is 30, and "DNA ligase" can be read at 360 (`26_3-0-s07`), with pointers to both gaps.
- Opening: the Riya/Aman student cards appear first, and Sir tells it as a story instead of reading the question aloud. The fork carries every idea and is built part by part. There are 3 asks of 3 kinds (catch, tiles, mcq+bet).
- Copy and marks: all four model-answer lines are on the board word for word, including "Correct option: (C) … " with mark 1, matching question.json.
- Science: the fork polarity, the continuous and discontinuous strands, and ligase at the gaps match NCERT Fig 5.8.
- Screens: nothing is cut or overlapping in the frames checked. The "Earlier boards" pill is a known player issue.
- Voice for s02, s04 and s07 must be recorded again before the video (not a lesson fix).
Verdict: PASS
