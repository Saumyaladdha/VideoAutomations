# Review log: c12-prism-min-deviation-01

## Round 1
- Content: FIX. The physics is correct (δ = 30°, slider values verified). Blocking issues:
  - the slider showed δ = 30° three scenes before the student works it out, and the "angle of deviation" word card said "turns by 30°";
  - Sir did the final calculation himself;
  - s06 had no set-up and a distractor that was not a real mistake;
  - the figure bent the ray inside the glass, with no normals and no δ marked;
  - an invented source label.
  Full review: review/round-1-content.md.
- Screens: not reviewed in round 1 (the tests were stale); done in round 2.

Fixes for the writer: 1–10, as listed in review/round-1-content.md.

Verdict: FIX

## Changes made (round 1)

Writer: `lesson-writer`. Scenes are renumbered s01–s08: Read (s01, s02) · See it (s03) · Solve (s04 catch, s05 mcq, s06 tiles) · Check (s07 slider) · Write in exam (s08). Pattern: `T T T A:catch A:mcq A:tiles A:slider T`.

1. **Fix 1:** I moved the slider after the calculation, into a new "Check" section (s07) placed before "Write in exam".
   - s07 uses the reviewer's set-up. Sir shows i = 30° (δ = 33.6°) and then swaps to i = 65° (δ = 34.1°).
   - "increase karo" became "increase karein", and "slider se dhoondo" became "slider se dhoondte hain", so Sir no longer gives a command.
   - The slider starts at i = 65°, the state already on the figure, so nothing jumps. Each state's label shows i and e, the goal status is "smallest δ = 30.0°: our answer ✓", and the new `ok_say` and both green lines are in. The "matches the slider" line is gone.
   - s03 keeps st0, with the status "i = 30°: δ = 33.6°". It shows the δ marking at 2.5, has the new sentence 3, and writes the green "i = e ⇒ minimum deviation" at 3.6.
2. **Fix 2:** s06 is now a tiles ask with the given set-up, board lines and feedback.
   - "jod diya" became "add kar diya".
   - The tiles are in ascending order: 30° ✓, 90°, 150°. The right answer's position now differs in every ask: catch 3rd, mcq 2nd, tiles 1st.
3. **Fix 3:** s05 has the three set-up sentences.
   - "Yaad hai," opens the recall sentence, and "jodo" became "add karo".
   - New board lines: "here i = e: minimum deviation case" at 0.8 and "δ = bend at entry + bend at exit" at 1.5. A heading, "Now find the deviation", keeps the screen light.
   - Options: δ = i + e / δ = i + e − A ✓ (middle) / δ = (n − 1)A, each with the given nudge. "chhota" became "small".
4. **Fix 4:** `figures.prism` is rebuilt by `fig_prism.py`. The generator was not run.
   - M sits at the midpoint of the left face, (146.0, 115.5), and st0–st4 are recomputed.
   - Each state has its own δ marking, lbd0–lbd4: the incident ray continued (dashed), the emergent ray traced back (dashed), an arc where the two meet, and the letter δ. For st2 they meet at (200.0, 101.0).
   - The goal state has dashed normals at its entry and exit points, with i and e arcs (`nrm`). "i = 45°" and "e = 45°" sit between each ray and its normal.
   - The ∥ dotted line moved from st2 into `lbpar`, so it no longer marks the goal while the student slides.
   - Also added: an apex arc, "A = 60°" moved just outside the apex, and arrowheads on the rays.
   - Checked in Python: every bend is within 0.04 px of its face, Snell's law holds at both faces, and every e and δ label matches n = √2. Checked in Chrome at 390 px wide: every label clears every line by at least 2.5 px (`figcheck/`).
5. **Fix 5:** both word-card examples are changed as given.
6. **Fix 6:** s04 has the new `say`. The "minimum deviation" line is removed, and the prompt and the "3/4" nudge are as given.
   - The praise pays off the hook: "Yahi tha wo ek word: deviation."
   - The last praise line now ends "aur yahin marks kat-te hain".
   - The right option is listed last.
7. **Fix 7:** `source.label` is now "Practice question", and the hook title is "Practice · Class 12 · Ray Optics · 2 marks". **c10 is not changed:** this round was limited to this lesson's folder.
8. **Fix 8:** s01 sentences 0, 2 and 3 and s03 sentences 1 and 2 are as given.
   - s03 now writes "the ray bends towards the base, twice" at 1.6.
   - s02's "three by four" became "three-fourth", to match.
   - The slider hint is rewritten for a slider that starts at 65°.
9. **Fix 9:** intro sentences 0 and 2, the hook text and the end `say` are as given.
   - In the end line Sir says "delta equal to i plus e minus A" in words.
   - The lab real-life line is added.
   - s08 now opens "To ab exam me aise likho."
10. **Fix 10:** validate passes (0 errors, 0 warnings) and compare passes (0 errors, 0 warnings). `script.md` is exported and `index.html` rebuilt. The tests pass at 390×844 (wrong answers first), 360×640 (wrong answers first) and 1280×720. Every run reaches the end with 0 errors, 0 overflow and 0 size changes. **For the screen review:** at 360×640 the figure is limited by height, so its 15 px labels look small.

## Round 2
- Content: FIX. All 10 round-1 fixes landed and the physics and figure are verified. Three new problems; full review: review/round-2-content.md.
- Screens: pending. The tests ran before voice and before the player fixes, so the screen review follows the rebuild.

Fixes for the writer (exact text in review/round-2-content.md):
1. s06 shows "δ = 45° + 45° − 60°" before the ask, so the student only does 90 − 60. Write the values at 1.5, and put the substitution on "ans" and the result on "ok:1.3". Board only.
2. s04's slip sounds staged and echoes c10 s07. Sir shows the answer many students write instead. Re-voice s04 and s04_ok.
3. s08 and end.title repeat c10's exam-scene template. New s08 lines, and the end title becomes "You spotted the one word!". Re-voice s08.

Verdict: FIX

## Changes made (round 2)

1. **s06, board only:** at 1.5 the board now writes "i = e = 45°,  A = 60°". On "ans" it writes "δ = 45° + 45° − 60°", and on "ok:1.3" it writes "δ = 30°" in green. No clip changed.
2. **s04:** `say[2]` is now "Exam me kai bachche is line ke baad pen rok dete hain…" and `say[3]` is now "Tum question se mila ke batao, kya yahi poocha tha?". The `fake` line moved from 2.6 to 2.8. The right option's praise `say[3]` is now "Jo 45 likh ke ruk gaya, uske yahin marks kat gaye." The prompt, options, nudges, strike and red line are unchanged.
3. **s08 and `end.title`:** `say` 0–3 are the new "teen lines" sentences, and the sheet and `sheetrow` timings are unchanged. `end.title` is now "You spotted the one word!".
4. **Checks:** validate passes, compare passes, and `compare --all` passes, each with 0 errors and 0 warnings. `script.md` is exported.
   - Clips to re-voice: `s04`, `s04_ok`, `s08`.
   - Voice, build and test were not run; the orchestrator runs them after the player change.

## Round 3
- Content: PASS. The round-2 fixes landed; the physics and every slider value are re-checked; it does not share a template with c10 (review/round-3-content.md).
- Screens: PASS. The figure is right in all 5 slider states, nothing gives an answer away, and the 360 px labels are small but readable (review/round-3-screen.md).

After the review, two changes were covered by a re-test:
- the reviewer's optional fix 1: the s01 mark on "3/4 of the angle of the prism" is now an underline, not a circle (a circled long phrase jumped lines);
- the shared player fixes: the end card text, and clearing the strike on the question's words after a catch.

Verdict: PASS

## Video review (round 1)
- Video check: PASS · 0 errors · 1 warning: the end card stood still for 21 s while Sir spoke (video/videocheck.md)
- Video review: PASS, with one [player] fix: the end card had no subtitle and did not change during the end line, and the points showed twice. Notes: the "inside ray ∥ base" label comes about 10 s before Sir says it (optional) (review/video-round-1.md)
Video verdict: PASS

## Changes made (video round 1)
- [player] End screen, for every lesson: Sir's closing words now show in the end card as he speaks. The remember points are written on the board one by one as he says them (`end.remember_at`), and their room is kept so nothing moves. The card no longer repeats the points, which also brings "Watch the lesson again" above the fold on small phones.
- [lesson] `remember` reordered to the order Sir says them (δ, not i → i = e ⇒ minimum deviation → δ = i + e − A), and `end.remember_at` = [1.05, 2.12, 2.6]. No spoken words changed, so the voice is the same (voice.py: 0 to record).
- Tests: all 3 sizes PASS. The video was recorded again for round 2.
Video verdict: FIX (changed after round 1: the new recording needs its own review)

## Video review (round 2)
- Video check: PASS · 0 errors · 0 warnings: the 21 s still end card is gone (video/videocheck.md)
- Video review: PASS: the round-1 fix landed (points written 0.7–0.9 s before Sir says each one, nothing jumps, his words readable in the card, end card complete). Follow-ups: subtitles lead the voice by 1–2.5 s (player, logged in KNOWN-ISSUES); the "inside ray ∥ base" label timing (optional) (review/video-round-2.md)
Video verdict: PASS

## Changes made (signature interactions)
1. `style` is now common-mistake · read-and-mark · explain-then-solve · sir-dictates · real-life-link, and every ask has a `device`.
2. Hook: `hook.text` is "Most students write 45° here and lose the marks. Can you see why?". Intro sentences 1 and 2 are rewritten to match and do not give away 30°.
3. s04: the catch is now a `sort` (given-or-asked) with bins Given / To find and 4 cards: i = e, angle of deviation, equilateral prism, each = ¾ of A. The two cards students misplace have their own nudge, there is a hint for the others, and the new `ok_say` says only δ is asked (45° is i, not δ). Sir's set-up (i = 45° first) is kept and his last sentence is now the question.
4. s04 board: the question card, i line, "Answer: 45°" and its strike are kept. The `dev` piece is now highlighted while Sir says "angle of deviation", and the red line now reads "to find: only δ (45° is i, not δ)".
5. s05: added `"bet": true` and a `sure_say` ("Itne sure the… Ray ke dono bends yaad karo, phir socho."). The device stays choose-formula.
6. s07: the slider is now an `aim` (explore-by-moving) on a live `prism` item {A 60, n 1.4142, i 30, graph}. It has goal {i 45, tol 1.5}, range [28, 75], a set-up that says what to drag and what to watch, and a hint. The section's `fig`, swaps and status lines are gone, and the figures in s01 and s03 are unchanged.
7. s07 `ok_say` sentence 1 now states the rule ("when i and e are equal, both 45°…") rather than "here both are 45°". The drag stops anywhere within 1.5° of 45°, so the readout can show i = 44°, e = 46.0°.
8. Knock-on, s02: the Given | Asked block and "Hume angle of deviation nikalna hai." gave away the sort, so they are removed. s02 now writes "A = 60° (equilateral)" and "i = e = ¾ A", and its title is "In symbols".
9. Knock-on, screen only: the "angle of deviation" word card no longer says "we must find", and `end.title` is "You didn't stop at 45°!" (the "one word" hook is gone).
10. Checked in Python: for n = √2, i = 45° gives δ = 30.000°, which is the minimum over 28°–75°. i = 30° gives 33.6° and i = 65° gives 34.1°. With the player's n = 1.4142, the readouts round to 30.0°.
11. Checks: validate PASS (0 errors, 0 warnings). compare PASS with 2 warnings: the same opening and skeleton as c10 (as specified), and the "Read … Write in exam" part titles, which were already there. Tests PASS at 390×844, 360×640 (wrong answers first) and 1280×720 with 0 errors, 0 overflow and 0 size changes. `script.md` is exported.
12. These clips need voice: intro, s02, s04, s04_ok, s04_w1, s04_w3, s04_hint, s05_sure, s07, s07_ok, s07_hint. s04_w0 is no longer used.

## Round 4 (signature interactions)
- Content: FIX: the physics is right; the aim ask ended before the student saw δ rise again; on Sure-and-wrong the bet replaced the option's own nudge; the sort hint did not end "phir socho"; the part titles repeated c10's (review/round-4-content.md)
- Screens: FIX: the circuit class ".cf" broke the card footer icons in every lesson; the δ graph's fixed axis hid the dip (review/round-4-screen.md)
Fixes:
1. [player] Aim: finish only on release near the goal, after dots on both sides (goal ± 3); test, video and idle sweep past the goal and back; graph axis fitted to the prism's own range.
2. [player] Bet: on Sure-and-wrong, the short sure line plays, then the option's own nudge.
3. [player] The drawing classes were renamed (cir*, prz*), so none clashes with the card footer (.cf) or the subtitles (.ct).
4. [lesson] s07: "dono taraf ghuma ke dekho", the new ok_say[1] and hint, "Yahan ray ki tail…", and the green line timed to "sabse kam"; s05: sure_say cut to one sentence, and the bet set up in Sir's question; s04 hint ends "phir socho"; parts renamed "Equilateral prism" and "Three exam lines".
Verdict: FIX

## Changes made (round 4)
All four fixes above are applied. Voice redone: s04_hint, s05, s05_sure, s07, s07_ok, s07_hint.
Why the opening (read-and-mark) and skeleton (explain-then-solve) are the same as c10: it is a different chapter, the s01 marking of the question feeds the s04 sort, and the signature interactions differ completely (sort, bet, aim against two, circuit, order).

## Round 5
- Content: PASS: every round-4 fix landed; physics re-solved; all 23 clips match (review/round-5-content.md)
- Screens: FIX: all four round-4 fixes landed. At 1280 the last praise line scrolled the live prism fully out of view; the ray and the dots turned green during the drag, before it was found (review/round-5-screen.md)
Fixes:
1. [player] engine.js edgeSnap never hides a figure or a tall block (cut at the top is better than gone).
2. [player] asks.js aim: green only once the goal is reached; the "both ways" nudge is spoken (s07_hint); the test, video and idle sweep go as far past the goal as they started before it, so the U is even.
3. [player] engine.js setBoard figure carry (found in c10 round 5): the fading board stays where the view was, and no blank box covers the figure.
Verdict: FIX

## Changes made (round 5)
Fixes 1–3 applied in pipeline/player/; the lesson is unchanged.

## Round 6 (screens only; content passed in round 5)
- Screens: FIX: the round-5 player fixes landed (no figure scrolled away, no early green, the fading board stays in place), but the figure carry between boards never worked in any lesson: the new figure started hidden, so carryFig measured nothing and the figure blinked or came back lower (review/round-6-screen.md)
Fixes:
1. [player] engine.js setBoard: the carried figure is shown before it is measured, so it glides; the fading copy hides its figure only when the carry starts; the live figure's wrapper is transparent during the 0.42 s carry.
Verdict: FIX

## Changes made (round 6)
Fix 1 applied in pipeline/player/engine.js, as the reviewers tested on the running page. The lesson is unchanged. It is checked in motion by frame captures across the board changes, and then by the video review.

## Round 6 check (after the fix)
- Tests: all three sizes PASS with the final player (in test.js, a figure's size is not compared while it glides to a new board).
- Motion: frame captures across the board changes (c10 s02→s03 and s07→s08, at 390x844, every ~60 ms) show the figure gliding into place, with no blink, no blank box and no old working in its place. Captures are in the session scratchpad (r6/V390_*).
- Content passed in round 5, and round 6's only fix is verified above. This is the third round for the version with signature interactions, so the lesson goes on to the video review, which watches the motion again in the real recording.
Verdict: PASS

Video verdict: FIX (the lesson changed after the last video review: the new recording needs its own review)

## Video review (round 3)
- Video check: PASS (video/videocheck.md)
- Video review: PASS: the new recording with the sort, the bet and the live-prism aim plays in sync, with no dead air beyond answer time (review/video-round-3.md)
- After the review: the hint clip s07_hint was voiced again. It is not played in this recording, so the video stands.
Video verdict: PASS
