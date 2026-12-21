# Analysis · c12-chem-solutions-01

Chemistry · Class 12 · Chapter 1 Solutions · 5 marks (1 + 2 + 2) · Long answer in three parts · teachers' bank Q5 (pages 4 and 5).

## At the top: what the check of the teachers' answer found

**No error of chemistry and no wrong number.** The reason in (i), the ion count, both formulas, every value (1.333 × 10^{−4} mol, 6.67 × 10^{−5} mol L^{−1}, 4.89 × 10^{−3} atm, 256 g mol^{−1}, x = 8, S_8) and the marks (1 + ½ + ½ + 1 + ½ + ½ + 1 = 5) are correct. `question.json` matches the page images p004 and p005 line for line. The question is clear and inside the syllabus (NCERT Sections 1.6.3, 1.6.4 and 1.7). The lesson can go ahead.

Seven small things in the bank's typing are **not** copied as they stand. None changes an answer or a mark. Each is reported here so that nothing is changed silently.

| # | Bank's line | What is different on the board | Why |
|---|---|---|---|
| 1 | `n = 2.32 × 10^{−2} / 174 = 1.333 × 10^{−4} mol ; C = 1.333 × 10^{−4} / 2 = 6.67 × 10^{−5} mol L^{−1}` [½] | Two lines, one for n and one for C. The ½ sits on the C line (the bank prints it at the end of the pair). | Guide §2: one operation per line. The bank's line is 85 characters. |
| 2 | The same line rounds n and C before the last step. | Kept exactly as the bank has it. | Guide §3 says "round only on the last line", but here it changes nothing: unrounded π = 4.8872 × 10^{−3} atm, the bank's line gives 4.8896 × 10^{−3} atm, both are 4.89 × 10^{−3} atm. |
| 3 | `π = 3 × 6.67 × 10^{−5} × 0.082 × 298 = 4.89 × 10^{−3} atm` | The value goes on an indented second line. | 51 characters by the validator's count; the limit is 44. |
| 4 | `∴ Osmotic pressure of the solution = 4.89 × 10^{−3} atm` [1] | Same words, written with `wrap` (or broken after "solution"). | 52 characters. |
| 5 | `π = i (w / M) (1 / V) R T` and `M_2 = (Kf × w_2 × 1000) / (ΔTf × w_1)` | Stacked fractions; `K_f`, `ΔT_f` with subscripts. | Guide §3: the bank's "(a) / (b)" is typing. |
| 6 | Given of (iii) has no "atomic mass of S = 32 g mol^{−1}", though the question gives it and the line `For S_x : 32 × x = 256` uses it. | Given kept as the bank and the guide's §2 example have it. The 32 is underlined on the question card when Sir reaches the `For S_x` line. | Not an error: an observation. If the planner adds it as a fifth item of the Given, no mark changes; say so in `plan.md`. |
| 7 | Symbol `π` (small) for osmotic pressure. | Kept. | NCERT prints the capital `Π`; the bank and the board papers' answers print `π`. Sir says "osmotic pressure, pi"; it must never be read as 3.14. |

## 1. Pattern and format

- **Pattern:** `multi-step-numerical` (Application group). Four of the five marks are two numericals whose answers need linked steps, each with its own decision: (ii) count the ions → moles → molarity → kelvin → π; (iii) molar mass → number of atoms → formula. This agrees with `question.json`. Part (i) alone is `conceptual-reasoning`: one reason, one mark.
- **Format:** `numerical`. Guide §2, "Long answer, 5 marks (Ch 1 Q5: 1 + 2 + 2)": a `heading` per part; part (i) is one `point` [1]; parts (ii) and (iii) each open with their own `given`, then "Formula :", values put in, and a green ∴ line. The profile allows a mark on a `point` in this format.
- **What is competency-based here, said plainly.** The question is close to the textbook. Part (i) is NCERT's own sentence (Section 1.7). Part (ii) is the standard osmotic pressure calculation for K_2SO_4 (NCERT's own example of i close to 3); part (iii) uses NCERT's formula M_2 = K_f × w_2 × 1000 / (ΔT_f × w_1) as it is printed. The competency is one idea used three times, in three directions: **count the particles before touching the formula.**
  - (i) two molecules become one particle, so i ≈ 0.5;
  - (ii) one formula unit becomes three ions, so i = 3;
  - (iii) the count runs backwards: from the measured ΔT_f the student finds the mass of one mole of particles, and from it how many atoms make one particle (x = 8).
  The unfamiliar part is (iii): the unknown is not a number with a unit but the formula of an element. A student who has only practised "find M_2" stops one line short.
- The same three ideas come in the past-year bank (`data/pyq-bank/out/chemistry.json`: `chemistry-ch01-q048` complete dimerisation gives i = 0.5; `q146` formula of sulphur S_x from ΔT_f; `q148` osmotic pressure of K_2SO_4). Their answers have the same steps and the same last lines as the teachers' answer here.

## 2. Answer

- **(i)** Ethanoic acid molecules associate in benzene to form dimers through hydrogen bonding, so the number of solute particles is reduced to nearly half. Hence, the van't Hoff factor is close to 0.5.
- **(ii)** Osmotic pressure of the solution = 4.89 × 10^{−3} atm (with i = 3 and T = 298 K).
- **(iii)** M_2 = 256 g mol^{−1}, x = 256/32 = 8. Molecular formula of sulphur = S_8.

## 3. The copy, line by line

The teachers' order, keywords and marks. `[½]` is the item's `mark`; `in` means `"indent": 1`. The number after each line is its width by the validator's count (limit 44; a marked line about 40).

```
 1  heading      (i) van't Hoff factor close to 0.5                                34
 2  point        Ethanoic acid forms dimers in benzene | Its molecules associate through hydrogen bonding, so the number of solute particles is reduced to nearly half. Hence, the van't Hoff factor is close to 0.5.     [1]

 3  heading      (ii) Osmotic pressure of K_2SO_4 solution                         39
 4  given        w = 2.32 × 10^{−2} g · M = 174 g mol^{−1} · V = 2 L · T = 25 °C = 298 K · R = 0.082 L atm K^{−1} mol^{−1}     asked: osmotic pressure, π
 5  write        K_2SO_4 → 2K^{+} + SO_4^{2−}, so i = 3                             29
 6  write        Formula : π = i × {w/M} × {1/V} × RT                     [½]      28
 7  write        n = {2.32 × 10^{−2}/174} = 1.333 × 10^{−4} mol                    38
 8  write        C = {1.333 × 10^{−4}/2} = 6.67 × 10^{−5} mol L^{−1}      [½]      40
 9  write        π = 3 × 6.67 × 10^{−5} × 0.082 × 298                              33
10  write in     = 4.89 × 10^{−3} atm                                              17
11  write green wrap   ∴ Osmotic pressure of the solution = 4.89 × 10^{−3} atm   [1]   52

12  heading      (iii) Molecular formula of sulphur, S_x                           38
13  given        w_2 = 25.6 g · w_1 = 1000 g · ΔT_f = 0.512 K · K_f = 5.12 K kg mol^{−1}     asked: x in S_x
14  write        Formula : M_2 = {K_f × w_2 × 1000/ΔT_f × w_1}            [½]      29
15  write        M_2 = {5.12 × 25.6 × 1000/0.512 × 1000}                           23
16  write in     = 256 g mol^{−1}                                         [½]      13
17  write        For S_x : 32 × x = 256, so x = {256/32} = 8                       37
18  write green  ∴ Molecular formula of sulphur = S_8                     [1]      35
```

Marks: (i) 1 · (ii) ½ + ½ + 1 = 2 · (iii) ½ + ½ + 1 = 2 · total 5. Seven lines carry marks. Eighteen blocks: inside the 15 to 20 lines of a 5-mark copy.

Notes on single lines:

- **Line 1, 3, 12 (headings).** The bank prints only "(i)", "(ii)", "(iii)". The words after the label are mine, taken from the question. No heading may give an answer away: not "dimer" or "association" in line 1, not "S_8" in line 12.
- **Line 2.** The bank's one sentence, cut at its keyword: the cause is the `head`, the effect and the "Hence" are the `text` (156 characters; the limit is about 200). Every keyword the examiner looks for is kept: **associate**, **dimers**, **hydrogen bonding**, **number of solute particles reduced to nearly half**, **Hence … close to 0.5**. "Nearly half" and "close to" matter: association is almost, not fully, complete.
- **Line 4.** The bank puts `T = 25 °C = 298 K` inside the Given, so kelvin is fixed before any formula (guide §3). 25 + 273 = 298.
- **Line 5.** The bank gives this line no mark, yet the last mark of part (ii) depends on it. It is written before the formula, as in the bank, and i is **counted** from the equation (guide §7, point 5): 2 + 1 = 3 ions. Atoms and charge balance: K 2, S 1, O 4; 0 = 2(+1) + (−2).
- **Line 6.** The bank's order of factors is kept: i, then w/M (moles), then 1/V, then RT. This is NCERT's Π = i n_2 R T / V.
- **Lines 7 and 8.** One division each. Line 8 is exactly 40 wide with its mark; if it looks tight at 360 px, move `= 6.67 × 10^{−5} mol L^{−1}` to an indented line and keep the ½ there.
- **Lines 9 to 11.** The bank states the value twice: once as the end of the working (line 10), once as the ∴ sentence with the mark (line 11). Keep both. Line 11 is one sentence of 52 characters: use `wrap`, or write `∴ Osmotic pressure of the solution` (34) and put `= 4.89 × 10^{−3} atm` on an indented green line that carries the [1].
- **Lines 13 to 18** are the guide's own example for this question (§2), unchanged.
- **Line 16.** 256 g mol^{−1} earns only ½. The last mark is on line 18.
- **Line 17.** 32 is the atomic mass given in the question. The line has no mark in the bank, but without it line 18 is a guess.

## 4. Concepts

1. **The van't Hoff factor i counts particles.** i = (moles of particles after association or dissociation) / (moles before). Association gives i < 1; dissociation gives i > 1. Every colligative formula carries it: Π = i C R T, ΔT_f = i K_f m (NCERT Section 1.7).
2. **A colligative property measures moles of particles, so it gives a molar mass.** From ΔT_f the student gets M_2, the mass of one mole of dissolved particles. For an element, M_2 ÷ atomic mass = number of atoms in one particle.

The student must already know: molarity C = n/V and n = w/M; T(K) = t(°C) + 273; molality needs the solvent in kg, which is where the 1000 in the formula comes from; how an ionic formula splits into ions; that a hydrogen bond can join two –COOH groups.

## 5. The trap

There is one trap per part. The lesson's main trap is the third (the guide names it for this pattern: "stopping early: 256 and not S_8").

- **(iii) "Calculate the molecular formula of sulphur (S_x)."** The formula on the board gives M_2 = 256 g mol^{−1}, which looks like a final answer with a unit. It is not what is asked. Two more lines are needed: x = 256/32 = 8, and "∴ Molecular formula of sulphur = S_8". Stopping at 256 loses the last mark. To be named at the To find step: "molar mass nahi, formula poocha hai".
- **(ii) "assuming that K_2SO_4 is completely dissociated".** These words mean i = 3. A student who writes π = CRT gets one-third of the answer. Two smaller ones sit in the same sentence: "at 25 °C" (298 K goes into the formula) and "in 2 L of solution" (the moles must be divided by 2).
- **(i) "close to 0.5".** 0.5 is less than 1, so the particles have become fewer. The answer must say association into dimers. "Dissociation" or "weak acid" gives a factor above 1 and contradicts the question.

## 6. Real mistakes

Every value below is computed in section 9.

**Part (i)**

| # | What the student writes | Why it is wrong |
|---|---|---|
| 1 | "Ethanoic acid is a weak acid, so it dissociates only partly (about 50%) in benzene." | Dissociation makes more particles: 50% dissociation gives i = 1.5, complete gives 2. Never below 1. |
| 2 | "Ethanoic acid associates in benzene." (stops there) | The cause is half-said: no "dimers", no "hydrogen bonding", no "number of particles is halved". The bank's point has all three and a "Hence". |
| 3 | "Ethanoic acid forms hydrogen bonds with benzene." | The hydrogen bonds are between two ethanoic acid molecules. Benzene only allows it (a solvent of low dielectric constant, NCERT). |
| 4 | "Its molar mass becomes half, so i is 0.5." | Reversed: the observed molar mass doubles (120 g mol^{−1} for 60 g mol^{−1}); i = normal / observed = 60/120 = 0.5. |

**Part (ii)** (right answer 4.89 × 10^{−3} atm)

| # | Mistake | Wrong answer |
|---|---|---|
| 5 | i left out (π = CRT), "completely dissociated" not used | 1.63 × 10^{−3} atm |
| 6 | i = 2: "two kinds of ion, K^{+} and SO_4^{2−}" | 3.26 × 10^{−3} atm |
| 7 | i = 7: atoms counted (2 K + 1 S + 4 O), SO_4^{2−} broken up | 1.14 × 10^{−2} atm |
| 8 | T = 25 put in the formula | 4.10 × 10^{−4} atm |
| 9 | Moles not divided by the volume (n used as C) | 9.77 × 10^{−3} atm |
| 10 | The habit "× 1000 / V" with V = 2 (meant for mL) | 4.89 atm |

**Part (iii)** (right answer S_8)

| # | Mistake | Wrong answer |
|---|---|---|
| 11 | Stops at the molar mass | "256 g mol^{−1}", no formula: the last mark is lost |
| 12 | Divides by 16, the atomic number of sulphur | x = 16, "S_{16}" |
| 13 | Leaves out the 1000 while w_1 is in grams | M_2 = 0.256 g mol^{−1}, x = 0.008 |
| 14 | Writes w_1 = 1 kg and still multiplies by 1000 | M_2 = 256000 g mol^{−1}, x = 8000 |
| 15 | Adds 273 to "0.512 K" (a difference needs no conversion) | M_2 = 0.479 g mol^{−1} |
| 16 | Writes "x = 8" or "8 S" and no formula | the ∴ line with S_8 is the marked line |

A caution for whoever writes options for (iii): w_1 is exactly 1000 g, so the two thousands cancel. A student who forgets both the 1000 and w_1 still lands on 256 by luck. Do not build an ask on that arithmetic; build it on the step after 256.

## 7. Where marks are won or lost

| Copy line | Marks | Decision | Who writes it |
|---|---|---|---|
| 2 · the reason | 1 | Is 0.5 more or fewer particles? Then the cause: dimers through hydrogen bonding. | **Student.** Ask on the cause word before the point is written. Wrong options: mistakes 1, 3, 4. |
| 5 and 6 · i and the formula | ½ (and the last 1 hangs on it) | How many particles from one K_2SO_4? This is the linking step the guide names. | **Student.** Ask before line 5 appears: 1, 2, 3 or 7 (mistakes 5, 6, 7). Line 5 is then written as the proof. |
| 7 to 10 · n, C, π | ½ | None: division and a product that need a calculator. | Sir writes all of it, one operation per line (guide §4: "long arithmetic: Sir writes it"). |
| 11 · ∴ osmotic pressure | 1 | The value cannot be done in the head, but the set-up can be judged: 298 and not 25, ÷ 2 L, i = 3, unit atm. | **Student**, as the examiner of another student's part (ii) (`examine`), or as a choice between substituted lines. Wrong lines: mistakes 5, 8, 9. T = 298 K is already in the Given, so it cannot be asked directly. |
| 14 · formula for M_2 | ½ | Routine recall. | Sir, unless a fifth ask is wanted (then: what goes on top, what below). |
| 16 · 256 g mol^{−1} | ½ | None. | Sir. |
| 17 and 18 · x and S_8 | 1 | "Is 256 g mol^{−1} the answer?" then 256/32 = 8, a sum the student can do. | **Student. This is the ask the lesson must have.** Wrong options: mistakes 11, 12, 16. |

That gives four asks (lines 2, 5–6, 11, 17–18), which is four of the seven marked lines and both final answers. A 5-mark lesson takes 3 to 5 asks. Never ask: the formula of K_2SO_4's ions after line 5 is on the board, the kelvin value after the Given is written, or the atomic mass 32 (it is printed in the question).

## 8. Figures and tables

- **Tables:** none. `answer_tables` is empty.
- **Figure on the copy:** none. The teachers drew nothing, and no mark is for a drawing.
- **The question card.** Three parts under "Answer the following :". Write them as `subs`, so that each part can be shown alone (`"only": 0`, `1`, `2`) above its own copy. Pieces worth marking (underline the givens, highlight what is asked; no circle):
  - (i) `close to 0.5` · `in benzene` · asked: `Explain`
  - (ii) `2.32 × 10^{−2} g` · `2 L of solution` · `25 °C` · `completely dissociated` · `R = 0.082 L atm K^{−1} mol^{−1}` · `174 g mol^{−1}` · asked: `osmotic pressure`
  - (iii) `25.6 g` · `1000 g of benzene` · `lowered by 0.512 K` · `5.12 K kg mol^{−1}` · `32 g mol^{−1}` · asked: `molecular formula of sulphur (S_x)`
  All numbers exactly as printed; powers of ten with ×; units in index form.
- **Optional teaching figure for part (i): the dimer.** NCERT prints it, without a figure number, in Section 1.7 (CHE12L chapter 1, page 24: `…/CHE12L/ch01/p024_fig01_12112026.png`): the line `2 CH_3COOH ⇌ (CH_3COOH)_2` and, under it, two ethanoic acid molecules facing each other, joined by two hydrogen bonds (dotted) O····H–O, one from each –COOH, closing a ring. `smiles.py` cannot draw hydrogen bonds, so it would be a small computed SVG with parts `m1` (left molecule), `m2` (right molecule), `hb` (the two dotted bonds) and a count label "2 molecules → 1 particle". It is worth 1 mark and the bank does not draw it: use it only if the plan needs something to look at while the student decides, and keep it out of the copy. The line `2CH_3COOH ⇌ (CH_3COOH)_2` is NCERT's and may be written unmarked above the point; it is not in the bank's answer, so leave it out if the board is tight.
- **What must NOT be visible before its ask:**
  - before the ask on (i): the head of line 2, the dotted bonds `hb`, the label "1 particle", the word "dimer" anywhere (headings, hook, subtitles of the board);
  - before the ask on i: line 5 and any "3 ×" ;
  - before the ask on the set-up or value of (ii): lines 9 to 11;
  - before the ask on the formula of sulphur: lines 17 and 18, and "S_8" anywhere (line 12's heading says S_x). 256 g mol^{−1} is on the board before that ask: the ask starts from it.

## 9. Checks

**Numbers.** Python, standard library, exact fractions. Script and output:

```python
from fractions import Fraction as F
def sci(x, sf=3): return f"{x:.{sf-1}e}"

print("== Part (i): association, n A -> A_n ; i = 1 - a + a/n")
for a in (1.0, 0.98, 0.9):
    print(f"   dimer, alpha = {a}: i = {1 - a + a/2:.3f}")
print("   normal M of CH3COOH =", 2*12 + 4*1 + 2*16, "g/mol ; observed M at i = 0.5 =", 60/0.5, "g/mol")
print("   if it dissociated fully into 2 ions: i =", 2, "; 50% dissociated: i =", 1 + 0.5)

print("== Part (ii): osmotic pressure")
w, M, V, R, T = F("0.0232"), 174, 2, F("0.082"), 25 + 273
print("   M(K2SO4) = 2*39 + 32 + 4*16 =", 2*39 + 32 + 4*16)
print("   ions: K2SO4 -> 2 K+ + SO4 2- : particles =", 2 + 1, "; charge =", 2*(+1) + (-2))
n = w / M; C = n / V
print("   n =", sci(float(n), 4), "mol   (bank: 1.333e-4)")
print("   C =", sci(float(C), 3), "mol/L (bank: 6.67e-5)")
pi_exact = 3 * C * R * T
print("   pi, nothing rounded      =", float(pi_exact), "->", sci(float(pi_exact)), "atm")
pi_bank = 3 * 6.67e-5 * 0.082 * 298
print("   pi, bank's line (C=6.67e-5) =", pi_bank, "->", sci(pi_bank), "atm")
print("   T = 298.15 K:", sci(float(3*C*R*F("298.15"))), "; R = 0.0821:", sci(float(3*C*F("0.0821")*T)))
print("   i = 1 (not counted)          :", sci(float(1*C*R*T)), "atm")
print("   i = 2 (two kinds of ion)     :", sci(float(2*C*R*T)), "atm")
print("   i = 7 (atoms counted)        :", sci(float(7*C*R*T)), "atm")
print("   T = 25 put in, i = 3         :", sci(float(3*C*R*25)), "atm")
print("   V forgotten (n used for C)   :", sci(float(3*n*R*T)), "atm")
print("   x1000/V habit (C = n*1000/2) :", sci(float(3*n*1000/2*R*T)), "atm")

print("== Part (iii): molar mass and formula of sulphur")
Kf, w2, w1, dT = F("5.12"), F("25.6"), 1000, F("0.512")
M2 = Kf * w2 * 1000 / (dT * w1)
print("   M2 =", M2, "g/mol ; x = M2/32 =", M2 / 32)
m = dT / Kf
print("   other route: m = dTf/Kf =", float(m), "mol/kg ; moles in 1 kg =", float(m*w1/1000), "; M2 =", float(w2/(m*w1/1000)))
print("   back-check: dTf for S8 =", float(Kf * (w2/256) / (F(w1, 1000))), "K")
print("   x = 256/16 (atomic number)    : x =", 256/16)
print("   1000 left out, w1 = 1000 g    : M2 =", float(Kf*w2/(dT*w1)), "-> x =", float(Kf*w2/(dT*w1))/32)
print("   w1 = 1 kg and x1000 as well   : M2 =", float(Kf*w2*1000/(dT*1)), "-> x =", float(Kf*w2*1000/(dT*1))/32)
print("   273 added to dTf (273.512 K)  : M2 =", round(float(Kf*w2*1000/((dT+273)*w1)), 3))
print("   1000 and w1 both left out     : M2 =", float(Kf*w2/dT), "(right by luck: w1 = 1000 g)")
print("== Marks:", "1 + (1/2 + 1/2 + 1) + (1/2 + 1/2 + 1) =", 1 + (F(1,2)+F(1,2)+1) + (F(1,2)+F(1,2)+1))
```

```
== Part (i): association, n A -> A_n ; i = 1 - a + a/n
   dimer, alpha = 1.0: i = 0.500
   dimer, alpha = 0.98: i = 0.510
   dimer, alpha = 0.9: i = 0.550
   normal M of CH3COOH = 60 g/mol ; observed M at i = 0.5 = 120.0 g/mol
   if it dissociated fully into 2 ions: i = 2 ; 50% dissociated: i = 1.5
== Part (ii): osmotic pressure
   M(K2SO4) = 2*39 + 32 + 4*16 = 174
   ions: K2SO4 -> 2 K+ + SO4 2- : particles = 3 ; charge = 0
   n = 1.333e-04 mol   (bank: 1.333e-4)
   C = 6.67e-05 mol/L (bank: 6.67e-5)
   pi, nothing rounded      = 0.0048872 -> 4.89e-03 atm
   pi, bank's line (C=6.67e-5) = 0.0048896436 -> 4.89e-03 atm
   T = 298.15 K: 4.89e-03 ; R = 0.0821: 4.89e-03
   i = 1 (not counted)          : 1.63e-03 atm
   i = 2 (two kinds of ion)     : 3.26e-03 atm
   i = 7 (atoms counted)        : 1.14e-02 atm
   T = 25 put in, i = 3         : 4.10e-04 atm
   V forgotten (n used for C)   : 9.77e-03 atm
   x1000/V habit (C = n*1000/2) : 4.89e+00 atm
== Part (iii): molar mass and formula of sulphur
   M2 = 256 g/mol ; x = M2/32 = 8
   other route: m = dTf/Kf = 0.1 mol/kg ; moles in 1 kg = 0.1 ; M2 = 256.0
   back-check: dTf for S8 = 0.512 K
   x = 256/16 (atomic number)    : x = 16.0
   1000 left out, w1 = 1000 g    : M2 = 0.256 -> x = 0.008
   w1 = 1 kg and x1000 as well   : M2 = 256000.0 -> x = 8000.0
   273 added to dTf (273.512 K)  : M2 = 0.479
   1000 and w1 both left out     : M2 = 256.0 (right by luck: w1 = 1000 g)
== Marks: 1 + (1/2 + 1/2 + 1) + (1/2 + 1/2 + 1) = 5
```

The answer does not move with the choice of 273 or 273.15, or of 0.082 or 0.0821: it is 4.89 × 10^{−3} atm each time.

**Line widths.** Each copy line was measured with the `plain()` function of `pipeline/steps/step05_validate/validate.py`; the widths are printed beside the lines in section 3. Only line 11 is over 44.

**Facts against NCERT** (`python3 pipeline/tools/ncert.py text CHE12L 1 --grep …`, latest edition, Chapter 1 Solutions):

| Fact in the answer | NCERT's words |
|---|---|
| Ethanoic acid dimerises in benzene through hydrogen bonding; particles are fewer | "Molecules of ethanoic acid (acetic acid) dimerise in benzene due to hydrogen bonding. This normally happens in solvents of low dielectric constant. In this case the number of particles is reduced due to dimerisation." |
| i is close to 0.5; association gives i < 1 | "In case of association, value of i is less than unity while for dissociation it is greater than unity. For example, the value of i for aqueous KCl solution is close to 2, while the value for ethanoic acid in benzene is nearly 0.5." |
| What i is | "i = (Normal molar mass)/(Abnormal molar mass) … i = (Total number of moles of particles after association/dissociation)/(Number of moles of particles before association/dissociation)" |
| The dimer picture and equation | the unnumbered figure on page 24: `2 CH_3COOH ⇌ (CH_3COOH)_2` with two O····H–O bonds (image looked at) |
| i = 3 for K_2SO_4 | "As expected, the value of i gets close to 3 for K₂SO₄." (with Table 1.4) |
| π = i (w/M)(1/V) R T | "Π = C R T", "Π = (n2 /V) R T", and with i: "Osmotic pressure of solution, Π = i n2 R T / V" |
| M_2 = K_f × w_2 × 1000 / (ΔT_f × w_1) | "M2 = (Kf × w2 × 1000)/(Δ Tf × w1)", word for word |
| K_f of benzene = 5.12 K kg mol^{−1}; unit of K_f | Example 1.10: "The freezing point depression constant of benzene is 5.12 K kg mol⁻¹"; "The unit of Kf is K kg mol⁻¹." |
| Sulphur is S_8 and dissolves in benzene | Older edition, p-Block (`CHE12O 7`): "sulphur exists as polyatomic molecule (S₈)"; "Both rhombic and monoclinic sulphur have S₈ molecules"; rhombic sulphur "dissolves to some extent in benzene". |
| R = 0.082 L atm K^{−1} mol^{−1} | given in the question. NCERT's own example uses 0.083 L bar K^{−1} mol^{−1}; use the question's value and the unit atm. |

**The bank.** `question.json` was compared with the raw text (`data/sme-cbq/raw/chemistry.md`, lines 90 to 126) and with the page images `data/sme-cbq/pages/chemistry/p004.png` and `p005.png` (both looked at): the same words, numbers and marks.

## 10. Words a student may not know

| Word | Meaning | In this question |
|---|---|---|
| van't Hoff factor (i) | particles actually present ÷ particles expected if nothing joined or split | 0.5 in (i), 3 in (ii) |
| associate, association | molecules joining to make a bigger particle | two ethanoic acid molecules join in benzene |
| dimer | a particle made of two molecules of the same kind | (CH_3COOH)_2 |
| hydrogen bonding | the pull between an H on O (or N, F) and an O of another molecule | what holds the dimer together |
| completely dissociated | every formula unit has split into its ions | K_2SO_4 gives 2K^{+} and SO_4^{2−} |
| osmotic pressure (π) | the extra pressure on a solution that just stops solvent flowing in through a semipermeable membrane | what part (ii) asks for |
| freezing point lowered (ΔT_f) | how many kelvin below the pure solvent the solution freezes | 0.512 K |
| K_f | the freezing point depression constant of a solvent (molal depression constant) | 5.12 K kg mol^{−1} for benzene |
| molar mass | the mass of one mole of particles, in g mol^{−1} | 256 g mol^{−1}, a step, not the answer |
| molecular formula | which atoms, and how many, make one molecule | S_8, the answer |
