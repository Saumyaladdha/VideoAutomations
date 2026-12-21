# Review · c12-math-integrals-01

Round 1 reviews: `review/round-1-examiner.md` (PASS, 0 fixes), `review/round-1-content.md` (FIX, 3 fixes; the first pass and its changes are in `review/round-1-content.first-pass.md`), `review/round-1-screen.md` (FIX, 2 fixes).

## Changes made (round 1)

Examiner: no fixes (PASS). Nothing changed on the copy: all 16 blocks keep the teachers' words and order, and the 1 mark stays on "Answer : (A)".

Content review:
1. **s02 sentence 3 now says where the 10 comes from.** "Limits 2 se 8 hain, to x ko 10 minus x banao, 8 minus x nahi." became "a plus b, 2 plus 8, 10 hai; to x ko 10 minus x banao, 8 minus x nahi." (dev "ए प्लस बी, टू प्लस एट, टेन है, तो एक्स को टेन माइनस एक्स बनाओ, एट माइनस एक्स नहीं।", en "a + b is 2 + 8, which is 10; so turn x into 10−x, not 8−x."). Block 3 moved from 2.55 to 2.6, on "10 minus x banao". Main path is now 252 words (≤ 253), so "Ab" in s04 did not need to go.
2. **Wording.** s03 s1 "Ab simplify karo:" → "Ab simplify karte hain:" (dev "अब सिंप्लिफ़ाई करते हैं", en "Now let's simplify"); block 4 stays at 0.5. s04 hint "Dono numerators jodo, …" → "Dono numerators add karo, phir denominator se milao." (dev "ऐड करो").
3. **plan.md updated to the lesson as built.** "In one line", §1 marks table (x → 10−x is Sir's, with a+b = 10 spoken; the sum-to-1 decision is the student's Ask 1), §2 block timings (block 3 s02 · 2.6; 7 s04 · "ans"; 8, 9 s05 · 0.3, 0.65; 10 "ans"; 11 "ok:1.6"; 12–16 s06 · 0.5, 0.85, 1.3, 2.0, 3.0), §3 question-card marks, §4 six scenes with Ask 1 in full (½ / ✓1 / 2, "Bilkul!", device `compute`) and Ask 2 in s05, §5, §6 device row, §7 word table (252), §8 notes 1, 2 and 6.

Screen review:
1. **s05: "= 8−2" 0.6 → 0.3 and "= 6" 0.92 → 0.65.** At 1x (`test.js --rate 1`, 390x844 frame 20 and 360x640 frame 19) both lines are on the board during "Ab A aur R judge karo…", before the "Which option gets the 1 mark?" card opens. Copies: `test/realspeed-1x/390x844_s05-before-ask.png`, `test/realspeed-1x/360x640_s05-before-ask.png`. In the standard 3x run the card can still open while "= 8−2" is being drawn. That is a test artifact: the pen animation is not sped up with RATE (plan.md, Needs 6).
2. **s06: "Hence, both (A) and (R)…" 2.2 → 2.0, and the last sentence split in two** as the review allowed: "Dono true, aur R explain karta hai." / "Answer A, poora 1 mark." (no words added). "Answer : (A)" is now at 3.0, at the start of its own sentence. Checked frame by frame at 360x640, 1x: "Answer : (A) ✓1" is on the board, fully visible, while the caption reads "Answer A, poora 1 mark.", before the end card (`test/realspeed-1x/360x640_s06-answer-line.png`). s06 now has 4 sentences; the clip count is unchanged at 18.
- Minor items (the "Earlier boards" pill over the first line in a glide, the small limits and the highlight box on the question card) are in the shared player: not changed here. They should go to `pipeline/KNOWN-ISSUES.md`, which the writer does not edit.

Reran: validate PASS (0 errors, 0 warnings, 18 clips) · compare PASS (0/0) · build · test 390x844 PASS · test 360x640 --wrong PASS · test 1280x720 PASS (no errors, overflow, hidden items or size changes) · export_script (script.md rewritten). Sheets at 390x844 looked at.

## Round 1
- Examiner: PASS: all 13 model-answer lines on the copy in the teachers' order and words, 1 mark on "Answer : (A)", every number checks (review/round-1-examiner.md)
- Content: FIX: no blocking failure; s02 did not say 10 = a+b, two wording slips (s03 "simplify karo", s04 hint "jodo"), plan.md out of date (review/round-1-content.md; first pass in review/round-1-content.first-pass.md)
- Screens: FIX: s05 "= 8−2"/"= 6" arrived after the MCQ card opened; s06 "Answer : (A)" arrived only with the end card (review/round-1-screen.md)
Fixes for the writer:
1. s02 sentence 3: "a plus b, 2 plus 8, 10 hai; to x ko 10 minus x banao, 8 minus x nahi."; block 3 at 2.6.
2. s03 s1 "Ab simplify karte hain:"; s04 hint "Dono numerators add karo, phir denominator se milao."
3. plan.md updated to the lesson as built.
4. s05: "= 8−2" at 0.3, "= 6" at 0.65.
5. s06: "Hence, both (A) and (R)…" at 2.0; last sentence split; "Answer : (A)" on "Answer A".
Verdict: FIX

## Round 2
- Final review: PASS: every round-1 fix landed; validate PASS (0/0, 18 clips), compare PASS (0/0); the three test runs (18:11–18:13, newer than index.html) are clean and every sheet was looked at; the 1x frames show "= 6" before the s05 card and "Answer : (A) ✓1" with "Answer A" before the end card; the copy matches the model answer line for line; all numbers recomputed (a+b = 10, sum of integrands = 1, 8−2 = 6, I = 3, answer (A)) (review/round-2-final.md)
- Not blocking (orchestrator): add to KNOWN-ISSUES the 3x pen lag in test.js, the "Earlier boards" pill over the first line in a glide, and the small limits and highlight on the question card; at step 10, check that "Answer : (A)" shows at 1280x720 before the end card.
Fixes for the writer: none.
Verdict: PASS

## Visual rework
- **Opening: "what would you do".** Sir no longer reads the question. In s01 he tells the story in two sentences over a new exam-desk picture (`desk`: the question paper, a clock with one minute left, the A–D answer bubbles), built part by part, and highlights the limits, "= 3" and "f(a+b−x)" on the question card as he names them. In s02 the student plays the student: a `pick` on three move cards on the desk (integrate head-on / use R: x → a+b−x / guess a letter). The right card glows. Each wrong card gets its own nudge. Style opening is now `predict-first`, which differs from the other two Mathematics lessons (`given-first`).
- **Visual anchors.** In Test the claim, a `mirror` figure: the number line from a = 2 to b = 8 shows x and its mirror 10−x about 5, drawn as Sir says "a plus b, 10". It pulses when 10−(10−x) gives back x. Below it, the numerators of (1) and (2) appear as two bars over the dashed common denominator. On the tiles answer they swap into one bar that fills the denominator exactly, "= 1". In The letter, a `verdict` figure: an Assertion card and a Reason card, each ticked true, an arrow "R gives A", then the Answer (A) bubble. All geometry is computed in `fig_integrals.py` (the sum of the two parts at x = 3 is asserted to be 1). `make_lesson.py` imports the figures. Renders were checked.
- **Asks: 3** (pick "your move" · tiles "the fractions add to 1" · mcq + bet "which option"). No kind repeats in a row, and there is no slider. Scenes were renumbered s01–s07.
- **Kept:** all 13 model-answer lines word for word, the 1 mark on "Answer : (A)", the three sections, and every number.
- **Main path:** 252 words ≈ 110 s before → 245 words ≈ 107 s after (limit 110 s). To make room, Sir's question reading, the second intro sentence and s02's "cannot integrate directly" line were cut, along with the padding in s03, s05, s06 and s04.
- **Checks:** validate PASS (0 errors, 1 warning: "3 asks for 1 mark (expected 1 to 2)" from the Maths profile; visual-first.md asks 2 to 3 for 1 mark and takes precedence). compare PASS (1 library warning: pick budget). build. test 390x844 PASS, 360x640 --wrong PASS, 1280x720 PASS on the rerun (the first run flagged a timing-only cut-off). The 390x844 sheets were looked at, and script.md was re-exported. The desk figure was cut to 150 high so that it and the question card fit together at 360x640.
- Needs a fresh review round and voice (23 clips, none recorded).

## Changes made (visual review)

Applied every fix of `review/round-v1-visual.md`. The teachers' copy (13 model-answer lines, word for word and in order) and the 1 mark on "Answer : (A)" are unchanged. The main path is now 241 words, about 105 s (limit 110 s).

1. **The pick is now a `two` ask on the trap.** The "Pick a move" scene is deleted, along with its pick, the `cards` and `okmove` desk parts, and their reveals. The `omr` bubbles now show in s01 at 1.3. The desk figure is shorter (150 → 100 high) because the empty card row is gone. In s02 ("Replace x"), sentence 1 is now "Ab x ko kya banaye?" followed by "Riya aur Aman alag-alag likhte hain: kaun sahi hai?". This was split in two because validate.py fails a `hi` field that holds two sentences, and an ask must come right after its question. There is a `students` board item at 1.3 and the ask `two / compare-answers` "Who changed x correctly?". The options are Riya, Aman (ok) and Both, with the nudges the review gave. The "Both" nudge now says "x ko alag-alag badla" instead of "integral alag", to match the shorter cards (see below). Aman's praise is "Aman sahi hai!" plus the reason; "Sahi!" was flagged by compare.py as a repeated praise opener. The equation "I = ∫…(10−(10−x))…" is now written on `ans`. `style.opening` is now `wrong-answer-first`, which is true: Riya's wrong substitution comes first and the student finds the error. The section titles are now "Riya's last minute" and "Riya or Aman?".
   - **Changed from the review's spec:** the students' cards show "b = 8, so / x → 8−x" and "a+b = 10, so / x → 10−x", not the full integrals. At half the board width, the full fractions wrapped into tall stacks. validate.py warned about them, and at 360x640 and 1280x720 they pushed "Adding (1) and (2)," under Sir's bar (test FAIL). The decision being asked about, which is what x becomes, is still on both cards. The full integral is still written on the board right after the answer.
2. **Mirror figure in s02:** only `nl` (0.25) and `x` (1.0) show before the ask. `ab`, `mid` and `mx` now show on `ans`, so 10−x does not appear before the student chooses.
3. **No giveaway bars:** parts `p1` and `p2` are removed from `mirror()`, and so are their two `show` items in s04. `den` stays at 1.4. On `ans` the swap `den → j1, j2, one` still fills the box.
4. **Mirror size and labels:** the viewBox is now 400 × 168 (number line at y 50, a/b labels at 100, den/j row at 116). Tick numbers, "a = 2", "b = 8", "a + b = 10", "√(10−x)", "√x" and "same denominator: √x + √(10−x)" are now `lb` (19), not `lb sm`. The denominator text still fits on one line. At 360x640 this is about 16 css px. Checked with render_svg.js (all parts, and the den-only state).
5. **A named person:** s01 sentence 0 is now "Riya exam hall me hai, ek minute bacha hai; …" (dev and en to match). Riya carries into the two ask, where her own trap (b−x) is the question.

Checks: validate.py PASS (0 errors; 1 warning, "3 asks for 1 marks", which visual-first allows). compare.py PASS (0 errors). Its 2 warnings, bet and confidence-bet in 2 of 3 Maths lessons, come from the mcq+bet that the review said to keep; the old pick warning is gone. build.py done. test.js PASS at 390x844, 360x640 --wrong and 1280x720 (hidden 0, overflow 0). export_script.py rewrote script.md. Voice is not recorded yet (22 clips).

## Visual rework check

Fresh checker; I did not write or fix this lesson.

- Read round-v1-visual.md and "Changes made (visual review)". All 5 fixes landed:
  1. The s02 pick is gone. s02 now has the `students` board (Riya "b = 8, so x → 8−x", Aman "a+b = 10, so x → 10−x") and a `two` ask, "Who changed x correctly?". The ask order is now two → tiles → mcq+bet. The full substituted integral is written only after the answer. The shorter cards were a reasoned change from the spec: they avoided wrapping and an overflow failure. The decision being asked about is still on both cards.
  2. The mirror figure shows only the number line and x before the ask. a+b = 10, the mid line and 10−x appear only after Aman is chosen (360x640 frames 05–09 against frame 10).
  3. No p1/p2 bars are left in fig_integrals.py. Before the tiles only the dashed "same denominator" box shows. The √(10−x) | √x = 1 fill comes after the tap.
  4. The mirror figure is shorter, and its labels are readable at 360x640: a = 2, a+b = 10, b = 8 and the denominator text are on one line.
  5. Riya is named in s01 and carries into the two ask. `style.opening` is `wrong-answer-first`, which is true.
- validate.py: PASS, 0 errors and 1 warning (3 asks for 1 mark, which visual-first allows). Pattern T A:two T A:tiles A:mcq T.
- Tests: the 390x844 and 360x640-wrong sheets (18:43–18:44) are newer than index.html (18:43:12), so I did not rerun them. In report.json, errors, overflow, hidden and sizeChanges are all empty. I looked at every sheet. Nothing is cut off or overlaps. Cards do not cover the deciding lines. Wrong-path nudges show and end in a retry.
- First thing on screen: the desk picture (paper, clock "1 min left", OMR) at 0 s. Sir tells it as a scene ("Riya is in the exam hall…") and does not read the question aloud.
- The student stays busy: there are three asks spaced through the lesson, and the longest stretch without one is about 28 s.
- Copy: all 13 model-answer lines are present, including "Hence, Assertion (A) is true.". The only mark is "mark": "1" on "Answer : (A)". The question has 1 mark. Maths: a+b = 10, 2I = ∫1 dx = 6, I = 3, answer (A). This is correct.
- Giveaways: the OMR bubbles are empty until the end. The ✓ true marks and the (A) bubble show only after the bet.
- Note, not a fix: during the glide, a few frames show half-drawn fragments of the next line (for example 360x640 #12, the "√ √" above the cards). This is ordinary write-on motion. Check it in the video.

Verdict: PASS

## Figure polish

Figures only: no sentence of Sir's, no line of the teachers' copy and no mark was changed (lesson.json is identical outside `figures`; build.py: 22 clips, 22 with audio). Every part name is kept with the same meaning and the same start state; the script is `fig_integrals.py`.

- **desk** (s01): redrawn. It was a flat gold box holding a white rectangle, a bare circle for a clock and four plain rings. It is now Riya's desk as she sees it: a light wooden top with grain, a soft edge shadow and her pencil lying on it (part `desk`, there from the start); the question paper as a stapled sheet with a folded corner and a shadow, same text (part `paper`); her wristwatch with a teal strap, a glass shine and the hands at 12:59, the last minute a crimson sliver before 12 (part `clock`; the old wedge was 30°, which reads as 5 minutes); the answer sheet with timing marks down its edge and the four bubbles (part `omr`). viewBox 400 × 104 (was 400 × 100).
- **mirror** (s02 to s05): redrawn lightly, the maths untouched. The number line from 2 to 8 is now a wooden scale with integer and tenth ticks (`nl`), x and 10 − x are round-headed pins in the same blue and orange (`x`, `mx`), and a small gold-framed mirror stands on the scale at 5 where the dashed line was (`mid`). The empty denominator box is a tray (`den`) and the two numerators are bevelled blocks in the same green and purple, widths still computed from the integrands at x = 3 (`j1`, `j2`, `one`). Nothing new is on at the start, so the mirror, 10 − x and a + b = 10 still appear only after the "Riya or Aman" ask, and the blocks only after the tiles ask. viewBox 400 × 170 (was 400 × 168).
- **verdict** (s06): redrawn. It was two rounded boxes, an arrow and a ring. It is now a cork pin board in a wooden frame (new part `board`, there from the start): the Assertion and the Reason are paper notes with a pin, a folded corner and a shadow, in the same teal and gold (`ca`, `cr`); each "✓ true" is a green rubber stamp (`ta`, `tr`); "R gives A" is a pink thread from R to A with a tag tied to it (`link`); the answer is an answer strip with bubble A filled in (`ans`). viewBox 400 × 150, as before.

Checks after the redraw: check_figures (no figure runs past its edge), validate PASS (0 errors, the same 1 warning as before), compare PASS, build 22 of 22 clips with audio, test.js PASS at 390x844, 360x640 --wrong and 1280x720 (0 errors, 0 overflow, 0 size changes). The recorded video in `video/` still shows the old figures: record again (step 10) before packaging.
