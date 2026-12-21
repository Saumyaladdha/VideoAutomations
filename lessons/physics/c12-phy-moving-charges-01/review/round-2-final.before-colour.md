# Final review, round 2: c12-phy-moving-charges-01

Reviewer: a fresh final reviewer. I did not write or fix this lesson.
Read: step09 README, examiner / content-reviewer / screen-reviewer briefs, `subjects/physics/guide.md` §2, §3, §7, `question.json`, `lesson.json`, `script.md`, `review/round-1-*.md`, `review.md`.

## 1. Round-1 fixes: did each one land?

| Round-1 fix | Where | Landed? | Evidence |
|---|---|---|---|
| Examiner 1 / Content 2: note line splits B_0 from its "=" line | s08/s09 | ✓ | s08 writes "N turns: N × the field of one loop" **above** `B_0 = {μ_{0}NI/2R}`. The s09 "=" line now sits directly under B_0 (390 `41_4-1-s09`, 360 `53_4-1-s09`). Content's alternative (repeat B_0 without indent) was refused with a good reason: the teachers' line is "B_0 = … = …" |
| Examiner 2: "wire to P" | s11 | ✓ | The red line reads "2R is r (dl to P), not x". The 20 cm nudge says "dl se P tak ki distance". "wire se P" / "wire to P" no longer appear anywhere in lesson.json |
| Content 1: cube-root step missing | s10 | ✓ | `{R/(x^2 + R^2)^{1/2}} = {1/2}` is written at 3.5, between the ratio line and `(x^2 + R^2)^{1/2} = 2R`. Sentences 3 and 4 say both halves of the step. The s11 praise sentence "Ye 2R to r hai…" is cut |
| Content 3: direction too general | s07 | ✓ | "Thumb B ki direction deta hai: axis ke along; is current ke liye P par loop se door." |
| Content 4: "jodna" → "add" | s04, s05, s06, end | ✓ | "jod"/"jud" occur 0 times. "girta" became "kam hota hai" |
| Content 5: Biot–Savart line not read aloud | s03 | ✓ | Sentence 1 reads it; the line is written at 1.4, on "dB equal to" |
| Screen 1: final mark line under the end card | s11, s12 | ✓ (lesson part) | s11 closing lines now at ok:1.5/1.85/2.4. New scene s12 writes `x ≈ 17.3 cm` ✓1. The contact sheets at 3× have no frame inside s12, so I checked it myself: a 1× run from section 5 on a scratch copy, at 390x844, 360x640 and 1280x720. Each `20_5-2-s12.png` shows `x ≈ 17.3 cm ✓1` card-free under `= 1.732 × 10 cm`. Keeping the bank's single row split into two was refused with a good reason: validate's one-operation-per-line rule, which the examiner accepted |
| Screen 1(c): end-card scroll-back | player | logged, not fixed | Still there: at the end card all three sizes scroll back up, to "2R is r…" / "x^2 = 3R^2 ⇒ …". It is a `[player]` issue and is logged in plan.md → Needs. It is not yet in `pipeline/KNOWN-ISSUES.md` (orchestrator) |
| Screen 2: Resolve dB point swept away on phones | s04→s05 | ✓ | Written in s05 at 0.3 under the figure. At 360 and 390 the point and "Add the axial components…" stay above the cos θ ask card (360 `32_3-0-ask`, `36_ask-s05`; 390 `27_ask-s05`) |
| Screen 3: s03 ask at 360 hides the dB line | s03 | ✓ | The heading is one line, and the status line appears with the answer. At 360 `12_1-1-ask`/`13_ask-s03` the dB line is fully above the tiles card |
| Screen 4: To find splits its equation | s08 | ✓ | "x where B = {B_0/8}" sits on one line at every size |
| Screen 5: line stubs under the pinned figure | player | logged | Still visible once at 360 `19_1-1-ask`, where a sliver of "4π / r" shows under the status line. Player-wide; logged in plan.md |
| Also: section title "dB" → "DB" | s04 | ✓ | Now "(a) Which part survives?" |

## 2. Checks run

- `validate.py`: PASS, 0 errors and 1 warning. The warning (s09, "write a fraction as {a/b}") is the known false positive: the line is one stacked fraction, and the brace match stops at the nested 10^{−7}. It renders stacked (390 `41_4-1-s09`).
- `compare.py`: PASS, 0 errors and 0 warnings against 7 lessons.
- Test freshness: index.html is 18:27:57. The tests are newer: 360 at 18:30, 390 at 18:33, 1280 at 18:35. All three `report.json`: finished, with errors, overflow, hidden and sizeChanges empty. Every ask was found, and every wrong option was tapped in the 360 run.
- Contact sheets: I opened all 16 (390 ×5, 360-wrong ×6, 1280 ×5), plus 1280 `51_5-2-end` and the three extra s12 frames above.
  - No text is cut off, and no option wraps.
  - The fractions with ^{1/2} and ^{3/2} are readable at 360. √3 draws correctly.
  - No Devanagari is on screen.
  - No answer shows before its ask: r^2 = x^2 + R^2, dB′, θ at dl, B_0 formula and "2R is r" all appear only on the right answer.
  - The figure is physically consistent: dB ⊥ r, dB′ is its mirror image, ⊙ is at the top, and B is along +x.

## 3. The copy against the teachers' model answer (re-marked)

| Model answer line | On the copy | Mark |
|---|---|---|
| (a) figure: loop, O, R, I, dl at top, P, x, r, dB ⊥ r, dB_x, dB_⊥, θ | s02–s04 fig (plus dl′, dB′, cancel marks) | – |
| Field of one element: By the Biot–Savart law… | s03 point, word for word | – |
| dB = {μ_{0}/4π} · {I dl sin 90°/r^2}, r^2 = x^2 + R^2 | s03, two lines | – |
| dB = {μ_{0}/4π} · {I dl/x^2 + R^2} | s03 | ½ ✓ |
| (dl is perpendicular to r for every element of the loop.) | s03 sm | – |
| Resolve dB … equal and opposite, so they cancel | s05 point, word for word | 1 ✓ |
| Add the axial components: from the figure, | s05 | – |
| cos θ = {R/r} = {R/(x^2 + R^2)^{1/2}} | s05 | – |
| B = ∮dB cos θ = … ∮dl | s06, split at "=" with indent | – |
| Use ∮dl = 2πR: | s06 | – |
| B = {μ_{0}IR/4π(x^2 + R^2)^{3/2}} × 2πR | s06 | 1 ✓ |
| B = {μ_{0}IR^2/2(x^2 + R^2)^{3/2}} | s07, green | ½ ✓ |
| The field is along the axis, … right-hand thumb rule. | s07, word for word | – |
| Given: N = 100, R = 0.1 m, I = 2 A | s08 given (R = 10 cm = 0.1 m) + To find | – |
| Field at the centre (x = 0): | s08 | – |
| B_0 = {μ_{0}NI/2R} = {4π × 10^{−7} × 100 × 2/2 × 0.1} | s08 + s09, continuous | – |
| B_0 = 1.26 × 10^{−3} T | s09 (adds "= 4π × 10^{−4} T"; ≈ on the rounded value) | 1 ✓ |
| Point where B = B_0/8: | s10 | – |
| {B/B_0} = {R^3/(x^2 + R^2)^{3/2}} = {1/8} | s10 | – |
| (x^2 + R^2)^{1/2} = 2R | s10 (cube-root line before it) | – |
| x^2 = 3R^2 ⇒ x = √{3} R = 1.732 × 10 | s11 (squaring line before it; unit added; two rows) | – |
| x ≈ 17.3 cm | s12, green | 1 ✓ |

- Every mark-earning line is on the copy, in the teachers' order, with the teachers' marks.
- Marks add up: ½ + 1 + 1 + ½ = 3 for (a), and 1 + 1 = 2 for (b), so 5 in total.
- The copy has nothing the question did not ask for. The added lines are one-operation splits, a reason note, or the red trap line (guide §7 item 14).
- Format checks: units have a space, and answer lines use T and cm. Greek subscripts take braces. The true minus is used. ∮ and ° are characters. ≈ marks a rounded value, to 3 s.f.

## 4. Numbers recomputed (Python)

- B_0 = 4π × 10^{−7} × 100 × 2 / (2 × 0.1) = 1.2566 × 10^{−3} T = 4π × 10^{−4} T, which rounds to 1.26 × 10^{−3} T ✓. In the speech, 200/0.2 = 1000 ✓ and 4 × 3.14 = 12.56 ✓.
- At x = √3 R, R^3/(x^2 + R^2)^{3/2} = 0.125 ✓. R/(x^2 + R^2)^{1/2} = 0.5 ✓. (x^2 + R^2)^{1/2} = 2R ✓. x = 0.17321 m, and 1.732 × 10 = 17.32 cm ≈ 17.3 cm ✓.
- Derivation: I summed Biot–Savart numerically round the loop (I = 2 A, R = 0.1 m, x = 0.13 m, 20 000 elements).
  - B_x = 2.848272 × 10^{−6} T, the same as μ_{0}IR^2/2(x^2 + R^2)^{3/2} and as the "× 2πR" line.
  - The perpendicular sum is about 10^{−22}, which is zero ✓.
- Distractors:
  - 20 cm gives B/B_0 = 0.089, and 10 cm gives 0.354. Neither is 1/8, so both are real and wrong.
  - Leaving out N, or using the 2πR wire form, gives a wrong B_0.
  - x^2 and (x + R)^2 are wrong for r^2. x/r and R/x are wrong for cos θ.

## 5. Remaining problems

None that needs a lesson fix. Non-blocking items for the orchestrator (`[player]`, add to `pipeline/KNOWN-ISSUES.md`):
- The end card scrolls the board back up at every size, so the final lines sit under the card at the end. The lesson works around it with s12.
- Half-hidden line stubs show under the pinned figure (360 `19_1-1-ask`).
- validate.py gives a false positive on stacked fractions with a nested 10^{−n} (s09).

Final verdict: PASS
