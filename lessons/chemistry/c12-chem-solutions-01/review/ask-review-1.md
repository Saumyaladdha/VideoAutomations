# Ask review 1 · c12-chem-solutions-01

5 marks · three parts (1 + 2 + 2) · reviewed: `lesson.json` as saved at 17:29 on 21 Dec 2026 (rules version 2).
Independent review of the asks and the wording only. Nothing was edited.

## Every ask

| Scene | Kind | Prompt | Outsider test | Why |
|---|---|---|---|---|
| s01 | mcq | "i = 0.5 : tap what ethanoic acid molecules do in benzene" | **FAIL** | The note on the board defines i as particles after ÷ before "(association or dissociation)" and Sir says "i 1 se kam hai". Fewer particles = the option with "associate". "Only half of them dissolve" is not a mistake students make. |
| s03 | tiles (2, 3, 7) | "Tap the number of particles one K_2SO_4 gives in water" | PASS | Needs K_2SO_4 → 2K^+ + SO_4^{2−}. 2 (kinds of ion) and 7 (atoms) are real slips. Easy for Class 12, but a wrong i loses the answer mark. |
| s04 | examine (3 lines) | "Tap ✓ or ✗ on each line of the student's working" | PASS, weak | The two wrong lines are the real mistakes (C not per litre, T in °C). But Sir says "T hamesha kelvin me", the Given already shows "= 298 K" and "C = n/V" is written just above, so the lines can be matched against the board. |
| s06 | tiles (256, 2.56, 0.256) | "Work out M_2 of sulphur in g mol^{−1}, then tap your answer" | **FAIL** | The question gives atomic mass 32 and the formula S_x, so M_2 must be a multiple of 32. 2.56 and 0.256 are impossible; 256 is left with no working. |

Checked and fine (Python): n = 2.32 × 10^−2 ÷ 174 = 1.333 × 10^−4 mol; C = 6.67 × 10^−5 mol L^−1; π = 3 × 6.67 × 10^−5 × 0.082 × 298 = 4.89 × 10^−3 atm; M_2 = 5.12 × 25.6 × 1000 ÷ (0.512 × 1000) = 256; 256 ÷ 32 = 8. The two wrong tiles of s06 are what the named mistakes give (2.56, 0.256). All three parts end as the teachers' answer does (S_8, not 256). No confidence step, no guessing ask. All lines inside the length limits; first ask at about 18 s.

## Fixes

1. **s06, ask for the arrangement of the formula** (the ½-mark line: where each term goes), then Sir substitutes. Tiles for "M_2 =": {K_f × w_2 × 1000/ΔT_f × w_1} (right) · {ΔT_f × w_2 × 1000/K_f × w_1} (K_f and ΔT_f swapped; gives 2.56) · {K_f × w_2/ΔT_f × w_1} (the 1000 for kilograms missed; gives 0.256) · {K_f × w_1 × 1000/ΔT_f × w_2} (solute and solvent swapped; gives 3.9 × 10^5). The present nudges fit the two middle tiles.
2. **s01, do not hand over the word.** Before the ask the note reads only "i = particles after / particles before", and Sir drops "association ya dissociation". Options from real confusions: "They ionise, as a weak acid does" (true in water, gives i above 1) · "They pair up into dimers through hydrogen bonds" (right) · "They pair up into dimers through covalent bonds" (the bond is the part of the mark students miss). Add "(association or dissociation)" to the note after the answer.
3. **s04, remove the give-aways before the copy is marked.** The Given shows "T = 25 °C" (add "= 298 K" in s05, where the thermometer pulses); Sir does not say "T hamesha kelvin me" in s03; the small line "n = w/M (moles) ; C = n/V" is written after the ask. The student then needs π = iCRT, with C per litre and T in kelvin, from the chapter.
4. **s03 (optional), same step, harder to count.** Tiles of the line the copy writes: "K_2SO_4 → 2K^+ + SO_4^{2−} , i = 3" (right) · "K_2SO_4 → K_2^{2+} + SO_4^{2−} , i = 2" · "K_2SO_4 → 2K^+ + S^{6+} + 4O^{2−} , i = 7".
5. **Dimer figure.** It still holds a part labelled "2 shoes → 1 pair". No scene shows it; delete it so it can never appear (not for Class 12).

Verdict: FIX
