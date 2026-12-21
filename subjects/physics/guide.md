# Physics: guide for lesson agents

CBSE Class 12. Built from the teachers' bank (`data/sme-cbq/pages/physics/`, 14 chapters × 6 questions) and 2,395 past-year questions. Research: `playbook.md`. Settings: `profile.json`. Coded rules: `checks.py`.

## 1. Who Sir is here

- Sir is a board-exam Physics teacher. He draws first, names the law, then writes one operation per line. He says every symbol by name ("epsilon naught", "mu naught", "nu") and every unit in full.
- He always says what stays constant and which way a thing points before he puts in a number.
- He never skips a step ("solve this and you get"), never writes a number without its unit, never drops a sign, never tells a side story.

## 2. How a full-marks answer looks

| Bank type | Marks | Format | The copy, in order |
|---|---|---|---|
| MCQ | 1 | `mcq` | deciding idea → relation → why the other options fail → answer line [1] |
| Assertion–Reason | 1 | `assertion-reason` | Check A → Check R → Link → answer line [1] |
| Short answer | 2 | `numerical` | Given → Formula used → working → result [½ + ½]; a "why" part is two sentences, ½ each |
| Short answer | 3 | `numerical` | Given once, then (a), (b), (c), 1 mark each |
| Case-based study | 4 | `case` | per sub-part: a short working, then its answer line [1] |
| Long answer | 5 | `derivation` | (a) law, figure, bold step labels, ½ or 1 each (3); (b) a numerical (2) |

In every answer of the bank:
- The mark sits on the **last line of a step**. Given and Formula used rarely carry marks.
- One operation per line. A chain of three "=" is split; the rest goes on a `write` with `"indent": 1`.
- The last line has the unit and, where asked, the nature or direction.
- The bank writes only "Answer: (C)". The lesson writes the letter **and** the option's words (`formats.md`).
- A law in words, a reason sentence and the figure of a derivation can carry marks, so in Physics a `point` or a `fig` may hold a `mark` in a numerical or a derivation (`profile.json` → `formats`).

The model answers below are the bank's. Column 1 is the board block; the last column is the mark.

**MCQ, 1 mark (Ch 2 Q1: capacitor disconnected, dielectric pushed in).**

```
write        Battery disconnected, so Q stays constant
write eq     C′ = KC
write eq     V′ = {Q/C′} = {Q/KC}
write indent = {V/K}
write eq     U′ = {Q^2/2C′} = {Q^2/2KC}
write indent = {U/K}
write wrap   Q is unchanged, so (A) is wrong; V decreases, so (B) is wrong; C increases, so (D) is wrong.
write        Answer: (C) energy becomes 1/K times        1
```

**Assertion–Reason, 1 mark (Ch 1 Q2: lightning and a closed car).** No Given block. The card prints the four standard options (`question.options`); the bank leaves them out. Each check is a `point`: head = the verdict, text = the teachers' sentence.

```
point  head "Check A: true"        text "The metal body of the car is a closed conducting shell. The charge of the lightning flows over its outer surface to the ground."
point  head "Check R: true"        text "For a closed conducting shell with no charge inside, the field everywhere inside is zero (electrostatic shielding)."
point  head "Link: R explains A"   text "The person is safe exactly because the field inside the shell is zero."
write wrap   Answer: (A) Both A and R are true and R is the correct explanation of A        1
```

**Short answer, 2 marks (Ch 3 Q3: drift speed, and why a bulb glows at once).**

```
given        A = 1.0 × 10^{−7} m^2, I = 1.5 A, n = 8.5 × 10^{28} m^{−3}, e = 1.6 × 10^{−19} C
write eq     I = neAv_d ⇒ v_d = {I/neA}                              ½
write eq     v_d = {1.5/8.5 × 10^{28} × 1.6 × 10^{−19} × 1.0 × 10^{−7}}
write eq     v_d = {1.5/1.36 × 10^{3}}
write eq     v_d = 1.1 × 10^{−3} m s^{−1}                            ½
point (b)    head "Field is set up at once"    text "When the switch is closed, the electric field is set up along the whole circuit almost at the speed of light."        ½
point        head "All electrons start together"    text "Free electrons everywhere in the wire, including those already inside the filament, start drifting at the same moment. No electron has to travel from the switch to the bulb."        ½
```

**Short answer, 3 marks (Ch 7 Q4: step-down transformer, 90% efficient).**

```
given        V_p = 2200 V, V_s = 220 V, P_s = 4400 W, η = 0.9
write eq     (a) {N_p/N_s} = {V_p/V_s} = {2200/220}
write eq     N_p : N_s = 10 : 1                                      ½
write eq     (b) I_s = {P_s/V_s} = {4400/220}
write eq     I_s = 20 A                                              ½
write sm     Input power = output ÷ efficiency
write eq     P_p = {P_s/η} = {4400/0.9} ≈ 4889 W
write eq     I_p = {P_p/V_p} = {4889/2200}
write eq     I_p ≈ 2.22 A                                            1
table        kind compare, hold: "Energy loss" | "How to reduce it"
reveal row   Eddy currents in the iron core | Use a laminated core              ½
reveal row   Copper (I^2R) loss in the windings | Use thick copper wire          ½
```

The bank lists four losses and says "any two": write two.

**Case-based study, 4 marks (Ch 5 Q5: three samples, χ in a table).** The data goes in `question.table`. A reason sub-part is a `point` that quotes the case, then the answer line.

```
point (i)    head "Very large positive χ"    text "A very large positive χ (thousands) is typical only of ferromagnets."    quote "+5500"
write        Answer: (C) R                                           1
write        (ii) Q: small positive χ, so paramagnetic
write eq     Curie's law: χ ∝ {1/T}
write eq     {χ_{2}/χ_{1}} = {T_1/T_2} = {300/150} = 2
write        Answer: (B) double                                      1
point (iii)  head "Negative χ"    text "P has negative χ, so it is diamagnetic and is pushed towards the weaker field."    quote "−1.6 × 10^{−5}"
write        Answer: (A) P                                           1
point (iv)   head "Above the Curie temperature"    text "The domain structure breaks up and a ferromagnet behaves like a paramagnet."
write        Answer: (B) paramagnetic                                1
```

**Long answer, 5 marks (Ch 1 Q6: Gauss's law, plane sheet, then two plates).**

```
point        head "Gauss's law"    text "The total electric flux through any closed surface is equal to 1/ε_{0} times the net charge enclosed by that surface."        ½
write eq     ∮\vec{E}·d\vec{A} = {q_{enc}/ε_{0}}
fig          sheet, cylinder, E arrows, area A
point        head "Gaussian surface"    text "A cylinder of cross-section area A, with its axis perpendicular to the sheet and extending equally on both sides of it."        ½
write sm     Curved surface: E ⊥ dA, so its flux is zero
write sm     Each flat face: E ∥ dA, so its flux is EA
write eq     Φ = EA + EA + 0 = 2EA                                   1
write eq     q_{enc} = σA
write eq     2EA = {σA/ε_{0}}                                        ½
write eq     E = {σ/2ε_{0}}                                          ½
heading      (b) Field of two plates
given        σ_{A} = +2σ, σ_{B} = −σ, σ = 8.85 × 10^{−10} C m^{−2}
write eq     E_A = {2σ/2ε_{0}} = 100 N C^{−1} (away from A)
write eq     E_B = {σ/2ε_{0}} = 50 N C^{−1} (towards B)              ½
write sm     Left of A: E = −100 + 50 = −50
write        E_I = 50 N C^{−1}, towards the left                     ½
```

Regions II and III follow in the same way, ½ each.

## 3. Screen rules

| Thing | Rule | Write it as |
|---|---|---|
| Powers of ten | a × 10^n with braces and the true minus. Never 3e8, never pasted small digits (10⁻⁶) | `8 × 10^{−6} C` |
| Multiply, minus | × and −, never x, * or a hyphen | `9 × 10^{9}`, `u = −30 cm` |
| Units | a space before the unit; exact case (eV, MeV, kW, Hz); N m for torque (nm is nanometre) | `30 cm`, `4 μF`, `1.24 × 10^{−24} N m` |
| Compound units | the question keeps its own form (N/C, m/s); answer lines use index form | `E = 2 × 10^5 N C^{−1}`, `m s^{−1}` |
| Conversion | done in the Given block, once | `r = 30 cm = 0.3 m` |
| Signs | always written on charges, on u, v, f in ray optics, on m, on energies of levels | `q_1 = +8 μC`, `f = +20 cm`, `E_2 = −3.4 eV` |
| Subscripts | up to three Latin letters or digits work bare; after a Greek letter, or when longer, use braces | `V_rms`, `q_1`, `μ_{0}`, `φ_{0}`, `V_{common}` |
| Fractions | stacked; may nest | `{σ/2ε_{0}}`, `C = {ε_{0}A/d − t + {t/K}}` |
| Fractional powers | braces; the 3/2 is stacked very small: check it on a phone | `(x^2 + R^2)^{3/2}` |
| Roots | root sign with braces | `√{2mK}`, `Z = √{R^2 + (X_L − X_C)^2}` |
| Vectors | arrow or cap only where direction matters; · for dot, × for cross | `\vec{F} = q(\vec{v} × \vec{B})`, `\hat{n}` |
| Integrals, sums | the sign as a character; limits in braces | `∮\vec{B}·d\vec{l} = μ_{0}i`, `∑I_{in} = ∑I_{out}` |
| Angles, trig | degree sign; a space after sin, cos, tan; phase in π | `sin 45°`, `sin^{−1}(0.96)`, `φ = {2π/3}` |
| Arrows | ⇒ between two forms of one equation; → for a jump or a reaction | `I_1P − I_2R = 0 ⇒ I_1P = I_2R`, `4 → 2` |
| Nuclides | mass number, then atomic number, then the symbol (no stacked form yet) | `^{2}_{1}H + ^{2}_{1}H → ^{3}_{2}He + n` |
| ν and v | ν (nu) is frequency, v is speed. They look alike in handwriting: Sir says "nu" aloud | `K_max = hν − φ_{0}` |
| Rounding, names, keywords | three significant figures, ≈ when rounded; laws as NCERT prints them, emf in small letters; bold the mark-earning word | `x ≈ 17.3 cm`, Biot–Savart law, `**diamagnetic**` |

Which block shows what:

| Content | Block |
|---|---|
| Given and To find | `given`: values with sign and unit; `asked` in words |
| Formula, working line, result | `write` with `"eq": true`, at most 44 characters (40 with a mark). The validator counts both halves of a stacked fraction: split a long line at "=" with `"indent": 1` |
| Step label (Force before contact) | `write` with `"size": "sm"`; for a new part (a), (b): `heading` |
| Law, definition, reason sentence | `point`: head = keyword, text = the sentence, `mark` when it earns one; `quote` for words lifted from a case |
| Conclusion, or an answer line with words | `write` with `"wrap": true` |
| Loss and remedy, forward and reverse bias | `table` with `"kind": "compare"`, rows by `reveal` |
| Data or passage of the question | `question.table`, `question.source` |
| Diagram, graph, circuit | `fig`, built part by part with `show`; one per section |

## 4. Pattern by pattern

Share = part of the 2,395 past-year questions.

| Pattern (share) | Format | What the student does | Usual trap | Cut |
|---|---|---|---|---|
| `multi-step-numerical` (17.1%) | numerical | `sort` Given / To find when a story hides the data; `tiles` or `mcq` on the formula and each step's result; `examine` a copy with a sign or power-of-ten slip; the final value is the student's | a quantity that changes between steps: charge after contact, Q fixed after "disconnected", input power = output ÷ η | arithmetic asks, constants |
| `formula-numerical` (14.9%; half are 1-mark MCQs) | numerical; `mcq` at 1 mark | `estimate` first; `mcq` on unit or sign in Given; `tiles` on the result | conversion in Given (cm, μF, nm, eV to J); numbers where a ratio is enough | a full Given block for 1 mark |
| `standard-derivation-or-proof` (12.4%) | derivation | `pick` on the figure (which face has zero flux, which component cancels); `mcq` for the reasoning line; `order` the step labels; `tiles` for the result | no reasoning line (symmetry, "perpendicular components cancel"); unlabelled figure | history, other methods, special cases |
| `direct-fact` (9.8%) | mcq | one `mcq` with `bet` on the deciding idea | an option true for another radiation or material | extra lines |
| `conceptual-reasoning` (8.8%) | points | the keyword of each ½-mark sentence (`mcq`); `catch` the phrase that sets the puzzle | a formula's name instead of cause then effect; one sentence for two halves | long analogies |
| `definition-or-statement` (6.9%) | points | `mcq` for the condition word; `sort` true and false statements | dropping closed, net, uniform, steady | proofs |
| `situation-application` (5.4%) | case | `catch` the deciding phrase of the passage; one ask per sub-part; `circuit` for house wiring | a sign or direction hidden in the story ("upper plate is positive") | the device's background |
| `misconception-check` (5.4%; nearly all 1 mark) | assertion-reason | two asks at most: `sort` or `lightning` for A and R, `mcq` for the Link | both true, but R is not the reason. The bank has only (A): plan (B), (C), (D) too | any derivation |
| `what-if-prediction` (5.2%) | points; `mcq` at 1 mark | `mcq` with `bet` to predict first; `slider` for one variable; `tiles` for the factor | two changes at once (D doubled, d halved: 4β); what stays constant | numbers where a ratio answers |
| `graph-or-data-interpretation` (5.0%) | case | `pick` on the graph; `mcq` on what slope or intercept means | intercept read as slope; axis units | the set-up |
| `standard-diagram` (4.5%) | diagram | `pick` a part; `tiles` for a label; `mcq` to predict a direction before it is drawn | no arrowheads; unnamed axes; diode the wrong way | theory not asked |
| `compare-or-differentiate` (3.3%) | table, kind compare; `mcq` at 1 mark | `sort` cards into the two columns | rows with no common basis | examples |
| `identify-from-case` (1.1%) | case | `catch` the deciding number, then `mcq` for the name | sign without size (χ = −1 is a superconductor) | |
| `procedure-or-format` (1 question) | points | `order` the steps | | |

`source-analysis` and `opinion-or-evaluation` do not occur in Physics.

## 5. Chapter by chapter

| Chapter | Ideas asked | Usual trap | The board needs | A hook that fits |
|---|---|---|---|---|
| 1 Electric Charges and Fields | Coulomb force, dipole torque, flux, Gauss's law (wire, sheet, shell) | charge at a corner: q/8ε_{0}; nature of the force after contact | Gaussian-surface figure, vectors, fields added region by region | why a car is safe in lightning |
| 2 Electrostatic Potential and Capacitance | energy of charges, dielectric, sharing charge, capacitor networks | "disconnected": Q is fixed, not V | capacitor figure; nested fraction for a slab | a defibrillator: 875 J in 2 ms |
| 3 Current Electricity | drift speed, stretched wire, internal resistance, Kirchhoff, Wheatstone, V–I graphs | same mass means R ∝ l^2; V = ε − Ir | circuit with named junctions, loop equations | headlights dim when the car starts |
| 4 Moving Charges and Magnetism | circular path, Biot–Savart, Ampere, parallel currents, galvanometer | same kinetic energy is not same speed (r ∝ √m); shunt uses I − I_g | 3D figures with ⊙ and ⊗; cross products; integrals | predict which way the beam bends |
| 5 Magnetism and Matter | dia, para, ferro; χ and μ_r; Curie's law | sign and size of χ; uniform or non-uniform field | compare table, data table | sort three samples by χ |
| 6 Electromagnetic Induction | Faraday, Lenz, motional emf, eddy currents, L and M | emf is zero when the plane is ⊥ B (flux is maximum) | figure with direction arrows; flux against time | a magnet falling slowly in a copper pipe |
| 7 Alternating Current | rms and peak, reactance, LCR phasors, resonance, transformer | V_L is not zero at resonance; input = output ÷ η | phasor diagram built arrow by arrow; root of squares | how a radio picks one station |
| 8 Electromagnetic Waves | displacement current, spectrum order and uses, wave equation | (kx + ωt) travels along −x; i_d equals i | spectrum strip; ∮ with vectors | remote, purifier, oven: three radiations at home |
| 9 Ray Optics and Optical Instruments | lens and mirror formula, lens maker, TIR, prism, telescope | sign of u; shift is not apparent depth | scaled ray diagram, signs in Given | a coin in water looks raised |
| 10 Wave Optics | Huygens, fringe width, intensity at a path difference, single slit | path difference → phase → halve before cos^2; narrower slit, wider band | wavefront construction; fringe pattern | dip the whole set-up in water |
| 11 Dual Nature of Radiation and Matter | photoelectric laws, Einstein's equation, V_0–ν graph, de Broglie | intensity changes the current, not K_max; proton λ is shorter by 43, not 1836 | graph from real numbers; hc = 1240 eV nm | a street light that switches itself on |
| 12 Atoms | α-scattering, Bohr radius and energy, spectral series | −1.51 − (−3.4) = 1.89; six lines from n = 4 | energy-level ladder | the four colours of hydrogen |
| 13 Nuclei | radius, mass defect, BE per nucleon curve, fission, fusion | six-decimal subtraction; MeV or J | BE/A graph, nuclide notation | how the Sun burns hydrogen |
| 14 Semiconductor Electronics: Materials, Devices and Simple Circuits | doping, p-n junction, I–V curve, rectifiers | ripple is 100 Hz; 2 diodes (centre tap) or 4 (bridge) | circuit, waveforms, I–V graph | inside a phone charger |

## 6. Figures

Every figure is an inline SVG, 400 wide, built part by part (`figure-guide.md`). A Python script in the lesson folder computes the geometry and checks the physics (a perpendicular by a dot product, a slope from the numbers) before writing it. Model: `lessons/physics/c12-prism-min-deviation-01/fig_prism.py`.

| Kind | Bank examples | How it is made | State |
|---|---|---|---|
| Ray diagram | prism (Ch 9 Q6), lenses | Python: Snell's law and the lens rules, to scale | works (4 lessons) |
| Graph | V_0 against ν (Ch 11 Q5), diode I–V and waveforms (Ch 14 Q6), BE/A (Ch 13 Q6) | Python: points from the equation → one path with class `dr`; axes, names with units, marked points and the slope triangle as separate parts | works; no shared axis helper yet |
| Circuit | Wheatstone bridge (Ch 3 Q6), rectifier (Ch 14 Q6), capacitor bank (Ch 2 Q4) | Python: junctions on a grid, one function per symbol (resistor, cell, capacitor, diode, coil) | slow: no symbol library. The `circuit` block only does up to 4 resistors in series or parallel |
| Field and vector figure | dipole in a field (Ch 1 Q4), Gaussian cylinder, two plates (Ch 1 Q6), phasors (Ch 7 Q6) | Python: arrows to scale; phasor lengths from the real values | works in two dimensions |
| Three-dimensional set-up | loop and axial point (Ch 4 Q6), coil in a field (Ch 5 Q6), charge at a cube corner (Ch 1 Q1) | Python projection (a circle becomes an ellipse); ⊙ and ⊗ for out of and into the page | works with care |
| Level and band diagram | hydrogen levels (Ch 12 Q1), band gap | Python: lines at scaled energies, arrows for jumps | works |
| Microscopic sketch | p-n junction (Ch 14 Q4) | Python: a grid of dots and ions, at most 4 rows | works, crowded on a small phone |

**NCERT's printed figures.** `python3 pipeline/tools/ncert.py figures PHY12L <chapter>` lists number, page and caption (chapter 4: Figure 4.9, the loop and its axis; chapter 11: Figure 11.5, V_0 against ν). `fetch` saves one; `svg` prints an `<svg>` holding the picture, to which you add your own `data-p` parts. Check every drawing against the printed figure. Put the printed figure itself on the board only when the drawing cannot be computed.

**What cannot be drawn well yet.**
- An NCERT picture is one bitmap: it cannot be drawn part by part. Only overlays can.
- Curved field lines (dipole, bar magnet) and hysteresis loops: no script yet.
- Circuits with many symbols: slow and easy to get wrong.
- A graph or diagram the **student** draws: no ask exists. A `standard-diagram` lesson can only reveal parts and ask about them.
- Nuclide symbols with stacked mass and atomic numbers.

## 7. Reviewer's list

1. **Unit.** Every Given value and every result has its unit: right case, a space, index form in answer lines.
2. **Sign.** u is negative for a real object; f, v, m and charges carry signs; the nature sentence agrees with the sign of m.
3. **Powers of ten.** Recompute every line in Python. Prefixes (μ, n, p, k, M) are converted in Given.
4. **What stays constant** is named before the working: Q after "disconnected", frequency on refraction, speed in a magnetic field.
5. **Direction.** Every field, force and current result says which way: "towards the left", "attractive", "along −x".
6. **Derivation.** The law is in words, with its condition words. The figure's symbols are those of the equations (is θ at the right angle?). The reasoning line is there. The result is the last line.
7. **Symbol clash.** I (current, moment of inertia), m (mass, magnetic moment, magnification), e (charge, emf), ν against v: one meaning per lesson.
8. **eV and J.** hc = 1240 eV nm only with λ in nm; 1 eV = 1.6 × 10^{−19} J is written where the change is made.
9. **Graph.** Axes are named with units; slope and intercept mean what the board says; the figure's numbers equal the copy's.
10. **No calculator.** Every step can be done by hand or from a table (sin 45° = 0.707). Flag one that cannot.
11. **MCQ and Assertion–Reason.** The answer line has the letter and the option's words. R must be the reason for A, not only true.
12. **Marks.** Each ½ mark has its own line; the marks add up; "any two" means two.
13. **Circuit.** Current direction, battery polarity and diode direction agree with the working.
14. **The trap** is named in one red line where it bites. No wrong final answer is written first.
15. **The bank's doubts** are not copied: i = i_0 sin(ωt + φ) with tan φ = (X_L − X_C)/R (Ch 7 Q6); "0.9 MeV × 236 ≈ 200 MeV" (Ch 13 Q2); microwaves "1 mm to 30 cm" (Ch 8 Q3).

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

What the Physics teacher said, and what it means here:
- "Option A is correct but the teacher said option C." In the Dual Nature case, part (iv) is an MCQ with options (A) to (D); the card showed three re-worded options. **A part that is an MCQ uses the paper's own options, letters and order**, and Sir says "option C, no electrons are emitted".
- "The solution is lengthy and a little boring (common)." Follow the budget; in a derivation Sir writes as he speaks and asks for the step that carries the mark.
- "Tone is not so engaging." Short sentences (16 words at most), one idea each; the voice direction changes with the kind of line.
