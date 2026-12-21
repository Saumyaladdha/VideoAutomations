# Examiner, round 1 (re-run): c12-phy-moving-charges-01

Reviewer: CBSE head examiner, Physics. I did not write this lesson.
Read: `.claude/agents/examiner.md`, `subjects/physics/guide.md` §2, §3, §7, `pipeline/rules/exam-first.md`, `pipeline/rules/formats.md`, `question.json`, `lesson.json` (18:48), `script.md`, test frames at 390x844 (18:51).

Why a re-run: `lesson.json`, `fig_loop-axis.py/.svg` and `index.html` were rebuilt at 18:48–18:49, after the round-2 final review (18:42), when the figure was recoloured. This round re-marks the whole copy against the rebuilt lesson, and checks that the recoloured figure is still correct.

## 1. The copy, as the board shows it at the end

| # | Scene | Block | Text on the copy | Mark |
|---|---|---|---|---|
| | s02 | fig | loop-axis: loop (front solid, back dashed), O, R, I, axis, P, x, dl ⊙ at the top, r from dl to P; later dB ⊥ r, dB_x, dB_⊥, θ at P, dl′ ⊗ at the bottom with r′ and dB′, cancel marks, 2 dB_x, θ at dl, B along +x | – |
| 1 | s03 | point | **Field of one element**: By the Biot–Savart law, the element dl at the top of the loop gives at P | – |
| 2 | s03 | write eq | dB = {μ_{0}/4π} · {I dl sin 90°/r^2} | – |
| 3 | s03 | write eq | r^2 = x^2 + R^2 | – |
| 4 | s03 | write eq | dB = {μ_{0}/4π} · {I dl/x^2 + R^2} | ½ |
| 5 | s03 | write sm | (dl is perpendicular to r for every element of the loop.) | – |
| 6 | s05 | point | **Resolve dB**: dB has a component dB_x = dB cos θ along the axis and dB_{⊥} = dB sin θ perpendicular to it. For diametrically opposite elements the perpendicular components are **equal and opposite**, so they **cancel**. | 1 |
| 7 | s05 | write sm | Add the axial components: from the figure, | – |
| 8 | s05 | write eq | cos θ = {R/r} = {R/(x^2 + R^2)^{1/2}} | – |
| 9 | s06 | write eq | B = ∮dB cos θ | – |
| 10 | s06 | write eq, indent | = {μ_{0}I/4π(x^2 + R^2)} · {R/(x^2 + R^2)^{1/2}} ∮dl | – |
| 11 | s06 | write sm | Use ∮dl = 2πR: | – |
| 12 | s06 | write eq | B = {μ_{0}IR/4π(x^2 + R^2)^{3/2}} × 2πR | 1 |
| 13 | s07 | write eq, green | B = {μ_{0}IR^{2}/2(x^2 + R^2)^{3/2}} | ½ |
| 14 | s07 | write wrap, green | The field is along the axis, in the direction given by the right-hand thumb rule. | – |
| 15 | s08 | given | N = 100, R = 10 cm = 0.1 m, I = 2 A · To find: field at the centre, B_0; x where B = {B_0/8} | – |
| 16 | s08 | write sm | Field at the centre (x = 0): | – |
| 17 | s08 | write sm | N turns: N × the field of one loop | – |
| 18 | s08 | write eq | B_0 = {μ_{0}NI/2R} | – |
| 19 | s09 | write eq, indent | = {4π × 10^{−7} × 100 × 2/2 × 0.1} | – |
| 20 | s09 | write eq, indent | = 4π × 10^{−4} T | – |
| 21 | s09 | write eq, green | B_0 ≈ 1.26 × 10^{−3} T | 1 |
| 22 | s10 | write sm | Point where B = {B_0/8}: | – |
| 23 | s10 | write eq | {B/B_0} = {R^3/(x^2 + R^2)^{3/2}} = {1/8} | – |
| 24 | s10 | write eq | {R/(x^2 + R^2)^{1/2}} = {1/2} | – |
| 25 | s10 | write eq | (x^2 + R^2)^{1/2} = 2R | – |
| 26 | s11 | write sm, red | 2R is r (dl to P), not x | – |
| 27 | s11 | write eq | x^2 + R^2 = 4R^2 | – |
| 28 | s11 | write eq | x^2 = 3R^2 ⇒ x = √{3} R | – |
| 29 | s11 | write eq, indent | = 1.732 × 10 cm | – |
| 30 | s12 | write eq, green | x ≈ 17.3 cm | 1 |

Marks: (a) ½ + 1 + 1 + ½ = 3; (b) 1 + 1 = 2; total 5 = question marks.

## 2. Model answer line → on the copy?

| Model answer line | On the copy? | Note |
|---|---|---|
| (a) | ✓ section heading "(a) Field on the axis of a loop" | |
| [Figure] loop at an angle, O, R, I, dl at top, P, x, r, dB ⊥ r, dB_x, dB_⊥, θ | ✓ fig, s02–s04 | Adds dl′, r′, dB′ and the cancel marks, as `figure_needs` asked |
| Field of one element: By the Biot–Savart law… | ✓ #1 | word for word |
| dB = {μ_{0}/4π} · {I dl sin 90°/r^2}, r^2 = x^2 + R^2 | ✓ #2, #3 | split in two lines (one operation per line) |
| dB = {μ_{0}/4π} · {I dl/x^2 + R^2} ½ | ✓ #4 ½ | |
| (dl is perpendicular to r for every element of the loop.) | ✓ #5 | |
| Resolve dB … equal and opposite, so they cancel. 1 | ✓ #6 1 | word for word; keywords bold |
| Add the axial components: from the figure, | ✓ #7 | |
| cos θ = {R/r} = {R/(x^2 + R^2)^{1/2}} | ✓ #8 | |
| B = ∮dB cos θ = … ∮dl | ✓ #9, #10 | split at "=" with indent, as the guide asks |
| Use ∮dl = 2πR: | ✓ #11 | |
| B = {μ_{0}IR/4π(x^2 + R^2)^{3/2}} × 2πR 1 | ✓ #12 1 | |
| B = {μ_{0}IR^2/2(x^2 + R^2)^{3/2}} ½ | ✓ #13 ½ | |
| The field is along the axis… right-hand thumb rule. | ✓ #14 | word for word; the figure adds B along +x |
| (b) | ✓ section heading | |
| Given: N = 100, R = 0.1 m, I = 2 A | ✓ #15 | conversion 10 cm = 0.1 m done in Given (guide §3) |
| Field at the centre (x = 0): | ✓ #16 | |
| B_0 = {μ_{0}NI/2R} = {4π × 10^{−7} × 100 × 2/2 × 0.1} | ✓ #18, #19 | #17 (reason note) sits above the formula, so the "=" continuation follows B_0 directly |
| B_0 = 1.26 × 10^{−3} T 1 | ✓ #21 1 | adds the step "= 4π × 10^{−4} T"; ≈ on the rounded value |
| Point where B = B_0/8: | ✓ #22 | |
| {B/B_0} = {R^3/(x^2 + R^2)^{3/2}} = {1/8} | ✓ #23 | |
| (x^2 + R^2)^{1/2} = 2R | ✓ #25 | the cube-root step #24 is written before it (the step students skip) |
| x^2 = 3R^2 ⇒ x = √{3} R = 1.732 × 10 | ✓ #27–#29 | squaring line added; unit "cm" added to the bank's bare "× 10" |
| x ≈ 17.3 cm 1 | ✓ #30 1 | |

- Every mark-earning line is on the copy, in the teachers' order, with the teachers' marks, and they add up to 5.
- Nothing the question did not ask for: the added lines are one-operation splits (#3, #20, #24, #27), reason notes (#17) or the red trap line (#26, guide §7 item 14).

## 3. Format (guide §2, §3)

- Units: a space before T and cm; answer lines carry units ✓. True minus in 10^{−7}, 10^{−4}, 10^{−3} ✓. × for multiply ✓.
- Greek subscripts in braces (μ_{0}); B_0, dB_x bare ✓. Fractions stacked; ^{1/2} and ^{3/2} in braces ✓ (frame 390 `50_5-2-end`: readable). √{3} ✓. ∮ and ° as characters ✓.
- Rounding: 1.26 × 10^{−3} T and 17.3 cm, 3 s.f., with ≈ ✓.
- Derivation (guide §7 item 6): law named; the reasoning line (#6, "equal and opposite, so they cancel") present and marked; the figure's symbols match the equations (θ at P between dB and the axis, and θ at dl between R and r); the result is the last line of (a) with its direction ✓.
- What stays constant / direction (items 4, 5): "μ₀, I, x and R are the same for every element" is said in s06; the direction sentence is on the copy and the figure shows B along +x ✓.
- No symbol clash: I is only current, r only the distance dl → P, R only the radius ✓.
- validate.json: 0 errors; its one warning (s09, "write a fraction as {a/b}") is the known false positive: the line is one stacked fraction and renders stacked (390 `41_4-1-s09`).

## 4. Numbers recomputed (Python)

| On the copy | Recomputed | OK |
|---|---|---|
| 4π × 10^{−7} × 100 × 2 / (2 × 0.1) | 1.2566 × 10^{−3} T | ✓ |
| = 4π × 10^{−4} T | 1.2566 × 10^{−3} T | ✓ |
| B_0 ≈ 1.26 × 10^{−3} T | 1.2566 → 1.26 | ✓ |
| {R^3/(x^2 + R^2)^{3/2}} at x = √3 R | 0.125 = 1/8 | ✓ |
| {R/(x^2 + R^2)^{1/2}} = 1/2 | 0.5 | ✓ |
| x = √3 × 10 cm; 1.732 × 10 | 17.32 cm ≈ 17.3 cm | ✓ |
| Result (a): Biot–Savart summed over 20 000 elements, I = 2 A, R = 0.1 m, x = 0.13 m | B_x = 2.848272 × 10^{−6} T = μ_{0}IR^2/2(x^2 + R^2)^{3/2} = the "× 2πR" line; perpendicular sums ≈ 10^{−22} (zero) | ✓ |
| Speech: 200/0.2 = 1000; 4 × 3.14 = 12.56; 2π/4π leaves 2 below | ✓ | ✓ |

**The recoloured figure** (SVG in `lesson.json` is identical to `fig_loop-axis.svg`; only colours changed, no geometry):
- dB · r = 1.8 px² against |dB||r| ≈ 15 550: dB ⊥ r to 0.01° ✓.
- x/R = 124.7/72 = 1.732 = √3, and r/R = 2.000, so the end labels "r = 2R" and "x = √3 R ≈ 17.3 cm" agree with the copy ✓.
- θ at P = 60.0°, so cos θ = 0.5 = R/r ✓; θ at dl is between R and r, also 60° ✓.
- Direction: dl ⊙ at the top, dl × r points right and up, as drawn; dl′ ⊗ at the bottom gives dB′ right and down, the mirror image ✓. The axial parts point along +x (away from the loop on P's side), as the copy's direction sentence and s07 speech say ✓. 2 dB_x arrow = 2 × the dB_x length ✓.
- Colours (390 `23_2-0-s04-ok`, `50_5-2-end`): dB, dB′, I and the cancelled dB_⊥ in red; dB_x and 2 dB_x in purple; r and r′ in orange; the R–x–r triangle shaded yellow; loop blue. Each colour names one kind of quantity and none clashes with the copy's colour code (green = answer line, red = trap line). The colouring does not change any label or mark.

## 5. The asks

| Scene | Ask | Right option | Wrong options: real mistake, and wrong? | Already on the board? |
|---|---|---|---|---|
| s03 | tiles: r^2 in x and R | x^2 + R^2 ✓ | x^2: takes x as the distance from the element (gives infinite field at the centre: true). (x + R)^2: adds lengths not on one line. Both real, both wrong | No: #3 is written on the answer |
| s04 | pick: which part of dB cancels | ⊥ part ✓ | axial part (they add); whole dB (then B = 0). Both real, both wrong | No: #6 is written in s05 |
| s05 | mcq: cos θ | R/r ✓ | x/r (cos of the angle between r and the axis; gives 0 at the centre: true); R/x (a tan). Both real, both wrong | No: #8 on the answer |
| s08 | mcq: B_0 formula | μ_{0}NI/2R ✓ | μ_{0}I/2R (forgets N); μ_{0}NI/2πR (straight-wire form). Both real, both wrong | No: #18 on the answer |
| s11 | tiles: x | 17.3 cm ✓ | 20 cm (stops at 2R = r: B/B_0 = 0.089); 10 cm (x = R, 2 not squared: B/B_0 = 0.354). Both real, both wrong | No: the board has only (x^2 + R^2)^{1/2} = 2R |

Five asks, all on mark-carrying decisions; the final value is the student's. All sound.

## 6. Problems

None that affects marking. Every mark-earning line is present, in order, with the right marks; every number and fact is right; the recoloured figure is geometrically and physically unchanged.

Notes for other reviewers (not marking issues):
- In the handwriting font the centre label "O" reads very like a zero (390 `23_2-0-s04-ok`, `50_5-2-end`), and it sits just below the axis next to "(x = 0)" ideas in part (b). The screen-reviewer may want to check it; a serif "O" (as used for R and x) would remove the doubt. Not a copy change.
- The validate.json s09 warning remains the known false positive.

Examiner verdict: PASS

Fixes: none.
