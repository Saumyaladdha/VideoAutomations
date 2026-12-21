# Final review, round 2 (after the colour pass): c12-phy-moving-charges-01

Reviewer: a fresh final reviewer. I did not write or fix this lesson.

The earlier round-2 final review (18:42, before the figure was recoloured) is kept as `review/round-2-final.before-colour.md`. This file reviews the current build: `fig_loop-axis.py` 18:58:27, `lesson.json` 18:58:49, `index.html` 18:58:50.

Read: step09 README; the examiner, content-reviewer and screen-reviewer briefs; `subjects/physics/guide.md` §2, §3, §7; `question.json`, `lesson.json`, `script.md`, `review/round-1-examiner.md`, `round-1-content.md`, `round-1-screen.md`, `review.md`.

## 1. Round-1 fixes (second round 1, after the colour pass): did each one land?

| Round-1 fix | Where | Landed? | Evidence |
|---|---|---|---|
| Content 1: dB and dB′ drawn in red, so "everything red is crossed out" read as "the whole dB cancels" | figure, s04–s07 | ✓ | In the SVG, `dB` and `dB2` are now `ln s6` / `arrow t6` / `mth t6` (teal). Red is left only for I, dl, dl′ and the `cancel` group (dashed dB⊥, dB′⊥, × marks). The triangle is the soft orange fill. At the s04 pick, dB_x and dB⊥ are both purple (390 `19_2-0-s04`, `21_ask-s04`; 360 `23_2-0-ask`), so colour gives nothing away. After the praise only the crossed-out parts are red (390 `23_2-0-s04-ok`, 1280 `30_3-0-s05-ok`) |
| Screen 1: a figure `show` after a board write made the board jump back up (s11, s12) | s11, s12 | ✓ | s11: `show lab_r` now comes first at "ans", then the red write. s12: `show lab_x` at 0.1, write `x ≈ 17.3 cm` at 0.3. At 360 --wrong, `63_ask-s11` → `64_after-s11` → `65_5-1-s11-ok` no longer scroll back: "2R is r (dl to P), not x" is written in plain view above the praise card. Same at 390 (`48` → `49` → `50`) |
| Screen 1 (check): `x ≈ 17.3 cm ✓1` gets card-free screen time | s12 | ✓ | The 3× runs have no frame inside s12 with the line written. So I ran `test.js --size 360x640 --rate 1 --from 5` on a scratch copy (current `index.html`). `20_5-2-s12.png` shows `x ≈ 17.3 cm ✓1` in green, card-free, under `= 1.732 × 10 cm`, with "x = √3 R ≈ 17.3 cm" on the figure. That run PASSED: 0 errors, overflow, hidden or size changes |
| Screen 2: the 1280x720 run tested the old build | process | ✓ | All three runs are newer than `index.html` (18:58:50): 390 first frame 18:58:54, 360 from 19:01:15, 1280 from 19:03:58. The 1280 frames show the new colours (`30_3-0-s05-ok`: teal dB and dB′, purple dB_x, green 2 dB_x, red only for the cancelled parts and current) |
| Screen 3: `[player]` `ensure()` → `edgeSnap()` ignores the pinned figure's cover | player | logged, not fixed | Correctly not touched in the lesson (`pipeline/player/` is shared). It is in plan.md → Needs. It is **not yet** in `pipeline/KNOWN-ISSUES.md`: orchestrator to add it |
| Screen 4 (nit): "r = 2R" orange `sm` on the yellow fill | figure | ✓ | `lab_r` is now `lb sm` (navy) on the soft orange fill; readable at 360 (`65_5-1-s11-ok`, 1× `20_5-2-s12`) |
| Examiner: no fixes | | n/a | The note on "O" looking like a zero was not a numbered fix and does not affect marking; leaving it is reasonable |

Earlier round fixes (pre-colour round 1 and round 2) are all still in place: the s10 cube-root line, the s09 "=" lines directly under `B_0 = {μ_{0}NI/2R}`, the s07 direction sentence, "add" not "jodna" (0 hits of jod/jud), the s03 law read aloud, the s05 Resolve dB point under the figure, the one-line To find, and "dl to P" (0 hits of "wire to/se P").

## 2. Checks run

- `validate.py`: PASS, 0 errors, 1 warning. The warning (s09, "write a fraction as {a/b}") is the known false positive on the nested 10^{−7} inside a stacked fraction; it renders stacked (390 `42_4-1-s09`).
- `compare.py`: PASS, 0 errors, 0 warnings against 7 lessons (none in this chapter).
- `fig_loop-axis.py` re-run in a scratch copy: every assertion passes (dB ⊥ r, cos θ = R/r = 0.500, r = 2R, dB′ mirrors dB, loop sum / formula = 1.000000000 along +x).
- `report.json` at 390x844, 360x640 --wrong and 1280x720: finished, errors / overflow / hidden / sizeChanges all empty; 5 asks found; at 360 every wrong option of each ask was tapped first.
- Contact sheets: all 16 opened (390 ×5, 360-wrong ×6, 1280 ×5), plus 1280 `30_3-0-s05-ok` and the 1× s11–s12 sheet.
  - No text cut off, no option wraps, ^{1/2} and ^{3/2} readable at 360, √3 drawn right, no Devanagari.
  - No answer before its ask, colour included (right-angle mark and triangle fill only after ask 1; dB′ only after the pick; θ at dl only after ask 3; B_0 line only after ask 4; "2R is r" only after ask 5).
  - Labels clear of lines at 360, 390 and 1280. The figure now uses blue (loop), orange (r, r′, triangle), purple (components), teal (dB, dB′), green (2 dB_x, B) and red only for the current and the crossed-out parts: colourful and still physically honest.
  - Known, `[player]`, no lesson action: at the end card the board scrolls back up at every size, so `x ≈ 17.3 cm ✓1` sits under the card in the last frames (it has had its card-free time in s12, see above); the end card opens before the `remember` tips finish (KNOWN-ISSUES "End card opens before the remember tips are written"); one-frame card-edge cuts before a glide (360 `13_1-1-ask`, `33_3-0-ask`); the "Earlier boards" pill over the part heading for one frame (360 `47_4-0-ask`).

## 3. The copy against the teachers' model answer (re-marked on the current lesson.json)

| Model answer line | On the copy | Mark |
|---|---|---|
| (a) figure: loop at an angle, O, R, I, dl at top, P, x, r, dB ⊥ r, dB_x, dB_⊥, θ | s02–s04 figure, plus dl′, r′, dB′ and the cancel marks that `figure_needs` asked for | – |
| Field of one element: By the Biot–Savart law, the element dl at the top of the loop gives at P | s03 point, word for word | – |
| dB = {μ_{0}/4π} · {I dl sin 90°/r^2}, r^2 = x^2 + R^2 | s03, two lines | – |
| dB = {μ_{0}/4π} · {I dl/x^2 + R^2} | s03 | ½ ✓ |
| (dl is perpendicular to r for every element of the loop.) | s03 sm | – |
| Resolve dB … equal and opposite, so they cancel | s05 point, word for word | 1 ✓ |
| Add the axial components: from the figure, | s05 | – |
| cos θ = {R/r} = {R/(x^2 + R^2)^{1/2}} | s05 | – |
| B = ∮dB cos θ = … ∮dl | s06, split at "=" with indent | – |
| Use ∮dl = 2πR: | s06 | – |
| B = {μ_{0}IR/4π(x^2 + R^2)^{3/2}} × 2πR | s06 | 1 ✓ |
| B = {μ_{0}IR^2/2(x^2 + R^2)^{3/2}} | s07 green | ½ ✓ |
| The field is along the axis, in the direction given by the right-hand thumb rule. | s07 green, word for word; B along +x on the figure | – |
| (b) Given: N = 100, R = 0.1 m, I = 2 A | s08 Given (R = 10 cm = 0.1 m) with To find | – |
| Field at the centre (x = 0): | s08 | – |
| B_0 = {μ_{0}NI/2R} = {4π × 10^{−7} × 100 × 2/2 × 0.1} | s08 note "N turns: N × the field of one loop" above, then B_0 and its "=" line directly under it (s09) | – |
| B_0 = 1.26 × 10^{−3} T | s09 green, after "= 4π × 10^{−4} T"; "≈" for the rounded value | 1 ✓ |
| Point where B = B_0/8: | s10 | – |
| {B/B_0} = {R^3/(x^2 + R^2)^{3/2}} = {1/8} | s10 | – |
| (x^2 + R^2)^{1/2} = 2R | s10, after the added cube-root line {R/(x^2 + R^2)^{1/2}} = {1/2} | – |
| x^2 = 3R^2 ⇒ x = √{3} R = 1.732 × 10 | s11: x^2 + R^2 = 4R^2; x^2 = 3R^2 ⇒ x = √{3} R; = 1.732 × 10 cm (red trap line "2R is r (dl to P), not x" above) | – |
| x ≈ 17.3 cm | s12 green | 1 ✓ |

Every mark-earning line is on the copy, in the teachers' order, with the teachers' marks: ½ + 1 + 1 + ½ + 1 + 1 = 5 = the question's marks (summed from lesson.json). Nothing unasked is on the copy: the additions are one-operation splits, a reason note and the one red trap line. Format (guide §2, §3): units with a space, true minus in powers of ten, × for multiply, Greek subscripts braced, fractions stacked, 3 s.f. answers with ≈, the result last in (a) with its direction.

## 4. Numbers recomputed (Python)

| On the copy / in the voice | Recomputed | OK |
|---|---|---|
| 4π × 10^{−7} × 100 × 2 / (2 × 0.1) | 1.256637 × 10^{−3} T | ✓ |
| = 4π × 10^{−4} T | 1.256637 × 10^{−3} T | ✓ |
| B_0 ≈ 1.26 × 10^{−3} T | 1.2566 → 1.26 | ✓ |
| Speech: 200/0.2 = 1000; 4 × 3.14 = 12.56 | 1000; 12.56 | ✓ |
| B/B_0 at x = √3 R | 0.125 = 1/8 | ✓ |
| R/(x^2 + R^2)^{1/2} | 0.5 | ✓ |
| (x^2 + R^2)^{1/2} / R | 2.0 | ✓ |
| x = √3 × 10 cm; 1.732 × 10 | 17.3205 cm; 17.32 → 17.3 cm | ✓ |
| Result (a): Biot–Savart summed over 20 000 elements (I = 1.7 A, R = 0.08 m, x = 0.05 m, my own values) | B_x = 8.141862 × 10^{−6} T = μ_{0}IR^2/2(x^2 + R^2)^{3/2} = the "× 2πR" line; perpendicular sums ≈ 10^{−22} | ✓ |
| Distractors: μ_{0}I/2R; μ_{0}NI/2πR; B/B_0 at 20 cm; at 10 cm | 1.26 × 10^{−5} T; 4.00 × 10^{−4} T; 0.0894; 0.354 (all wrong, each a real mistake) | ✓ |

## 5. Remaining problems

None that needs a lesson fix. No wrong fact or number, no missing mark-earning line, no broken or cut-off screen that is the lesson's own, no answer given away.

For the orchestrator (`[player]`, add to `pipeline/KNOWN-ISSUES.md`, no lesson change):
1. `ensure()` → `edgeSnap()` ignores the pinned figure's cover when a figure part is `show`n, and scrolls the board up (code pointer and two possible fixes in plan.md → Needs and `review/round-1-screen.md` fix 3).
2. The end card scrolls the board back up at every size, so the final lines sit under the card at the very end (the lesson works around it with s12).
3. validate.py false positive on a nested 10^{−n} inside a stacked fraction (s09).

Final verdict: PASS
