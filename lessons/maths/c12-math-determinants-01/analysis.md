# Analysis · c12-math-determinants-01

Mathematics, Class 12, Chapter 4 Determinants · teachers' bank, Chapter 4 · Case Based Q2 · 4 marks (1 + 1 + 2)

**Status of the teachers' answer: no error found.** Every number of the model answer was recomputed (section 9): |A| = −22, all nine cofactors, adj A, A^{−1}, and in the OR part A^2, 5A and P. A times the printed inverse gives I. The question is clear, complete and inside the syllabus.

Three things the next agents should know (none is an error):

1. **OR path to teach: (iii) (a), Find A^{−1}.** It is the Determinants idea (cofactors, adjoint, inverse) and it uses the |A| of part (ii). Path (iii) (b) is a Chapter 3 product; it is verified below but is not taught (the guide: one OR path only).
2. **The bank gives the nine cofactors as values only**, with no working. The values are right. The nine workings are in section 3 so that Sir can say each one as he writes it.
3. **The bank's answer has no "Hence, …" sentence in any part of this question**: each part ends on its result (a matrix equation, a number, a matrix). The copy keeps the teachers' wording and adds none. Reviewer's item 16 of the guide should be read with this in mind.

## 1. Pattern and format

- **Pattern: `situation-application`.** A shop story with three bills. Nothing in the story says "matrix" until the parts do; the student must see that three bills with three unknown prices are one system, and that the system is one matrix equation.
- **Format: `case`.** Three sub-parts with labels (i), (ii), (iii) (a), each with its own lines and its own marks: 1 + 1 + 2.
- **What makes it competency-based.** The concept is the matrix form AX = B of a system of linear equations, then |A|, then A^{−1} = {1/|A|} adj A. The unfamiliar situation is a shop: the student has to decide what x, y and z stand for, that each buyer is one row, and that each item is one column. After that the parts are routine, so the competency sits in part (i); parts (ii) and (iii) test care with signs.

## 2. Answer

- (i) \mat{5,3,1;2,1,3;1,2,4}\mat{x;y;z} = \mat{160;190;250}, that is, AX = B, where A = \mat{5,3,1;2,1,3;1,2,4}, X = \mat{x;y;z}, B = \mat{160;190;250}; x, y, z are the costs in ₹ of one pen, one bag and one instrument box.
- (ii) |A| = −22
- (iii) (a) A^{−1} = {1/22} \mat{2,10,−8;5,−19,13;−3,7,1}
- Not taught, (iii) (b): P = \mat{7,5,13;5,8,2;8,3,3}

## 3. The copy, line by line

The teachers' model answer in their order and their words, path (iii) (a). Marks: (i) 1, (ii) 1, (iii) (a) 2; total 4. The part totals are the bank's; the ½ splits inside a part are the pipeline's working rule (guide, section 2).

```
write (wrap)  Let the cost of one pen, one bag and one instrument box be ₹ x, ₹ y and ₹ z respectively.
heading       (i)
write         According to the given information,
write         5x+3y+z = 160
write         2x+y+3z = 190
write         x+2y+4z = 250                                               [½]
write         In matrix form,
write         \mat{5,3,1;2,1,3;1,2,4}\mat{x;y;z} = \mat{160;190;250}      [½]
write         that is, AX = B, where
write         A = \mat{5,3,1;2,1,3;1,2,4}, X = \mat{x;y;z}, B = \mat{160;190;250}
heading       (ii)
write         |A| = 5(4−6)−3(8−3)+1(4−1)                                  [½]
write >       = −10−15+3
write >       = −22                                                       [½]
heading       (iii) (a)
write         Since |A| = −22 ≠ 0, A^{−1} exists.
write         Cofactors of the elements of A:
write         A_{11} = −2, A_{12} = −5, A_{13} = 3
write         A_{21} = −10, A_{22} = 19, A_{23} = −7
write         A_{31} = 8, A_{32} = −13, A_{33} = −1                       [1]
write         adj A = \mat{−2,−10,8;−5,19,−13;3,−7,−1}                    [½]
write         ∴ A^{−1} = {1/|A|} adj A
write >       = −{1/22} \mat{−2,−10,8;−5,19,−13;3,−7,−1}
write >       = {1/22} \mat{2,10,−8;5,−19,13;−3,7,1}                      [½]
```

Marks: ½ + ½ + ½ + ½ + 1 + ½ + ½ = 4.

Notes on the layout (the wording is the teachers'; only line breaks changed):

- The bank writes "In matrix form, [A][X] = [B], that is, AX = B," on one line. With a 3 × 3 grid and two columns it is wider than a board line (44 characters), so it is broken into three lines: "In matrix form," / the grid equation / "that is, AX = B, where".
- The bank writes A, X and B on three lines and the nine cofactors on nine lines. Here A, X, B share one line and the cofactors sit three to a line, one line per row of A, which is how the bank groups them (a comma after the first two of each row). If the A, X, B line is too wide on a phone, break it back into the bank's three lines.
- The copy has 21 written lines, more than the 8 to 12 of `exam-first.md` for 4 marks. They are all the teachers' lines; none can be dropped without skipping working. The time is saved in the speech: the three equations, "In matrix form," and the A, X, B line are routine and need one short sentence each.
- The mark of part (i) sits half on the three equations (the story read correctly) and half on the matrix equation (what the part asks for). The mark of the cofactors is one whole mark on the third cofactor line: the nine cofactors are the longest working of the part and the place where most sign errors happen.
- The first line of (ii) is the expansion along the first row, R_1. The bank does not write a `\det` grid before it, so none is added.

**The nine cofactors, worked** (not in the bank; for Sir's speech, and for one optional `sm` reason line under a cofactor that carries a sign change, for example under A_{12}). A_{ij} = (−1)^{i+j} M_{ij}.

| Cofactor | Minor (cross out row i and column j) | Value |
|---|---|---|
| A_{11} | +\det{1,3;2,4} = (4−6) | −2 |
| A_{12} | −\det{2,3;1,4} = −(8−3) | −5 |
| A_{13} | +\det{2,1;1,2} = (4−1) | 3 |
| A_{21} | −\det{3,1;2,4} = −(12−2) | −10 |
| A_{22} | +\det{5,1;1,4} = (20−1) | 19 |
| A_{23} | −\det{5,3;1,2} = −(10−3) | −7 |
| A_{31} | +\det{3,1;1,3} = (9−1) | 8 |
| A_{32} | −\det{5,1;2,3} = −(15−2) | −13 |
| A_{33} | +\det{5,3;2,1} = (5−6) | −1 |

The first three are the brackets of the |A| line in part (ii): (4−6), (8−3), (4−1). Sir can point back to them, so the first row of cofactors costs no new working.

**Path (iii) (b), verified, not taught.** For the record only.

```
heading       (iii) (b)
write         A^2 = \mat{5,3,1;2,1,3;1,2,4}\mat{5,3,1;2,1,3;1,2,4}
write > (sm)  = \mat{25+6+1,15+3+2,5+9+4;10+2+3,6+1+6,2+3+12;5+4+4,3+2+8,1+6+16}
write >       = \mat{32,20,18;15,13,17;13,13,23}                          [1]
write         5A = \mat{25,15,5;10,5,15;5,10,20}
write         ∴ P = A^2−5A
write > (sm)  = \mat{32−25,20−15,18−5;15−10,13−5,17−15;13−5,13−10,23−20}
write >       = \mat{7,5,13;5,8,2;8,3,3}                                  [1]
```

## 4. Concepts

1. **A system of linear equations is one matrix equation AX = B.** A holds the coefficients (one row per equation, one column per unknown), X is the column of unknowns, B is the column of constants.
2. **The inverse of a square matrix by the adjoint:** A^{−1} = {1/|A|} adj A, which exists only when |A| ≠ 0. adj A is the transpose of the matrix of cofactors, and A_{ij} = (−1)^{i+j} M_{ij}.

The student must already know: how to form a linear equation from a bill; the order of a matrix and when a product is defined (3 × 3 times 3 × 1); the value of a 2 × 2 determinant, ad − bc; the expansion of a 3 × 3 determinant along a row with the signs +, −, +; the transpose.

## 5. The trap

Three places, one in each part.

- **Part (i): which numbers make a row.** The story gives the data buyer by buyer: "Gautam buys 5 pens, 3 bags and 1 instrument box and pays a sum of ₹ 160." Each buyer is one equation, so each buyer is one **row** of A: 5, 3, 1. A student who lists the pens of the three buyers first (5, 2, 1) writes the transpose of A. Part (ii) does not catch this, because the transpose has the same determinant, −22; the student learns nothing is wrong until the marks are gone. The other small catch is the singular: "1 instrument box", "1 bag", "1 pen" are coefficients 1, written as z, y, x with no number in front.
- **Part (ii): "Find |A|."** The middle term of the expansion takes a minus sign: −3(8−3). With a plus the answer is 8, not −22.
- **Part (iii) (a): "Find A^{−1}."** Three sign and position decisions in a row: the cofactor signs (A_{12}, A_{21}, A_{23}, A_{32} change sign), the transpose that turns the cofactor matrix into adj A, and the minus sign of |A| = −22, which changes every entry in the last line.

## 6. Real mistakes

Each wrong result below was computed (section 9).

| # | Mistake | Wrong result it gives |
|---|---|---|
| 1 | A is written item by item, the buyers down the columns | A = \mat{5,2,1;3,1,2;1,3,4}. Its determinant is still −22, so part (ii) looks right; but its first row says 5x+2y+z = 160, which is nobody's bill. Part (i) loses its mark and the inverse comes out transposed |
| 2 | The middle term of \|A\| is taken with a plus sign | \|A\| = −10+15+3 = 8, and then A^{−1} = {1/8} adj A |
| 3 | A slip in −10−15+3 | \|A\| = −28 (the 3 subtracted) or \|A\| = 22 (the sign lost) |
| 4 | Minors are used as cofactors: the sign (−1)^{i+j} is forgotten | adj A = \mat{−2,10,8;5,19,13;3,7,−1} |
| 5 | The cofactor matrix is written as adj A, without the transpose | adj A = \mat{−2,−5,3;−10,19,−7;8,−13,−1}, so A^{−1} = {1/22} \mat{2,5,−3;10,−19,7;−8,13,1} |
| 6 | The minus sign of \|A\| is dropped in the last step | A^{−1} = {1/22} \mat{−2,−10,8;−5,19,−13;3,−7,−1}: every entry has the wrong sign |
| 7 | Only if (iii) (b) is ever taught: A^2 is found by squaring each entry | A^2 = \mat{25,9,1;4,1,9;1,4,16}, P = \mat{0,−6,−4;−6,−4,−6;−4,−6,−4} |

Mistakes 5 and 6 are the best wrong options for the final answer: each differs from the right matrix in a way a student can see and name (rows and columns swapped; all signs flipped).

## 7. Where marks are won or lost

Seven lines carry marks. A 4-mark lesson takes 3 to 4 asks, and the `case` format takes one ask per sub-part where it can. In order of importance:

1. **Part (i), the matrix equation line [½].** This is the competency of the question. A `catch` on the question card for the words that make the first row ("5 pens, 3 bags and 1 instrument box"), or a choice between A and its transpose (mistake 1). Sir writes the three equations himself; they are routine once the "Let" line is on the board.
2. **Part (ii), the line "= −22" [½].** The final value, as tiles or an mcq: −22, 8 (mistake 2), −28 and 22 (mistake 3). The expansion line is written by Sir, who says the signs +, −, + aloud as he writes.
3. **Part (iii) (a), the line adj A [½].** The trap line of the part. The student chooses adj A from the cofactors already on the board: the right grid against mistake 5 (not transposed) and mistake 4 (signs forgotten). An `examine` fits: one grid on the board, "is this adj A?".
4. **Part (iii) (a), the last line [½].** The final answer must be the student's: the right matrix against mistake 6 (signs not flipped) and mistake 5. If the planner keeps to one ask per sub-part, keep this one and let Sir say "rows become columns" at the adj A line.

Not asked: the "Let" line, the three equations, the A, X, B line, "Since |A| = −22 ≠ 0, A^{−1} exists" (the value is on the board one line above), the formula line. Sir writes the nine cofactors; at most one of them (A_{12}, the first with a sign change) is worth a quick question.

## 8. Figures and tables

- **No figure.** The question has none and the answer needs none (`figure_needs` is empty).
- **No table block on the copy.** A "who bought what" table is not a line of the exam answer, so it is not written on the board. The table of nine cofactors in section 3 is for the writer, not for the screen.
- **Grids.** Every matrix is `\mat{…}` and every 2 × 2 minor Sir may show is `\det{…}`; the two brackets are never mixed. Exact entries are in section 3. The fraction in front of a grid is stacked: `−{1/22}`, `{1/22}`, `{1/|A|}`.
- **Question card.** `underline` the three sets of data: "5 pens, 3 bags and 1 instrument box … ₹ 160", "2 pens, 1 bag and 3 instrument boxes … ₹ 190", "1 pen, 2 bags and 4 instrument boxes … ₹ 250". `highlight` what is asked: "matrix equation of the form AX = B", "Find |A|", "Find A^{−1}". The OR part (iii) (b) is shown on the card as printed but is not worked.
- **What must stay hidden until its ask:**
  - the grid of A (and so the matrix equation line and the A, X, B line) until the ask of part (i);
  - the value −22 until the ask of part (ii); the line "Since |A| = −22 ≠ 0, A^{−1} exists." of part (iii) (a) comes only after it;
  - adj A until its ask; the cofactor values may be on the board before it, since the ask is about where they go;
  - the last line, {1/22} \mat{2,10,−8;5,−19,13;−3,7,1}, until the final ask. The line above it, −{1/22} adj A, may be visible: the ask is what the minus sign does.
- **Not on the copy:** the prices x = 10, y = 20, z = 50. They are true (section 9) but no part asks to solve the system; writing them would be a side topic.

## 9. Checks

**Numbers.** Python, exact integer and fraction arithmetic. Script and output:

```python
from fractions import Fraction as F
A = [[5, 3, 1], [2, 1, 3], [1, 2, 4]]
B = [160, 190, 250]
I3 = [[1, 0, 0], [0, 1, 0], [0, 0, 1]]

def minor(M, i, j):
    m = [[M[r][c] for c in range(3) if c != j] for r in range(3) if r != i]
    return m[0][0] * m[1][1] - m[0][1] * m[1][0]
def det(M): return sum(M[0][j] * (-1) ** j * minor(M, 0, j) for j in range(3))
def mul(P, Q): return [[sum(P[i][k] * Q[k][j] for k in range(3)) for j in range(3)] for i in range(3)]
def T(M): return [[M[j][i] for j in range(3)] for i in range(3)]

# (ii) |A| along the first row, as the teachers expand it
terms = [A[0][j] * (-1) ** j * minor(A, 0, j) for j in range(3)]
print("(ii) terms:", terms, " |A| =", sum(terms), " Sarrus:", 5*1*4 + 3*3*1 + 1*2*2 - 1*1*1 - 3*2*4 - 5*3*2)
assert terms == [-10, -15, 3] and det(A) == -22

# (iii)(a) minors, cofactors, adjoint, inverse
M = [[minor(A, i, j) for j in range(3)] for i in range(3)]
C = [[(-1) ** (i + j) * M[i][j] for j in range(3)] for i in range(3)]
adj = T(C)
print("minors   :", M)
print("cofactors:", C)
print("adj A    :", adj)
assert C == [[-2, -5, 3], [-10, 19, -7], [8, -13, -1]]
assert adj == [[-2, -10, 8], [-5, 19, -13], [3, -7, -1]]
print("A·adj A  :", mul(A, adj))
inv = [[F(adj[i][j], det(A)) for j in range(3)] for i in range(3)]
print("22·A^-1  :", [[int(22 * v) for v in r] for r in inv])
assert [[int(22 * v) for v in r] for r in inv] == [[2, 10, -8], [5, -19, 13], [-3, 7, 1]]
assert mul(A, inv) == I3 and mul(inv, A) == I3
print("A·A^-1 = I and A^-1·A = I: True")

# the story is consistent (not asked, not on the copy)
X = [sum(inv[i][k] * B[k] for k in range(3)) for i in range(3)]
print("x, y, z  :", [int(v) for v in X], " bills:", [sum(A[i][k] * int(X[k]) for k in range(3)) for i in range(3)])

# (iii)(b) the OR path
cells = [["+".join(str(A[i][k] * A[k][j]) for k in range(3)) for j in range(3)] for i in range(3)]
A2 = mul(A, A); A5 = [[5 * v for v in r] for r in A]
P = [[A2[i][j] - A5[i][j] for j in range(3)] for i in range(3)]
print("A^2 cells:", cells)
print("A^2      :", A2)
print("5A       :", A5)
print("P        :", P)
assert A2 == [[32, 20, 18], [15, 13, 17], [13, 13, 23]] and P == [[7, 5, 13], [5, 8, 2], [8, 3, 3]]

# the wrong answers of section 6
print("--- wrong answers ---")
print("M1 middle term with +      :", 5*(4-6) + 3*(8-3) + 1*(4-1))
print("M2 slip in −10−15+3        :", -10 - 15 - 3, "or", 10 + 15 - 3)
print("M3 minors used as cofactors:", T(M))
print("M4 cofactors not transposed:", C, " 22·(wrong inverse):", [[-v for v in r] for r in C])
print("M5 sign of |A| dropped     : (1/22) ×", adj)
At = T(A)
print("M6 A written column-wise   :", At, " |A'| =", det(At), " first bill with 10, 20, 50:", sum(At[0][k] * [10, 20, 50][k] for k in range(3)))
print("M7 (OR) entries squared    : A^2 =", [[v * v for v in r] for r in A], " P =", [[v * v - 5 * v for v in r] for r in A])
print("ALL CHECKS PASS")
```

Output:

```
(ii) terms: [-10, -15, 3]  |A| = -22  Sarrus: -22
minors   : [[-2, 5, 3], [10, 19, 7], [8, 13, -1]]
cofactors: [[-2, -5, 3], [-10, 19, -7], [8, -13, -1]]
adj A    : [[-2, -10, 8], [-5, 19, -13], [3, -7, -1]]
A·adj A  : [[-22, 0, 0], [0, -22, 0], [0, 0, -22]]
22·A^-1  : [[2, 10, -8], [5, -19, 13], [-3, 7, 1]]
A·A^-1 = I and A^-1·A = I: True
x, y, z  : [10, 20, 50]  bills: [160, 190, 250]
A^2 cells: [['25+6+1', '15+3+2', '5+9+4'], ['10+2+3', '6+1+6', '2+3+12'], ['5+4+4', '3+2+8', '1+6+16']]
A^2      : [[32, 20, 18], [15, 13, 17], [13, 13, 23]]
5A       : [[25, 15, 5], [10, 5, 15], [5, 10, 20]]
P        : [[7, 5, 13], [5, 8, 2], [8, 3, 3]]
--- wrong answers ---
M1 middle term with +      : 8
M2 slip in −10−15+3        : -28 or 22
M3 minors used as cofactors: [[-2, 10, 8], [5, 19, 13], [3, 7, -1]]
M4 cofactors not transposed: [[-2, -5, 3], [-10, 19, -7], [8, -13, -1]]  22·(wrong inverse): [[2, 5, -3], [10, -19, 7], [-8, 13, 1]]
M5 sign of |A| dropped     : (1/22) × [[-2, -10, 8], [-5, 19, -13], [3, -7, -1]]
M6 A written column-wise   : [[5, 2, 1], [3, 1, 2], [1, 3, 4]]  |A'| = -22  first bill with 10, 20, 50: 140
M7 (OR) entries squared    : A^2 = [[25, 9, 1], [4, 1, 9], [1, 4, 16]]  P = [[0, -6, -4], [-6, -4, -6], [-4, -6, -4]]
ALL CHECKS PASS
```

What the output confirms, line by line of the teachers' answer:

| Teachers' line | Recomputed | Agrees |
|---|---|---|
| 5(4−6)−3(8−3)+1(4−1) = −10−15+3 = −22 | terms −10, −15, 3; sum −22; Sarrus' rule also −22 | Yes |
| A_{11} … A_{33} = −2, −5, 3, −10, 19, −7, 8, −13, −1 | the same nine values | Yes |
| adj A = \mat{−2,−10,8;−5,19,−13;3,−7,−1} | the transpose of the cofactor matrix; A · adj A = −22 I | Yes |
| A^{−1} = {1/22} \mat{2,10,−8;5,−19,13;−3,7,1} | the same; A A^{−1} = I and A^{−1} A = I | Yes |
| A^2 = \mat{32,20,18;15,13,17;13,13,23}, all nine sums | the same nine sums and values | Yes |
| 5A and P = \mat{7,5,13;5,8,2;8,3,3} | the same | Yes |

The story is consistent: the system has the one solution x = 10, y = 20, z = 50 (a pen ₹ 10, a bag ₹ 20, an instrument box ₹ 50), all positive, and these prices give the three bills ₹ 160, ₹ 190 and ₹ 250.

**Facts and formulas.** `pipeline/tools/ncert.py` holds only Physics, Chemistry and Biology, so the NCERT Mathematics text could not be looked up with it. The formulas used are the standard ones of NCERT Class 12 Mathematics Part I, Chapter 4 (Determinants), written here from knowledge of the book and not from a look-up; each is also confirmed by the numbers above:

- A_{ij} = (−1)^{i+j} M_{ij}; adj A is the transpose of the cofactor matrix. Confirmed: A · adj A = |A| I = −22 I.
- A square matrix is invertible if and only if it is non-singular, |A| ≠ 0; then A^{−1} = {1/|A|} adj A. Confirmed: A A^{−1} = I.
- A system of linear equations is written AX = B with A the coefficient matrix. Confirmed: AX with X = (10, 20, 50) gives B.

**Wording and notation** against the guide: "adj A", "|A|", `A^{−1}` with braces, `A_{11}` subscripts, real minus signs, "₹ 160" with a space, stacked `{1/22}`. All as the bank and the guide write them.

## 10. Words a student may not know

- **instrument box**: a geometry box (compass, divider, set squares).
- **pays a sum of ₹ 160**: the total bill is ₹ 160.
- **respectively**: in the same order: pen is x, bag is y, instrument box is z.
- **matrix equation**: one equation between matrices, AX = B, that stands for all three equations.
- **coefficient**: the number multiplying an unknown; "1 bag" has coefficient 1.
- **minor** M_{ij}: the determinant left when row i and column j are crossed out.
- **cofactor** A_{ij}: the minor with its sign (−1)^{i+j}.
- **adjoint**, adj A: the cofactor matrix with rows and columns interchanged.
- **non-singular**: |A| ≠ 0; only such a matrix has an inverse.
- **inverse**, A^{−1}: the matrix that multiplies A to give I.
