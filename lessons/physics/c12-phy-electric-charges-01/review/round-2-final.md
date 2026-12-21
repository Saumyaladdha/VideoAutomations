# Final review, round 2 · c12-phy-electric-charges-01

Lightning and a closed car · Physics, Class 12 · Ch 1 Electric Charges and Fields · Assertion–Reason · 1 mark.
Reviewer: fresh final reviewer (did not write or fix the lesson). Read: step09 README, examiner / content-reviewer / screen-reviewer briefs, `subjects/physics/guide.md` §2, §3, §7, `question.json`, `lesson.json`, `script.md`, `review/round-1-*.md`, `review.md`.

## 1. Round-1 fixes

| Round-1 fix | Landed? | How checked |
|---|---|---|
| Content 1 [voice]: record s01, s02, s02_w0 again (clips cut at the wrong sentence) | **Not done, good reason.** Every Gemini request returned 402 (no credits). `status.json` voice: failed, s03_ok and s04 have no audio; speech: failed (2 wrong). `lesson.json` text is right, so no lesson change is due. | `status.json`, `dur.json` (no s03_ok/s04 entries), `review.md` "Changes made (round 1)". Carried as an open item for the voice step (below), not a lesson fix. |
| Content 2 [figure]: no red in the charge flow | **Landed.** `fig_car.svg` flow: 4 strokes `#DD6B20`, 6 arrow heads `fill:#DD6B20`, label "outer surface" `#C05621`; bolt `#E0A800`/`#B7791F`, body light blue, "E = 0" green. The SVG in `lesson.json` is byte-identical to `fig_car.svg`. `fig_car.py`: all checks passed. On every s03/s04 screen the only red is the trap line. | SVG grep, Python compare, sheets 360x640 `10`–`19`, 390x844 `07`–`12`, 1280x720 `11`. |
| Screen 1: Check R, Link, Answer line hidden under the MCQ card at 360x640 | **Landed.** s03 praise is now "Bilkul! / Andar charge nahi, to har point par field zero hai." (e0 at ok:1.6, green status at ok:1.75). New no-ask scene **s04 "Write the answer"** writes Check R (0.35), Link (1.3) and the Answer line [1] (2.3) with the card closed. | 360x640 sheet1 `17`, `18`; my own timed 360x640 run of s04 (scratchpad, rate 1): heads of Check R and Link and both lines of "Answer: (A) … explanation of A ✓1" all on screen together while Sir says "…aur R correct explanation hai". 1280x720 `11`: both heads sharp, no faded Link head. |
| Examiner: no fix on the copy | n/a | — |

## 2. Checks run

- `validate.py`: PASS, 0 errors, 0 warnings · pattern T A:catch A:mcq T · 15 voice clips.
- `compare.py`: PASS, 7 peers, 0 errors, 0 warnings.
- Test folders: exactly `390x844`, `360x640-wrong`, `1280x720`; every `sheet*.png` (18:53:37 to 18:54:54) is newer than `index.html` (18:53:01), which is newer than `lesson.json` (18:52:52). No rebuild needed.
- All three `report.json`: finished, 0 errors, 0 overflow, 0 hidden, 0 size changes; both asks found; the wrong run tapped "field" then "shell", and (B) then (A).
- Contact sheets, all six looked at:
  - Question card with A, R and the four options fits at all sizes; marks on "closed car", "is safe", "is zero" sit on the words; the wrong tap strikes "electrostatic field" cleanly; "shell" is underlined only after the right tap.
  - Check A point fully readable under the question (360 `09`, 390 `06`).
  - Figure is pinned, keeps its size, and is colourful with meaning: light-blue body, amber bolt, orange charge path and "outer surface", dark wheels and ground, green "E = 0". Labels do not sit on lines. "E = 0" and the green status appear only after the right MCQ answer.
  - MCQ options on one line at 360x640; wrong (B) red, right (A) green.
  - End: recap board and end card fit; the end card covers the Answer line only after s04 has finished (normal end behaviour; the recap repeats the answer).
  - No Devanagari on screen.

## 3. Board copy against the teachers' model answer

| Model answer line | On the copy | Note |
|---|---|---|
| Check A: The metal body … does not enter the inside. So A is true. | s02 ok:1.3, `point` "Check A: true" | Text equals the model sentence word for word (Python); "So A is true" is the head. |
| Check R: For a closed conducting shell with no charge inside … (electrostatic shielding). So R is true. | s04 0.35, `point` "Check R: true" | Word for word; condition words bold. |
| Link: The person is safe exactly because the field inside the shell is zero. So R correctly explains A. | s04 1.3, `point` "Link: R explains A" | Word for word. |
| Answer: (A) [1] | s04 2.3, `write` wrap green, mark 1 | Equals "Answer: " + card option (A) without its full stop; letter and words (guide §7.11). |

- Order Check A → Check R → Link → Answer, as guide §2. Trap line "Even if both are true: test 'A because R'" in red once, where it bites (guide §7.14); it states no verdict.
- Marks: only the answer line is marked; total 1 = question marks.
- Question text on the card (with `[[…]]` removed) equals `question.json` exactly.
- Facts: A true, R true, R explains A, answer (A): agrees with the teachers' answer of record and NCERT (electrostatic shielding). Wrong-option nudges (B tyres, C "charged car must have a field inside", D "metal conducts to the person") are physically right and give nothing away.

## 4. Numbers recomputed

- No numbers on the copy except "E = 0" (right).
- Main path: intro 10.43 + s01 9.85 + s02 14.86 + s02_ok 11.96 + s03 18.64 + end 12.89 = 78.63 s with audio; s03_ok (11 words) + s04 (35 words) at the lesson's own 2.28 words/s ≈ 20.2 s; total ≈ 98.8 s, inside 40 to 100 s (fail limit 112 s). Re-measure once s03_ok and s04 are voiced.

## 5. Remaining problems

No lesson fix. Nothing on the copy is wrong or missing, no screen is broken or cut off, and no answer is given away.

Open items for later steps (not FIX under step 9, no `lesson.json` change):
- [voice] Once Gemini credits are added: `python3 pipeline/steps/step06_voice/voice.py c12-phy-electric-charges-01 --only s01,s02,s02_w0,s03_ok,s04 --force --batch 1`, then the speech check (s01 ends "…electrostatic field zero hota hai"; s02 runs "Car ki body metal ki hai … kaunse words hain wo?"; s02_w0 starts "'Electrostatic field' to wo quantity hai"), build, test, and record the video again (the current video, 18:13, predates the colourful figure and s04).
- The four option wordings still await the teachers' confirmation (`question.json` → `challenge`).
- `script.md` header says "1 marks" (generator wording, not on the board).

Final verdict: PASS
