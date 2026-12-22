# Analysis · c12-chem-electrochemistry-01

Bank id `chem-ch02-q016` · Chemistry · Chapter 2 Electrochemistry · 4 marks · CBSE Board 2024 (Main), Set 56/4/1, Q.30 (also 56/4/2 Q29, 56/4/3 Q29).

**Verdict on the model answer: correct in every part.** Nothing to stop. Two notes for the writer, neither an error:
- The teachers' key is one line for the whole question. It is split by part here; no word is changed.
- The key gives E°cell "= 1.10 V". On the board the value is written +1.10 V (the subject guide: "plus shown on E°"), because the sign is the point of part (c).

## 1. Pattern and format

- **Pattern:** `source-analysis` (a passage, then sub-parts: the 4-mark case-based question of Section D).
- **Format:** `case`: each sub-part has its label, then its lines or points. Part (c) holds one small calculation, written the numerical way inside the case (formula, values, result, conclusion).
- **Why it is competency-based:** the passage describes the Zn–Cu cell in words only. The student must (1) see that a zinc pot holding copper sulphate is that same cell with the two half-cells touching, (2) decide which electrode potential is the cathode's and which the anode's, and (3) read the sign of E°cell as a verdict on a practical act (storing a solution).

## 2. Answer (the answer of record, the teachers' words)

| Part | Marks | Teachers' key |
|---|---|---|
| (a) | 1 | Allows flow of ions/maintains electrical neutrality. |
| (b) | 1 | When Eext > Ecell. |
| (c) | 2 | E°cell = 1.10 V is positive, so the reaction is spontaneous and CuSO4 cannot be stored in a zinc pot. |
| OR (c) | 2 | (i) 5F (ii) 2F. |

Total 4: (a) + (b) + one of the two (c). The marks per part are the paper's own, printed beside the parts: (1), (1), (2), and (2) for the OR (`data/pyq-bank/out/chemistry.json`, `chemistry-ch02-q128`, "Answer: 1 + 1 + 2").

## 3. The copy, line by line

Board blocks, in the teachers' order. Formulas with the player's markup (the teachers' file types them flat).

**(a) 1 mark**

```
point (a)   The salt bridge allows the **flow of ions** between the two solutions. This completes the circuit
            and maintains the **electrical neutrality** of the solutions.                                  [1]
```

Either idea earns the mark in the marking scheme (the "/" in the key); a full-marks copy writes both, in one or two lines.

**(b) 1 mark**

```
point (b)   When an external opposite potential greater than the cell potential is applied
            (**E_{ext} > E_{cell}**). The cell reaction is reversed.                                        [1]
```

**(c) 2 marks**

```
write       E°_{cell} = E°_{cathode} − E°_{anode}
write in    = 0.34 V − (−0.76 V)
write in    = +1.10 V                                                                                     [1]
point       E°_{cell} is positive, so the reaction is spontaneous :
            Zn(s) + Cu^{2+}(aq) → Zn^{2+}(aq) + Cu(s).
            ∴ Copper sulphate solution cannot be stored in a zinc pot.                                     [1]
```

The split inside (c) (1 for the value of E°cell, 1 for the reasoned conclusion) follows the question's own wording, "Explain with the help of the value of E°cell": the paper prints only (2) for the part.

**OR (c) 2 marks** (an alternative to (c); never added to the total)

```
heading     (i)
write       MnO_4^{−} + 8H^{+} + 5e^{−} → Mn^{2+} + 4H_2O
write green ∴ Charge required = 5 F                                                                        [1]
heading     (ii)
write       2H_2O → O_2 + 4H^{+} + 4e^{−}
write sm    2 mol H_2O → 4 mol e^{−} ; 1 mol H_2O → 2 mol e^{−}
write green ∴ Charge required = 2 F                                                                        [1]
```

## 4. Concepts

1. **A galvanic cell and its parts** (NCERT 2.1, 2.2, Fig. 2.1): oxidation at the anode (Zn, negative), reduction at the cathode (Cu, positive); electrons go through the wire from the zinc to the copper electrode; the two electrolytes are connected internally through the salt bridge, through which ions move.
2. **E°cell = E°cathode − E°anode**, both as reduction potentials (NCERT 2.2). A positive E°cell means Δ_rG° = −nFE°cell is negative: the reaction is spontaneous (NCERT 2.3.2).
3. **An opposing external potential** (NCERT 2.1, Fig. 2.2): below 1.1 V the cell still works as a galvanic cell; at 1.1 V the reaction stops and no current flows; above it the reaction runs in the opposite direction and the cell functions as an electrolytic cell.
4. For the OR: **1 F is the charge of 1 mol of electrons** (NCERT 2.5.1); count the electrons in the half-reaction for 1 mol of the species named.

Already known to the student: oxidation number, reduction potential, the Daniell cell from Class 11 (Redox Reactions).

## 5. The trap

"Explain with the help of **the value of E° cell**" with "(E° Zn2+ / Zn = **– 0.76 V**)".
The anode's value is negative and it is subtracted: 0.34 − (−0.76). A student who drops the bracket writes 0.34 − 0.76 = −0.42 V and concludes the opposite ("non-spontaneous, so it can be stored"): both marks of (c) are lost on one sign.

Two smaller traps:
- (a) "function of a salt bridge": **ions** move through it, never electrons.
- (b) "When": **greater than**, not equal. At E_ext = E_cell the reaction only stops.
- OR (c)(ii) "**1 mol of H2O**": the half-reaction is written for 2 mol of water (4 electrons), so the answer is 2 F, not 4 F.

## 6. Real mistakes (these become the wrong options)

| # | The mistake | What it produces |
|---|---|---|
| 1 | Drops the bracket: 0.34 − 0.76 | E°cell = −0.42 V, "can be stored" |
| 2 | Anode and cathode swapped: −0.76 − 0.34 | E°cell = −1.10 V, "can be stored" |
| 3 | Right value, wrong reading: "+1.10 V is positive, so it is feasible to store" | "+1.10 V, can be stored" |
| 4 | Writes only "No" with no value of E°cell | 1 of 2 marks at most |
| 5 | (a): "the salt bridge allows the flow of electrons" | 0 for (a) |
| 6 | (b): "when E_ext = E_cell" (the two balance), or "when any external voltage is applied" | 0 for (b) |
| 7 | Opening decision: copper taken as the anode because it "is the positive one" | mistake 2 follows |
| 8 | OR (i): 7 F (the oxidation number) or 2 F (the charge of Mn2+) | 0 for (i) |
| 9 | OR (ii): 4 F (per mole of O2) | 0 for (ii) |

## 7. Where marks are won or lost: the steps the marking scheme rewards

These are the only candidates for asks (rules version 2, R7).

| Step | Marks | Who | Why |
|---|---|---|---|
| Which electrode is oxidised (anode = Zn), from the two E° values | the base of (c): its sign | student, on the cell figure | it decides which value is subtracted; mistakes 2 and 7 |
| (a) what moves through the salt bridge, and what moves through the wire | 1 | student | mistake 5 is the usual way to lose this mark |
| (b) the sign between E_ext and E_cell | 1 | student | mistake 6 |
| (c) the value of E°cell and the verdict | 2 | student (the final answer) | mistakes 1, 2, 3 are the three wrong options |
| (c) writing the substitution with the bracket | part of the 2 | Sir writes it, with the reason beside it | routine once the anode is decided |
| OR (i) the number of electrons | 1 | student | mistake 8 |
| OR (ii) per mole of water | 1 | student | mistake 9 |

Budget for 4 marks (R6): at most 210 s of voice on the main path, 3 or 4 asks, the first within 20 s. The OR alternative is not on the main path.

## 8. Figures and tables

All computed in Python (`fig_cell.py`), in the board's style, in colour. Not NCERT's printed picture: its labels would give away the direction of electron flow and the names anode and cathode before the first ask.

| Figure | Shows | Hidden until |
|---|---|---|
| `cell` (opening) | Zn rod in ZnSO4(aq), Cu rod in blue CuSO4(aq), wire through a voltmeter, salt bridge; the two E° values under the beakers | the electron-flow arrow (Zn → Cu) and the labels "anode (−)", "cathode (+)": after the first ask |
| `cell_a` (part a) | the working cell with its electron flow; "+" building up round the zinc rod, "−" round the copper rod | the ion arrows in the salt bridge (anions towards the anode side, cations towards the cathode side): after the ask |
| `cell_b` (part b) | the same cell with an opposing source E_ext in place of the voltmeter; electrons still Zn → Cu | the reversed flow (Cu → Zn): after the ask |
| `pot` (part c) | a zinc pot holding blue copper sulphate solution | Zn2+ leaving the wall and the copper deposit: after the ask |

Colours, the same in every figure: zinc and everything of the anode side blue-grey (1), copper and the cathode side orange (2), electrons crimson flow (4), salt bridge and its ions purple (5), the external source green (3). CuSO4 solution is its real blue; ZnSO4 solution is colourless (drawn as very pale water).

Facts the figure must keep: electrons leave the zinc rod and enter the copper rod; anode on the left (NCERT's convention); the salt bridge dips into both solutions; no label says "anode", "cathode", "oxidation" or shows an arrow before the first ask.

No table is needed.

## 9. Checks

```
E°cell = E°cathode − E°anode = 0.34 − ( -0.76 ) = 1.10 V
slip 1 (bracket dropped): 0.34 − 0.76 = -0.42 V
slip 2 (reversed): −0.76 − 0.34 = -1.10 V
slip 3 (magnitudes): 0.76 − 0.34 = 0.42 V
ΔrG° = −nFE°cell = -212271.40 J mol−1 = -212.27 kJ mol−1 (negative: spontaneous)
Zn + Cu2+ -> Zn2+ + Cu | atoms {'Zn': 1, 'Cu': 1} = {'Zn': 1, 'Cu': 1} | charge 2 = 2 | balanced: True
anode Zn -> Zn2+ + 2e- | atoms {'Zn': 1} = {'Zn': 1} | charge 0 = 0 | balanced: True
cathode Cu2+ + 2e- -> Cu | atoms {'Cu': 1} = {'Cu': 1} | charge 0 = 0 | balanced: True
MnO4- + 8H+ + 5e- -> Mn2+ + 4H2O | atoms {'Mn': 1, 'O': 4, 'H': 8} = {'Mn': 1, 'H': 8, 'O': 4} | charge 2 = 2 | balanced: True
2H2O -> O2 + 4H+ + 4e- | atoms {'H': 4, 'O': 2} = {'O': 2, 'H': 4} | charge 0 = 0 | balanced: True
Mn in MnO4−: x = 7 ; change to +2 = 5 electrons per Mn → 5 F per mol
H2O → O2: 4 e− per 2 mol H2O → 2 F per mol H2O ; per mol O2 it would be 4 F (the trap)
passage check: 1 F discharges 1/2 mol of a divalent ion (Cu2+ + 2e− → Cu)
```

(Python, `decimal` and `fractions`; the code computes each line from 0.34, −0.76, n = 2, F = 96487 C mol−1 and the species' atoms and charges.)

Facts against NCERT Class 12 Chemistry, Unit 2 (`python3 pipeline/tools/ncert.py text CHE12L 2 --grep …`):

| Fact in the answer | NCERT's words |
|---|---|
| The cell of the passage | "Daniell cell having electrodes of zinc and copper dipping in the solutions of their respective salts" (Fig. 2.1); "has an electrical potential equal to 1.1 V when concentration of Zn²⁺ and Cu²⁺ ions is unity" |
| Salt bridge | "The electrolytes of the two half-cells are connected internally through a salt bridge" (2.2) |
| Anode and cathode, electron flow | "the half-cell in which oxidation takes place is called anode and it has a negative potential with respect to the solution. The other half-cell in which reduction takes place is called cathode … the electrons flow from negative electrode to positive electrode"; "The reduction half reaction occurs on the copper electrode while the oxidation half reaction occurs on the zinc electrode" |
| (b) | "If an external opposite potential is applied in the galvanic cell and increased slowly, we find that the reaction continues to take place till the opposing voltage reaches the value 1.1 V when, the reaction stops altogether and no current flows through the cell. Any further increase in the external potential again starts the reaction but in the opposite direction. It now functions as an electrolytic cell" (2.1, Fig. 2.2) |
| E°cell | "The cell potential is the difference between the electrode potentials (reduction potentials) of the cathode and anode" (2.2) |
| Spontaneity | "ΔᵣG° = –nFE°(cell)"; for this very cell NCERT works out ΔᵣG° = −212.27 kJ mol⁻¹ (2.3.2) |
| (c) as a question | Intext Question 2.2: "Can you store copper sulphate solutions in a zinc pot?" |
| OR | "the charge on one mole of electrons … This quantity of electricity is called Faraday and is represented by the symbol F"; "one mole of Mg²⁺ and Al³⁺ require 2 mol of electrons (2F) and 3 mol of electrons (3F) respectively" (2.5.1) |

The past-year bank's worked solution of the same paper (`chemistry-ch02-q128`, verified by the SMEs) agrees line for line with the teachers' key, including "Eext > Ecell" and 5 F, 2 F.

## 10. The book's wording of each term (R11), and words a student may not know

| Term | The book's words | Used in the lesson as |
|---|---|---|
| Salt bridge | connects "the electrolytes of the two half-cells … internally" | "joins the two solutions" (the passage's own words), then its function |
| Anode / cathode | "the half-cell in which oxidation takes place is called anode … reduction takes place is called cathode" | named the moment the student finds the rod that loses electrons |
| Cell potential, emf | "the difference between the electrode potentials (reduction potentials) of the cathode and anode"; the passage: "electromotive force" | E°_{cell} = E°_{cathode} − E°_{anode} |
| Electrolytic cell | "a device for using electrical energy to carry non-spontaneous chemical reactions" | Sir's line after the reversed flow is seen |
| External opposite potential | "an external opposite potential is applied" | E_{ext}, "an external opposite potential" in the written point |
| Faraday (F) | "the charge on one mole of electrons" | "1 F = charge of 1 mol of electrons" |

Word cards: electromotive force (emf), salt bridge, spontaneous, faraday.

## The paper's options (R3)

No part of this question is an MCQ or an Assertion and Reason: there are no printed options to carry over.
