# Examiner review, round 1 · c12-phy-electric-charges-01

Physics, Class 12 · Ch 1 Electric Charges and Fields · Assertion–Reason · 1 mark · teachers' bank Q2 (lightning and a closed car).
Read: `question.json`, `lesson.json`, `script.md`, `analysis.md`, `validate.json`, `dur.json`, `video/check/speech.json`, `subjects/physics/guide.md` §2, §3, §7, `pipeline/rules/exam-first.md`, `pipeline/rules/formats.md`.

## 1. The copy as the board shows it at the end

Question card (s01): A and R as printed, with the four options
(A) Both A and R are true and R is the correct explanation of A. · (B) Both A and R are true and R is not the correct explanation of A. · (C) A is true but R is false. · (D) Both A and R are false.

| # | Scene | Block | Copy | Mark |
|---|---|---|---|---|
| 1 | s02 (ok:1.3) | `point` | **Check A: true** · The metal body of the car is a **closed conducting shell**. The charge of the lightning flows over its **outer surface** to the ground and does not enter the inside. | – |
| – | s03 (0 to 0.65) | `fig` car | car body (closed outline), bolt, charge flow over the outer surface to the ground; `e0` hidden | – |
| – | s03 (1.3) | `status` | no charge inside the shell | – |
| 2 | s03 (2.3) | `write` red, sm | Even if both are true: test 'A because R' (the trap line, guide §7 item 14) | – |
| 3 | s03 (ok:1.3) | `point` | **Check R: true** · For a closed conducting shell with **no charge inside**, the field everywhere inside is **zero** (**electrostatic shielding**). | – |
| – | s03 (ok:1.5, 1.6) | `show` e0, `status` | "E = 0" inside the car · E = 0 inside: shielded | – |
| 4 | s03 (ok:2.3) | `point` | **Link: R explains A** · The person is safe exactly because the field inside the shell is zero. | – |
| 5 | s03 (ok:3.2) | `write` wrap, green | Answer: (A) Both A and R are true and R is the correct explanation of A | **1** |

Total on the copy: 1 = the question's 1 mark.

## 2. Model answer against the copy

| Model answer line | On the copy? | Note |
|---|---|---|
| **Check A:** The metal body of the car is a closed conducting shell. The charge of the lightning flows over its outer surface to the ground and does not enter the inside. So A is true. | Yes, block 1 | Word for word. "So A is true" sits in the head "Check A: true", as guide §2 lays down. Keeps "does not enter the inside" (the guide's sample drops it; the teachers wrote it: right to keep). |
| **Check R:** For a closed conducting shell with no charge inside, the field everywhere inside is zero (electrostatic shielding). So R is true. | Yes, block 3 | Word for word; verdict in the head. Condition words "closed" and "no charge inside" kept and bolded. |
| **Link:** The person is safe exactly because the field inside the shell is zero. So R correctly explains A. | Yes, block 4 | Word for word; "R explains A" in the head. |
| **Answer: (A)** [1] | Yes, block 5 [1] | Letter and the option's words, as `formats.md` and guide §7 item 11 require. Words identical to option (A) on the card. |

- Order: Check A → Check R → Link → Answer, as the teachers wrote it and as guide §2 orders it. Heads start "Check A", "Check R", "Link".
- Keywords: closed conducting shell, outer surface, no charge inside, zero, electrostatic shielding: all present and bolded.
- Nothing added that the question did not ask for. The red line (block 2) is the trap line the guide asks for (§7 item 14); it states no fact and gives no wrong answer.
- Marks: only the answer line carries a mark (1), as the bank's scheme gives it. Adds up to 1.

## 3. Format (guide §2, §3, formats.md, exam-first.md)

- No Given block, no formula: right for a word-only Assertion–Reason (guide §2).
- Each check is a `point` with head = verdict, text = teachers' sentence; answer is a `write` with `"wrap": true`: as guide §3 "Which block shows what".
- Lengths: heads 13, 13, 18 characters; texts 165, 127, 70; answer line 71 (wrapped line limit 110). `validate.json`: 0 errors, 0 warnings.
- Copy lines: 4 mark-path blocks + 1 trap line = 5 (1-mark range 3 to 6).
- Main path: intro 10.43 + s01 9.85 + s02 14.86 + s02_ok 11.96 + s03 18.64 + s03_ok 19.45 + end 12.89 = **98.08 s** (range 40 to 100 s): inside, recomputed in Python.
- Asks: 2 (catch in s02, mcq in s03): within "two asks at most" (guide §4) and "three at most" (formats.md). The only marked line, the final option, is the student's.
- Option wording: short form, as in `physics-ch01-q029` (2024, 55/5/1) and guide §2; analysis.md checked it against 127 past Assertion–Reason questions. Still to be confirmed by the teachers (the bank prints no options): a note, not a fix.

## 4. Numbers and facts

- No numbers on the copy, so nothing to recompute; the only count, the main-path time, is recomputed above.
- Facts: every sentence on the copy is the teachers' own, and analysis.md §9 matches each with NCERT Class 12 Ch 2 §2.9 (charge on the outer surface; zero field in a charge-free cavity; "electrostatic shielding"). No over-claim: no "Faraday cage", no skin effect, nothing about potential being zero.
- Figure: the car outline is closed; charge-flow arrows run on or outside the outline, none inside; "E = 0" appears only after the student has judged R (`ok:1.5`), as `figure_needs` asks. `flow` is shown at s03 0.65, after Check A is already on the board, so it gives nothing away. Colour coding agrees with the copy: light-blue car body, yellow bolt, red charge path and "outer surface" label (red = the charge/trap), green "E = 0" (green = the answer line). Colour does not change any mark.

## 5. The asks

**s02 catch, "Which words in R name the car's metal body?"**
- Right: "closed conducting shell": correct, and it is the bridge from A to R.
- "electrostatic field": a real slip (picking the quantity, not the body); feedback correct.
- "is zero": a real slip (picking the value); feedback correct.
- Not already on the board: "shell" is underlined only on the right answer (`at: "ans"`).

**s03 mcq, "Which option is correct?"**
- (A) right; ok-feedback restates Check R, Link and the answer in the teachers' terms.
- (B) maps to mistake 1 (rubber tyres); feedback's physics is right (the stroke has crossed the air from cloud to car; the tyre gap does not stop it).
- (C) maps to mistake 3 ("a charged car must have a field inside"); points to the figure, where the charge is on the outer surface. Right.
- (D) maps to mistake 4 ("metal conducts, so the charge reaches the person"); points to Check A on the board. Right.
- Nothing asked is already on the board: Check R, Link and `e0` appear only after the right answer.

## 6. Problems

No problem on the exam copy: every mark-earning line of the model answer is present, in order, in the teachers' words; the mark is on the answer line and adds up to 1; no fact is wrong.

Notes outside the copy (no examiner fix; for the steps that own them):

- **s01 / s02 voice clips are cut at the wrong place** (`status.json` speech: failed, "2 wrong"). `video/check/speech.json`: s01 ends after "Reason R:" (score 0.736), s02 begins with "closed conducting shell ke andar electrostatic field zero hota hai" and lacks "kaunse words hain wo?" (0.677), and s02_w0 begins with "Kaunse words hain wo?". On the main path the student therefore hears R read only at the start of s02, and never hears the catch prompt aloud (it is still on screen). Owner: voice step. Fix: re-take s01 and s02 as separate clips (or re-split the batched take at the right sentence boundaries), run the speech check until s01, s02 and s02_w0 score ≥ 0.95, then rebuild the video. The text in `lesson.json` is right and needs no change.
- `video/*.record.json` warns that 4 of 18 clips have no audio (mm_intro, m_done, ms_0, mx_0). Owner: voice/build step.
- `script.md` header reads "1 marks": generator wording only, not on the board.
- Option wording on the card awaits the teachers' confirmation (`question.json` → `challenge`).

Examiner verdict: PASS

Fixes: none on the copy.
