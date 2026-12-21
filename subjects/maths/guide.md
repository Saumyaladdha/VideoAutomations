# Mathematics (CBSE Class 12): guide for every agent

Read this before you analyse, plan, write, draw or review a Mathematics lesson. Research: `playbook.md`. Teachers' bank: `data/sme-cbq/raw/maths.recovered.txt` (13 chapters, 78 questions). Settings: `profile.json`. Coded rules: `checks.py`.

## 1. Who Sir is here

- Sir works the sum on the board, one step per line, and says the reason as he writes it: "kyunki a plus b is 10". He reads symbols in English: "integral two se eight", "A inverse", "dy by dx", "i cap".
- He names the method before he uses it: "pehle type pehchano: linear hai". Choosing the method is the lesson; the arithmetic is still written in full.
- He never says "solve karke aa jayega", never rounds an exact value, never drops `+ C`, `dx`, a unit or the "Hence, …" sentence, and never shows a second method.

## 2. How a full-marks answer looks

The bank has two question types only. It prints no marks on any step.

| Type in the bank | Marks | How many | Layout of the copy |
|---|---|---|---|
| Assertion–Reason ("1 Marker") | 1 | 39 | Working of A, verdict. Check of R, verdict. Does R explain A (when both are true). The option's full sentence. "Answer : (D)" |
| Case-based: (i), (ii), (iii)(a) OR (iii)(b) | 4 = 1 + 1 + 2 | 28 | A "Let …" or "Given that …" line. Each label alone on its line. One step per line, starting "=" or "⇒". Each part ends "Hence, …" with the unit |
| Case-based: (i), (ii) only | 4 = 2 + 2 | 11 | The same; 6 to 8 lines a part |

Part totals are CBSE's, not the bank's. Inside a part the split is our working rule: the set-up line (the formula with its values, the integral with its limits) and the "Hence" line carry the marks, in ½ steps when a part has more decisions. In the exam an Assertion–Reason answer is one letter; the lesson shows the bank's full check and puts the 1 mark on the "Answer" line. Teach one OR path.

The bank has no stand-alone 2-, 3- or 5-mark answer. For those use `numerical` or `derivation` with ½ mark per step, as CBSE schemes do.

In the models: `write >` is a `write` with `"indent": 1` (under the "=" above); `(wrap)` is `"wrap": true`; `(sm)` is `"size": "sm"`; `[1]` is the block's mark. A reason the bank writes at the end of a line, `(∵ …)`, gets its own `(sm)` line.

**Assertion–Reason, 1 mark (Chapter 4, AR Q2).** A: "If A is a square matrix of order 3 and |A|=4, then |2A|=8." R: "|kA|=k^n|A|."

```
write (wrap)  Assertion (A) : A is a square matrix of order n = 3 and |A| = 4.
write         |2A| = 2^3|A|
write >       = 8×4
write >       = 32 ≠ 8
write (red)   So, Assertion (A) is false.
point         head: Reason (R)
              text: When every element of a square matrix of order n is multiplied by k, each of
                    the n rows gets multiplied by k, so the determinant gets multiplied by k^{n},
                    i.e. |kA| = k^{n}|A|.
write (green) So, Reason (R) is true.
write (wrap)  Hence, Assertion (A) is false, but Reason (R) is true.
write         Answer : (D)                                                        [1]
```

**Case-based, three parts, 4 marks (Chapter 8, Case Q3: park with A(0,4), B(−2,0), C(3,0)).** Path (iii)(a).

```
fig           axes, A, B, C, O and the sides; region OAC is shaded only in part (iii)
heading       (i)
write (wrap)  The line AB passes through A(0,4) and B(−2,0).
write         y−4 = {0−4/−2−0}(x−0)
write (sm)    (∵ y−y_1 = {y_2−y_1/x_2−x_1}(x−x_1))
write         ⇒ y−4 = 2x
write (wrap)  Hence, the equation of AB is y = 2x+4.                               [1]
heading       (ii)
write (wrap)  The line AC passes through A(0,4) and C(3,0).
write         y−4 = {0−4/3−0}(x−0)
write (sm)    (∵ y−y_1 = {y_2−y_1/x_2−x_1}(x−x_1))
write         y−4 = −{4/3}x
write (wrap)  Hence, the equation of AC is 4x+3y = 12, i.e. y = 4−{4x/3}.          [1]
heading       (iii) (a)
write (wrap)  The region OAC is bounded by AC, the x-axis and the y-axis, for 0≤x≤3.
write         Area of region OAC = ∫_{0}^{3} (4−{4x/3}) dx                         [1]
write >       = [4x−{2x^2/3}]_{0}^{3}
write >       = 12−6
write >       = 6
write (wrap)  Hence, the area of region OAC is 6 sq. units.                        [1]
```

**Case-based, two parts, 4 marks (Chapter 12, Case Q2: tables and chairs).** A `fig` cannot carry marks in the `case` format; the lines and the table do.

```
heading       (i)
write (wrap)  Let the dealer buy x tables and y chairs. Then the total profit is Z = 250x+75y.   [½]
write (wrap)  Since he can store at most 60 pieces,
write         x+y ≤ 60                                                             [½]
write (wrap)  Since he can invest at most ₹ 50,000,
write         2500x+500y ≤ 50000, i.e. 5x+y ≤ 100                                  [½]
write (wrap)  The number of items cannot be negative, so x ≥ 0, y ≥ 0.             [½]
write         Hence, the Linear Programming Problem is :
write         Maximise Z = 250x+75y
write         subject to the constraints
write         x+y ≤ 60, 5x+y ≤ 100, x ≥ 0, y ≥ 0
heading       (ii)
fig           both lines, corner points, region OABC shaded (computed in Python)
write (wrap)  The lines x+y = 60 and 5x+y = 100 meet where 4x = 40, i.e. x = 10 and y = 50.     [½]
write (wrap)  The corner points are O(0, 0), A(20, 0), B(10, 50) and C(0, 60).     [½]
table (hold)  cols: Corner point · Z = 250x+75y
              rows: O(0, 0) · 0 / A(20, 0) · 5000 / B(10, 50) · 6250 ← Maximum / C(0, 60) · 4500
              one reveal per row; the reveal of row B carries                       [½]
write (wrap)  Hence, the maximum profit is ₹ 6250, when the dealer buys 10 tables and 50 chairs. [½]
```

## 3. Screen rules

**Numbers**
- Exact values, as the bank: `{95/22}`, `12π`, `{√{61}/2}`, `log 2`, `−{4/101}` rad/s. A decimal only when the question's own data are decimals (probability 0.26).
- Every fraction is stacked: `{a/b}`, nested `{{dy/dt}/{dx/dt}}`. A plain `1/2` is not stacked here (`auto_fractions` is off); `checks.py` stops it.
- Real minus "−" and real "×". Money: `₹ 1,80,000`, with a space and Indian commas.

**Units**
- Area: "sq. units" ("sq. m" when the story has metres). Rates: "m/s", "rad/s". A distance with no unit given: "units".
- The unit is written once, in the "Hence" sentence, after a space.

**Names**
- Points: `A(0, 4)`. Lines: `l_1`. Matrices: A, X, B. Events: `E_1`. Constant of integration: capital C. Parameters: λ, μ.
- Short forms exactly as the bank: L.H.L., R.H.L., L.H.D., R.H.D., I.F., adj A, L.P.P.
- "log", "cosec", `sin^{−1} x`: never "ln", "csc", "arcsin".

**Symbols and their markup**

| Thing | Type it as |
|---|---|
| Power, subscript | `x^2`, `k^{n}`, `e^{kt}`, `A^{−1}`, `sin^{−1} x`, `a_{ij}`, `A_{11}`. Only a plain whole number may follow ^ without braces |
| Prime | `f′(x)`, `f″(x)`, `A′` (the prime character, not an apostrophe) |
| Root | `√{64−x^2}`; a cube root as the bank writes it: `(y−2)^{1/3}` |
| Integral | `∫_{2}^{8} … dx`; indefinite `∫ {dx/x^2+a^2}` with `+ C` on the answer; evaluated bracket `[x^2+4x]_{−2}^{0}` |
| Limit | `\lim{x→3^−} f(x)`, `\lim{h→0}` |
| Matrix | `\mat{5,3,1;2,1,3;1,2,4}`; a column `\mat{x;y;z}`. Cells split by ",", rows by ";". A cell cannot hold a comma |
| Determinant | `\det{1,1;3,4}`; a cross product `\det{\hat{i},\hat{j},\hat{k};1,2,3;0,4,3}`. Never mix the two brackets |
| Vector | `\vec{a}`, `\vec{AB}`, `\hat{i}`, `\bar{E}`; dot is "⋅", cross is "×" |
| Derivative | `{dy/dx}`, `{d^2y/dx^2}`, `{d/dx}(x^{n})` |
| Other signs | ≤ ≥ ≠ ± ∈ ∉ ⊥ ∥ △ ∠ ∴ ∵ ⇒ → ∞ π θ ∑ ∩ ∪ typed as the character |

**Quotes.** Words lifted from the story are marked on the question card (`underline` data, `highlight` what is asked) or go in a `point`'s `quote`: "at most 60 pieces", "open from the top".

**Headings.** Each part label, "(i)", "(ii)", "(iii) (a)", is a `heading`. "OR" is never written on the copy. "Assertion (A) :" and "Reason (R) :" open their lines. The bank underlines nothing.

**Which block shows what**
- `write`: one step; with `indent`, each "=" line of a chain; with `wrap`, a "Hence" or "Let" sentence; with `size: "sm"`, the reason `(∵ log 1 = 0)` under its step and a wide 3 × 3 working line.
- `point`: a reasoning sentence: the Reason of an assertion–reason; "Reflexive", "Symmetric", "Transitive" as heads in a proof.
- `table`: the corner-point table; a probability distribution as two columns, X and P(X) (a table holds 5 columns at most); relations against properties with `kind: "compare"`.
- `fig`: every graph and picture (section 6). `given`: optional here; the bank opens with a "Given that …" line instead.
- A piecewise function has no brace yet: one case per line, the second with `indent`.
- A board line holds 44 characters, a marked line 40. Break a long line before "=". A matrix counts as its widest row. A tag `…(1)` ends its line.

## 4. Pattern by pattern

Shares of 2,352 past-year questions (`data/pyq-bank/patterns.json`). `source-analysis` and `opinion-or-evaluation` do not occur here.

| Pattern · share | Format | What the student does | Usual trap | Cut |
|---|---|---|---|---|
| `formula-numerical` · 30.7% (448 are 1-mark) | `numerical`; an MCQ takes `mcq` with 2 or 3 working lines | Chooses the formula or property (mcq) on the formula line; gives the final value (tiles) on the last line | One letter of the formula: n in k^n, a + b in the property, which vector takes the 2 in a 2:1 split | The derivation of the formula; a second method |
| `multi-step-numerical` · 29.7% | `numerical` | The set-up line (substitution, limits, event) and the trap line; one `order` or `examine` on a 5-mark chain | A slip carried forward: a sign, limits not changed after substitution, a lost ± | Re-explaining finished steps |
| `procedure-or-format` · 14.2% (184 are 3-mark) | `numerical`; `table` when the answer is a table | Decides each fixed step: reflexive? symmetric? transitive?; which row meets which column; `sort` fits | One fixed step skipped: f(a) in continuity, x ≥ 0, y ≥ 0 in an L.P.P. | Why the procedure works |
| `conceptual-reasoning` · 5.1% | `mcq`; a 2-mark "justify" as `points` | Names the deciding idea first, then the option; a `catch` on the deciding word ("onto", "closed interval") | Codomain read as range; the domain condition forgotten | More than one counter-example |
| `standard-derivation-or-proof` · 4.8% | `derivation` | Supplies the reason beside a step (mcq) or puts the steps in order (`order`) | "Proving" with one example; a counter-example is right only for "not" | Other proofs |
| `situation-application` · 4.7% (38 at 4 marks) | `case` | One ask per sub-part at most: a `catch` on the phrase that sets the equation, then the set-up line | Words turned into the wrong sign or variable (≤ for "at least"); the answer not returned to the story | Story facts; the OR part not taken |
| `misconception-check` · 4.6% | `assertion-reason` | The verdict on A after the working, the verdict on R, "does R explain A?": three asks at most; `lightning` or a bet fits | Both true, yet R is not the reason (Ch 3 AR Q3, Ch 12 AR Q1); a formula with one letter wrong | Reading the four options aloud: they are the same every time |
| `direct-fact` · 2.4% | `mcq` | The deciding fact, then the option | Near-miss options: range of cos^{−1} against sec^{−1} | Any working over two lines |
| `graph-or-data-interpretation` · 1.4% | `case` | A `pick` on the figure (a corner, a region); reads a value off the graph | The shaded side read wrongly; the scale | Redrawing a graph the question printed |
| `compare-or-differentiate` · 0.9% | `mcq`; at 2 marks a `table` with kind compare | A `sort` of relations or functions by property | "Reflexive" needs every element of the set | Recited definitions |
| `definition-or-statement` · 0.7% | `mcq` (15 of 16 are 1-mark) | The interval or keyword as tiles | Round bracket against square bracket | Proofs |
| `identify-from-case` · 0.4% | `mcq` | Names the type (skew-symmetric, scalar) from the entries; a `catch` on the entries that decide | Diagonal, scalar and identity mixed up | Theory of all the types |
| `what-if-prediction` · 0.2% | `case` | Predicts before computing (`estimate` or a bet): a constraint removed, N in place of R | Answering for the old condition | Recomputing what did not change |
| `standard-diagram` · 0.1% | `diagram` | A `pick` of the key points (intercepts, end points), then the area | A sketch without labelled points | Decoration |

## 5. Chapter by chapter

| Chapter | Ideas asked | Usual trap | The board needs | A hook that fits |
|---|---|---|---|---|
| 1 Relations and Functions | Reflexive, symmetric, transitive; one-one, onto; counting relations and functions | n^m counted as the onto functions (it is 2^5 − 2 = 30); ⊥ taken as transitive | A `table` of relations against properties; an arrow diagram for a function; the pair that breaks a property | "32 functions, only 30 are onto. Which two fail?" |
| 2 Inverse Trigonometric Functions | Principal value branches, domain, range, sin^{−1}(sin x) | An answer outside the branch (3π/5); range of sin^{−1} taken as [0, π] | A `note` with the branch; a branch figure; exact brackets | "Aman wrote sin^{−1}(sin 3π/5) = 3π/5. The branch says no." |
| 3 Matrices | Order, building from a_{ij}, product, transpose, symmetric and skew-symmetric | AB taken as BA; the order of a product; scalar against diagonal | `\mat` grids; the row-times-column line in full | "Monday's bill is one row times one column." |
| 4 Determinants | \|A\|, cofactors, adj A, A^{−1}, AX = B, consistency, area, collinearity | \|2A\| = 2\|A\|; cofactor signs; adj A not transposed; area without ± | `\det` and `\mat` grids; the nine cofactors; `sm` for 3 × 3 working | "Three bills, three unknown prices: one matrix equation." |
| 5 Continuity and Differentiability | Piecewise continuity, k for continuity, log and parametric derivatives, f″ | f(a) not checked; continuous taken as differentiable; x^x by the power rule | L.H.L., R.H.L. and f(a) as three short chains; `\lim{x→3^−}` | "The track joins at x = 3. Does it join smoothly?" |
| 6 Application of Derivatives | Rates, increasing functions, maxima and minima, absolute extrema | End points not compared; f″ = 0 read as "no extremum"; the sign of a rate | A figure of the situation (pole and car, tumbler); exact rates | "The car moves away at 20 m/s. How fast does the angle fall?" |
| 7 Integrals | Substitution, partial fractions, completing the square, by parts, properties | `+ C` dropped; log x for log\|x\|; limits not changed | Integrals with limits, the evaluated bracket, the property as the reason | "Ugly integral. Add it to its mirror image and it becomes ∫ 1 dx." |
| 8 Application of Integrals | Area under a line, parabola, circle, ellipse; symmetry | Half of a symmetric region; area below the axis cancelling | The figure first: curve, limits, shaded region; "sq. units" | "Shade first. The picture gives the limits." |
| 9 Differential Equations | Order, degree, variable separable, homogeneous (y = vx), linear (I.F.) | A degree stated when it is not defined; the constant added late; e^{log x} left as it is | The type named on line one; the fixed steps; `{dy/dx}` stacked | "Name the type first. Then the method is fixed." |
| 10 Vector Algebra | Magnitude, unit vector, dot, cross, projection, section formula, area | Dot and cross mixed; collinear against perpendicular; a scalar set equal to a vector | An arrow or cap on every vector; the cross product as a `\det` grid; a line or triangle figure | "Two checkpoints on the drone's path. Which is nearer Q?" |
| 11 Three Dimensional Geometry | Direction ratios, line in vector and Cartesian form, coplanar and skew lines, shortest distance | The sign of a direction ratio; the third equation not verified; pp′ + rr′ = 1 for −1 | The symmetric form with stacked fractions; the cross-product grid; a schematic of two lines | "Do the two wires touch? One determinant tells." |
| 12 Linear Programming | Formulation, feasible region, corner points, maximum and minimum, unbounded regions | ≤ and ≥ swapped; an unbounded region not tested with the open half-plane | The graph, computed in Python; the corner-point `table` with "← Maximum" | "The best point is always a corner. Which one?" |
| 13 Probability | Conditional probability, independent events, total probability, Bayes, distributions, mean | Independent mixed with mutually exclusive; the Bayes denominator; ∑P(X) ≠ 1 | A tree figure for Bayes; the distribution `table`; events named in a "Let" line | "The car is electric. Whose factory made it?" |

## 6. Figures

Every figure is an SVG computed by a Python script kept in the lesson folder (`pipeline/rules/figure-guide.md`): 400 wide, 150 to 240 high, parts named with `data-p` and shown as Sir names them. The script asserts the maths before it writes the figure.

| Kind | Chapters | How it is made |
|---|---|---|
| Feasible region | 12 | Solve pairs of boundary lines exactly (fractions) for the corners; clip the half-planes into the polygon; scale the axes and print tick values. Parts: axes, each line, the shading, each corner (`data-pick`), the dashed Z-line. Assert that every corner satisfies every constraint |
| Area under a curve | 8, 7 | Sample the curve at 60 or more points into a path; shade between the limits; draw one strip. Assert that the shaded area agrees with the integral to 1% |
| Function graph | 2, 5, 6 | Sampled path; open and closed dots at a break of a piecewise function; equal scales when a reflection in y = x is shown |
| Coordinate figure | 4, 8 | Points and sides from the coordinates (triangle PQR, the park ABC) |
| Situation sketch | 6, 9 | Pole, car and angle θ; a cylinder; marked "not to scale". Motion as states (`st0`, `st1`) with `swap` |
| Probability tree | 13 | Computed layout: one branch per event with its probability; the path of the answer is highlighted last |
| Arrow diagram, number line | 1, 2, 6 | Two ovals with arrows for a function; a line with open and closed ends for an interval or the sign of f′(x) |
| Vectors on a line or in a plane | 10 | A flat picture when the vectors are collinear or coplanar: PQ with R at 2:1 |

What cannot be drawn well yet:
- **True 3-D** (skew lines, shortest distance, stars in space): only an oblique schematic, marked "schematic"; no values are read off it.
- **A graph the student builds.** No block lets the student place a line or shade a side; the playbook's L.P.P. board, area shader and matrix pad are not built. Use `pick` on a computed figure or a `slider` over prepared states.
- **Unbounded regions.** The shading runs off the edge: leave the open side without a border and write "unbounded" in the status line.
- **Very unequal scales** (x to 60, y to 100 inside 240 px): slopes look wrong; print both scales.
- **The bank's 18 scene photos** are not redrawn; they carry no data.
- Never draw the answer before it is asked: no shading before "which side?", no corner labels before "find the corner points".

## 7. Reviewer's list

1. Every indefinite integral carries `+ C` on every line after integrating; no definite integral has one.
2. Every ∫ has its `dx`; after a substitution the limits are changed or the variable is put back.
3. `log|x|`, not `log x`, unless a reason line says why the bars go (∵ 1 + x^2 > 0).
4. An inverse trigonometric value lies inside its principal branch, with the right brackets.
5. Matrix brackets and determinant bars are not mixed; orders read 2 × 3; a product shows its row-times-column line.
6. adj A is the transpose of the cofactor matrix; cofactor signs are right; A^{−1} = {1/|A|} adj A keeps the sign of |A|; |kA| = k^n|A|.
7. Area: the region is shaded before the integral; a part below the x-axis takes its absolute value; "× 2" or "× 4" for symmetry is said in words; the answer ends "sq. units". Area by determinant takes ±.
8. Vectors: every vector has its arrow or cap; "⋅" and "×" are not swapped; no scalar equals a vector; a unit vector is divided by the magnitude; "perpendicular to both" keeps ±.
9. 3-D: signs of the direction ratios; a zero under a term of the symmetric form is allowed; the third equation is verified before a point of intersection is given.
10. L.P.P.: x ≥ 0, y ≥ 0 are written; the corner table is complete; an unbounded region gets the open half-plane test.
11. Probability: every value lies from 0 to 1; a distribution adds up to 1; P(A|B) has a bar; independent is not mutually exclusive.
12. Exact values are kept: nothing is rounded unless the question's data are decimals.
13. Continuity shows L.H.L., R.H.L. and f(a), all three. Assertion–Reason keeps the teachers' order and ends with the option's full sentence.
14. One operation per line; every part ends "Hence, …" in the story's words; part marks add to 1 + 1 + 2 (or 2 + 2); only one OR path is taught.

## From the teachers' review (21 December 2026)

Subject teachers reviewed the first lessons. Their comments are rules now: `pipeline/rules/teacher-review.md` (rules version 2), with the full analysis in `docs/teacher-review-2026-12.md`. Every new lesson declares `"rules": 2`.

For every subject:
- **Length follows the marks.** 1 mark: at most 75 s of voice and 1 or 2 asks. 6 marks: at most 300 s and 4 or 5 asks. The first ask comes within 20 s.
- **Every ask earns a mark** or is the trap of the question. No warm-up asks. At most one ask in three is choose-one.
- **Short feedback.** After a right answer: one word and the reason, 6 s at most. After a wrong answer: one nudge of 7 s at most that points to a place on the board.
- **Everything Sir works out is written.** Each part ends with its exam answer in points, with the marks.
- **The paper's own options and letters** when a part is an MCQ. Sir names an option by its words and its letter.
- **Class 12 register.** The student is 17, a few weeks from the board exam. No childish stories; the book's term first, in the book's words.
- **A clean screen:** the figure, the lines being written, one card.

What the Maths teacher said, and what it means here:
- "Solutions are all correct, but many things spoken were not written; every step of the solution should be written." **Every line of working is on the board**: each multiplication, each addition, each sign change, and the reason beside it ("internal division, so +"). Sir never does arithmetic only aloud.
- "Glitch in the third question; the dashboard is not working properly." Most likely the "mark each line" ask in Vectors: it now shows a tick and a cross on every line. Use it only when the copy has 3 or 4 short lines.
