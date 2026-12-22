# Final check · c12-phy-moving-charges-01

5 marks · derivation (3) and numerical (2) · Field on the axis of a circular loop · checked 21 Dec 2026.
Judged: `lesson.json` saved 17:51, `index.html` built 18:35, screenshots taken 18:58 to 19:02 (newer than both, so the pictures show the lesson as it stands). Nothing was edited except this file.

## A. The asks

| Scene | Kind | On the board and said before the ask opens | Verdict | Why |
|---|---|---|---|---|
| s02 | pick on the figure (3 spots) | Hook and intro: "Every element gives a tilted field at P. Which way will the net field point?" Figure: loop, I, axis, P, dl, r, dB, its two components dB_x and dB_⊥, then dl′ and its r. Status line "dB is perpendicular to r". dB′ is **not** drawn. | pass | The result is no longer named anywhere before the ask (fix 1 of the first review applied). The student must picture dB′ as the mirror image and resolve it; "dB_x" and "the whole dB" are the two real slips. Earns the 1-mark cancelling line. |
| s04 | tiles (3) | Point "Resolve dB … equal and opposite, so they cancel" [1], "Add the axial components: from the figure,", θ marked at P between dB and the axis, the two right angles pulsed. cos θ = R/r is written only after the answer; θ at the element appears only after the answer. | pass | θ sits at P, the triangle is at O: the student must carry the angle across using dB ⊥ r. x/r is the usual slip, R/x is tan. One right answer (cos θ = sin of the angle at P = R/r). |
| s06 | mcq (4 values) | Only the Given (N = 100, R = 10 cm = 0.1 m, I = 2 A) and To find. Sir: "What is the field B₀ at the centre of the coil?" No formula, no "x = 0", no "× N". | pass | The student must put x = 0 in result (a), multiply by N and compute. All four values recomputed: 1.26 × 10⁻³ T right; 1.26 × 10⁻⁵ T (N left out), 4.0 × 10⁻⁴ T (μ₀NI/2πR, straight wire), 2.5 × 10⁻³ T (the 2 dropped). Earns 1 mark. Fixes 3 and 4 of the first review applied. |
| s08 | tiles (3) | "Point where B = B₀/8:" and B/B₀ = R³/(x² + R²)^{3/2} = 1/8. Sir: "R is 10 cm: so what is x?" | pass | The set-up is written and the student produces the result (allowed by R7). 17.3 cm right (√3 R); 20 cm is stopping at 2R (the trap); 26.5 cm is √7 R (the power 3/2 ignored). Earns 1 mark. |

No confidence step anywhere ("Sure / Think so / Guessing" not in `lesson.json`). Four asks for 5 marks, one choose-one. First ask at 18 s.

**Numbers recomputed in Python.** B₀ = 4π × 10⁻⁷ × 100 × 2 ÷ (2 × 0.1) = 1.2566 × 10⁻³ T (100 × 2 ÷ 0.2 = 1000; 4π = 12.566). x = √3 × 10 cm = 17.32 cm, and R³ ÷ (x² + R²)^{3/2} = 0.125 there. One turn 1.257 × 10⁻⁵ T; μ₀NI/2πR = 4.0 × 10⁻⁴ T; μ₀NI/R = 2.51 × 10⁻³ T; √7 R = 26.46 cm; 2R = 20 cm.

**Derivation, line by line.** dB = (μ₀/4π) I dl sin 90°/r², r² = x² + R² [½]; resolve and cancel [1]; cos θ = R/r = R/(x² + R²)^{1/2} (θ between dB and the axis, as drawn); B = ∮dB cos θ; × 2πR [1]; B = μ₀IR²/2(x² + R²)^{3/2} [½]; direction by the right-hand thumb rule. All correct, same steps and marks as the teachers' answer (3 + 2 = 5). Direction of the figure checked by hand: dl out of the page at the top, r̂ down-right, dl × r̂ is up-right and perpendicular to r; net B points away from the loop along the axis, which agrees with the current arrow.

**Wording.** Praise 10 to 13 words (word + reason). Nudges 12 to 16 words, all end "phir socho". No spoken sentence over 16 words. Wrong answers get "No problem!", not "Correct!". Prompts can be understood without the voice. "lagbhag" is gone ("about").

**First review (`ask-review-1.md`), fix by fix.** 1 applied (intro and hook no longer give the result). 2 not applied (it was the "better still" alternative; with fix 1 the ask passes as it is). 3 applied (values; four options, as an mcq). 4 applied. 5 applied (new prompt). 6 applied.

## B. Screens

Looked at: all four contact sheets of `test/360x640-wrong/`, the three of `test/1280x720/`, and singly 03, 07, 11, 13, 20, 22, 29, 30, 31, 38, 39, 40 (360x640), 27 (1280x720), 10 and 27 (390x844).

Faults:

1. **End card, model answer not complete** (`test/360x640-wrong/40_end.png`, `test/390x844/27_end.png`, `test/1280x720/27_end.png`). Part (b) is two bare results: "B₀ ≈ 1.26 × 10⁻³ T" and "x ≈ 17.3 cm". No formula, no substitution, no ratio: a student who copies this writes two numbers for 2 marks. Part (a) jumps from dB to "B = μ₀IR/4π(x² + R²)^{3/2} × 2πR" with no cos θ line (where the R and the power 3/2 come from) and has no direction line.
2. **A cancel cross sits on the x dimension line** (`test/360x640-wrong/11_2-0-s04.png`, `13_ask-s04.png`, `test/390x844/10_ask-s04.png`). The lower red ✕ is drawn on the right end (arrowhead and tick) of the dimension line "x", just below P. It reads as if the end of x were crossed out. On screen through s04 and s05, and at the s04 ask.
3. Small: on the s02 card the choices read "dB x, dB ⊥ or the whole dB" (`03_ask-s02.png`): the x is not a subscript, unlike the figure's "dB_x".
4. Small: in the s02 figure dB_⊥ is dashed and dB_x is solid before the ask (`03_ask-s02.png`). Same colour (good), but the different line style singles one out.
5. Small, shared player: at 360x640 the s04 card slices the last line of the "Resolve dB" point (`13_ask-s04.png`), and on the end screen the "20 XP in this question" chip is half under the card (`40_end.png`; also `1280x720/27_end.png`). The figure and the answer block are not affected.

Clean otherwise: nothing else covered or cut, all options fully visible, what to tap is marked (three dashed boxes, 55 to 69 px) and named in the card, the figures are textbook figures (loop, vectors, triangle; a B against x graph with the coil), the 3/2 powers are readable on the phone, each part ends with its marked answer line, no Devanagari and no draft tag on screen, the question is one tap away at every ask. End lines are not cut at the right edge.

## C. The numbers

- `validate.py`: **PASS, 0 errors, 2 warnings** (s07 board[6] "a/b on one line": it renders stacked, see `29_3-1-s07.png`; C8: part (b) has 16 lines on the copy for 2 marks). Voice on the main path 155 s of 240 s allowed; 4 asks; first ask 18 s; longest talk 37 s; 1 choose-one.
- `test/360x640-wrong/report.json`, `test/390x844/report.json`, `test/1280x720/report.json`: finished true; errors, overflow, hidden, sizeChanges, figure, figcut, tapWarnings all empty; every ask found (wrong first, then right, in the wrong run). Tap spots 56 × 55 px at 360 wide.
- Screen tests and voice were not run again.

## Fixes

1. **End card: put the missing lines of the copy into the model answer.** No new text and no voice change: add `"answer": true` to these board items in `lesson.json` (the end board then shows them in place, without a marks chip):
   - s04 board[9] `cos θ = {R/r} = {R/(x^2 + R^2)^{1/2}}`
   - s05 board[1] `B = ∮dB cos θ`
   - s05 board[7] `The field is along the axis, in the direction given by the right-hand thumb rule.`
   - s07 board[5] `B_0 = {μ_{0}NI/2R}` and s07 board[6] `= {4π × 10^{−7} × 100 × 2/2 × 0.1}`
   - s08 board[3] `{B/B_0} = {R^3/(x^2 + R^2)^{3/2}} = {1/8}`
   - s09 board[1] `(x^2 + R^2)^{1/2} = 2R` and s09 board[5] `x^2 = 3R^2 ⇒ x = √{3} R`

   Then build and run the three screen tests; check `40_end.png` shows part (b) as formula, substitution, B₀, ratio, 2R line, x = √3 R, x ≈ 17.3 cm.
2. **Figure `fig_loop-axis.py`, part `cancel`: move the crosses off the dimension line.** The lower cross is at the mirror of `MID_DBP`, which is the height of the x dimension line (`YD`). Put both crosses at about 70 % of the way from P to the arrow tips (`DBP_TIP` and `DB2P_TIP`) so the lower one clears `YD + 5` by at least 6 px and the two stay symmetric. Rebuild the figure and the page.
3. **Polish, same figure:** draw dB_x dashed like dB_⊥ in part `dBx` (or both solid), so the two components look alike before the s02 ask.
4. **Polish:** on the s02 card write the choices as "dB_x, dB_⊥ or the whole dB" with the subscript rendered (the label built from the option texts drops it).
5. **Note for the shared player (not this lesson):** the card slicing a board line at 360x640 and the XP chip half under the end card; add to `pipeline/KNOWN-ISSUES.md` if not already there.

All four asks pass; the lesson is held back only by the end card (fix 1) and the cross on the dimension line (fix 2). Neither needs new voice.

Verdict: FIX

## Re-check after the fixes

Fresh re-check, 21 Dec 2026 (a different agent from the one above; I did not write or earlier review this lesson). Judged: `lesson.json` saved 19:26, `index.html` built 19:26 with the shared player of 19:22 (it contains `ansTop`, the end-board glide-back), screenshots 19:27 to 19:29: newer than both, so the pictures show the lesson as it stands. Nothing was edited except this file; screen tests and voice were not run.

### The earlier fixes, one by one (checked in `lesson.json` and on the screens, not taken from `writer-notes.md`)

1. **End card model answer: applied.** `"answer": true` is on s04 board[9] (cos θ), s05 board[1] (B = ∮dB cos θ) and board[7] (direction), s07 board[5] and [6] (B₀ formula, substitution), s08 board[3] (ratio = 1/8), s09 board[1] ((x² + R²)^{1/2} = 2R) and [5] (x = √3 R). On screen: part (a) reads dB [½] · Resolve dB [1] · cos θ = R/r = R/(x² + R²)^{1/2} · B = ∮dB cos θ · B = μ₀IR/4π(x² + R²)^{3/2} × 2πR [1] · B = μ₀IR²/2(x² + R²)^{3/2} [½] · direction line (`test/1280x720/27_end.png`, `test/390x844/28_end.png`); part (b) reads B₀ = μ₀NI/2R · substitution (stacked) · B₀ ≈ 1.26 × 10⁻³ T [1] · B/B₀ = R³/(x² + R²)^{3/2} = 1/8 · (x² + R²)^{1/2} = 2R · x² = 3R² ⇒ x = √3 R · x ≈ 17.3 cm [1] · Marks 5 of 5 (`test/360x640-wrong/40_end.png`). A student can copy it; no end line is cut at the right edge.
2. **Cancel cross off the x dimension line: applied.** Both ✕ now sit on the dashed ⊥ lines, symmetric about the axis; the lower one is clearly below the x arrow's end tick (`test/360x640-wrong/09_1-0-s03.png`, `11_2-0-s04.png`, `13_ask-s04.png`, `test/390x844/10_ask-s04.png`).
3. **dB_x drawn like dB_⊥: applied.** Both components are dashed, same colour, before the s02 ask (`01_0-1-s02.png`, `03_ask-s02.png`).
4. **s02 card choices: applied.** The card reads "dBₓ, dB⊥ or the whole dB" (`03_ask-s02.png`, `06_ask-s02.png`).
5. **Player notes: recorded** in `pipeline/KNOWN-ISSUES.md` (XP chip under the end card; card slicing the last line of a long point; pick list losing subscripts).

### A. The asks, judged fresh

| Scene | Kind | On the board and said before the ask opens | Verdict | Why |
|---|---|---|---|---|
| s02 | pick on the figure (3 marked spots, 56 × 55 px) | Hook "…What is left when the whole loop is added?"; intro "Which way will the net field of the whole loop point?"; figure: loop, I, P, dl, r, dB ⊥ r with dB_x and dB_⊥ (both dashed), then dl′ and its r. Status "dB is perpendicular to r". dB′ not drawn. | pass | Nothing names the result. The student must picture dB′ (mirror image, ⊥ to its own r) and resolve it: the 1-mark cancelling step. "dBₓ" (axial parts add) and "the whole dB" (not along the same line) are real slips. One right answer. |
| s04 | tiles (x/r, R/r, R/x) | "Resolve dB" point [1]; "Add the axial components: from the figure,"; θ marked at P between dB and the axis; the right angles at P and at O pulsed. cos θ = R/r and θ at the element appear only after the answer. | pass | θ sits at P, the triangle is at O: the student must carry θ across using dB ⊥ r. x/r (cos of the angle between r and the axis) is the classic slip, R/x is tan. Not readable off the board. cos θ = sin(angle at P) = R/r: right. |
| s06 | mcq (4 values) | Only the Given (N = 100, R = 10 cm = 0.1 m, I = 2 A) and To find. Sir: "What is the field B₀ at the centre of the coil?" No formula, no "x = 0", no "× N" on screen or in speech. | pass | The student must put x = 0 in result (a), multiply by N and use μ₀: chapter work, not arithmetic Sir set up. Wrong options are computed real slips: N left out (1.26 × 10⁻⁵ T), straight-wire μ₀NI/2πR (4.0 × 10⁻⁴ T), the 2 dropped (2.51 → 2.5 × 10⁻³ T). The only choose-one ask (1 of 4). |
| s08 | tiles (20, 17.3, 26.5 cm) | "Point where B = B₀/8:" and B/B₀ = R³/(x² + R²)^{3/2} = 1/8. Sir: "R is 10 cm: so what is x?" | pass | The calculation ask R7 allows: Sir writes the set-up, the student produces the result, and it is the trap of the question (2R is r, not x). 20 cm = stopping at 2R; 26.5 cm = √7 R (power 3/2 ignored). Not a one-step "finish the arithmetic". |

No confidence step ("Sure / Think so / Guessing" absent). Praise: 12 to 13 Hinglish words, a word and the reason. Nudges: 12 to 16 Hinglish words, every one ends "phir socho" and points to the board or the Given; none hands over the answer. Longest spoken sentence 16 words. Prompts can be understood without the voice. Wrong answers get "No problem!", never "Correct!" (`04_after-s02.png`, `14_after-s04.png`, `23_after-s06.png`, `33_after-s08.png`).

**Numbers recomputed in Python.** B₀ = 4π × 10⁻⁷ × 100 × 2 ÷ (2 × 0.1) = 1.2566 × 10⁻³ T (100 × 2 ÷ 0.2 = 1000; 4π = 12.566). One turn 1.2566 × 10⁻⁵ T; μ₀NI/2πR = 4.00 × 10⁻⁴ T; μ₀NI/R = 2.513 × 10⁻³ T. x = √3 × 10 cm = 17.32 cm, and R³ ÷ (x² + R²)^{3/2} = 0.1250 there; √7 R = 26.46 cm; 2R = 20 cm; 1.732 × 10 = 17.32. All match the board, the options and the teachers' answer (½ + 1 + 1 + ½, then 1 + 1 = 5).

### B. Screens

Looked at: the four sheets of `test/360x640-wrong/` and the three of `test/1280x720/`; singly 01, 03, 06, 09, 10, 11, 13, 18, 22, 30, 32, 35, 39, 40 (360x640-wrong), 27 (1280x720), 10 and 28 (390x844).

No lesson fault found. Every option of every card is fully visible; what to tap is marked and counted; the figures are textbook figures (loop, vectors, triangle; a B against x graph with the coil); nothing persistent covers anything; no Devanagari and no draft tag on screen; the question is one tap away at every ask; each part ends with its marked answer line.

Shared player, not this lesson (for the owner, not a lesson fix):
- **End board placement at phone sizes.** At 360x640 the end view starts at "B = ∮dB cos θ" (`test/360x640-wrong/40_end.png`) and at 390x844 one line into part (a) (`test/390x844/28_end.png`): the heading, the dB [½] line (and at 360 the Resolve point and cos θ) sit above the top edge, one swipe up. At 1280x720 the glide-back works and part (b) continues below the card (`test/1280x720/27_end.png`). `pipeline/KNOWN-ISSUES.md` calls the glide-back fixed; on this lesson it does not show the model answer from its top at the two phone sizes. The answer is complete and reachable by scrolling, so I do not hold the lesson for it.
- The s04 card still slices the last line of the "Resolve dB" point at 360x640 (`13_ask-s04.png`, `16_ask-s04.png`); already in KNOWN-ISSUES.
- Glide frames only, gone a moment later: the s03 status passing under the dB′ label (`10_2-0-s04.png`), the "Earlier boards · 2" pill over the s05 heading (`18_2-1-s05.png`), the substitution line passing under the pinned graph (`30_4-0-s08.png`).
- After a wrong tap on s02 the card still says "Tap one of the 3 marked spots" with two left (`06_ask-s02.png`).

### C. The numbers

- `validate.py c12-phy-moving-charges-01`: **PASS, 0 errors, 2 warnings** (s07 board[6] "a/b on one line": it renders stacked, see `28_3-1-s07.png` and the end screens; C8: part (b) has 16 copy lines for 2 marks, the written working). 4 asks for 5 marks, 1 choose-one, first ask about 18 s.
- `test/360x640-wrong/report.json`, `test/390x844/report.json`, `test/1280x720/report.json`: finished true; errors, overflow, hidden, sizeChanges, figure, figcut, tapWarnings all empty; every ask found (wrong first, then right, in the wrong run). Tap spots 56 × 55 px at 360 wide.

### Polish (does not mislead a student; optional)

1. End model answer: add `"answer": true` to s03 board[2] (the "Field of one element: By the Biot–Savart law…" point), so the copied answer names the law the question asks for.
2. s08 prompt: "R = 10 cm. The distance x along the axis comes to…" so the card carries R without the voice.
3. s06 nudge for 2.5 × 10⁻³ T, subtitle (`en`): "Keep it and work it out again; think again." → "Keep it and work it out; think again." (no voice change).

All four asks pass, the earlier fixes 1 to 4 are applied and visible, and the numbers are right. The only open point is the shared player's end-board placement at phone sizes, reported above for the owner.

Verdict: PASS

## Final check, 22 December 2026 (after the teachers' second review)

By a fresh checker who did not write or earlier review this lesson. Judged: `lesson.json` (saved 19:41:21), `index.html` (built 19:43:01), the copy check `test/copy-check/` (19:43:06 to 19:43:45, made with that build), and the three screen tests (390x844 19:35, 360x640-wrong 19:36, 1280x720 19:37). The screen tests are 4 to 6 minutes older than `lesson.json` and the build, but they already show the new marks and the new heading (see B). The shared player's `app.js` and `runtime.js` changed again at 19:50 to 19:51, after every picture here; when I looked (19:57) the coordinator's queue had not yet re-run the three screen tests, so I judged what is there. `writer-notes.md` was checked, not trusted. Nothing was edited except this section; no test or voice step was run.

**The new marks are a fair split, add up, match what Sir says, and every number is right. The four asks pass again. One fault, in the copy check: the 1-mark "Resolve dB" point offers "Heading only" for ½, and at 360x640 its mark-earning sentence (the cancelling) is hidden below the edge of the check box. One data fix, no voice.**

### The change: marks on the whole calculation (R13, T3)

| Part | Marked lines now (board and copy check) | Sum | Judgement |
|---|---|---|---|
| (a) 3 marks | dB = μ0/4π · I dl/(x² + R²) ½ · point "Resolve dB" (components and cancelling) 1 · **= μ0I/4π(x² + R²) · R/(x² + R²)^{1/2} ∮dl ½ (new)** · B = μ0IR/4π(x² + R²)^{3/2} × 2πR **½ (was 1)** · B = μ0IR²/2(x² + R²)^{3/2} ½ | 3 | Fair, CBSE-like: Biot–Savart for the element ½, resolving and cancelling 1, setting up the integral ½, ∮dl = 2πR ½, result ½. The teachers' ½ + 1 + 1 + ½ is kept, with their "× 2πR" mark split over the integral and its evaluation. cos θ and B = ∮dB cos θ are unmarked but both sit inside the marked integral line. |
| (b) 2 marks | **= 4π × 10^−7 × 100 × 2 / 2 × 0.1 ½ (new)** · B_0 ≈ 1.26 × 10^−3 T **½ (was 1)** · **x² + R² = 4R² ½ (new)** · x ≈ 17.3 cm **½ (was 1)** | 2 | Fair: the teachers' 1 + 1 per result is kept, each spread over working and answer. The formula line B_0 = μ0NI/2R is unmarked, but the check shows the marked substitution with its left side, "B_0 = 4π × 10^−7 × 100 × 2 / 2 × 0.1" (`copy-check/05_line-6-line.png`), so the formula is inside it. x² + R² = 4R² is the step past the trap (2R is r, not x); the ratio line was unmarked in the teachers' answer too. |

Total 5; no written line over 1. No MCQ or assertion–reason line; no OR.

**The reworded heading** "Point where B falls to B_0/8:" uses the question's words ("falls to one-eighth") and is on every s08/s09 screen (`360x640-wrong/30_4-0-s08.png` to `37_4-1-s09.png`); it is not spoken and not a marked line.

**Sir's words match the board.** No clip changed. s03 "Ise law me rakho: pehla half mark yahin hai" is still the first marked line (dB ½); s04 "ye sentence poore ek mark ka hai" is the "Resolve dB" point (1); no other scene names a mark. `validate.py` counts 29 of 29 clips recorded for the current words.

### A. The asks (unchanged; judged fresh)

| Scene | Kind | On the board and said before the ask opens | Verdict | Why |
|---|---|---|---|---|
| s02 | pick on the figure (3 marked spots, 56 × 55 px) | Hook and intro ask which way the net field points; figure: loop, I, P, dl, r, dB ⊥ r with dashed dB_x and dB_⊥, then dl′ and its r; status "dB is perpendicular to r". dB′ not drawn. | pass | Nothing names the result; the student must picture dB′ and resolve it (the 1-mark cancelling step). "dBₓ" and "the whole dB" are real slips. |
| s04 | tiles x/r · R/r · R/x | "Resolve dB" point 1; "Add the axial components: from the figure,"; θ at P between dB and the axis; right angles at P and O pulsed. | pass | θ must be carried from P to the element through dB ⊥ r; x/r is the classic slip, R/x is tan. cos θ = R/r is written after the answer. |
| s06 | mcq 4 values | Only the Given (N = 100, R = 0.1 m, I = 2 A) and To find. Sir: "What is the field B_0 at the centre of the coil?" | pass | The student must put x = 0 in result (a) and multiply by N. Wrong options computed real slips: one turn 1.26 × 10^−5 T, straight wire μ0NI/2πR 4.0 × 10^−4 T, the 2 dropped 2.5 × 10^−3 T. The only choose-one ask. |
| s08 | tiles 20 · 17.3 · 26.5 cm | "Point where B falls to B_0/8:"; B/B_0 = R³/(x² + R²)^{3/2} = 1/8. Sir: R is 10 cm; what is x? | pass | Sir writes the set-up, the student solves it, and it is the trap: 20 cm stops at 2R, 26.5 cm is √7 R (power 3/2 ignored). |

No confidence step. Praise 10 to 13 Hinglish words, a word and the reason; nudges 12 to 16 words, each ends "phir socho". Everything on screen is English. `ask-review-1.md`: fixes 1 to 5 applied (checked in the earlier sections; nothing about them changed).

### B. Screens

Looked at the four sheets of `360x640-wrong/`, the three of `1280x720/`, and singly `360x640-wrong/39_end.png`, `40_end-answer.png`, `1280x720/26_4-1-end.png`, `27_end.png`, `390x844/28_end.png`, and the copy-check pictures 00, 01, 05, 08, 09.

- The new marks are on the board where Sir writes them and in the model answer: part (a) dB ✓½, Resolve dB ✓1, cos θ, B = ∮dB cos θ, the integral ✓½, × 2πR ✓½, result ✓½, direction line; part (b) B_0 = μ0NI/2R, substitution ✓½, B_0 ≈ 1.26 × 10^−3 T ✓½, ratio, (x² + R²)^{1/2} = 2R, x² + R² = 4R² ✓½, x = √3 R, x ≈ 17.3 cm ✓½; "Marks: 5 of 5" (`39_end.png`, `390x844/28_end.png`, `1280x720/27_end.png`). The end view now starts at "MODEL ANSWER" at 360x640 (`40_end-answer.png`), which the earlier check had reported as missing. No end line is cut at the right edge.
- Every option and tile is whole at 360x640 and 1280x720; tap spots marked and counted; the question one tap away at each ask; no Devanagari, no draft tag; nothing covers anything once a card has settled.

**The copy check (point 9), `test/copy-check/`:** 9 steps (dB ½, Resolve dB 1, integral ½, × 2πR ½, result ½, substitution ½, B_0 ½, x² + R² = 4R² ½, x ½); runs all 5, none 0, half 4.5; `report.json` errors, overflow, hidden, sizeChanges, figure all empty. Steps 1 and 3 to 9 offer exactly "Yes, I wrote it" and "No, or it is wrong", and each label shows the line's own maths. **Step 2 is the fault:**

1. **`copy-check/01_line-2-line.png`, step 2/9, 1 mark, "Resolve dB".** The choices are "Yes, all of it" · "Heading only" (½) · "No, or it is wrong". The player offers "Heading only" by default on any headed point; here the heading is the instruction "Resolve dB", and no examiner gives ½ for writing those two words in a derivation. That is the half for a half-written step the teachers have just rejected (R13, T2). At the same time the box (capped at 84 px at this size) shows only the heading and the first sentence, "dB has a component dB_x = dB cos θ along the axis and dB_⊥ = dB sin θ perpendicular to it."; the sentence the mark is for, "For diametrically opposite elements the perpendicular components are equal and opposite, so they cancel.", is below the box edge with no sign that it scrolls. So a student who resolved dB but never wrote the cancelling sees exactly what they wrote and taps "Yes, all of it" for the full mark, the mark Sir says this sentence carries ("ye sentence poore ek mark ka hai") and the end tells them never to skip ("cancel wali line zaroor likhna"). Fix 1 below.

Shared player, not this lesson (for the owner):
- The copy-check box cap (`player.css` line 1076, `max-height:84px` below 700 px tall) hides the end of any long point at 360x640 with no "more" cue, while the Sir bubble above it holds one short line in a tall box. A fade with "more ↓", or letting the box take that space, would show the whole point (also seen in Chemistry solutions, step 1).
- The s04 ask card slices the last line of the "Resolve dB" point (`13_ask-s04.png`, `16_ask-s04.png`); the "XP in this question" chip half under the end card (`39_end.png`); both already in `pipeline/KNOWN-ISSUES.md`.

### C. The numbers

- Recomputed in Python: B_0 = 4π × 10^−7 × 100 × 2 ÷ (2 × 0.1) = 1.2566 × 10^−3 T (100 × 2 ÷ 0.2 = 1000; 4π = 12.566) · one turn 1.2566 × 10^−5 T · μ0NI/2πR = 4.00 × 10^−4 T · μ0NI/R = 2.513 × 10^−3 T · x = √3 × 0.1 m = 0.1732 m, where R³ ÷ (x² + R²)^{3/2} = 0.1250 and x² + R² = 0.04 = 4R² · 1.732 × 10 = 17.32 cm · √7 R = 26.46 cm · 2R = 20 cm · marks (a) ½ + 1 + ½ + ½ + ½ = 3, (b) 4 × ½ = 2, total 5. All as on the board, the options and `question.json`.
- `validate.py c12-phy-moving-charges-01`: PASS, 0 errors, 2 warnings (s07 board[6] "a/b on one line": it is in braces and renders stacked, `28_3-1-s07.png`; C8: part (b) has 16 copy lines for 2 marks), 4 asks for 5 marks, 1 choose-one, first ask about 18 s, voice 155 s of 240.
- `report.json` at 360x640-wrong, 390x844, 1280x720 and copy-check: finished; errors, overflow, hidden, sizeChanges, figure (and figcut, tapWarnings) all empty; every ask found, wrong first then right in the wrong run.

### Fixes

1. **Copy check, the "Resolve dB" point: name what earns the half.** In `reshape_rules2.py` (line 125, the s04 item `{'type': 'point', 'head': 'Resolve dB', …, 'mark': '1', 'at': 0.3}`) add `'half': 'Components, no cancelling'`, run the script so `lesson.json` matches, then `build.py` and `copycheck.js`. Step 2 then offers "Yes, all of it" · "Components, no cancelling" (½) · "No, or it is wrong": the full mark needs the cancelling sentence, writing only dB cos θ and dB sin θ earns ½, writing only the heading earns 0, and the middle choice names the cancelling even when the box hides that sentence. Expected copy-check runs: all 5, none 0, half 4.5. No voice, no board or screen change in the lesson itself.

Polish, not needed for a pass (unchanged from the last check): `"answer": true` on the s03 "Field of one element: By the Biot–Savart law…" point, so the copied answer names the law; s08 prompt "R = 10 cm. The distance x along the axis comes to…".

Verdict: FIX

## Final check, 22 December 2026 (re-check after the Resolve dB fix)

By a fresh checker who did not write or earlier review this lesson. Judged: `lesson.json` (20:01:31), `reshape_rules2.py` (20:01:09), `index.html` (built 20:01:44), and the tests made after it. The page carries the shared player as it is now (`runtime.js` 19:58:48, `app.js` 19:50:13, `player.css` 19:42:54: their text is in the page). Nothing was edited except this section. No screen test, copy check or voice step was run. I ran `validate.py` as asked; it rewrote `validate.json` and the validate time in `status.json` (21:15:07) with the same result.

### 1. The fix is in, and nothing else changed

- `lesson.json`, s04 board[1] (sections[2].scenes[0].board[1], the point "Resolve dB", mark 1) now has `"half": "Components, no cancelling"`. It is the only marked line with a half.
- `reshape_rules2.py` line 125 has the same key. I ran a copy of the script in the scratch folder: it gives `lesson.json` byte for byte. Run again without the half, its output differs from `lesson.json` in that one key only. So `lesson.json` is the script's output and the half is its only new effect.
- Against the saved copy of the script from 21 Dec 19:22, every other difference is one the earlier checks already judged: the pick labels dBₓ and dB⊥, the `answer` flags of the model answer, the marks on the working ((a) ½ + 1 + ½ + ½ + ½, (b) 4 × ½) and the heading "Point where B falls to B_0/8:". No spoken line, ask, option or figure changed.
- `index.html` has the new label once and no "Half / wrong".
- `validate.py c12-phy-moving-charges-01`: PASS, 0 errors, 2 warnings, the same two as before (s07 board[6] a/b on one line, which renders stacked; C8, 16 copy lines for 2 marks in part (b)). 29 of 29 clips recorded, voice 155 s of 240, 4 asks, first ask about 18 s.

### 2. The copy check (`test/copy-check/`, 20:05:32 to 20:06:12, after the build)

- `report.json`: finished; errors, overflow, hidden, sizeChanges, figure all empty. Runs: main · all 5 of 5, main · none 0 of 0, main · half 4.5 of 4.5. The half run is 4.5 because the only half on offer is the one on "Resolve dB" (5 − ½).
- `01_line-2-line.png` (step 2/9, 1 mark): "Yes, all of it" · "Components, no cancelling" · "No, or it is wrong". The half names what earns it and what is missing. A student who wrote dB cos θ and dB sin θ but no cancelling now has an honest choice for ½, even though the box still hides the cancelling sentence at this size (shared player, below).
- Steps 1 and 3 to 9 (`00_line-1-line.png`, `02_line-3-line.png` to `08_line-9-line.png`) offer exactly "Yes, I wrote it" and "No, or it is wrong". Each label shows the line's own maths with the right left side. Step 3 reads "B = μ0I/4π(x² + R²) · R/(x² + R²)^{1/2} ∮dl" (left side from "B = ∮dB cos θ"). Step 6 reads "B_0 = 4π × 10^−7 × 100 × 2 / 2 × 0.1" (from "B_0 = μ0NI/2R", not from the side note "Field at the centre (x = 0), N turns:"). Steps 4, 5, 7, 8 and 9 have their own left side. No side note's left side shows anywhere.
- Every choice is in sight at 360x640 on every step. Marks in the list: ½ + 1 + ½ + ½ + ½ + ½ + ½ + ½ + ½ = 5. The ends read 5 / 5 with every line ticked (`09_main-all-end.png`) and 0 / 5 with every line crossed (`10_main-none-end.png`).

### 3. Is the half fair?

Yes. An examiner marking this step in halves gives ½ for resolving dB into dB cos θ along the axis and dB sin θ across it, and the other ½ for saying the perpendicular parts of opposite elements cancel, which is why only the axial parts are added. A copy with the components and no cancelling gets ½; the heading alone gets 0; the full mark needs the cancelling. This agrees with Sir at s04 ("this sentence carries one full mark") and at the end ("always write the line about cancelling"). The label is short and names the missing step. No change.

### 4. The other test reports, against `index.html` (20:01:44)

- `test/390x844/`: 20:01:46 to 20:02:53, run straight after the build. Finished; errors, overflow, hidden, sizeChanges, figure, figcut, tapWarnings empty; 4 of 4 asks found; 30 screens. Looked at `sheet1.png` and `29_end-answer.png`: the same board and asks as before; the model answer starts at its top; no end line cut.
- `test/1280x720/`: 20:04:15 to 20:05:21. Finished and clean in the same way; 4 of 4 asks; 29 screens. Looked at the three sheets, `10_ask-s04.png` and `28_end-answer.png`: tiles whole, the model answer from its top.
- `test/360x640-wrong/`: 20:07:39 to 20:22:59, after the build, but **not finished**. `"finished": false`, error "the lesson did not reach the end (stuck at guided:0:1::card)", 919 s, 10 screens, only the s02 ask (dBₓ wrong, then dB⊥ right). The Mac's power log shows "Entering Sleep state due to 'Clamshell Sleep'" at 20:07:54 and a dark wake at 20:22:57. Screens 00 to 07 were taken by 20:07:55, 08 and 09 at 20:22:57 and 20:22:58. The sleep cut the run, not the lesson. The ten screens it has (`sheet0.png`) show nothing wrong. At 21:18 the queue had not re-run it yet. The gate must see a finished, clean 360x640-wrong report before the lesson goes out.

### Shared player, not this lesson (for the owner)

- The copy-check box at 360x640 still shows only the heading and the first sentence of "Resolve dB" (`01_line-2-line.png`); the cancelling sentence is below the box edge with no "more" cue. With the named half it no longer misleads, but the earlier note stands.
- On the same screen the three two-line choice buttons lose their bottom edge under the divider above the controls. The labels are whole and the buttons still read as buttons.

### Fixes

None. The earlier fix 1 is applied and shows on screen. The polish from the earlier checks stays optional.

Verdict: PASS
