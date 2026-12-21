# Examiner review, round 1: c12-phy-dual-nature-01 (Street-light photocell)

Physics · Class 12 · Ch 11 Dual Nature of Radiation and Matter · Case-based study, format `case` · 4 marks (4 × 1).

Read: `question.json` (teachers' model answer, bank Q5, pp. 43–44), the current `lesson.json` (18:44, with the coloured figure), `script.md`, `subjects/physics/guide.md` §2, §3, §6, §7, `pipeline/rules/exam-first.md`, `pipeline/rules/formats.md`. Ran `fig_v0nu.py` again: all its checks pass, and the SVG it writes is byte-identical to `figures.v0nu` in lesson.json. Frames looked at: 390×844 `11_1-0-s02-ok`, `21_2-1-ask` (end of part (ii), coloured graph).

## 1. The copy as the board shows it at the end of the lesson

```
(i) hν_{0} = φ_{0}                                        [write eq, blue]
φ_{0} is in eV, h is in J s                               [write sm, red: the trap]
┌ Kabir's answer (examine box, ✓ ✗ ✗)
│ ν_{0} = {φ_{0}/h} · ν_{0} = {2.14 × 10^{−19}/6.63 × 10^{−34}} · ν_{0} ≈ 3.2 × 10^{14} Hz
└
ν_{0} = {φ_{0}/h}                                         [write eq]
   = {2.14 × 1.6 × 10^{−19}/6.63 × 10^{−34}}              [indent 1]
   = {3.42 × 10^{−19}/6.63 × 10^{−34}}                    [indent 1]
ν_{0} ≈ 5.2 × 10^{14} Hz                                  [write eq]
Answer: (B) 5.2 × 10^{14} Hz                                            [1]

fig v0nu (pinned): axes V_0 (V), ν (Hz), 0 [dark] · line [blue] · ν_0, 5.2 × 10^{14} Hz [orange]
                   · slope triangle "slope = h/e" [green] · dashed back [blue] · −φ_0/e [purple]
(ii) From Einstein's equation:                            [write sm]
eV_0 = hν − φ_{0}                                         [write eq]
V_0 = ({h/e})ν − {φ_{0}/e}                                [write eq, on the right answer of s03]
This is a straight line (y = mx + c)
   with slope {h/e}.                                      [indent 1]
Answer: (C) {h/e}                                                       [1]

Brighter ≠ more energy per photon                         [write sm, red: the trap]
point (iii) More photons per second · quote "brighter at the same frequency"
   Brighter light means more photons per second, so more photoelectrons and a larger
   **saturation current**. V_0 and ν_{0} do not depend on intensity.
Answer: (B) the saturation current increases              [wrap]        [1]

φ_{0} = 2.14 eV (caesium)                                 [write sm]
point (iv) 1.77 eV < 2.14 eV · quote "work function 2.14 eV"
   No photon has enough energy to free an electron, however bright the light.
Answer: (C) no electrons are emitted                                    [1]
```

Marks: 1 + 1 + 1 + 1 = 4 = the question's marks. Each mark sits on the answer line of its sub-part, as in the bank.

## 2. Model answer line → on the copy? → note

| Model answer line | On the copy? | Note |
|---|---|---|
| **(i)** | yes | "(i)" opens the first line, "(i) hν_{0} = φ_{0}", the threshold condition the bank's first line rests on |
| ν_0 = φ_0/h = 2.14 × 1.6 × 10^{−19}/6.63 × 10^{−34} = 3.42 × 10^{−19}/6.63 × 10^{−34} | yes, split | The three "=" are split into three lines with `indent 1`, as guide §2 and question.json `challenge` ask. Same numbers in the same order, and the eV-to-J factor 1.6 × 10^{−19} sits on the line where the change is made (§7 item 8) |
| ν_0 ≈ 5.2 × 10^{14} Hz | yes | ≈ and unit kept |
| **Answer: (B)** [1] | yes | "Answer: (B) 5.2 × 10^{14} Hz", letter and option text |
| **(ii)** From Einstein's equation: | yes | word for word |
| eV_0 = hν − φ_0 | yes | exact |
| V_0 = (h/e)ν − φ_0/e | yes | exact, fractions stacked |
| This is a straight line (y = mx + c) with slope h/e. | yes | the same sentence, split over two lines at "with" (the second is indented) |
| [Figure] V_0 against ν: crosses ν-axis at ν_0; triangle "slope = h/e"; dashed below the axis to −φ_0/e on the V_0 axis | yes | All elements present, revealed in the order of `figure_needs` (ax, line, ν_0, triangle, dashed part, intercept). The new colours keep one colour per meaning: the solid and dashed parts of the one line share blue, ν_0 is orange, the slope is green, the intercept is purple, and the axes are dark. None of the colours changes what a label says |
| **Answer: (C)** [1] | yes | "Answer: (C) h/e" |
| **(iii)** Brighter light means … saturation current. V_0 and ν_0 do not depend on intensity. **Answer: (B)** [1] | yes | The `point` text is the bank's sentence word for word, with the keyword bold. The answer line has the option's words |
| **(iv)** 1.77 eV < 2.14 eV, so no photon has enough energy to free an electron, however bright the light. **Answer: (C)** [1] | yes | The point head is "1.77 eV < 2.14 eV" and its text is the rest of the bank's sentence. The answer line has the option's words |

Nothing in the model answer is missing, and nothing is reordered. The figure sits at the top of part (ii) because the board pins figures (house rule).

The copy has lines the bank does not. None carries a mark:
- "(i) hν_{0} = φ_{0}", the relation the bank's first line divides;
- the two red trap lines (guide §7 item 14, one where each trap bites);
- "φ_{0} = 2.14 eV (caesium)", the value being compared in (iv);
- Kabir's ✗-marked box, which the `examine` ask needs. It is labelled as Kabir's, so it is not the lesson's own wrong answer written first.

The copy adds no side topic.

## 3. Format against the guide

- **Case format (guide §2, Ch 5 Q5 model).** Every sub-part has its label, a short working or point, then an answer line worth 1 mark. The words lifted from the case are quoted on the points of (iii) and (iv).
- **Answer lines (§2, §7 item 11).** All four have the letter and the option's words.
- **Screen rules (§3).**
  - Powers of ten use braces and the true minus, and × is used, never x.
  - Units have a space before them, in the right case: Hz, eV, J s, V.
  - φ_{0} has braces after the Greek letter. V_0 means stopping potential and ν means frequency; Sir says "nu" aloud.
  - The fractions are stacked.
- **One operation per line in (i).** Yes.
- **Symbols (§7 item 7).** There is no clash: e is only the electron's charge, ν is never confused with v, and no I or m is used.
- **Graph (§6, §7 item 9).**
  - The axes are named with units, "V_0 (V)" and "ν (Hz)".
  - The slope label h/e and the intercept −φ_0/e mean what the copy says.
  - The figure's ν_0 = 5.2 × 10^{14} Hz equals the copy's line.
  - The line is computed by Python, not sketched.
- **Line lengths.**
  - The marked answer lines are 28, 17 and 36 characters.
  - "Answer: (B) the saturation current increases" is 44 characters, but it is a `wrap` answer line with words, which guide §3 allows.
  - `validate.json` shows 0 errors and 0 warnings.

## 4. Numbers, recomputed in Python (h = 6.63 × 10^{−34} J s, 1 eV = 1.6 × 10^{−19} J)

| Quantity | Copy / voice | Python | OK |
|---|---|---|---|
| φ_0 in J | 2.14 × 1.6 × 10^{−19} = 3.42 × 10^{−19} | 3.424 × 10^{−19} J | yes |
| 3.42 ÷ 6.63 (voice) | 0.516 | 0.5158 | yes |
| power of ten (voice) | −19 − (−34) = +15 | 15 | yes |
| ν_0 | ≈ 5.2 × 10^{14} Hz (voice 5.16) | 5.164 × 10^{14} Hz | yes |
| Kabir's line 3 (1.6 dropped) | ≈ 3.2 × 10^{14} Hz | 3.228 × 10^{14} Hz | yes: follows from his line 2, so the dropped 1.6 is his only error |
| Distractors of (i) | 2.6 × 10^{14}, 7.8 × 10^{14}, 1.0 × 10^{15} Hz | 1.08, 3.23, 4.14 eV, none 2.14 eV | wrong, as they should be |
| h/e | slope h/e | 4.144 × 10^{−15} V s; drawn line 4.1439 × 10^{−15}; triangle rise/run 4.1434 × 10^{−15}; triangle corners lie on the line (79.77 and 42.48 px) | yes |
| Intercept | −φ_0/e | −2.140 V, drawn at −2.140 V (45 px per V) | yes |
| 700 nm photon | ≈ 1.77 eV | 1.776 eV (1240/700 = 1.771) | yes |
| Option (A) of (iv) | 0.37 eV | 2.14 − 1.77 = 0.37 | yes, a real slip of subtracting the wrong way round |

The facts agree with the model answer:
- hν_0 = φ_0;
- eV_0 = hν − φ_0, which gives slope h/e and intercept −φ_0/e;
- intensity changes only the photon rate, so only the saturation current changes, and V_0 and ν_0 stay as they are;
- one photon frees one electron, and 1.77 eV < 2.14 eV, so no electron is emitted at any brightness.

## 5. The asks against the copy

| Scene | Ask | Right option right? | Wrong options real mistakes? | Already on the board? |
|---|---|---|---|---|
| s02 | examine Kabir's 3 lines: ✓ ✗ ✗ | yes: line 1 is the relation; line 2 drops the eV-to-J factor 1.6; line 3 follows from the wrong line 2 | the error is the classic eV/J slip, and it is the one the red line warns about | no: the correct working is written only on `ok` |
| s03 | mcq: divide every term by e | yes: it gives V_0 = (h/e)ν − φ_0/e, written only on the right answer | "divide by h" leaves the wrong quantity (on the x-axis) alone; "the slope is h" is true for eV_0 against ν, not for V_0, and is option (A) of the question | no: only the axes are on the figure |
| s05 | tiles: energy of each photon when brighter at the same ν → same | yes, E = hν | "more" is the trap of (iii); "less" is the energy-shared-out misconception | no: the red line, point and answer come on `ok` |
| s06 | mcq: 1.77 eV photons on caesium of 2.14 eV → no electron comes out | yes | "0.37 eV" is option (A), the subtraction slip; "if it is bright" is option (D), photons adding up | no: point (iv) comes at the answer |

There are 4 asks for 4 marks, within the exam-first range of 3 to 4. One ask covers each sub-part (the `case` rule). Each sub-part's deciding step is the student's.

## 6. Problems

No mark-earning line is missing or wrong, the marks add up, and every number and fact checks. The coloured figure is still the computed, correct graph, and its labels agree with the copy.

Notes for the orchestrator, not lesson fixes:
- **Voice.** `voice-meta.json` (18:04) is older than the text revised in round 1. `status.json` shows `speech: failed`, and round 2 found 13 stale clips. The 18:44 change touched only the figure, so it needs no new voice. The stale clips still need `python3 pipeline/run.py c12-phy-dual-nature-01 --from voice --to test` and a speech check before the video, as round 2 noted.
- **Colour (optional).** The slope triangle is green (`--c3`), which is close to the green of the answer lines. Nothing reads wrongly because of it, and the examiner does not require a change.

Examiner verdict: PASS

Fixes required: none.
