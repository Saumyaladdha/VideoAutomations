# Final review, round 2: c12-phy-dual-nature-01 (Street-light photocell)

Physics · Class 12 · Ch 11 Dual Nature of Radiation and Matter · Case-based study (format `case`) · 4 marks (4 × 1).
Reviewer: a fresh final reviewer. I did not write or fix this lesson.
Read: step09 README, the examiner / content-reviewer / screen-reviewer agent files, `subjects/physics/guide.md` §2, §3, §7, `question.json`, `lesson.json`, `script.md`, `review/round-1-*.md`, `review.md` (writer's "Changes made (round 1)").

## 1. Checks run

| Check | Result |
|---|---|
| `validate.py` | PASS: 0 errors, 0 warnings · pattern T A:examine A:mcq T A:tiles A:mcq · 25 voice clips |
| `compare.py` | PASS: 7 peers, 0 errors, 1 warning ("same ending as c12-tir-three-liquids-01", answered in plan.md's variety table) |
| Tests | `test/` holds exactly 390x844, 360x640-wrong, 1280x720. Every sheet is newer than `index.html` (index.html epoch 1797425720; sheets 1797425930 to 1797426141), so I did not rebuild. All three `report.json`: finished, no errors, no overflow, nothing hidden, no size changes, every ask found (examine, mcq, tiles, mcq). The 360 run taps a wrong answer first at every ask |
| Contact sheets | I opened all 10: 390x844 sheet0 to sheet2, 360x640-wrong sheet0 to sheet3, 1280x720 sheet0 to sheet2. I also opened single screens 1280 `03_0-0-s01`, 1280 `04_1-0-s02` and 390 `12_1-0-ask` |

## 2. Round-1 fixes: did they land?

| Round-1 item | Landed? | Evidence |
|---|---|---|
| Content 1 [Blocking]: the student makes the (i) decision (`examine`, `be-the-examiner`) | yes | s02 ask is `examine`. Kabir's lines are ν_{0} = {φ_{0}/h} ✓ · {2.14 × 10^{−19}/6.63 × 10^{−34}} ✗ · ≈ 3.2 × 10^{14} Hz ✗. Each wrong judgment gets a nudge ending "phir socho". On the right answer Sir writes the correct copy, one operation per line. Shown on 390 `07` to `12` and 360 `07` to `15` (wrong first: all ✓ → line-2 nudge → right) |
| Content 2: write hν_{0} = φ_{0} and the eV/J caution as Sir says them; "passage" | yes | blue `(i) hν_{0} = φ_{0}` at 1.6 and red sm `φ_{0} is in eV, h is in J s` at 2.5 (390 `05`, `06`). Sentence 2 now says "passage me" |
| Content 3: s06 honest device | yes | `device: "what-if"` |
| Content 4: Hinglish words | yes | end "decide karti hai", "photons ka number"; s04 "cut karti hai"; s05 "Agar same frequency par light bright ho jaaye, … kya hoga?" `en` and `dev` match |
| Content 5: s06 "Passage me diya tha" + φ_{0} on the board | yes | blue sm `φ_{0} = 2.14 eV (caesium)` at 1.35. Both numbers are on screen before the ask (390 `29`, `30`; 360 `37` to `39`) |
| Screen 1 [lesson]: (iii) sentence before (iv); highlight in view | yes at 360 and 390 | 360 `04_0-0-ask` and 390 `03`, `04` show the yellow "brighter at the same frequency" with the (iv) underline below it. The card scrolls downward only. The [player] half is open: see note A |
| Screen 2: slots rules through fractions | n/a | the slots sheet is gone. In the `copy` block the stacked fractions sit inside their rows (390 `12_1-0-ask`) |
| Screen 3: split "with slope h/e." | yes | `This is a straight line (y = mx + c)` / indented `with slope {h/e}.`; the fraction no longer sits alone (390 `20`, `21`; 360 `25` to `27`) |
| Screen 4: red status above (ii) | yes | removed. Sir says it while the −φ_{0}/e label appears |
| Screen 5: idle board in s02 | yes | `thr` highlight at 0.4 and two writes at 1.6 and 2.5 |
| Screen 6: "Earlier boards" pill [player] | logged | `pipeline/KNOWN-ISSUES.md` lines 18 and 42. On these sheets it covers no mark-earning text |
| Examiner optional: hook wording; "5.16 × 10^{14}" said aloud | yes | hook "One idea behind “brighter” in part (iii) decides two of these four marks…"; s02 ok_say sentence 4 |

## 3. The copy as the board shows it at the end, against the model answer

```
(i) hν_{0} = φ_{0}                                  [blue, teaching line]
φ_{0} is in eV, h is in J s                         [red sm, the trap of (i)]
[Kabir's answer: ✓ ✗ ✗, the marked student copy]
ν_{0} = {φ_{0}/h}
   = {2.14 × 1.6 × 10^{−19}/6.63 × 10^{−34}}
   = {3.42 × 10^{−19}/6.63 × 10^{−34}}
ν_{0} ≈ 5.2 × 10^{14} Hz
Answer: (B) 5.2 × 10^{14} Hz                                            [1]
fig v0nu: axes V_0 (V), ν (Hz) · line · ν_0 = 5.2 × 10^{14} Hz · triangle slope = h/e · dashed to −φ_0/e
(ii) From Einstein's equation:
eV_0 = hν − φ_{0}
V_0 = ({h/e})ν − {φ_{0}/e}
This is a straight line (y = mx + c)
   with slope {h/e}.
Answer: (C) h/e                                                         [1]
Brighter ≠ more energy per photon                   [red sm, the trap of (iii)]
point (iii) More photons per second · "brighter at the same frequency" · bank sentence word for word
Answer: (B) the saturation current increases                            [1]
φ_{0} = 2.14 eV (caesium)
point (iv) 1.77 eV < 2.14 eV · "work function 2.14 eV" · No photon has enough energy to free an electron, however bright the light.
Answer: (C) no electrons are emitted                                    [1]
```

| Model answer line | On the copy? | Note |
|---|---|---|
| (i) ν_0 = φ_0/h = 2.14 × 1.6 × 10^{−19}/6.63 × 10^{−34} = 3.42 × 10^{−19}/6.63 × 10^{−34} | yes | split into three lines, one "=" each (guide §2); 1.6 is on the line where eV → J is made (§7 item 8) |
| ν_0 ≈ 5.2 × 10^{14} Hz | yes | ≈ and unit |
| Answer: (B) [1] | yes | letter + words |
| (ii) From Einstein's equation: / eV_0 = hν − φ_0 / V_0 = (h/e)ν − φ_0/e | yes | exact |
| This is a straight line (y = mx + c) with slope h/e. | yes | same words on two lines |
| Figure: crosses ν-axis at ν_0, triangle "slope = h/e", dashed to −φ_0/e | yes | built part by part; ν_0 label equals line 4 |
| Answer: (C) [1] | yes | "Answer: (C) h/e" |
| (iii) sentence + Answer: (B) [1] | yes | word for word, **saturation current** bold |
| (iv) 1.77 eV < 2.14 eV … however bright the light. Answer: (C) [1] | yes | head + text = the bank's sentence |

Nothing is missing, the order is the bank's, and the marks are 1 + 1 + 1 + 1 = 4. Every answer line carries its option words. Kabir's wrong 3.2 × 10^{14} Hz is on the board, but it sits inside the labelled, marked ✗ "Kabir's answer" box that the `examine` device needs (round-1 content fix 1). It is not the lesson's own answer written first (§7 item 14).

## 4. Numbers recomputed (Python, h = 6.63 × 10^{−34} J s, 1 eV = 1.6 × 10^{−19} J)

| Quantity | Board / voice | Python | OK |
|---|---|---|---|
| 2.14 × 1.6 | 3.42 | 3.424 | ✓ |
| 3.42 / 6.63 | 0.516 (voice) | 0.5158 | ✓ |
| −19 − (−34) | +15 | 15 | ✓ |
| ν_0 | ≈ 5.2 × 10^{14} Hz (5.16 said) | 5.164 × 10^{14} Hz | ✓ |
| Kabir's line 3 (1.6 dropped) | ≈ 3.2 × 10^{14} Hz | 3.228 × 10^{14} Hz | ✓ (consistent with his line 2, so only the dropped 1.6 is the error) |
| Distractors of (i) | 2.6, 7.8 × 10^{14}, 1.0 × 10^{15} Hz | 1.08, 3.23, 4.14 eV ≠ 2.14 eV | wrong, as they should be |
| h/e | slope h/e | 4.144 × 10^{−15} V s | ✓ |
| Intercept | −φ_0/e | −2.14 V | ✓ |
| 700 nm photon | ≈ 1.77 eV | 1.776 eV (1240/700 = 1.771) | ✓ |
| 2.14 − 1.77 | 0.37 eV (option A, distractor) | 0.37 | ✓ |

The facts agree with the model answer: hν_0 = φ_0; eV_0 = hν − φ_0; slope h/e and intercept −φ_0/e; intensity changes only the photon rate, so only the saturation current; one photon frees one electron.

## 5. Asks against the copy

- s02 examine: the right marking (✓ ✗ ✗) is not on the board before Done. The correct lines are written only on `ok`. The red "φ_{0} is in eV, h is in J s" is the taught caution and does not mark any of Kabir's lines.
- s03 mcq: V_0 = (h/e)ν − φ_0/e appears only on the right answer. Only the axes are on the figure (390 `15`, `16`).
- s05 tiles: the red line, point and answer appear only on `ok`. The 360 wrong run (`31` to `33`) shows nothing early.
- s06 mcq: point (iv) at `ans`. In the 360 wrong-first run (`41` to `43`) it does not appear after the wrong tap, only after the right one (`44`).

## 6. Remaining problems

No wrong fact or number, no missing mark-earning line, no broken or cut-off screen, no answer given away. **No fixes for the writer.**

Notes for the next steps (not lesson fixes):

- **A. [voice, next step] The recorded voice is the pre-round-1 text.** The clip hashes in `voice-meta.json` (recorded 18:02 to 18:04) no longer match 13 clips of the current lesson.json: intro, s01, s02, s02_ok, s02_hint, s02_w0, s02_w1, s02_w2, s04, s05, s05_ok, s06 and end. `s02_w0` has no audio. `video/check/speech.json` heard the old words, e.g. s02 "Ye rahin working ki 4 lines. Batao copy mein ye kis order mein aayengi?" (the old order ask) and s01 with (iv) before (iii). `status.json` still shows "voice: done" and "speech: failed". By CLAUDE.md the voice comes after review, so this is the next step, not a FIX: `python3 pipeline/run.py c12-phy-dual-nature-01 --from voice --to test`, then `python3 pipeline/steps/step06_voice/check_speech.py c12-phy-dual-nature-01`. Do not record the video before both pass.
- **B. [player, check in video] s01 at 1280×720.** In `03_0-0-s01` Sir is already on the (iv) sentence, but the card still shows only the passage through (ii). The scroll to the (iii) highlight and the (iv) underline shows only in `04_1-0-s02`. 360 and 390 are fine. This is the open player half of round-1 screen fix 1 (`mark` should scroll its piece into view). Check it in the video.
- **C. [housekeeping] plan.md's scene table** (rows for s02 and s06 and "Explain-before-ask" for s02) still describes the old `order` ask and device `why`. Only the "Round 1 revision" section has the new design. This does not affect the lesson.

Final verdict: PASS

Fixes required: none.
