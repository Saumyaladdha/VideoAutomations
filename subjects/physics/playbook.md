# Physics: playbook

## 1. The source

I read 100% of the bank (14 chapters, 84 questions, every solution) and re-did every calculation.

**What it holds.** CBSE Class 12 Physics, all 14 syllabus chapters. Each chapter has the same six questions: Q1 MCQ (1 mark), Q2 Assertion–Reason (1), Q3 short answer (2), Q4 short answer (3), Q5 case-based, a passage with four MCQs (4), Q6 long answer (5).

**Missing or broken.**
- **No figures.** Twelve answers need one: Ch1 Q6, Ch2 Q4, Ch3 Q6, Ch4 Q6, Ch5 Q6, Ch7 Q6, Ch8 Q6, Ch9 Q6, Ch10 Q6, Ch13 Q6, Ch14 Q4, Ch14 Q6. Ch13 Q6 and Ch14 Q6 have empty slots: "Graph: [1]", "Circuit: [1]", "Waveforms: [1]".
- **Formulas are flattened.** Fraction bars, powers and Greek letters are lost. "T=10 s" means π/10 s (Ch5 Q6). "∮Bdl=0i" means μ₀i, but "∮Bdl=0" two lines later really is zero (Ch8 Q6). Rebuild every formula; never copy it.
- **Assertion–Reason options are never printed**, and all 14 answers are (A).

**Errors and doubts in the answers.** No arithmetic error found. A teacher should check:
- Ch7 Q6(a): current is i = i₀ sin(ωt + φ), yet tan φ = (X_L − X_C)/R. The signs disagree.
- Ch13 Q2: "0.9 MeV × 236 ≈ 200 MeV". The product is 212.
- Ch8 Q3: microwaves are "1 mm to 30 cm" (NCERT: 1 mm to 0.1 m).
- Ch5 Q6: I is current in (a), moment of inertia in (b).
- Ch2 Q4 and Ch14 Q4(a) ask a drawing; Ch12 Q3(b) asks a colour. No mark is shown for these.

## 2. How a full-marks answer is written

| Type | Marks | Layout the teachers use | Lines |
|---|---|---|---|
| MCQ | 1 | Working shown: idea → formula → result → **Answer: (C)** [1] | 3–8 |
| Assertion–Reason | 1 | **Check A** → **Check R** → **Link** → **Answer** [1] (Ch1 Q2) | 3 |
| Short | 2 | **Given** → **Formula used** → named step → substitute → simplify → result with unit. "Why" parts: two sentences, ½ each | 5–13 |
| Short | 3 | Given once, then (a)(b)(c): formula, 2–3 lines, result [1] | 8–15 |
| Case-based | 4 | Each part: short working, then **Answer: (B)** [1] | 1–4 per part |
| Long | 5 | (a) bold step labels, ½ or 1 per step; (b) as a numerical | 20–25 |

In every answer the mark sits on the **last line of a step**, on the right. Given and Formula used rarely carry marks. One operation per line. The last line has the unit and, where asked, the nature.

**Real 2-mark answer (Ch1 Q3), formulas rebuilt:**

```
Given:
q₁ = +8 μC = 8 × 10⁻⁶ C
q₂ = −2 μC = −2 × 10⁻⁶ C
r = 30 cm = 0.3 m
Formula used (Coulomb's law):
F = (1/4πε₀) |q₁q₂| / r²,  1/4πε₀ = 9 × 10⁹ N m² C⁻²
Force before contact:
F₁ = 9×10⁹ × 8×10⁻⁶ × 2×10⁻⁶ / (0.3)²
F₁ = 0.144 / 0.09
F₁ = 1.6 N (attractive)                                  [½]
Charge after contact: identical spheres share the total charge equally.
q′ = (q₁ + q₂)/2 = (8 + (−2))/2
q′ = +3 μC on each sphere                                [½]
Force after contact:
F₂ = 9×10⁹ × (3×10⁻⁶)² / (0.3)²
F₂ = 0.081 / 0.09
F₂ = 0.9 N (repulsive)                                   [½]
Conclusion: The force decreases from 1.6 N to 0.9 N (F₂ : F₁ = 9 : 16), and it changes
from attractive to repulsive because both spheres now carry positive charge.   [½]
```

**Real derivation, the 3-mark part of a long answer (Ch1 Q6a):**

```
Gauss's law: The total electric flux through any closed surface is equal to 1/ε₀ times
the net charge enclosed by that surface.                 [½]
∮E·dA = q_enc/ε₀
Gaussian surface: Take a cylinder of cross-section area A, with its axis perpendicular
to the sheet and extending equally on both sides of it.  [½]
Flux through the cylinder: By symmetry, E is perpendicular to the sheet and points away
from it on both sides.
Curved surface: E ⊥ dA, so its flux is zero.
Each flat face: E ∥ dA, so the flux through each is EA.
Φ = EA + EA + 0 = 2EA                                    [1]
Charge enclosed: q_enc = σA
Apply Gauss's law: 2EA = σA/ε₀                           [½]
E = σ/2ε₀                                                [½]
```

## 3. Formatting: how the answer must look

| Thing | Rule, with a bank example |
|---|---|
| Fractions | Stacked: V/V_max = 1000/250 (Ch2 Q4) |
| Powers | 8 × 10⁻⁶; (x² + R²)^{3/2} (Ch4 Q6) |
| Subscripts, primes | q₁, V_rms, X_L, δ_m; q′, β′ |
| Units | Space before the unit. Answers use index form: N C⁻¹, m s⁻¹. Convert in Given: "30 cm = 0.3 m" |
| Signs | Always written: +8 μC, u = −90 cm, v = +180 cm, m = −2 |
| Symbols | Greek letters (ε₀ μ₀ τ θ φ λ ν ω χ σ Δ), √, ∝, ≈, ⊥, ∥ |
| Arrows | ⇒ between two forms of an equation ("I₁P − I₂R = 0 ⇒ I₁P = I₂R"); → for jumps (4→2) and reactions |
| Headings, keywords | Bold labels (Given, Formula used, Conclusion) and bold keywords (**diamagnetic**). The bank never underlines: should students? |
| Mark tags | [½], [1], [½ + ½], right-aligned |

**A plain text line cannot show these. Each needs a special board block:**
- a fraction inside a fraction, or a root over one: C = ε₀A/(d − t + t/K) (Ch2 Q6);
- ∮E·dA, F = q(v × B), nuclides such as ²₁H + ²₁H → ³₂He + n (Ch13 Q6);
- two-column tables: loss / how to reduce it (Ch7 Q4c), the χ table (Ch5 Q5);
- every diagram and graph listed in section 1;
- result lines over 40 characters: "N = 24 capacitors: 6 parallel rows of 4 in series" (Ch2 Q4).

## 4. Length by marks

The bank gives lines, not minutes. Times follow the pipeline's exam-first rule.

| Marks | Type | Lesson length | Lines on the copy | Asks |
|---|---|---|---|---|
| 1 | MCQ | 40–100 s | 3–6 + answer | 1 |
| 1 | Assertion–Reason | 40–100 s | 3 checks + answer | 1–2 |
| 2 | Short | 1½–2¾ min | 6–8 after the Given block | 2 |
| 3 | Short | 2¾–4¼ min | 10–14 | 3 |
| 4 | Case-based | 3½–5¼ min | 8–12 | 4, one per part |
| 5 | Long | 5–7¼ min | 15–20 | 4–5 |

The bank's own answers run longer (2 marks: up to 13 lines; 5 marks: up to 25). Keep every mark-carrying line.

## 5. Where the student should answer

| Type | The student does | Sir writes | Never ask |
|---|---|---|---|
| MCQ | the deciding idea, then the option | the algebra | the option with no working |
| Assertion–Reason | A true? R true? Does R explain A? | the reason sentences | only the letter |
| Numericals | formula; sign or unit in Given; final value with unit and nature | substitution, simplifying | arithmetic (0.144 ÷ 0.09), constants |
| "Explain why" parts | the key idea of each ½-mark sentence | the sentence | wording by heart |
| Case-based | one decision per part | the working | facts printed in the passage |
| Derivations | the surface or loop, the reasoning line, the final result | law statements, diagram, algebra | a law word for word |

**Traps the bank's answers point to** (more in section 8):

| Trap | Question |
|---|---|
| Charge at a corner: flux is q/8ε₀, not q/6ε₀ | Ch1 Q1 |
| "Disconnected": Q is fixed, not V | Ch2 Q1 |
| Same kinetic energy is not same speed: r ∝ √m | Ch4 Q1 |
| Input power = output ÷ 0.9, not × 0.9 | Ch7 Q4 |
| (kx + ωt) travels along −x | Ch8 Q6 |
| Coin rises 3 cm; 9 cm is the apparent depth | Ch9 Q1 |
| Path difference λ/3 → phase 2π/3 → halve before cos² | Ch10 Q3 |
| Intensity changes the current, not K_max | Ch11 Q1 |

## 6. Which interactions fit

| Type | Interactions that fit | Why |
|---|---|---|
| MCQ | confidence bet; guess first on a number line (Ch9 Q1) | the wrong options are the traps |
| Assertion–Reason | true/false round for A and R; multiple choice for the Link | three decisions, like the three checks |
| Numericals | sort cards (Given / To find); tap words ("disconnected"); value tiles; examiner on a copy with a sign slip | marks sit on formula, sign and final value |
| Case-based | tap words in the passage; value tiles; resistor circuit (Ch3 Q5) | data hides in a story |
| Derivations | put exam lines in order; tap a figure part (curved surface, Ch1 Q6); slider (coil angle, Ch6 Q5); prism aim (Ch9 Q6) | the order of steps is the answer |

## 7. New tools worth building

| Tool | The student does | It shows | Bank questions | Size |
|---|---|---|---|---|
| Powers-of-ten strip | sets the number and the power of ten separately | the powers adding up | Ch1 Q3, Ch2 Q5, Ch3 Q3, Ch13 Q4 | small |
| Arrow adder | sets each arrow's direction and length | the live resultant: fields by region, forces, phasors | Ch1 Q5, Ch1 Q6b, Ch4 Q5, Ch7 Q6 | medium |
| Energy-level ladder | taps two levels to make a jump | ΔE, wavelength, colour, series | Ch12 Q1, Q3, Q5, Q6 | medium |
| Graph and diagram builder | places labelled points or parts on a blank frame | the exam drawing, with marks | Ch13 Q6, Ch14 Q4, Ch14 Q6 | large |

## 8. Chapter by chapter

| Chapter | Main topics in the bank | Usual trap | What makes its lessons different |
|---|---|---|---|
| 1 Electric Charges and Fields | flux, Coulomb force, dipole, Gauss sheet | nature of force after contact (Q3) | symmetry first: count the 8 cubes |
| 2 Potential and Capacitance | dielectric, sharing charge, capacitor bank | Q fixed or V fixed (Q1) | "what stays constant" comes first |
| 3 Current Electricity | drift speed, internal resistance, Wheatstone | same mass: R ∝ l² (Q1) | home devices: car battery, fuse |
| 4 Moving Charges and Magnetism | circular path, parallel wires, galvanometer | shunt uses I − I_g (Q4) | predict the bend before any number |
| 5 Magnetism and Matter | Curie's law, χ classes, coil torque | sign and size of χ (Q3, Q5) | sort the samples first |
| 6 Electromagnetic Induction | eddy currents, motional emf, inductance | emf zero when the plane ⊥ B (Q5) | "oppose the cause" prediction |
| 7 Alternating Current | resonance, rms, transformer, LCR | V_L not zero at resonance (Q1) | build phasors one by one |
| 8 Electromagnetic Waves | spectrum, displacement current, wave equation | i_d equals i in the gap (Q4) | read the equation: tap k, ω, E₀ |
| 9 Ray Optics | apparent depth, lenses, telescope, prism | sign of u (Q4) | sign convention is line one |
| 10 Wave Optics | double slit, single slit, Huygens | narrower slit, wider band (Q2) | "what changes, by what factor" |
| 11 Dual Nature | photoelectric laws, de Broglie | proton λ shorter by 43, not 1836 (Q3) | eV shortcut: hc = 1240 eV nm |
| 12 Atoms | spectral lines, Bohr model | −1.51 − (−3.4) = 1.89 (Q3) | the ladder is the board |
| 13 Nuclei | radius, binding energy, fission, fusion | six-decimal subtraction (Q3, Q6) | column arithmetic, like a ledger |
| 14 Semiconductors | doping, junction, rectifier | ripple 100 Hz; 2 diodes or 4 (Q5) | the drawing is the answer |

**Angles for topics with many past-year questions:**
- **Gauss's law:** pick the surface (Ch1 Q6a) · count by symmetry (Ch1 Q1) · add sheets region by region (Ch1 Q6b).
- **Capacitors:** what stays constant (Ch2 Q1) · energy before and after (Ch2 Q3) · design a bank (Ch2 Q4).
- **Photoelectric effect:** predict the change (Ch11 Q1) · eV numerical (Ch11 Q4) · two readings give h (Ch11 Q6b).

## 9. Open questions for the teacher

- Can we get the original file, with figures and typeset formulas?
- All 14 Assertion–Reason answers are (A). Do you want (B), (C), (D) cases too?
- Case-based questions here are four MCQs. Board papers use 1 + 1 + 2 with a choice. Which do we follow?
- For a 1-mark MCQ, must the student write the working, or only the option?
- Do Given and Formula used earn marks? Ch3 Q3 gives the formula ½; most give none.
- How many marks go to a drawing when it is asked (Ch2 Q4, Ch14 Q4a)?
