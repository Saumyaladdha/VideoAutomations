# Mathematics: playbook

Formulas here are in a one-line form: `(a)/(b)` is a stacked fraction, `∫_(a)^(b)` an integral with limits and `[a, b; c, d]` a matrix. "Ch 4 AR Q2" is chapter 4, Assertion–Reason question 2. "Case" is case-based.

## 1. The source

I read 100% of the text: 78 questions with solutions (2,032 lines). I opened all 29 pictures.

| Question type | Per chapter | Total | Marks |
|---|---|---|---|
| Assertion–Reason (heading "1 Marker") | 3 | 39 | 1 |
| Case-based: (i), (ii), (iii)(a) OR (iii)(b) | 0 to 3 | 28 | not printed |
| Case-based: (i), (ii) only | 0 to 2 | 11 | not printed |

13 chapters, 6 questions each. Option (B) is the AR answer only twice in 39.

**Formula recovery.** The Word file has 2,073 equation objects. All became text; no construct failed (597 fractions, 514 powers, 348 subscripts, 85 roots, 46 integrals, 96 matrices and determinants, 3 piecewise braces, 373 vector arrows and caps, 13 limits). I redid three answers as a check: Ch 7 AR Q1 (integral = 3), Ch 4 Case Q2 (∣A∣ = −22; A times the printed inverse gives I), Ch 8 Case Q2 (area 12π). All agree. One limit: `sin^(−1) x/4` does not show where the function ends; the Word file has the same doubt. Recovered text: `input/bank/maths-recovered.txt`.

**Missing or broken**
- No marks on any step. Case-based questions print no marks; CBSE gives 4 (not from the bank).
- Only two question types. No 2-, 3- or 5-mark question, so no model of a long answer.
- All 29 pictures are present. 18 are scene pictures. 7 carry data the student needs (Ch 2 Case Q1; Ch 8 Case Q2, Q3; four graphs in Ch 12). 4 are part of the answer (Ch 2 Case Q1, Ch 6 Case Q2, Ch 8 Case Q1, Ch 12 Case Q2). These 11 must be redrawn.
- Errors in answers: no wrong final answer found. Small faults:
  - Ch 1 AR Q3: empty bracket in the Reason, `x=(y−2())^(1/3)`.
  - Ch 1 Case Q2: parts labelled "(a) … OR (b)", not "(iii)(a) OR (iii)(b)" as elsewhere.
  - Ch 8 Case Q1: part (iii)(a) answers 64π, then adds 60π "excluding the circular pond": two answers.
  - Ch 13 Case Q1: the working stops at `=0.08+0.18`; 0.26 has no line of its own.

## 2. How a full-marks answer is written

| Type | Marks | Layout the teachers use | Lines |
|---|---|---|---|
| Assertion–Reason | 1 | "Assertion (A) :" and its working. A verdict line. "Reason (R) :" and its verdict. If both are true, one line on whether R explains A. "Hence, …" as the full option sentence. "Answer : (D)" | 4 to 17, usually 9 |
| Case, 3 parts | 4 | "Given that" or "Let" line if needed. Each label "(i)" alone on a line. One step per line; new lines start with "=" or "⇒". Each part ends "Hence, …" with the unit. "OR" alone on a line | (i) about 4, (ii) about 4, (iii) about 7 |
| Case, 2 parts | 4 | Same | (i) about 6, (ii) about 8 |

**Real answer, Assertion–Reason (Ch 4 AR Q2).** A: "If A is a square matrix of order 3 and |A|=4, then |2A|=8." R: "|kA|=k^n|A|."

```
Assertion (A) : A is a square matrix of order n=3 and |A|=4.
|2A|=2^3|A|
=8×4
=32≠8
So, Assertion (A) is false.
Reason (R) : When every element of a square matrix of order n is multiplied by k, each of the n rows gets multiplied by k, so the determinant gets multiplied by k^n, i.e. |kA|=k^n|A|.
So, Reason (R) is true.
Hence, Assertion (A) is false, but Reason (R) is true.
Answer : (D)                                             [1 mark]
```

**Real answer, case-based (Ch 8 Case Q3: park with A(0,4), B(−2,0), C(3,0)).** Parts (i) and (iii)(a). Marks are the CBSE pattern (not from the bank).

```
(i)                                                      [1]
The line AB passes through A(0,4) and B(−2,0).
y−4=(0−4)/(−2−0) (x−0) (∵ y−y_1=(y_2−y_1)/(x_2−x_1) (x−x_1))
⇒y−4=2x
Hence, the equation of AB is y=2x+4.
(iii) (a)                                                [2]
The region OAC is bounded by AC, the x-axis and the y-axis, for 0≤x≤3.
Area of region OAC=∫_(0)^(3) (4−4x/3)dx
=[4x−(2x^2)/3]_0^3
=12−6
=6
Hence, the area of region OAC is 6 sq. units.
```

## 3. Formatting: how the answer must look

| Thing | Rule seen in the bank | Plain text line enough? |
|---|---|---|
| Fractions | Always stacked. Nested too: `(dy/dt)/(dx/dt)`, `(1/4)/(3/4)` | Simple yes, nested no |
| Powers, subscripts | `e^(kt)`, `a_(ij)`, `x_1`, `sin^(−1) x`, primes `f′`, `f″`, `A′` | Yes |
| Roots | The bar covers all of `sqrt(64−x^2)` | No |
| Integrals | Limits below and above the sign. `dx` never dropped. `+C` on every indefinite integral. Bracket with limits: `[x^2+4x]_(−2)^0` | No |
| Matrices, determinants | A grid in `[ ]` for a matrix, in `∣ ∣` for a determinant (96 in the bank) | No: grid block |
| Limits, piecewise | `x→3^−` sits under "lim". One big brace, a row per case | No |
| Vectors | Arrow over `a` and `AB`, cap over `i, j, k`. `⋅` and `×` must look different | No |
| Step chain | One step per line. 239 lines start with "=", 72 with "⇒", 33 with "∴", 112 with "Hence". Line up the "=" signs | No: aligned-steps block |
| Reason beside a step | `(∵ log 1=0)` at the line end; tags `…(1)`. Nothing is underlined | Yes |
| Signs, symbols | Real minus "−". `≤ ≥ ≠ ± ∈ ∉ ⊥ ∥ △ ∠`. Modulus bars: `log∣x−1∣` | Yes |
| Units, numbers | "sq. units", "₹ 1,80,000". Exact values (`−4/101 rad/s`, `12π`), not decimals | Yes |
| Tables, graphs | Corner-point table with "← Maximum" (Ch 12); X and P(X) table (Ch 13 Case Q2); shaded feasible region with corner labels | No: table block, figure |

Width: 28% of the bank's answer lines are longer than the 44 characters a board line holds. Maths needs a wrap that breaks before "=".

## 4. Length by marks

| Question | Marks | Lesson length | Lines on the copy | Asks |
|---|---|---|---|---|
| Assertion–Reason | 1 | 60 to 100 s | 5 to 9 | 1 to 2 |
| Case sub-part | 1 | 40 to 70 s | 2 to 5 | 1 |
| Case sub-part | 2 | 90 to 150 s | 5 to 9 | 1 to 2 |
| Whole case, one OR path | 4 | 200 to 320 s | 12 to 18 | 3 to 4 |

2, 3 and 5 marks are not in the bank; use the pipeline's general table.

## 5. Where the student should answer

| Type | Student does | Sir writes | Never ask |
|---|---|---|---|
| Assertion–Reason | Verdict on A after the working. Verdict on R. "Does R explain A?" | The working. The final option sentence | The option wording: the same four every time |
| Case, 1-mark part | The deciding line: which formula, which interval, the final value | "Given that" line. "Hence" sentence | Story facts. Values printed in the question |
| Case, 2-mark part | The set-up line and the trap line | Expansion and arithmetic, in full | Every cell of a matrix product |

Traps the answers point to:
- All functions counted as onto: `n^m`, not `2^5−2=30` (Ch 1 AR Q1).
- Aman writes `sin^(−1)(sin 3π/5)=3π/5`, outside the branch (Ch 2 Case Q3).
- `|2A|=2|A|` in place of `2^3|A|` (Ch 4 AR Q2).
- `log x` in place of `log|x|` (Ch 7 AR Q3).
- Area below the x-axis cancels the area above, giving 0 (Ch 8 AR Q2).
- Both true, yet R is not the reason: Ch 3 AR Q3, Ch 12 AR Q1.

## 6. Which interactions fit

| Type | Interactions | Why |
|---|---|---|
| Assertion–Reason | True/false lightning round; confidence bet on the MCQ | Two verdicts, then one option |
| Case, 1-mark part | Value tiles; multiple choice; tap words in the question | One value or formula. "Open from the top" (Ch 6 Case Q3) sets the equation |
| Case, 2-mark part | Put exam lines in order; examiner; guess first on a number line | Fixed order: L.H.L., R.H.L., f(3) (Ch 5 Case Q2). Aman's line is a ready wrong copy |
| Sorting and graph questions | Sort cards into boxes; tap a part of the figure; slider | R_1 to R_5 by property (Ch 1 Case Q3). Tap the best corner (Ch 12). Slide the car, watch θ fall (Ch 6 Case Q2) |

The resistor and prism tools do not fit.

## 7. New tools worth building

| Tool | Student does | It shows | Bank questions | Size |
|---|---|---|---|---|
| Matrix pad | Fills cells; taps a row and a column | `20×30+30×20+40×15` writes itself | Ch 3 and Ch 4 Case Q1 to Q3; cross products in Ch 10 Case Q2, Ch 11 Case Q2, Q3 | Medium |
| LPP graph board | Places each line, taps a side to shade, drags the Z line | Feasible region, corners, corner table | 5 of 6 in Ch 12 | Large |
| Area shader | Picks limits and strip direction | The shaded region and its integral | All 6 of Ch 8; Ch 7 Case Q3 | Medium |
| Principal-value dial | Turns an angle on the unit circle | The angle inside the branch with the same sine | 5 of 6 in Ch 2 | Small |

## 8. Chapter by chapter

| Chapter | Main topics in the bank | Usual trap | What makes its lessons different |
|---|---|---|---|
| 1 Relations and Functions | Reflexive, symmetric, transitive; one-one, onto; counting | Perpendicular lines taken as transitive (Case Q2) | Angles: sort given relations; prove on a story set; count (2^6=64) |
| 2 Inverse Trigonometric Functions | Principal branches; domain, range | Range of `sin^(−1) x` taken as [0, π] (AR Q1) | The dial: turn the angle back into the branch |
| 3 Matrices | Order, building from `a_(ij)`, product, transpose | AB taken as BA (AR Q3) | A shop bill: row times column is money (Case Q1) |
| 4 Determinants | ∣A∣, adjoint, inverse, AX=B, area | `∣2A∣` taken as `2∣A∣` (AR Q2) | Angles: a story solved by `X=A^(−1)B`; area of a triangle |
| 5 Continuity and Differentiability | Piecewise continuity; log and parametric derivatives | Continuous taken as differentiable (Case Q2) | L.H.L. and R.H.L. side by side |
| 6 Application of Derivatives | Increasing functions; rates; maxima, minima | Critical point x=1 not checked (AR Q1) | A moving picture: slide x, watch the rate |
| 7 Integrals | Partial fractions; completing the square; properties | `log x` for `log∣x∣` (AR Q3) | Angles: by property; by partial fractions; by standard form |
| 8 Application of Integrals | Area under circle, ellipse, line, parabola | Half the region only (AR Q1) | Shade first, then write the integral |
| 9 Differential Equations | Order, degree; separable, homogeneous, linear | Degree given when not defined (AR Q2) | Name the type first, then the fixed method |
| 10 Vector Algebra | Magnitude, unit vector, dot, cross, section formula | Collinear mixed with perpendicular (AR Q3) | Arrows in space: stars D, A, V (Case Q1) |
| 11 Three Dimensional Geometry | Line equations; coplanar lines; shortest distance | Sign of a direction ratio (AR Q1) | Angles: do they meet; how far apart; a line through a point |
| 12 Linear Programming | Constraints, corner points, bounded and unbounded regions | Unbounded region not tested (Case Q1) | Angles: read constraints off the graph; build them from a story |
| 13 Probability | Conditional, independent events, Bayes, distributions | `P(A∩B)=0` read as independent (AR Q2) | Angles: Bayes tree (Case Q3); distribution table (Case Q2); two archers (Case Q1) |

## 9. Open questions for the teacher

- How are 4 marks split inside a case-based answer? Which line earns each mark?
- In the exam an Assertion–Reason answer is one letter. Should the copy show the full check?
- Can you share model answers for 2-, 3- and 5-mark questions?
- For "(iii)(a) OR (iii)(b)": teach (a), (b), or both?
- Ch 8 Case Q1 (iii)(a): is the answer 64π or 60π?
- Ch 2 Case Q1 and Ch 12 Case Q2 need a drawn graph. Which parts earn marks?
