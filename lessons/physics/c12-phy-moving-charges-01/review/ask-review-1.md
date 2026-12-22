# Ask review 1 · c12-phy-moving-charges-01

5 marks · derivation (3) and numerical (2) · reviewed: `lesson.json` as saved at 17:18 on 21 Dec 2026 (rules version 2).
Independent review of the asks and the wording only. Nothing was edited.

## Every ask

| Scene | Kind | Prompt | Outsider test | Why |
|---|---|---|---|---|
| s02 | pick on the figure | "With dl′ too, which part of dB cancels? Tap it on the figure." | **FAIL** | The intro and the hook card already say the net field is along the axis. So the part across the axis must be the one that cancels; nobody has to picture dB′. |
| s04 | tiles | "From the figure, cos θ is…" | PASS | θ is marked at P between dB and the axis. The student must carry it into the triangle using the two right angles. x/r is the usual slip. |
| s06 | mcq | "At the centre of the coil, B_0 is…" | **FAIL** | Sir says both steps ("x zero hai", "N turns ke liye") with result (a) on the board. One option has no N; the other has a π that is nowhere in the result. Substitution only. |
| s08 | tiles | "The distance along the axis, x, comes to…" | PASS | The student must solve the ratio (cube root, then square). 20 cm is stopping at 2R, 26.5 cm is ignoring the power 3/2 (√7 R). |

Checked and fine (Python): B_0 = 4π × 10^−7 × 100 × 2 ÷ (2 × 0.1) = 1.257 × 10^−3 T; R^3 ÷ (x^2 + R^2)^{3/2} = 1/8 gives x = √3 R = 17.32 cm; √7 R = 26.46 cm. The steps and marks follow the teachers' answer (½ + 1 + 1 + ½, then 1 + 1); every spoken step is written. All lines are inside the length limits; first ask at about 17 s.

## Fixes

1. **Intro and hook, do not give the result.** Now: "…phir bhi net field axis ke along: kyun?" Change to a question the ask answers: "Har element ka field P par tilted hai. Poore loop ka net field kis taraf hoga?" Hook: "Every element of the loop gives a tilted field at P. What is left when the whole loop is added?"
2. **s02, better still: ask for dB′ itself.** Draw three faint arrows at P and ask "Tap the field dB′ of the opposite element dl′": the mirror image of dB about the axis (right) · parallel to dB · opposite to dB. The two wrong ones are the real mistakes (everything adds, everything cancels). The cancel swap then plays as it does now.
3. **s06, replace the formula pick with the value.** Sir says only "Part (b): centre par field nikalo"; the Given is on the board; the student produces B_0. Tiles: 1.26 × 10^−3 T (right) · 1.26 × 10^−5 T (N left out, or R kept as 10) · 4.0 × 10^−4 T (2πR of the straight wire) · 2.5 × 10^−3 T (the 2 dropped). All four computed. s07 then writes x = 0, × N and the working as now.
4. **s06, lines before the ask.** Remove "Centre par x zero hai: N turns ke liye…" and the "(x = 0)" of the heading until after the answer.
5. **s04, prompt (optional).** "θ is between dB and the axis. Tap the ratio equal to cos θ."
6. **Wording (small).** s07, s09: "lagbhag" → "about".

Verdict: FIX
