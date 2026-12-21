# Final review, round 2 (after the colour pass): c12-phy-dual-nature-01 (Street-light photocell)

Physics · Class 12 · Ch 11 Dual Nature of Radiation and Matter · Case-based study (format `case`) · 4 marks (4 × 1).
Reviewer: a fresh final reviewer. I did not write or fix this lesson.

This is round 2 of the review run that followed the colour pass on figure `v0nu` (the "make diagrams colourful" request). The earlier cycle's final review is kept, unchanged, at `review/earlier-run/round-2-final.md`.

Read:
- step09 README;
- the examiner, content-reviewer and screen-reviewer agent files;
- `subjects/physics/guide.md` §2, §3 and §7;
- `question.json`, `lesson.json` (18:53), `script.md` (18:56);
- `review/round-1-examiner.md`, `review/round-1-content.md`, `review/round-1-screen.md`;
- `review.md`, including the writer's second "Changes made (round 1)".

## 1. Checks run

| Check | Result |
|---|---|
| `validate.py` | PASS: 0 errors, 0 warnings · pattern T A:examine A:mcq T A:tiles A:mcq · about 7.2 min of speech · 25 voice clips |
| `compare.py` | PASS: 7 peers, 0 errors, 1 warning ("same ending as c12-tir-three-liquids-01", answered in plan.md's variety table) |
| `fig_v0nu.py` (checks only) | "all checks passed". The SVG it writes is byte-identical to `lesson.json → figures.v0nu` |
| Test freshness | `index.html` was built at 18:54:00. The sheets and reports are from 18:55:40 to 18:55:57, so they are newer and I did not rebuild. `test/` holds exactly 390x844, 360x640-wrong and 1280x720 |
| `report.json` ×3 | All three finished with 0 errors, 0 overflow, nothing hidden and no size changes. 390: 36 screens, 4 asks. 360 wrong-first: 48 screens, 8 ask taps. 1280: 36 screens, 4 asks |
| Contact sheets | I opened all 10: 390x844 sheets 0 to 2, 360x640-wrong sheets 0 to 3, and 1280x720 sheets 0 to 2. I also cropped and opened 1280 `03_0-0-s01` and `21_2-1-s04` at full size |

## 2. Round-1 fixes (this run): did they land?

| Round-1 item | Landed? | Evidence |
|---|---|---|
| Examiner: no fixes; optional note that the green slope triangle is close to the green answer lines | Left unchanged, for a good reason | The writer explained that the green "slope = h/e" means the same thing as the green `Answer: (C) {h/e}`, and figure-guide.md allows `s3` for a graph part. I agree, since nothing reads wrongly. In 1280 `21` and 390 `21` the triangle is a dotted green that is clearly separate from the pen-green answer line |
| Content 1 [Important]: s05, write "One photon: E = hν, frees one electron" as Sir says it | yes | `lesson.json` s05 has `write` blue sm at 1.35, right after the `bright` highlight at 0.7. `script.md` line 212 has it. On screen: 390 `22`, `23` (during "ek photon ki energy h nu hai"), on during the tiles ask (390 `24`; 360 `30` to `34`), and above the red trap line and point (iii) on `ok` (390 `26`; 360 `35`). It does not give the tile away, because the student still has to see that ν is unchanged |
| Content note B (red base classes `ray`/`arrow` under the colour classes) | Refused, for a good reason | The writer showed that `ln s1` has the same specificity problem, so the order dependence belongs to the player. The built page renders blue, orange, green and purple at all three sizes (390 `19` to `21`, 360 `25` to `27`, 1280 `21`) |
| Screen 1 [player]: the s01 `bright` highlight is below the view at 360 and 1280 | Not a lesson fix; still open in the player | The lesson half is right: (iii) is read before (iv). It still shows in this run. At 360 `02` and `03`, and at 1280 `03`, the card shows only the passage to (ii) while Sir says the (iii) sentence and then the (iv) sentence. The view reaches (iii) at `04`. 390 is fine (`03` shows the highlight). **`pipeline/KNOWN-ISSUES.md` still has no entry for it.** It is listed only under Needs in plan.md, so the orchestrator should add it there (see §6) |
| Screen 2 / content note A [voice]: record the 13 stale clips and the missing `s02_w0` | Not done yet; this is step 6, not a lesson fix | `status.json`: voice 18:04, speech "failed, 4 wrong", and build "25 clips, 24 with audio". The writer was right not to spend quota before review PASS. It must run before the video (see §6) |

None of the earlier cycle's fixes has regressed:
- s02 is an `examine` of Kabir's copy;
- "(i) hν_{0} = φ_{0}" and the red eV/J line are written;
- s04 splits "with slope h/e." onto its own line and has no red status line;
- s06 writes "φ_{0} = 2.14 eV (caesium)" before its ask;
- the Hinglish fixes are kept.

## 3. The copy as the board shows it at the end

```
(i) hν_{0} = φ_{0}                                         [blue eq]
φ_{0} is in eV, h is in J s                                [red sm: trap of (i)]
[Kabir's answer: ν_0 = φ_0/h ✓ · ν_0 = 2.14 × 10^{−19}/6.63 × 10^{−34} ✗ · ν_0 ≈ 3.2 × 10^{14} Hz ✗]
ν_{0} = {φ_{0}/h}
   = {2.14 × 1.6 × 10^{−19}/6.63 × 10^{−34}}
   = {3.42 × 10^{−19}/6.63 × 10^{−34}}
ν_{0} ≈ 5.2 × 10^{14} Hz
Answer: (B) 5.2 × 10^{14} Hz                                             [1]

fig v0nu (pinned): navy axes V_0 (V), ν (Hz), 0 · blue line (solid for ν ≥ ν_0, dashed back)
                   · orange ν_0, 5.2 × 10^{14} Hz · green triangle "slope = h/e" · purple −φ_0/e
(ii) From Einstein's equation:
eV_0 = hν − φ_{0}
V_0 = ({h/e})ν − {φ_{0}/e}
This is a straight line (y = mx + c)
   with slope {h/e}.
Answer: (C) {h/e}                                                        [1]

One photon: E = hν, frees one electron                     [blue sm, new]
Brighter ≠ more energy per photon                          [red sm: trap of (iii)]
point (iii) More photons per second · quote "brighter at the same frequency"
   Brighter light means more photons per second, so more photoelectrons and a larger
   **saturation current**. V_0 and ν_{0} do not depend on intensity.
Answer: (B) the saturation current increases                             [1]

φ_{0} = 2.14 eV (caesium)
point (iv) 1.77 eV < 2.14 eV · quote "work function 2.14 eV"
   No photon has enough energy to free an electron, however bright the light.
Answer: (C) no electrons are emitted                                     [1]
```

Marks: 1 + 1 + 1 + 1 = 4, the question's marks, each on the answer line of its sub-part.

## 4. Copy against the teachers' model answer

| Model answer line | On the copy? | Note |
|---|---|---|
| **(i)** | yes | It opens "(i) hν_{0} = φ_{0}" |
| ν_0 = φ_0/h = 2.14 × 1.6 × 10^{−19}/6.63 × 10^{−34} = 3.42 × 10^{−19}/6.63 × 10^{−34} | yes, split | The three "=" are on three lines (guide §2). The 1.6 × 10^{−19} is on the line where eV changes to J (§7 item 8) |
| ν_0 ≈ 5.2 × 10^{14} Hz | yes | ≈ and the unit are kept |
| **Answer: (B)** [1] | yes | It reads "Answer: (B) 5.2 × 10^{14} Hz", with the letter and the option's words |
| **(ii)** From Einstein's equation: | yes | word for word |
| eV_0 = hν − φ_0 | yes | |
| V_0 = (h/e)ν − φ_0/e | yes | the fractions are stacked |
| This is a straight line (y = mx + c) with slope h/e. | yes | split at "with" |
| [Figure] V_0 against ν: crosses ν-axis at ν_0; triangle "slope = h/e"; dashed back to −φ_0/e | yes | computed, and revealed as ax, line, ν_0, tri, ext, icpt. The colours change only the look, not the geometry or the labels |
| **Answer: (C)** [1] | yes | It reads "Answer: (C) h/e" |
| (iii) … saturation current. V_0 and ν_0 do not depend on intensity. **Answer: (B)** [1] | yes | The point text is the bank's sentence. The keyword is bold |
| (iv) 1.77 eV < 2.14 eV, so no photon … however bright the light. **Answer: (C)** [1] | yes | head plus text = the bank's sentence |

Nothing is missing or reordered. The extra lines carry no mark: the relation line, the two red traps, the photon line, the φ_0 recall and Kabir's labelled box. None of them is a side topic.

## 5. Numbers, recomputed in Python (h = 6.63 × 10^{−34} J s, 1 eV = 1.6 × 10^{−19} J)

| Quantity | Board / voice | Python | OK |
|---|---|---|---|
| φ_0 in J | 2.14 × 1.6 × 10^{−19} = 3.42 × 10^{−19} | 3.424 × 10^{−19} | yes |
| 3.42 ÷ 6.63 (voice) | 0.516 | 0.5158 | yes |
| power of ten (voice) | −19 − (−34) = +15 → 5.16 × 10^{14} | 15 | yes |
| ν_0 | ≈ 5.2 × 10^{14} Hz | 5.164 × 10^{14} Hz | yes |
| Kabir's line 3 | ≈ 3.2 × 10^{14} Hz | 2.14 × 10^{−19}/6.63 × 10^{−34} = 3.228 × 10^{14} | yes, it follows from his wrong line 2 |
| (i) distractors as photon energies | 2.6 × 10^{14}, 7.8 × 10^{14}, 1.0 × 10^{15} Hz | 1.08, 3.23, 4.14 eV (only (B) gives 2.15 ≈ 2.14 eV) | yes |
| h/e | slope | 4.14 × 10^{−15} V s | yes |
| intercept | −φ_0/e | −2.14 V; fig_v0nu.py checks it and it passes | yes |
| 700 nm photon | ≈ 1.77 eV | hc/λ = 1.776 eV (1240/700 = 1.771) | yes |
| (iv) option (A) | 0.37 eV | 2.14 − 1.77 = 0.37, the subtraction slip | yes, wrong as intended |
| figure label | ν_0 = 5.2 × 10^{14} Hz | equals the copy | yes |

Every fact agrees with the model answer:
- hν_0 = φ_0;
- the slope is h/e and the intercept is −φ_0/e;
- intensity changes only the photon rate, and so only the saturation current;
- one photon frees one electron, and 1.77 eV < 2.14 eV.

The answers (B), (C), (B), (C) are the bank's.

## 6. Screens

What is fine at all three sizes:
- No text is cut off or overlapping. The 44-character answer line of (iii) wraps once, and its √1 is level with the last line (390 `26`, 360 `36`).
- Kabir's stacked fractions sit inside their rows.
- The coloured graph is clean (1280 `21`, 390 `21`, 360 `27`):
  - no label sits on a line;
  - the orange ν_0 value is under the axis and clear of "ν (Hz)";
  - the purple −φ_0/e is beside its dot;
  - the green triangle is under the solid line.
- **No answer is given away.**
  - During the s03 ask only the navy axes are drawn (390 `15`, `16`; 360 `18` to `22`).
  - The s05 tiles open with the "One photon: E = hν" line but not the red trap or the point.
  - Point (iv) appears only after the s06 answer.
- There is no Devanagari, and the ask cards never cover the line being asked about.

Open, and not lesson fixes:
1. **[player] The s01 `bright` highlight is below the view at 360×640 and 1280×720** (360 `02`, `03`; 1280 `03`). It is the same item as the round-1 screen fix 1. The card is not broken or cut off, and the trap is shown again with its highlight at the start of s05 at every size (360 `28`; 390 `22`). The lesson order is already right. It needs a `peek()` fix in `pipeline/player/engine.js`, or an entry in `pipeline/KNOWN-ISSUES.md` naming this lesson and these screens. That entry is still missing.
2. **[voice] The recorded voice is the pre-round-1 text.** 13 clips are stale and `s02_w0` has no audio; speech is "failed, 4 wrong". Run `python3 pipeline/run.py c12-phy-dual-nature-01 --from voice --to test`, then `check_speech.py`. After that, look again at s01 at 360 and 1280, and at the order of the s04 figure parts, because the `at` times of these runs land on the old clip lengths.
3. **[video] The end screen.** The runs stop while remember item 1 is being written (390 `35`, 360 `47`). Check in the video that all three items show and that the "Lesson complete" card does not cover them.

## 7. Remaining lesson problems

None. No fact or number is wrong, no mark-earning line is missing, no screen is broken or cut off, and no answer is given away.

Final verdict: PASS (lesson fixes: 0)
