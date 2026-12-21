# Analysis · c12-phy-dual-nature-01

Physics, Class 12 · Chapter 11, Dual Nature of Radiation and Matter · Case-based study, 4 marks (4 × 1) · teachers' bank Q5, pages 43 and 44 · source line for the lesson: "Competency-based question · teachers' bank" (no exam year).

**Verdict on the teachers' answer: no error.** All four answers, (B), (C), (B), (C), and every number are right (recomputed in Python, checked against NCERT; see "Checks"). The question is clear, has one correct option in each sub-part and is inside the syllabus. Three things to carry forward, none of them an error:

1. **Layout only.** The bank writes sub-part (i) as one line with three "=". On the board it is split into one operation per line (section 3). No value or word changes.
2. **5.2 against 5.16.** The exact value is ν_0 = 5.16 × 10^{14} Hz (NCERT Example 11.2 prints 5.16 × 10^{14} Hz for the same data). The bank writes "≈ 5.2 × 10^{14} Hz" because the stem says "about" and option (B) is 5.2 × 10^{14} Hz. Keep the bank's line.
3. **1.77 eV is given: do not recompute it on the board.** hc/λ with hc = 1240 eV nm gives 1.771 eV, as the question prints. With the passage's own rounded constants and c = 3 × 10^{8} m s^{−1} it comes to 1.776 eV, which would round to 1.78 eV and clash with the question card. The conclusion is the same either way (below 2.14 eV).

## 1. Pattern and format

- **Pattern: `situation-application`** (as in `question.json`). A passage about a real device, an automatic street light, and the student must see which photoelectric idea decides each sub-part. The sub-parts are of four kinds: (i) a one-formula numerical with powers of ten, (ii) reading a straight-line graph, (iii) a what-if prediction, (iv) a threshold check. The passage, not a graph or a data table, carries the question, so the whole is not `graph-or-data-interpretation`.
- **Format: `case`** (guide section 2, "Case-based study, 4 marks": per sub-part a short working, then its answer line carrying 1 mark). The passage goes in `question.source`, the four stems with their options in `question.parts`. No Given block: the bank's case answers have none.
- **Why it is competency-based.** The concept to be used is Einstein's photon picture: one photon gives its energy hν to one electron, so K_max = hν − φ_0 = eV_0 and ν_0 = φ_0/h. The unfamiliar situation is a street-light photocell, not the textbook's evacuated tube with a collector plate. The student has to connect "brightness" with the number of photons (the current that holds the relay) and "colour" with the energy of each photon (whether there is any current at all). The passage itself shows the first link: "At dusk the current drops".

## 2. Answer

- (i) **(B) 5.2 × 10^{14} Hz**
- (ii) **(C) h/e**
- (iii) **(B) the saturation current increases**
- (iv) **(C) no electrons are emitted**

## 3. The copy, line by line

The teachers' lines, in their order, with their marks. Only the three-"=" line of (i) is split. The mark sits on the answer line of each sub-part; the answer line has the letter and the option's words (the bank prints only the letter).

| # | Block | Text | Mark |
|---|---|---|---|
| 1 | `write` eq | `(i) ν_{0} = {φ_{0}/h}` | |
| 2 | `write` eq, indent 1 | `= {2.14 × 1.6 × 10^{−19}/6.63 × 10^{−34}}` | |
| 3 | `write` eq, indent 1 | `= {3.42 × 10^{−19}/6.63 × 10^{−34}}` | |
| 4 | `write` eq | `ν_{0} ≈ 5.2 × 10^{14} Hz` | |
| 5 | `write` | `Answer: (B) 5.2 × 10^{14} Hz` | 1 |
| 6 | `write` sm | `(ii) From Einstein's equation:` | |
| 7 | `write` eq | `eV_0 = hν − φ_{0}` | |
| 8 | `write` eq | `V_0 = ({h/e})ν − {φ_{0}/e}` | |
| 9 | `write` wrap | `This is a straight line (y = mx + c) with slope h/e.` | |
| 10 | `fig` | `v0-nu-graph` (section 8) | |
| 11 | `write` | `Answer: (C) h/e` | 1 |
| 12 | `point` (iii) | head `More photons per second` · text `Brighter light means more photons per second, so more photoelectrons and a larger **saturation current**. V_0 and ν_{0} do not depend on intensity.` · quote `brighter at the same frequency` | |
| 13 | `write` wrap | `Answer: (B) the saturation current increases` | 1 |
| 14 | `point` (iv) | head `1.77 eV < 2.14 eV` · text `No photon has enough energy to free an electron, however bright the light.` · quote `work function 2.14 eV` | |
| 15 | `write` | `Answer: (C) no electrons are emitted` | 1 |

Marks: 1 + 1 + 1 + 1 = **4**.

Notes for the planner and the writer:
- **Length.** 12 written lines, 2 points and 1 figure. The guide gives 8 to 12 lines for a 4-mark case; this one is at the top of the range because line (i) had to be split. Do not drop a teachers' line to shorten it, and do not join lines 1 and 2: on one row they are 47 characters by the validator's count (it counts both halves of a stacked fraction), over the limit of 44.
- **Widths** (validator's count, limit 44, or 40 beside a mark): every unwrapped line is 36 characters or fewer (the longest working line, line 2, is 33). Line 13 is 44 characters with a mark, so it is a `wrap` line. Point texts are 139 and 74 characters (limit 200), heads 23 and 17 (limit 48).
- **Where eV becomes J.** The change is made inside line 2: the factor 1.6 × 10^{−19} sits beside 2.14 (reviewer's list, item 8). Sir says it aloud there. The bank adds no separate conversion line, so none is added.
- **Line 3** is the bank's own middle step (2.14 × 1.6 = 3.424, written 3.42). It makes the division one that can be done by hand: 3.42 ÷ 6.63 ≈ 0.516, and 10^{−19} ÷ 10^{−34} = 10^{15}, so 0.516 × 10^{15} = 5.16 × 10^{14}.
- **Two symbol clashes to say aloud (reviewer's list, item 7).** In line 7, "eV_0" is the charge e times the stopping potential V_0, not the unit eV: Sir says "e into V naught". ν is "nu", the frequency; it is never v.
- **Point (iv).** The bank's sentence is "1.77 eV < 2.14 eV, so no photon has enough energy to free an electron, however bright the light." It is kept whole: the comparison is the head, the rest is the text.
- **Quotes** are words lifted from the question card: "brighter at the same frequency" is the stem of (iii); "work function 2.14 eV" is the passage.

## 4. Concepts

1. **Einstein's photoelectric equation, photon by photon.** K_max = hν − φ_0, and K_max = eV_0. Emission needs hν ≥ φ_0, so ν_0 = φ_0/h. Dividing by e gives V_0 = (h/e)ν − φ_0/e, a straight line in ν.
2. **Intensity is the number of photons, frequency is the energy of each.** More intensity at the same frequency gives more photoelectrons per second (a larger saturation current) and leaves V_0, K_max and ν_0 unchanged.

The student must already know: the meaning of work function, threshold frequency, stopping potential and saturation current; 1 eV = 1.6 × 10^{−19} J; dividing powers of ten; reading slope and intercept from y = mx + c.

## 5. The trap

**The main trap: brightness cannot do the work of frequency** (the guide's chapter trap: "intensity changes the current, not K_max"). It bites twice, in the question's own words:
- (iii) "When the daylight becomes **brighter at the same frequency**": students read "brighter" as "more energy" and choose "(A) the stopping potential increases".
- (iv) option "(D) electrons are emitted **only if the light is bright**": the wave-picture idea that enough light must free an electron in the end.

Smaller traps, one per remaining sub-part:
- (i) "work function **2.14 eV**" beside "h = 6.63 × 10^{−34} **J s**": two energy units in one fraction. The passage hands over the remedy, "1 eV = 1.6 × 10^{−19} J", but the student must see that it is needed.
- (ii) "a straight line whose **slope** equals": option "(D) φ_0/e" is the size of the intercept on the V_0 axis, and "(A) h" is the slope of the other graph, K_max against ν.
- (iv) "(photon energy ≈ **1.77 eV**)" with "(A) electrons are emitted with **0.37 eV**": 0.37 is 2.14 − 1.77, the subtraction done the wrong way round. The true K_max would be −0.37 eV, which is impossible, so there is no emission.

## 6. Real mistakes

| # | Sub-part | What the student does | Wrong result |
|---|---|---|---|
| 1 | (i) | Puts 2.14 eV straight over h in J s, with no change to joule | ν_0 = 2.14 ÷ 6.63 × 10^{−34} = 3.2 × 10^{33} Hz |
| 2 | (i) | Writes 2.14 × 10^{−19} J: keeps the power of ten but drops the 1.6 | ν_0 = 3.2 × 10^{14} Hz |
| 3 | (i) | Slips on the powers of ten: adds the indices (−19 − 34 = −53), or forgets to move the decimal after 0.516 × 10^{15} | 5.2 × 10^{−54} Hz, or 5.2 × 10^{15} Hz |
| 4 | (ii) | Reads the intercept as the slope; or remembers the K_max against ν graph; or puts frequency on the vertical axis | (D) φ_0/e; (A) h; (B) e/h |
| 5 | (iii) | "Brighter light has more energy, so the electrons come out faster" | (A) the stopping potential increases |
| 6 | (iv) | Subtracts the smaller from the larger without looking at the sign; or forgets the work function; or thinks strong light makes up for low frequency | (A) 0.37 eV; (B) 1.77 eV; (D) only if the light is bright |

About the printed options of (i): (A), (C) and (D) are 0.5, 1.5 and about 2 times the answer. No single slip of a student leads to any of them, so an ask on a working line of (i) should use mistakes 1 to 3 as its wrong options. The options on the question card stay exactly as the bank prints them.

## 7. Where marks are won or lost

Four marks, one per sub-part, so 3 to 4 asks and at most one per sub-part (`formats.md`, case). Each ask sits on the deciding line, before the answer line; the option itself is never the first thing asked.

| Sub-part | The deciding line | Why it deserves an ask | What Sir writes himself |
|---|---|---|---|
| (i) | Line 2, the numerator 2.14 × 1.6 × 10^{−19} (the unit decision); or line 4, the power of ten of the result | This is where the mark is lost: mistakes 1, 2 and 3. A copy with the slip in it (an `examine`) or an `estimate` of the power of ten fits this line | The formula (line 1) and the product 3.42 × 10^{−19} (line 3) |
| (ii) | Line 9, matching V_0 = (h/e)ν − φ_0/e with y = mx + c | Slope and intercept are confused (mistake 4). A `pick` on the graph (which part is h/e: the triangle, the crossing on the ν axis, or the crossing on the V_0 axis) tests it without repeating the printed options | Einstein's equation and the division by e (lines 7 and 8) |
| (iii) | The point: what "brighter" changes | The main trap (mistake 5). The student can `catch` "at the same frequency" in the stem, or sort saturation current, stopping potential and threshold frequency into "changes" and "does not change" | The sentence of the point |
| (iv) | The head 1.77 eV < 2.14 eV | The student must go back to the passage for the number to compare with (a `catch` on "2.14 eV"), then decide. Mistake 6 gives the wrong options | The sentence of the point |

The final answer of every sub-part is the student's. Routine lines (1, 3, 7, 8) are Sir's.

What to cut (guide section 4, `situation-application`): how the relay and the lamp circuit work, the experiment's set-up, the wave theory's failure, Millikan, de Broglie. The passage is read once in its own scene; the card is long (a passage, four stems, sixteen options).

## 8. Figures and tables

**No table.** `answer_tables` is empty and the question has no data table.

**Figure `v0-nu-graph` (needed, for sub-part (ii)).** Stopping potential V_0 against frequency ν for caesium. A computed SVG, 400 wide, from a Python script in the lesson folder (guide section 6, "Graph"): the line is drawn from the equation with the unrounded numbers, never by eye.

| Part, in the order of reveal | Exact values |
|---|---|
| 1. Axes | Horizontal: ν (Hz), 0 to 10 × 10^{14} Hz. Vertical: V_0 (V), from −2.14 V to +2 V. Origin marked 0 |
| 2. Line (solid) | V_0 = (h/e)ν − φ_0/e, drawn solid from (5.16 × 10^{14} Hz, 0) up to (10 × 10^{14} Hz, +2.00 V) |
| 3. ν_0 | The crossing on the ν axis, at 5.16 × 10^{14} Hz. If a number is shown, it is the copy's: ν_0 ≈ 5.2 × 10^{14} Hz |
| 4. Slope triangle | Run from 7 × 10^{14} Hz to 9 × 10^{14} Hz (V_0 from +0.76 V to +1.59 V): run 2 × 10^{14} Hz, rise 0.83 V. Label as in the bank: slope = h/e |
| 5. Intercept (dashed) | The line produced back, dashed, from (5.16 × 10^{14} Hz, 0) to (0, −2.14 V). Label as in the bank: −φ_0/e |

- h/e = 6.63 × 10^{−34} ÷ 1.6 × 10^{−19} = 4.14 × 10^{−15} V s. The question asks for the slope as a symbol, so the number need not be on the figure.
- The script should assert: V_0 = 0 at ν = φ_0/h; V_0 = −2.14 V at ν = 0; rise ÷ run of the triangle = h/e.
- Draw from unrounded values. The rounded labels do not close: 4.14 × 10^{−15} × 5.2 × 10^{14} = 2.15 V, not 2.14 V.
- The solid part starts at ν_0. A stopping potential is never negative; the dashed part is only the line produced back to read the intercept (NCERT writes the equation "for ν ≥ ν_0").
- Source and conventions: the bank's own figure (page 44: red line, crossing at ν_0, dotted triangle labelled "slope = h/e", dashed part to "−φ_0/e", axes V_0 and ν, origin 0). NCERT Figure 11.5 (page 279) is the printed version for two metals: axes "Stopping potential (V_0)" and "Frequency of incident radiation (ν)", lines starting at ν_0 on the axis, no dashed part. Use it to check the labels, not on the board.
- **Hidden until the ask of (ii) is answered:** the label "slope = h/e" and the label "−φ_0/e". They are options (C) and (D). If the ask is a `pick` on the graph, the triangle and the two crossings are visible but unlabelled.
- The figure appears in sub-part (ii), after (i) is answered, so ν_0 may carry its value.
- Optional, not in the bank: for (iv), a mark on the ν axis for the 700 nm light, to the left of ν_0, on the dashed side. Label it "700 nm", not with a frequency (c/λ gives 4.29 × 10^{14} Hz, 1.77 eV ÷ h gives 4.27 × 10^{14} Hz).

**Photocell and relay sketch: not needed.** It is not in the bank and earns no mark, and the guide cuts "background on the device" for this pattern. NCERT Figure 11.3 (photocurrent against collector potential for three intensities) is not in the teachers' answer to (iii) either; leave it out.

## 9. Checks

Python (standard library), with h and 1 eV as the passage gives them:

```python
import re
h, eV, c = 6.63e-34, 1.6e-19, 3e8          # h and eV as the passage gives them; c only for cross-checks
phi_eV = 2.14

print("--- (i) threshold frequency")
phi_J = phi_eV * eV
print("2.14 x 1.6            =", round(phi_eV * 1.6, 4), "-> phi0 =", f"{phi_J:.4e} J  (bank: 3.42e-19)")
nu0 = phi_J / h
print("nu0 exact             =", f"{nu0:.4e} Hz")
print("nu0 from bank's 3.42  =", f"{3.42e-19 / h:.4e} Hz")
print("3.42 / 6.63           =", round(3.42 / 6.63, 4), "; power: -19 - (-34) =", -19 - (-34))
opts = {"A": 2.6e14, "B": 5.2e14, "C": 7.8e14, "D": 1.0e15}
for k, v in opts.items(): print(f"  option ({k}) {v:.1e} Hz = {v / nu0:.2f} x nu0")
print("nearest option        =", min(opts, key=lambda k: abs(opts[k] - nu0)))
print("slips: no eV->J       =", f"{phi_eV / h:.3e} Hz")
print("       1.6 dropped    =", f"{phi_eV * 1e-19 / h:.3e} Hz")
print("       exponents added=", f"{3.42 / 6.63:.3f}e{-19 + -34}  = {3.42 / 6.63 * 10:.2f}e{-19 - 34 - 1} Hz")
print("       decimal not moved: 0.516e15 written as 5.2e15 Hz")
print("       h / phi0       =", f"{h / phi_J:.3e} s")

print("--- (ii) graph V0 = (h/e) nu - phi0/e")
slope = h / eV
print("slope h/e             =", f"{slope:.4e} V s")
print("V0-axis intercept     =", -phi_J / eV, "V")
print("nu-axis intercept     =", f"{phi_J / eV / slope:.4e} Hz  (= nu0: {abs(phi_J / eV / slope - nu0) < 1})")
for nu in (0, 4.3e14, nu0, 7e14, 9e14, 10e14): print(f"  nu = {nu:.3e} Hz -> V0 = {slope * nu - phi_eV:+.3f} V")
dv = slope * 9e14 - slope * 7e14
print("slope triangle 7e14 -> 9e14: rise =", round(dv, 3), "V ; rise/run =", f"{dv / 2e14:.3e} V s")
print("rounded labels: 4.14e-15 x 5.2e14 =", round(4.14e-15 * 5.2e14, 3), "V (not 2.14: draw from unrounded values)")

print("--- (iv) 700 nm")
print("hc/lambda, hc = 1240 eV nm      =", round(1240 / 700, 4), "eV")
print("hc/lambda, CODATA 1239.84 eV nm =", round(1239.84 / 700, 4), "eV")
E_J = h * c / 700e-9
print("with h = 6.63e-34, c = 3e8, e = 1.6e-19:", f"{E_J:.4e} J =", round(E_J / eV, 4), "eV")
print("1.77 < 2.14           :", 1.77 < 2.14, "; K_max would be", round(1.77 - 2.14, 2), "eV (negative: no emission)")
print("option (A) 0.37       = 2.14 - 1.77 =", round(2.14 - 1.77, 2), "eV")
print("threshold wavelength  =", round(1240 / 2.14, 1), "nm (hc = 1240) ;", round(c / nu0 * 1e9, 1), "nm (c/nu0)")
print("frequency of 700 nm   =", f"{c / 700e-9:.3e} Hz (c/lambda) ;", f"{1.77 * eV / h:.3e} Hz (1.77 eV / h)  < nu0")
print("visible light 400-700 nm =", f"{c / 700e-9:.2e} to {c / 400e-9:.2e} Hz ; nu0 = {nu0:.2e} Hz lies inside")

print("--- marks")
marks = {"(i)": 1, "(ii)": 1, "(iii)": 1, "(iv)": 1}
print(marks, "sum =", sum(marks.values()))
```

Output:

```
--- (i) threshold frequency
2.14 x 1.6            = 3.424 -> phi0 = 3.4240e-19 J  (bank: 3.42e-19)
nu0 exact             = 5.1644e+14 Hz
nu0 from bank's 3.42  = 5.1584e+14 Hz
3.42 / 6.63           = 0.5158 ; power: -19 - (-34) = 15
  option (A) 2.6e+14 Hz = 0.50 x nu0
  option (B) 5.2e+14 Hz = 1.01 x nu0
  option (C) 7.8e+14 Hz = 1.51 x nu0
  option (D) 1.0e+15 Hz = 1.94 x nu0
nearest option        = B
slips: no eV->J       = 3.228e+33 Hz
       1.6 dropped    = 3.228e+14 Hz
       exponents added= 0.516e-53  = 5.16e-54 Hz
       decimal not moved: 0.516e15 written as 5.2e15 Hz
       h / phi0       = 1.936e-15 s
--- (ii) graph V0 = (h/e) nu - phi0/e
slope h/e             = 4.1438e-15 V s
V0-axis intercept     = -2.14 V
nu-axis intercept     = 5.1644e+14 Hz  (= nu0: True)
  nu = 0.000e+00 Hz -> V0 = -2.140 V
  nu = 4.300e+14 Hz -> V0 = -0.358 V
  nu = 5.164e+14 Hz -> V0 = +0.000 V
  nu = 7.000e+14 Hz -> V0 = +0.761 V
  nu = 9.000e+14 Hz -> V0 = +1.589 V
  nu = 1.000e+15 Hz -> V0 = +2.004 V
slope triangle 7e14 -> 9e14: rise = 0.829 V ; rise/run = 4.144e-15 V s
rounded labels: 4.14e-15 x 5.2e14 = 2.153 V (not 2.14: draw from unrounded values)
--- (iv) 700 nm
hc/lambda, hc = 1240 eV nm      = 1.7714 eV
hc/lambda, CODATA 1239.84 eV nm = 1.7712 eV
with h = 6.63e-34, c = 3e8, e = 1.6e-19: 2.8414e-19 J = 1.7759 eV
1.77 < 2.14           : True ; K_max would be -0.37 eV (negative: no emission)
option (A) 0.37       = 2.14 - 1.77 = 0.37 eV
threshold wavelength  = 579.4 nm (hc = 1240) ; 580.9 nm (c/nu0)
frequency of 700 nm   = 4.286e+14 Hz (c/lambda) ; 4.271e+14 Hz (1.77 eV / h)  < nu0
visible light 400-700 nm = 4.29e+14 to 7.50e+14 Hz ; nu0 = 5.16e+14 Hz lies inside
--- marks
{'(i)': 1, '(ii)': 1, '(iii)': 1, '(iv)': 1} sum = 4
```

What the numbers show:
- (i) 2.14 × 1.6 = 3.424, written 3.42 by the bank; 3.42 ÷ 6.63 = 0.516; 10^{−19} ÷ 10^{−34} = 10^{15}; ν_0 = 5.16 × 10^{14} Hz, "about 5.2 × 10^{14} Hz", option (B). The other options are 0.50, 1.51 and 1.94 times ν_0.
- (ii) the slope is h/e = 4.14 × 10^{−15} V s, the line meets the ν axis at ν_0 and the V_0 axis at −2.14 V.
- (iv) 1.77 eV is right for 700 nm and is below 2.14 eV; 0.37 eV is 2.14 − 1.77. The threshold wavelength is about 580 nm, so 700 nm (red) is beyond it.
- The story holds: ν_0 lies inside the visible range (4.3 to 7.5 × 10^{14} Hz), so part of daylight is above threshold and the cell does give a current by day.
- No calculator is needed: every step is a product or a quotient of three-figure numbers and a subtraction of indices.

Facts checked against NCERT Class 12 Physics, Chapter 11 (`python3 pipeline/tools/ncert.py text PHY12L 11 --grep …` and `figures PHY12L 11`):

| Fact in the answer | NCERT |
|---|---|
| Work function of caesium is 2.14 eV; ν_0 = φ_0/h; the same substitution | Example 11.2: "The work function of caesium is 2.14 eV … ν_0 = φ_0/h = (2.14 × 1.6 × 10^{−19} J)/(6.63 × 10^{−34} J s) = 5.16 × 10^{14} Hz" |
| eV_0 = hν − φ_0; V_0 = (h/e)ν − φ_0/e; straight line with slope h/e | "e V_0 = hν − φ_0; for ν ≥ ν_0, or V_0 = (h/e)ν − φ_0/e … the V_0 versus ν curve is a straight line with slope = (h/e), independent of the nature of the material" |
| Brighter light at the same frequency: larger saturation current, same V_0 | "For a given photosensitive material and frequency of incident radiation, saturation current is found to be proportional to the intensity of incident radiation whereas the stopping potential is independent of its intensity (Fig. 11.3)" |
| ν_0 does not depend on intensity | "This minimum, cut-off frequency ν_0, is called the threshold frequency. It is different for different metals"; it "depends on the nature of the material of the emitter plate" |
| Below the threshold there is no emission, however bright the light | Summary, point 5: "Below a certain frequency (threshold frequency) ν_0, characteristic of the metal, no photoelectric emission takes place, no matter how large the intensity may be" |
| Caesium answers to visible light | "some alkali metals such as lithium, sodium, potassium, caesium and rubidium were sensitive even to visible light" |
| Names and symbols | work function φ_0, threshold frequency ν_0, stopping potential V_0, saturation current, K_max: as NCERT prints them |
| The graph | Figure 11.5, page 279: "Variation of stopping potential V_0 with frequency ν of incident radiation for a given photosensitive material" |

The bank's own pages were read as images (`data/sme-cbq/pages/physics/p043.png`, `p044.png`): the question, the options, the solution and the figure agree with `question.json`.

## 10. Words a student may not know

- **photocell**: a device that gives an electric current when light falls on it
- **cathode**: here, the plate that gives out electrons when light falls on it
- **caesium**: a soft alkali metal that gives out electrons even in visible light
- **photoelectron**: an electron knocked out of a metal by light
- **relay**: a switch worked by a small current, which turns a bigger circuit on or off
- **dusk**: the time just after sunset, when the light fades
- **work function (φ_0)**: the least energy an electron needs to leave the metal surface
- **threshold frequency (ν_0)**: the lowest frequency of light that can free an electron from the metal
- **stopping potential (V_0)**: the retarding potential that just stops even the fastest photoelectrons
- **saturation current**: the largest photoelectric current, when every emitted electron is collected
- **intensity**: brightness; the number of photons falling on the cathode each second
- **slope**: the rise of a straight line divided by its run
- **intercept**: the point where the line meets an axis
