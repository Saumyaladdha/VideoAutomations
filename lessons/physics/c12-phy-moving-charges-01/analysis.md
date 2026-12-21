# Analysis · c12-phy-moving-charges-01

Physics · Class 12 · Chapter 4 Moving Charges and Magnetism · 5 marks · Long answer · teachers' bank Q6 (pages 16 and 17).

## At the top: what the check of the teachers' answer found

**No error of physics and no wrong number.** The derivation, the marks (½ + 1 + 1 + ½ + 1 + 1 = 5), B_0 and x are all correct. The question is clear and inside the syllabus (NCERT Section 4.5, Eq. 4.11 and 4.12, Figure 4.9). The lesson can go ahead.

Four small things in the bank's answer are **not** to be copied as they stand. None changes an answer. Each is reported here, with the corrected line, so that nothing is changed silently.

| # | Bank's line | What is wrong | Corrected line |
|---|---|---|---|
| 1 | `x^2 = 3R^2 ⇒ x = √{3} R = 1.732 × 10` | The last number has no unit, and it uses R = 10 (centimetres) although the Given says `R = 0.1 m`. | Given: `R = 10 cm = 0.1 m`. Line: `x = √{3} R` then `= 1.732 × 10 cm` |
| 2 | `B_0 = 1.26 × 10^{−3} T` | The value is rounded (exact value 4π × 10^{−4} T = 1.2566 × 10^{−3} T) but is written with "=". The same answer writes `x ≈ 17.3 cm` with "≈". The guide's rule is "≈ when rounded". | `B_0 ≈ 1.26 × 10^{−3} T` |
| 3 | `B_0 = {μ_{0}NI/2R}` | Part (a) derives the field of **one** loop. The bank puts N in without a word. Not wrong, but a step is missing. | Say (and, if there is room, write small): "N turns: B is N times that of one loop" |
| 4 | The figure (page 16) | It does not show which half of the loop is nearer the viewer, so the sense of the current, and with it the direction of dB, cannot be read. It also has no second element, so "equal and opposite" cannot be seen. | See "Figures and tables": near half solid, far half dashed (or ⊙ at the top element, ⊗ at the bottom one), and a second element at the bottom |

Two lines of the bank are too long or hold too much for one board line. They are split below; the teachers' steps and wording are kept:
- `B = ∮dB cos θ = … ∮dl` (48 characters by the validator's count; the limit is 44).
- `x^2 = 3R^2 ⇒ x = √{3} R = 1.732 × 10` (three "=" on one line).

## 1. Pattern and format

- **Pattern:** `standard-derivation-or-proof` (Recall group). Part (a) is the textbook derivation of NCERT Section 4.5. Part (b) is a short numerical on the result. This is the shape of the Section E long answer: a derivation (3) plus a numerical (2).
- **Format:** `derivation`. The copy is: figure → the law for one element → the reasoning line → one step per line → the result → heading (b) → Given → working → answers. This is the guide's row "Long answer, 5 marks: (a) law, figure, bold step labels, ½ or 1 each (3); (b) a numerical (2)".
- **What is competency-based here, said plainly:** part (a) is recall, not competency. The competency is in the second half of part (b). The student must **use** the derived result as a ratio, B/B_0 = R^3/(x^2 + R^2)^{3/2}, to find where the field has fallen to one-eighth. No formula for that point is in the textbook. The student has to see that μ_{0}, N and I cancel, that 8 is 2^3, and that the cube root leaves (x^2 + R^2)^{1/2} = 2R. NCERT's own example (4.6) stops at the field at the centre.

## 2. Answer

- **(a)** B = μ_{0}IR^2 / 2(x^2 + R^2)^{3/2}, along the axis of the loop, in the direction given by the right-hand thumb rule.
- **(b)** Field at the centre: B_0 = 4π × 10^{−4} T ≈ 1.26 × 10^{−3} T. The field is one-eighth of this at x = √3 R ≈ 17.3 cm from the centre, along the axis (on either side of the coil).

## 3. The copy, line by line

The teachers' order, wording and marks. "Bank" in the last column means the line is the bank's own; a note says where a line was split or a unit added.

**(a) 3 marks**

| # | Block | Text | Mark | Note |
|---|---|---|---|---|
| 1 | `heading` | (a) Field on the axis of a loop | | the bank writes only "(a)" |
| 2 | `fig` | `loop-axis`, built part by part: loop, O, R, current I, axis, P, x, element dl at the top, r, dB ⊥ r | | bank's figure, completed (section 8) |
| 3 | `point` | head "Field of one element" · text "By the Biot–Savart law, the element dl at the top of the loop gives at P" | | bank |
| 4 | `write eq` | `dB = {μ_{0}/4π} · {I dl sin 90°/r^2}` | | bank; it has line 5 on the same line after a comma |
| 5 | `write eq` | `r^2 = x^2 + R^2` | | bank, split off: one operation per line |
| 6 | `write eq` | `dB = {μ_{0}/4π} · {I dl/x^2 + R^2}` | ½ | bank |
| 7 | `write wrap` (small) | (dl is perpendicular to r for every element of the loop.) | | bank; 57 characters, so it wraps |
| 8 | `point` | head "Resolve dB" · text "dB has a component dB_x = dB cos θ along the axis and dB_{⊥} = dB sin θ perpendicular to it. For diametrically opposite elements the perpendicular components are **equal and opposite**, so they **cancel**." | 1 | bank; this is the reasoning line |
| 9 | `write sm` | Add the axial components: from the figure, | | bank's step label |
| 10 | `write eq` | `cos θ = {R/r} = {R/(x^2 + R^2)^{1/2}}` | | bank |
| 11 | `write eq` | `B = ∮dB cos θ` | | bank, first half of its long line |
| 12 | `write eq`, indent 1 | `= {μ_{0}I/4π(x^2 + R^2)} · {R/(x^2 + R^2)^{1/2}} ∮dl` | | bank, second half |
| 13 | `write sm` | Use ∮dl = 2πR: | | bank's step label |
| 14 | `write eq` | `B = {μ_{0}IR/4π(x^2 + R^2)^{3/2}} × 2πR` | 1 | bank |
| 15 | `write eq` | `B = {μ_{0}IR^2/2(x^2 + R^2)^{3/2}}` | ½ | bank; the result, to be boxed |
| 16 | `write wrap` | The field is along the axis, in the direction given by the right-hand thumb rule. | | bank; no mark, but the guide wants a direction on every field result |

**(b) 2 marks**

| # | Block | Text | Mark | Note |
|---|---|---|---|---|
| 17 | `heading` | (b) Coil of 100 turns | | the bank writes only "(b)" |
| 18 | `given` | `N = 100` · `R = 10 cm = 0.1 m` · `I = 2 A` · asked: field at the centre B_0; distance x on the axis where B = B_0/8 | | bank has `R = 0.1 m`; the conversion is shown once, here (finding 1) |
| 19 | `write sm` | Field at the centre (x = 0): | | bank's step label |
| 20 | `write eq` | `B_0 = {μ_{0}NI/2R}` | | bank; N explained aloud (finding 3) |
| 21 | `write eq`, indent 1 | `= {4π × 10^{−7} × 100 × 2/2 × 0.1}` | | bank; lines 20 and 21 are one line in the bank (42 characters: it also fits unsplit) |
| 22 | `write eq` | `B_0 ≈ 1.26 × 10^{−3} T` | 1 | bank writes "=" (finding 2) |
| 23 | `write sm` | Point where B = B_0/8: | | bank's step label |
| 24 | `write eq` | `{B/B_0} = {R^3/(x^2 + R^2)^{3/2}} = {1/8}` | | bank |
| 25 | `write eq` | `(x^2 + R^2)^{1/2} = 2R` | | bank; the cube-root step |
| 26 | `write eq` | `x^2 = 3R^2 ⇒ x = √{3} R` | | bank, first half of its line |
| 27 | `write eq`, indent 1 | `= 1.732 × 10 cm` | | bank, second half, unit added (finding 1) |
| 28 | `write eq` | `x ≈ 17.3 cm` | 1 | bank |

Marks: (a) ½ + 1 + 1 + ½ = 3; (b) 1 + 1 = 2; total 5. Six lines carry marks.

Length: 20 working lines and sentences, plus 2 headings, 5 step labels and the figure. This is at the top of the "15 to 20 lines" range for 5 marks, so there is no room for extra lines.

**Steps the bank skips** (not in the bank; add one only if the planner finds room, otherwise Sir says it while writing the next line):
- between 21 and 22: `B_0 = 4π × 10^{−4} T` (exact; 4 × 3.14 = 12.56 then gives 1.26 × 10^{−3}).
- between 24 and 25: the cube root of both sides, `{R/(x^2 + R^2)^{1/2}} = {1/2}`.
- between 25 and 26: squaring, `x^2 + R^2 = 4R^2`. This is where "20 cm" is born (mistake 6 below), so it is the first one to add.

**Symbols.** θ has one meaning in this lesson: the angle between dB and the axis at P (as in the bank and in NCERT Figure 4.9). NCERT writes the general Biot–Savart law with "sin θ", where θ is the angle between dl and r. The bank avoids the clash by writing `sin 90°` at once. Do the same: never write the general law with sin θ on this board. I is current only. x is the distance along the axis; the multiplication sign is ×.

## 4. Concepts

1. **Biot–Savart law for one current element:** dB = (μ_{0}/4π) · I dl sin(angle between dl and r) / r^2, with dB perpendicular to the plane of dl and r. Here every element is perpendicular to its r, and every element is at the same distance r = (x^2 + R^2)^{1/2} from P.
2. **Add vectors by components and use symmetry:** dB from each element points in a different direction. The components perpendicular to the axis cancel in pairs (diametrically opposite elements); the components along the axis, dB cos θ, add.

What the student must already know: resolving a vector into two components; Pythagoras; the circumference of a circle (∮dl = 2πR means "add up all the small lengths round the loop"); the right-hand thumb rule for a loop; indices (8 = 2^3, a power of 3/2 is a square root cubed).

## 5. The trap

- Part (a), in the question's words: "**at a point on the axis** … **at a distance x from its centre**". x is measured from the centre O, not from the wire. The distance in the Biot–Savart law is r, from the element to P, and r^2 = x^2 + R^2. The second half of the same trap: dB is not along the axis. Only dB cos θ is, and cos θ = R/r, not x/r. The line that says why the other component goes ("perpendicular components are equal and opposite, so they cancel") carries a full mark, the largest of part (a), and it is the line students leave out.
- Part (b), in the question's words: "**falls to one-eighth of this value**" and "**the distance along the axis**". One-eighth is a ratio: no number needs to be put in until the last line. The cube root gives (x^2 + R^2)^{1/2} = 2R, and that 2R is r, the distance from the wire. The question asks for x, the distance along the axis, which is √3 R.

## 6. Real mistakes

Each wrong result was computed (section 9).

| # | The mistake | What it gives |
|---|---|---|
| 1 | Takes cos θ = x/r (reads θ as the angle between r and the axis at P, not between dB and the axis). | B = μ_{0}IRx / 2(x^2 + R^2)^{3/2}. At the centre (x = 0) this gives zero field, which is absurd. |
| 2 | Does not resolve dB: adds the magnitudes, ∮dB, and leaves out the reasoning line. | B = μ_{0}IR / 2(x^2 + R^2), and the 1-mark line is lost. Too large by the factor r/R everywhere except the centre. |
| 3 | Uses x for the distance in the Biot–Savart law (r^2 = x^2). | dB = (μ_{0}/4π) · I dl / x^2, which becomes infinite at the centre. |
| 4 | Part (b): leaves out N, **or** puts R = 10 without changing centimetres to metres. Both slips give the same number. | B_0 = 1.26 × 10^{−5} T (100 times too small) |
| 5 | Part (b): writes the straight-wire formula μ_{0}NI/2πR for the centre of a coil. | B_0 = 4 × 10^{−4} T |
| 6 | Stops at (x^2 + R^2)^{1/2} = 2R and gives 2R as the answer (r taken for x; the R^2 is not subtracted). | x = 20 cm |
| 7 | Takes the cube root but does not square the 2: x^2 + R^2 = 2R^2. | x = R = 10 cm |
| 8 | Ignores the power 3/2: x^2 + R^2 = 8R^2. | x = √7 R ≈ 26.5 cm |

Other values, if more options are needed: the 2 dropped from the formula, μ_{0}NI/R = 2.51 × 10^{−3} T; μ_{0}/4π = 10^{−7} used in place of μ_{0}, 1 × 10^{−4} T.

For an ask on the component that cancels, the wrong options are: "the axial components cancel", "both cancel, so B = 0 on the axis", "nothing cancels, add dB directly".

## 7. Where marks are won or lost

Six lines carry marks. At least three of them, and always the last one, are the student's.

| Line | Mark | Why it deserves an ask |
|---|---|---|
| 8 · Resolve dB: which components cancel | 1 | The largest mark of part (a) and the line students omit. The guide's own suggestion for this pattern: a `pick` on the figure ("which component cancels"), before the second element is shown. |
| 10 · cos θ = R/r | feeds the 1 on line 14 | A real decision between R/r and x/r (mistake 1). The figure must show where θ sits. |
| 4 to 6 · sin 90° and r^2 = x^2 + R^2 | ½ | Two small decisions: the angle between dl and r, and which distance goes in the law (mistake 3). One of them is enough for an ask. |
| 15 · the result | ½ | Building the final expression from pieces (`tiles`), or ordering the bank's four step labels (`order`): Field of one element → Resolve dB → Add the axial components → Use ∮dl = 2πR. |
| 22 · B_0 | 1 | The formula with N and R in metres. Wrong options from mistakes 4 and 5. |
| 28 · x | 1 | The final answer: always the student's. Wrong options 20 cm, 10 cm, 26.5 cm (mistakes 6, 7, 8). |

Sir writes in full, with no ask: the substitution (line 21), the long line 11 and 12, line 14, the ratio line 24. Three to five asks fit a 5-mark lesson; lines 8, 10 or 4, 22 and 28 are the strongest.

## 8. Figures and tables

One figure, `loop-axis`, a computed SVG (Python script in the lesson folder), 400 wide, built part by part. No table. Part (b) reuses the same figure.

**How it is drawn.** An oblique view: the plane of the page is the plane that holds the axis and the top and bottom elements, drawn true to scale, so every right angle in it is a real right angle on screen. The depth direction of the loop is squeezed sideways, so the loop is an upright ellipse (height 2R, width about 0.5R to 0.6R). The bank's figure (page 16) and NCERT Figure 4.9 are both drawn this way.

**Draw it with x = √3 R.** Then r = 2R, θ = 60° exactly, and r makes 30° with the axis. The angles are easy to see, and the same P is the point of part (b), so nothing has to be redrawn.

Suggested values (px, viewBox about 400 × 240; the figure artist may rescale, the ratios must hold):

| Part | Value | From |
|---|---|---|
| O | (78, 120) | free |
| R | 72 | free |
| Loop | ellipse, centre O, ry = 72, rx about 20 | projection |
| Top element (dl) | (78, 48) | O − R upward |
| Bottom element (dl′) | (78, 192) | O + R downward |
| P | (202.7, 120) | x = √3 R = 124.7 |
| r | line from (78, 48) to P; length 144 = 2R | computed |
| dB at P | from P to (241.7, 52.5): length 78, 60° above the axis | perpendicular to r: dot product 0 (section 9) |
| dB_x | from P to (241.7, 120), along the axis | dB cos 60° = 39 |
| dB_{⊥} | from P to (202.7, 52.5), dashed | dB sin 60° = 67.5 |
| dB′ of the bottom element | from P to (241.7, 187.5) | mirror image of dB in the axis |
| θ | arc at P between dB and the axis, 60° | cos θ = R/r = 0.5 |
| Axis | dashed line through O and P, running on to about x = 330 | |
| x | dimension line from O to P, under the axis | |

**Sense of the current (must agree with the direction of dB).** With dB at P pointing up and to the right, as in the bank's figure, the current at the top of the loop comes **out of the page**, flows **down the near half** of the loop, goes into the page at the bottom, and up the far half. In this view the near half is the left half of the ellipse. So: the arrow I points down on the left half (as in the bank's figure and in NCERT Figure 4.9); the near half is a solid line, the far half dashed or thinner; and the top element may carry ⊙, the bottom element ⊗ (the guide's convention for this chapter). The field at P then points along the axis away from the loop, which is what the right-hand thumb rule gives. Checked with the cross product in section 9. If the artist reverses the current, dB must be reversed too.

**Labels,** in the bank's own symbols: O, R, I, dl, r, x, P, dB, dB_x, dB_{⊥}, θ. Put dB_x under the axis, as the bank does: three labels meet near P and crowd at 360 px. The stacked 3/2 and 1/2 on lines 10 to 15 and 24, 25 are the smallest things on the board; check them on the 360 × 640 sheet.

**Two additions to the bank's figure,** both for teaching, neither changes the answer:
1. The second element at the bottom of the loop, with its dB′. It makes "equal and opposite, so they cancel" visible: show dB_{⊥} and dB′_{⊥} cancelling with a `swap`, leaving 2 dB_x on the axis. The bank's figure does not draw it (the question file says so); NCERT's Figure 4.9 does draw the second dl.
2. A second θ, at the top element, between R and r. dB is perpendicular to r and the axis is perpendicular to R, so the angle between dB and the axis equals the angle between r and R. That is the triangle (O, element, P) from which cos θ = R/r is read. Without it, "from the figure" cannot be followed, and mistake 1 comes from here.

**What must stay hidden, and until when:**
- The bottom element, dB′ and the cancelling: until the ask on which components cancel (line 8) is answered.
- The right-angle mark between dl and r, and the label r^2 = x^2 + R^2: until the ask on lines 4 to 6, if that ask is used.
- The second θ at the top element: until the ask on cos θ (line 10), if that ask is used.
- In part (b): the marks "x = √3 R", "17.3 cm", "r = 2R" and "60°": until the last ask (line 28) is answered. The figure must not give 30° or 60° away earlier, so no angle is written as a number in part (a).
- The result of part (a) appears nowhere, on the figure or the question card, before line 15.

## 9. Checks

**Facts, against NCERT (Class 12 Physics, latest edition, chapter 4, read with `pipeline/tools/ncert.py text PHY12L 4 --grep …`):**

| Fact in the answer | NCERT |
|---|---|
| The derivation and its figure | Section 4.5, "Magnetic field on the axis of a circular current loop"; Figure 4.9 (page 115), fetched and compared with the bank's figure: same labels, θ between dB and the axis at P |
| dB_x and dB_{⊥}; opposite elements cancel | "It has an x-component dBₓ and a component perpendicular to x-axis, dB⊥. … the dB⊥ component due to dl is cancelled by the contribution due to the diametrically opposite dl element … only the x-component survives … integrating dBₓ = dB cos θ over the loop." |
| Direction | "its direction is along the axis and given by the right-hand thumb rule (Fig. 4.10)"; "Curl the palm of your right hand around the circular wire with the fingers pointing in the direction of the current. The right-hand thumb gives the direction of the magnetic field." |
| Centre of the loop | "As a special case of the above result, we may obtain the field at the centre of the loop. Here x = 0"; B = μ_{0}I/2R is Eq. (4.12) |
| N turns, and the size of the answer | Example 4.6: 100 turns, radius 10 cm = 0.1 m, 1 A: B = μ_{0}NI/2R = 2π × 10^{−4} = 6.28 × 10^{−4} T. Our coil carries 2 A: twice that, 1.26 × 10^{−3} T. Agrees. |
| μ_{0} | "μ₀/4π = 10⁻⁷ T m/A"; "µ₀ the permeability of free space" |
| Name of the law | NCERT prints "Biot-Savart law"; the guide writes it "Biot–Savart law" |

**Numbers, in Python.** The full script is `lessons/physics/c12-phy-moving-charges-01/check_analysis.py` (run: `python3 lessons/physics/c12-phy-moving-charges-01/check_analysis.py`). Its computing part is below, without the print lines; the output is the script's own.

```python
import math, re
mu0 = 4 * math.pi * 1e-7

def cross(a, b): return (a[1]*b[2]-a[2]*b[1], a[2]*b[0]-a[0]*b[2], a[0]*b[1]-a[1]*b[0])
def dot(a, b): return sum(p*q for p, q in zip(a, b))
def norm(a): return math.sqrt(dot(a, a))

def loop_field(I, R, x, n=20000):
    """Biot-Savart summed over a loop in the y-z plane, centre O, point P = (x, 0, 0).
    Current sense: at the top (0, R, 0) the element points along +z (out of the page)."""
    B = [0.0, 0.0, 0.0]; worst_dl_r = 0.0; worst_dB_r = 0.0
    for k in range(n):
        phi = 2*math.pi*(k+0.5)/n; dphi = 2*math.pi/n
        pos = (0.0, R*math.cos(phi), R*math.sin(phi))
        dl = (0.0, -R*math.sin(phi)*dphi, R*math.cos(phi)*dphi)
        r = (x-pos[0], -pos[1], -pos[2]); rn = norm(r)
        c = cross(dl, r)
        dB = tuple(mu0/(4*math.pi)*I*ci/rn**3 for ci in c)
        worst_dl_r = max(worst_dl_r, abs(dot(dl, r))/(norm(dl)*rn))
        worst_dB_r = max(worst_dB_r, abs(dot(dB, r))/(norm(dB)*rn))
        B = [B[i]+dB[i] for i in range(3)]
    return B, worst_dl_r, worst_dB_r

I, R, x = 2.0, 0.1, 0.25
B, w1, w2 = loop_field(I, R, x)
closed = mu0*I*R**2/(2*(x**2+R**2)**1.5)          # the bank's result
top = cross((0, 0, 1), (x, -R, 0)); bot = cross((0, 0, -1), (x, R, 0))
r = math.hypot(x, R); cos_theta = top[0]/norm(top)
lhs = mu0*I*R/(4*math.pi*(x**2+R**2)**1.5)*2*math.pi*R   # the line "× 2πR"

N, R, I = 100, 0.1, 2.0
B0 = mu0*N*I/(2*R); xs = math.sqrt(3)*R
Bx = mu0*N*I*R**2/(2*(xs**2+R**2)**1.5)
# wrong answers
mu0*I/(2*R); mu0*N*I/(2*10); mu0*N*I/R; mu0*N*I/(2*math.pi*R); 1e-7*N*I/(2*R)
2*R*100; R*100; math.sqrt(7)*R*100
```

Output:

```
(a) numeric  B = (6.437287e-07, 5.6e-23, -1.0e-22) T
    formula  B = 6.437287e-07 T   ratio 1.000000000
    largest |cos(angle between dl and r)| = 2.5e-17  -> dl is perpendicular to r for every element
    largest |cos(angle between dB and r)| = 1.6e-16  -> dB is perpendicular to r
    top element    dB is along (0.1, 0.25, -0.0)  -> axial +, perpendicular +(up)
    bottom element dB is along (0.1, -0.25, 0.0)  -> axial +, perpendicular -(down): the perpendicular parts cancel, the axial parts add
    cos(theta) between dB and the axis = 0.371391 ; R/r = 0.371391 ; x/r = 0.928477
    dB.r for the top element = 0.0
    line "x 2 pi R" = 6.437287e-07 ; last line = 6.437287e-07
    x = 0 gives 1.256637e-05 ; mu0 I / 2R = 1.256637e-05

(b) B0 = mu0 N I / 2R = 1.256637e-03 T  = 4 pi x 10^-4 = 1.256637e-03  -> 1.26 x 10^-3 T
    by hand: 4 x 3.14 = 12.56 -> 12.56 x 10^-4 = 1.256 x 10^-3 -> 1.26 x 10^-3 T
    x = sqrt(3) R = 0.17321 m = 17.32 cm -> 17.3 cm
    check: B(x) = 1.570796e-04 T ; B0/8 = 1.570796e-04 T ; B/B0 = 0.125000
    (x^2+R^2)^(1/2) = 0.2000 m = 2R ; x^2/R^2 = 3.0000
    whole loop summed numerically at x = sqrt(3)R, N = 100: 1.570796e-04 T
    figure angles at x = sqrt(3)R: theta = 60.00 deg, angle of r with the axis = 30.00 deg

Wrong answers
  N left out, or R = 10 (cm not changed): 1.257e-05 T | 1.257e-05 T
  the 2 dropped (mu0 N I / R): 2.513e-03 T
  straight-wire formula mu0 N I / 2 pi R: 4.000e-04 T
  mu0/4pi used for mu0: 1.000e-04 T
  r taken for x: 2R = 20.0 cm
  2 not squared (x^2 + R^2 = 2R^2): x = R = 10.0 cm
  power 3/2 read as 1 (x^2 + R^2 = 8R^2): x = sqrt(7) R = 26.46 cm
  power 3/2 read as 3 (x^2 + R^2 = 2R^2): x = R = 10.0 cm
  B taken as 1/x^3 from the centre, "x = 2R": 20.0 cm ; real B/B0 at x = 2R = 0.0894
  "falls BY one-eighth" (B = 7/8 B0): x = 3.05 cm
  (a) with cos(theta) = x/r: mu0 I R x / 2 (x^2+R^2)^{3/2} -> at x = 0 it gives 0.0 T (must be mu0 I / 2R)
  (a) dB added without resolving: mu0 I R / 2 (x^2+R^2) -> at x = 0: 1.257e-05 T, right there, but too big elsewhere by r/R
```

What the output shows:
- The loop summed element by element gives the bank's formula to nine figures, and the two components perpendicular to the axis add to zero.
- dl is perpendicular to r for every element, and dB is perpendicular to r.
- The angle between dB and the axis has cos θ = R/r (0.371391), not x/r (0.928477).
- With the current coming out of the page at the top element, dB at P has a positive axial part and an upward part; the bottom element gives the same axial part and a downward part. This is the figure of section 8.
- B_0 and x are as the bank gives them, and B at x = √3 R is exactly B_0/8.

**No calculator needed:** 4π × 10^{−7} × 100 × 2 / (2 × 0.1) = 4π × 10^{−4}; 4 × 3.14 = 12.56; cube root of 8 is 2; √3 = 1.732 (a value students are expected to know).

**Figure geometry** (the suggested values of section 8): r on screen = P − top element = (124.7, 72); dB on screen = (39, −67.5); dot product = 124.7 × 39 − 72 × 67.5 = 4863.3 − 4860 = 3.3, zero within the rounding of the pixel values (the script of the figure must assert it with the unrounded numbers).

**Board line lengths,** counted with `plain()` of `pipeline/steps/step05_validate/validate.py` (limit 44; 40 with a mark):

```
  39 ok       dB = {μ_{0}/4π} · {I dl sin 90°/r^2}, r^2 = x^2 + R^2   [bank, one line]
  25 ok       dB = {μ_{0}/4π} · {I dl sin 90°/r^2}   [split]
  12 ok       r^2 = x^2 + R^2   [split]
  20 ok  ½    dB = {μ_{0}/4π} · {I dl/x^2 + R^2}
  22 ok       cos θ = {R/r} = {R/(x^2 + R^2)^{1/2}}
  48 LONG     B = ∮dB cos θ = {μ_{0}I/4π(x^2 + R^2)} · {R/(x^2 + R^2)^{1/2}} ∮dl   [bank, one line]
  13 ok       B = ∮dB cos θ   [split]
  34 ok       = {μ_{0}I/4π(x^2 + R^2)} · {R/(x^2 + R^2)^{1/2}} ∮dl   [split, indent]
  27 ok  1    B = {μ_{0}IR/4π(x^2 + R^2)^{3/2}} × 2πR
  21 ok  ½    B = {μ_{0}IR^2/2(x^2 + R^2)^{3/2}}
  42 ok       B_0 = {μ_{0}NI/2R} = {4π × 10^{−7} × 100 × 2/2 × 0.1}   [bank, one line]
  12 ok       B_0 = {μ_{0}NI/2R}   [split]
  29 ok       = {4π × 10^{−7} × 100 × 2/2 × 0.1}   [split, indent]
  18 ok  1    B_0 = 1.26 × 10^{−3} T
  19 ok       {B/B_0} = {R^3/(x^2 + R^2)^{3/2}} = {1/8}
  15 ok       (x^2 + R^2)^{1/2} = 2R
  32 ok       x^2 = 3R^2 ⇒ x = √{3} R = 1.732 × 10   [bank, one line: three "="]
  19 ok       x^2 = 3R^2 ⇒ x = √{3} R   [split]
  15 ok       = 1.732 × 10 cm   [split, indent, unit added]
  11 ok  1    x ≈ 17.3 cm
```

Not checked here: how the stacked 3/2 and the nested fractions look on a 360 px screen. That is for the writer's test sheets and the screen reviewer.

## 10. Words a student may not know

| Word | Meaning for the word card |
|---|---|
| Current element (I dl) | A very small piece of the wire, of length dl, carrying the current I |
| Axis of the loop | The straight line through the centre of the loop, perpendicular to its plane |
| Component (to resolve) | The part of a vector along a chosen direction; to resolve is to split a vector into two such parts |
| Diametrically opposite | At the two ends of one diameter of the loop |
| ∮ (closed-loop integral) | Add up over the whole loop, once round; ∮dl is the full length of the wire, 2πR |
| μ_{0}, permeability of free space | A constant of nature: 4π × 10^{−7} T m A^{−1} |
| Right-hand thumb rule (for a loop) | Curl the fingers of the right hand the way the current goes round; the thumb shows the field |
| Turns (N) | How many times the wire goes round; N turns close together give N times the field of one |
| Tesla (T) | The SI unit of magnetic field |
