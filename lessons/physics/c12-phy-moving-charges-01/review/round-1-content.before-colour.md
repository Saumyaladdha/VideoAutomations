# Content review · round 1 · c12-phy-moving-charges-01

Reviewer: content-reviewer, a fresh agent that did not write this lesson. This is the first round: there is no `review.md` and no earlier `review/` file, so there are no earlier fixes to check.

Read: `review-checklist.md`, `lesson-rules.md`, `exam-first.md`, `subjects/physics/guide.md` (§1, §7), `question.json`, `lesson.json`, `script.md`, `analysis.md`, `plan.md`, `validate.json`, `compare.json`, `test/*/report.json`, and the screens at 390×844 and 360×640 (s04 ask, s05, s09, s11).

## 1. Re-solve (Python, my own script)

- **(a)** I summed Biot–Savart element by element round a loop (I = 1.3 A, R = 0.07 m, x = 0.11 m, which are not the analyst's values). Numeric B_x = 1.805701e-06 T and μ₀IR²/2(x²+R²)^{3/2} = 1.805701e-06 T. The perpendicular components sum to about 1e-23, which is zero. The line "{μ₀IR/4π(x²+R²)^{3/2}} × 2πR" gives the same 1.805701e-06 T. ✓
- **(b)** B₀ = μ₀NI/2R = 1.256637e-03 T = 4π × 10⁻⁴ T, so ≈ 1.26 × 10⁻³ T. 200/0.2 = 1000 ✓. 4 × 3.14 = 12.56 ✓. x = √3 R = 0.17321 m ≈ 17.3 cm, and B(x)/B₀ = 0.125000 ✓. This matches the teachers' answer.
- **Distractors:**
  - N left out: 1.26 × 10⁻⁵ T. Straight-wire form μ₀NI/2πR: 4.00 × 10⁻⁴ T. Both are real mistakes.
  - x = 20 cm means stopping at r = 2R. At 20 cm the real B/B₀ is 0.089, not 0.125.
  - x = 10 cm means the 2 was not squared. At 10 cm the real B/B₀ is 0.354.
  - x² makes dB infinite at the centre. x/r gives zero field at the centre. R/x is a tan. Every nudge's physics claim is true.
- **Figure (pixel values from the SVG):**
  - dB·r = 49.5 × 124.7 − 85.7 × 72 = 2.25 px², which is ⊥ within rounding.
  - dB makes 59.99° with the axis. |r| = 144.0 = 2R. x = 124.7 = √3 × 72. cos θ = 72/144 = 0.500.
  - dB_x = 54 px = ½ |dB| ✓.
  - The second θ at the element, between R and r, is 60° ✓.
  - Current sense: with ⊙ at the top, dl × r ∝ (R, x, 0), which points up and away along the axis. That matches the dB arrow, the downward I on the near (solid, left) half, ⊗ at the bottom, and dB′ as the mirror image ✓.

## 2. Checklist

### Blocking: physics
- ✓ Final answer correct and equal to the teachers' answer: B = μ₀IR²/2(x²+R²)^{3/2}; B₀ ≈ 1.26 × 10⁻³ T; x ≈ 17.3 cm.
- ✓ Every number, unit and sign on the board and in the voice is correct. R = 10 cm = 0.1 m is converted once, in Given. "≈" is used on rounded values. (One direction sentence is too general: fix 3, a wording fix, not a wrong value.)
- ✓ Each wrong option is a real mistake (analysis §6 mistakes 3, 1, 4, 5, 6, 7). Each nudge names the mistake, ends "phir socho" and does not give the answer.
- ✓ The figure is physically right and to scale (see §1). Nothing in it gives an answer before its ask: `ra_O`/`tri`, `dB2`/`dB2p`, `th2`, `lab_r` and `lab_x` are all hidden until their asks.
- ✓ Both parts are covered, with headings. "(a) ke teen marks ho gaye" closes (a). Marks on the copy: ½ + 1 + 1 + ½ + 1 + 1 = 5.

### Blocking: the student's experience
- ✓ No ask has its answer visible beforehand (checked on 19_2-0-ask, 24_3-0-s05 and the s11 screens; the word cards hold no answer).
- ✓ Sir explains before every ask, and each answer is followed by a bridge ("Size mil gaya…", "To ab sirf axial parts…", "Ek element ho gaya…", "Formula sahi hai…", "Ruko…").
- ✓ The student does 5 of the 6 mark steps, including the final value.
- ✓ No Devanagari outside `dev` (checked by script over all of `lesson.json`).
- ✓ Readable at 390×844 and 360×640 (the screen reviewer owns the details). The s09 layout problem is a content problem: see fix 2.
- ✓ Nothing jumps: the s04 cancel and the s07 B arrow use `swap`, and lines are never wiped.
- ✓ All three test runs finished with no errors, no overflow and no size changes.
- ✓ No invented source: "Competency-based question · teachers' bank".

### Important: quality
- ✗ **What Sir says is written as he says it.**
  - **s10:** Sir calls the cube root "the step students skip". He takes the cube root and flips the ratio aloud, but the board jumps from `{B/B_0} = … = {1/8}` straight to `(x^2 + R^2)^{1/2} = 2R`. That is two operations (cube root, then cross-multiply) in one jump, against exam-first "one operation per line" and guide §1 "never skips a step". The voice also never says that R³ becomes R. (Fix 1.)
  - **s03:** the Biot–Savart line is written but never read aloud. Guide §1 says Sir says every symbol by name. (Fix 5.)
- ✗ **Hinglish sounds like a teacher.** It is mostly natural. But "jodna / judte" is used where a Hinglish physics teacher says "add" (s04 nudge `dbx`, s04 praise, s05 sentence 0, s06 sentence 1), and the lesson itself says "add karte hain" in s06 sentence 0. (Fix 4.)
- ✓ Each ask is the last sentence of a short scene. Prompts are one line and options are short.
- ✓ Praise is a word plus a reason (Sahi socha, Wah, Yahi to, Shabaash, Perfect, all different). Every nudge ends "phir socho".
- ✓ The kinds vary: tiles, pick, mcq, mcq, tiles. The right option sits at 3, figure, 1, 3, 2. There are 5 asks.
- ✓ There is a bridge after every answer.
- ✓ The trap is told in context: x from the centre in s01, and once in red in s11, "2R is r (wire to P), not x".
- ✓ The copy shows the marking steps in order, with marks beside the lines.
- ✓ Length: the main path is 968 words, about 421 s, inside 290 to 440 s for 5 marks but near the top. Fixes 1 and 5 add words, so trim as said in fix 1.

### Important: variety
- ✓ `compare.json` has no errors and no warnings.
- ✓ `style` and the devices are honest. The pick is predict-then-see: dB′ is drawn after the tap.
- ✓ The pick teaches the mark-carrying decision on the figure, as the guide suggests for this pattern. The part titles are specific to this question.
- ✓ The hook, opening line, closing and real-life link (wireless charger) differ from every other lesson. This is the first lesson of chapter 4.
- ✓ The device suits this derivation, and it is not the pick device of c12-tir-bulb-tank-01 (where-on-figure).

### Guide §7 (reviewer's list)
1. Units ✓
2. Signs n/a, apart from direction
3. Powers of ten ✓ (recomputed)
4. What stays constant ✓: r is the same for every element; μ₀, I, x and R come out of the integral
5. Direction ✓ (wording in fix 3)
6. Derivation ✓: the reasoning line carries the mark; θ has one meaning; the law is in the bank's form
7. Symbol clash ✓: I is only current; θ is one angle (shown twice as the same angle)
8. eV and J n/a
9. Graph n/a
10. No calculator ✓
11. MCQ and A–R n/a
12. Marks ✓: they add to 5
13. Circuit n/a
14. Trap ✓: no wrong final answer is written
15. The bank's doubts: the bank's slips (no unit on "1.732 × 10", "=" on a rounded value, the silent N) are corrected and reported in `analysis.md` ✓

## 3. Notes for the screen reviewer (not counted here)
- The section heading renders as "(A) WHICH PART OF DB SURVIVES?": the uppercase turns dB into "DB".
- In the To-find box, `B = {B_0/8}` breaks across two lines, with the fraction alone on the second.

Content verdict: FIX

1. **s10: write the cube-root step that Sir calls "the step students skip".**
   - Add a board line between `{B/B_0} = {R^3/(x^2 + R^2)^{3/2}} = {1/8}` and `(x^2 + R^2)^{1/2} = 2R`:
     - `write`, eq: `{R/(x^2 + R^2)^{1/2}} = {1/2}`, timed at about 4.3, on "cube root".
   - Change sentence 4 to say both halves of the step: "8 hai 2 cube, aur R cube ka cube root R; to ratio banta hai R upon root of x square plus R square equal to 1 by 2, aur cross-multiply karke 2R."
   - Keep `(x^2 + R^2)^{1/2} = 2R` at the end of that sentence.
   - To stay under 440 s, cut the s11 praise sentence "Ye 2R to r hai, wire se P tak, x nahi." It repeats the s11 set-up and the red line, which is written at the same moment.
2. **s09 board[0]: the substitution line hangs under a sentence.**
   - On the screen it reads "N turns: N × the field of one loop" followed by an indented "= {4π × 10^{−7} × 100 × 2/2 × 0.1}" (see test/390x844/40_4-1-s09.png). On the exam copy the sentence seems to equal the fraction.
   - Write the line without indent, with its left side: `B_0 = {4π × 10^{−7} × 100 × 2/2 × 0.1}`. This is 34 characters.
   - Keep `= 4π × 10^{−4} T` (indent 1) under it.
3. **s07 sentence 2: the direction is stated too generally.**
   - "Thumb B ki direction deta hai: axis ke along, loop se door." is true only at P, for this current. On the far side of the loop the field points towards the loop.
   - Say: "Thumb B ki direction deta hai: axis ke along; is current ke liye P par loop se door." Update `dev` and `en` to match.
4. **Language: use "add" where Sir says "jodna".**
   - s05 sentence 0: "sirf axial parts add karne hain".
   - s06 sentence 1: "poore loop par ek baar ghoom kar add karna".
   - s04 praise sentence 3: "sirf axial parts add hote hain".
   - s04 nudge `dbx`: "Same direction wale parts add hote hain, cancel nahi hote, phir socho."
   - Optional, end sentence 4: "itni jaldi girta hai" → "itni jaldi kam hota hai".
5. **s03: Sir writes the Biot–Savart line without saying it.**
   - Make sentence 1 read the line as it is written: "dl page se bahar hai aur r page me, isliye angle 90 degree: dB equal to mu naught by 4 pi, I dl sin 90 degree upon r square, aur sin 90 degree equal to 1."
   - Set the `at` of `dB = {μ_{0}/4π} · {I dl sin 90°/r^2}` on "dB equal to", at about 1.5.
