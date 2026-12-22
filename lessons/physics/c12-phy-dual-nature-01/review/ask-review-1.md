# Ask review 1 · c12-phy-dual-nature-01

4 marks · case with four 1-mark MCQs · reviewed: `lesson.json` as saved at 17:35 on 21 Dec 2026 (rules version 2; the 17:35 save changed one praise line of s06, nothing else).
Independent review of the asks and the wording only. Nothing was edited.

## Every ask

| Scene | Kind | Prompt | Outsider test | Why |
|---|---|---|---|---|
| s02 | mcq, the paper's options | "(i) The threshold frequency of caesium is about:" | PASS | hν_0 = φ_0 is not on the board yet. The student needs it, and the change from eV to J. |
| s04 | tiles, the paper's options | "(ii) The slope of the V_0 against ν graph equals:" | PASS | Einstein's equation is not on the board. The student must recall it and divide by e. |
| s06 | mcq, the paper's options, with the confidence step | "(iii) Daylight gets brighter at the same frequency:" | **FAIL** | Sir says and writes the whole reason first ("one photon frees one electron", "brighter means more photons every second") and the figure counts "2 photons → 2 electrons". Only "more electrons, so more current" is left. |
| s08 | mcq, the paper's options | "(iv) Only 700 nm light (photon energy ≈ 1.77 eV) falls on the cell:" | PASS | The student must compare one photon's 1.77 eV with φ_0 = 2.14 eV and reject brightness (D) and 0.37 eV (A). The comparison appears only after the answer. |

Checked and fine (Python): ν_0 = 2.14 × 1.6 × 10^−19 ÷ 6.63 × 10^−34 = 5.16 × 10^14 Hz; 2.14 − 1.77 = 0.37. Option letters, order and words match the paper in all four parts; Sir names each option with its letter and its words. Every spoken step of (i) is written; each part ends with its answer line and mark. All lines are inside the length limits; first ask at about 18 s.

## Fixes

1. **s06, ask before explaining.** Before the card, show only the phrase "brighter at the same frequency" and the dim and brighter pictures without counts. Sir asks: "Daylight brighter hui, frequency same: cell me kya badlega?" Move to s07 (after the answer): "Ek photon ki energy h nu hai…", "Brighter matlab har second zyada photons", the line "One photon (hν) frees at most one electron" and "2 photons → 2 electrons". Option (A), the stopping potential, is then a real trap.
2. **s06, nudge for (D).** It tells the student to count photons in the figure. After fix 1 use: "Brighter light me har second zyada photons aate hain; kuch to badlega, phir socho."
3. **s06, the confidence step.** Remove `"bet": true` and `sure_say`. "How sure are you?" is a second tap after the answer; it was taken out of Chemistry for confusing the student, and this is the only ask in the seven lessons that still has it.
4. **s02, Sir's line.** "Units dhyan se dekho" names the trap before the student meets it. Say only: "Nu naught kitna aayega?"
5. **s02, nudge for (A).** It blames the units, but unconverted units give 3.2 × 10^33, not 2.6 × 10^14 (the paper's (A) is half the answer). Use the pointer that (C) has: "h nu naught, phi naught ke equal hai. Phi naught joule me lo, phir socho."
6. **Variety (optional).** All four asks are option cards. A paper MCQ part may be answered another way, so one could change: for example an `order` ask for the three lines of (ii), with Sir then writing "Answer: (C) h/e".
7. **Wording (small).** s03: "lagbhag" → "about" ("nu naught about 5.2 into 10 ki power 14 hertz").

Verdict: FIX
