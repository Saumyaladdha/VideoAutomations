# Plan · c12-phy-electric-charges-01

Physics, Class 12 · Chapter 1 Electric Charges and Fields · Assertion–Reason · 1 mark
Pattern `misconception-check` · format `assertion-reason` · topic "Electrostatic shielding" · title "Lightning and a closed car" (26 characters)
Source: Competency-based question, teachers' bank (Q2). No exam year anywhere.

## Before writing: two things carried over from the analysis

1. **The four options are not in the teachers' bank.** The card and the answer line use the short form printed in past board papers (analysis, point 2). It is still to be confirmed by the teachers. Nothing else is added to their question; the text below is theirs, word for word (checked in Python).
2. **The teachers' answer is right** and is kept in their words. Only the verdicts ("So A is true") move into the heads of the points, as the subject guide does.

## Marks table

The board scheme gives the one mark for the correct option only.

| Mark step | Marks | Who |
|---|---|---|
| Answer line: (A) with the option's words | 1 | **student** (mcq, scene s03) |

The three decisions behind that line:

| Decision | Who | How |
|---|---|---|
| What the car is: a closed conducting shell (the ground for Check A) | **student** | `catch` on the question card, s02 |
| A is true | Sir, in the praise line of s02 | it follows at once from what the student caught |
| R is true | **student** | inside the final mcq: (C) and (D) stay open |
| R explains A (the Link) | **student** | inside the final mcq: (A) against (B) |

1 of 1 mark steps and 3 of 4 decisions are the student's. The final answer is the student's.

## The copy on the board (the exam answer)

| # | Block | Head / text | Mark | Written |
|---|---|---|---|---|
| 1 | `point` | head "Check A: true" · text "The metal body of the car is a **closed conducting shell**. The charge of the lightning flows over its **outer surface** to the ground and does not enter the inside." | | s02, when the catch is right |
| 2 | `write`, red, `size: sm` | Even if both are true: test 'A because R' | | s03, as Sir says it (the trap, where it bites) |
| 3 | `point` | head "Check R: true" · text "For a closed conducting shell with **no charge inside**, the field everywhere inside is **zero** (**electrostatic shielding**)." | | s03, praise line |
| 4 | `point` | head "Link: R explains A" · text "The person is safe exactly because the field inside the shell is zero." | | s03, praise line |
| 5 | `write`, green, `wrap: true` | Answer: (A) Both A and R are true and R is the correct explanation of A | 1 | s03, praise line |

- 5 lines (a 1-mark copy has 3 to 6). Marks: 1 = 1.
- Checked in Python: the three texts are in the bank word for word (157, 115, 70 characters; limit 200); heads 13, 13, 18 (limit 48); the red line 41 (limit 44); the answer line 71 (limit 110).
- Heads begin "Check A", "Check R", "Link", in this order (`subjects/physics/checks.py`). No Given block, no formula, no number.

## The question card

```
"text": "Assertion (A): A person sitting inside a [[car|closed car]] [[safe|is safe]] if [[strike|lightning strikes]] the car.\nReason (R): The [[field|electrostatic field]] inside a [[shell|closed conducting shell]] [[zero|is zero]]."
"options": ["(A) Both A and R are true and R is the correct explanation of A.",
            "(B) Both A and R are true and R is not the correct explanation of A.",
            "(C) A is true but R is false.",
            "(D) Both A and R are false."]
```

- Sir marks while reading: `car` underline, `safe` highlight (A's claim), `zero` highlight (R's claim).
- **Never marked by Sir: `shell`** (it is the answer of the catch) **and `field`** (a catch option).
- `strike` is a piece only so that it can be marked later if a reviewer wants; it is not used.

## Figure: `car` (one, in section 2, `size: "s"`)

Not in the bank and not needed for the mark, but the whole question is seeing a car as a shell, and it gives the board something to show while Sir sets up the last ask. Computed SVG (`fig_car.py` in the lesson folder), 400 wide, about 170 high, no numbers.

| Part | What | Appears |
|---|---|---|
| `car` | the body as ONE closed outline (no windows drawn), two wheels, the road line with the label "ground", a seated person inside | s03, sentence 0 |
| `bolt` | a zigzag stroke from the top edge to the roof, label "lightning" | s03, sentence 0 |
| `flow` | arrows along the OUTSIDE of the outline from the strike point, down both ends, on to the road; label "outer surface" | s03, sentence 0 (A is already judged in s02, so it gives nothing away) |
| `e0` | the label "E = 0" inside the body, green | s03, praise line, with Check R. **Hidden until then.** |

The status line under the figure says "no charge inside the shell" (blue) in s03 sentence 1, then "E = 0 inside: shielded" (green) in the praise line.

## Scenes

Two sections (enough for 1 mark). Pattern of turns: tell, ask (catch), ask (mcq).

| section | scene | tell / ask | what Sir explains or demonstrates | what is written on the board | ask kind + prompt | options (✓ / the mistake each one catches) | why this ask, here |
|---|---|---|---|---|---|---|---|
| question screen | intro | tell | Hook card: "A thunderstorm, and you are in a car. Stay inside or get out? This 1-mark question decides." Two sentences: the storm and the car as a question (he does NOT say the car is safe: that is Check A); "chalo saath me dekhte hain". | hook title "Class 12 · Electric Charges and Fields · 1 mark" | | | |
| 1 · "Check A: the car" | s01 Read A and R | tell | Reads A, then R, once each. Two sentences. He reads "closed conducting shell" aloud but does not mark it. | `question` at 0 · underline `car` at 0.3 · highlight `safe` at 0.55 · highlight `zero` at 1.8 | | | |
| 1 | s02 What the car is | **ask** | Set-up (2 sentences): the body of the car is metal, and this metal covers the person on every side. Then the question: R already has the physics name of such a body, which words? | at `ok:1.3`: `point` Check A (copy line 1) | **catch**, device `trap-word`. Prompt: "Which words in R name the car's metal body?" | `shell` "closed conducting shell" ✓ (2nd of 3) · `field` "electrostatic field": takes the quantity for the body; nudge: that is what R gives a value for, not a body · `zero` "is zero": takes R's claim for the body; nudge: that is the value of the field, the name of the body is needed | Nothing in the question says "metal" or "shielding". Seeing that "closed car" in A and "closed conducting shell" in R are the same thing is the competency, and it is what makes Check A and the Link possible. A phrase on the question card that decides the answer is exactly what `catch` is for. |
| 2 · "Check R and the Link" | s03 Field inside, then the option | **ask** | Bridge "Ab R dekho" (next step). Sentence 0: draws the car, the stroke on the roof, the charge running over the outer surface to the ground (recalls Check A on the figure). Sentence 1: no charge came inside the shell, so is the field inside zero or not? Sentence 2, the trap in context: even if both are true, read "A because R" as a test, then choose the option. | `fig car` at 0 · show `car` 0.2 · show `bolt` 0.4 · show `flow` 0.65 · `status` "no charge inside the shell" (blue) 1.3 · red `write` sm (copy line 2) 2.4 · praise line: `point` Check R `ok:1.3`, show `e0` `ok:1.5`, `status` "E = 0 inside: shielded" (green) `ok:1.6`, `point` Link `ok:2.3`, `write` wrap Answer with mark 1 `ok:3.2` | **mcq**, device `why`. Prompt: "Which option is correct?" | "(A) Both true, R explains A" ✓ · "(B) Both true, R does not explain A": the rubber-tyres belief (mistake 1), also "lightning is not electrostatics" (2) and "R is only for a sphere" (6); nudge: the stroke has already crossed all the air from the cloud to the car, so the small gap at the tyres does not stop it; read "A because R" again · "(C) A true, R false": "a charged car must have a field inside" (mistake 3); nudge: look where the charge sits, on the outer surface or inside · "(D) Both false": "metal conducts, so the car is the worst place" (mistake 4); nudge: the charge left along the outer surface, Check A is on the board | The only marked line, so it must be the student's. R's verdict is NOT written before this ask, so all four options are live and each wrong one is a real mistake from the analysis. The printed order (A) to (D) is kept, as on the card. |
| end | end | tell | Bridge "To yaad rakho…". Three short sentences, one per remember point, in order. Ending `exam-tip`. | end title "Safe inside the car: option (A)" · the three remember points as he says them (`remember_at` 0.5, 1.3, 2.4) · end card "Full marks: the letter and its words." | | | |

**Praise lines (they write the copy, so their content is fixed):**
- s02: "Sahi pakda!" · the metal body of the car is a closed conducting shell · the charge of the lightning goes over its outer surface to the ground and does not come inside, so A is true.
- s03: "Bilkul!" · no charge inside, so the field everywhere inside is zero, this is electrostatic shielding: R is true · the person is safe because of this zero field, so R is the reason for A · answer (A), with the option's words. Sir says "electrostatic shielding" here for the first time, as the point is written.

**Hints:** s02: metal lets charge flow; what is such a material called? Look for that word in R. · s03: make one sentence, "The person is safe because the field inside the shell is zero", and ask whether it reads true.

**Remember (3):** "Closed metal body = closed conducting shell" · "Test the Link: read 'A because R'" · "Write the letter and the option's words".

## Explain-before-ask

- **s02 (catch):** Sir has read both statements and underlined "closed car". He then supplies the two facts the question leaves out: the body is metal, and it covers the person on every side. Only then does he ask for the words in R. The answer is not on the board: `shell` is never marked, Check A is written only after the answer, and no word card may contain it (see the notes).
- **s03 (mcq):** Check A is on the board. Sir draws the car and shows the charge on the outer surface, says that no charge is inside (the condition R needs), and gives the test for the Link ("A because R"). He does not say whether the field is zero and he does not write Check R: that verdict and the Link are the student's. "E = 0" on the figure stays hidden.
- **The trap** of this pattern (both statements true, yet the student must still decide whether R is the reason) is named in one red line at the moment of choosing. No wrong answer is written first. The rubber-tyres belief is met only in the nudge for (B), where it bites; it is not told as a side story.
- **(B), (C), (D) are planned**, as the guide asks: each has its own mistake and its own nudge. No changed statements (R′, A′) are shown: a 1-mark lesson has no room, and they are another question.

## Variety

| Choice | Value | Why |
|---|---|---|
| hook | `real-life` (assigned) | the question is a real scene: a car in a thunderstorm. Ledger: used once, in another chapter (c12-tir-bulb-tank-01) |
| opening | `given-first` | fixed for exam-first. An Assertion–Reason copy has no Given block, so the first scene reads the card |
| skeleton | `exam-copy` | fixed |
| exam | `copy-on-board` | fixed |
| ending | `exam-tip` (assigned) | the mark is lost by writing only a letter or by skipping the Link test. Ledger: used once (budget 1 in 2) |
| s02 | `catch` · `trap-word` | the assigned first choice, and it truly fits: the answer turns on matching a phrase in R to a phrase in A. Ledger: catch 0 of 5, trap-word 0 |
| s03 | `mcq` · `why` | plain mcq on the printed options; the live decision is whether R is the reason. No bet (left to the other lessons) |

- **Why not `lightning`:** it is an end-of-lesson recall round. Here the three verdicts are the solving itself, and with a catch and the answer mcq the two asks allowed for 1 mark are used up.
- **Ask kinds and positions:** tell, catch, mcq. One special interaction. The right option is 2nd of 3 in the catch and 1st of 4 in the mcq; the mcq keeps the printed order (A) to (D) because the letters are the exam's.
- **Against the other lessons:** no other lesson of Chapter 1 exists. No lesson in the library has a catch or the device `trap-word`. c12-tir-bulb-tank-01 has the same hook and ending ids, but it is Ray Optics, a 3-mark numerical with slider, pick and tiles, and another topic; its hook is a pool light and its tip is "every step on its own line", ours is a storm and "the letter and its words". The two lessons planned alongside (Dual Nature, Moving Charges) were given other hooks, endings and interactions (order, bet, sort, pick).
- **Praise openers:** "Sahi pakda!" and "Bilkul!", once each.
- The run of `compare.py` after the first draft is the check.

## Length

About 1.5 minutes. Main path, with a draft of every line counted in Python: intro 25 words · s01 28 · s02 29 + praise 27 · s03 44 + praise 39 · end 28 = **220 words, about 96 s** (target 40 to 100 s; the validator fails above 112 s, which is 257 words). Keep the main path at or under 230 words (100 s); it is close to the top of the range, so every added word must replace another. 2 asks (the profile allows 1 to 2). Nothing may be added: no Gauss's law, no "Faraday cage", no skin effect, no potential, no open jeep.

## Notes for the writer

- `"pattern": "misconception-check"`, `"format": "assertion-reason"`, `"topic": "Electrostatic shielding"`, `"source": {"label": "Competency-based question"}`, `style` as in the table.
- **Word cards must not give the catch or the verdicts away.** No card may contain "closed conducting shell", say that a car body is a shell, or explain "electrostatic shielding". Safe cards: Assertion, Reason, correct explanation, electrostatic field, lightning.
- Section 1 holds the question card (the catch needs it there). Section 2 holds the figure, pinned. If the pinned figure with two points and the answer line is crowded at 360 × 640, keep `size: "s"` and tell the screen reviewer; do not drop a copy line.
- The mcq options are the short labels above (27, 35, 19, 14 characters); the full wording is on the card and in the answer line.
- Sir says "A", "R", "option A"; "E equal to zero"; never "Faraday cage".
- Open item for the teachers: confirm the wording of the four options.

## Changes after review round 1
- Scene s04 "Write the answer" (no ask, section 2, figure still pinned) now writes Check R (0.35), the Link (1.3) and the Answer line [1] (2.3) with the card closed, so all three are readable at 360x640. The s03 praise is "Bilkul!" + "Andar charge nahi, to har point par field zero hai." with `e0` at ok:1.6 and the green status at ok:1.75. Main path 226 words.
- Figure `car`: the charge flow (arrows, dashed jumps, "outer surface") is orange (#DD6B20, label #C05621), not red; red on this board is only the trap line.

## Needs
- Voice: s01, s02, s02_w0 (wrong cuts in the 17:54 take) and s03_ok, s04 (new text) are not recorded: on 2026-12-16 the Gemini project returned 402 "no credits left". After funds are added: `python3 pipeline/steps/step06_voice/voice.py c12-phy-electric-charges-01 --only s01,s02,s02_w0,s03_ok,s04 --force --batch 1`, then `check_speech.py`, build, test, and record the video again.

## Reshaped for rules version 2 (21 December 2026)

Rewritten after the teachers' review (`pipeline/rules/teacher-review.md`); the script is in `reshape_rules2.py`, which rewrites `lesson.json` (question, figure and word cards are kept). Where this section and the plan above disagree, this section is what the lesson does.

| | Before | After | Limit (1 mark) |
|---|---|---|---|
| Voice on the main path | about 108 s recorded (219 words) | 53 s recorded (164 words) | 75 s |
| Asks | 3: lightning, catch, mcq | 2: lightning, mcq (the paper's options) | 1 or 2 |
| First ask | after the opening story (not measured) | 14 s | 20 s |

**What was cut, and why**
- **The catch ask** (tap "closed conducting shell" on the question card): a third ask for one mark, and a tap on words that earned no mark of its own. Sir now writes Check A with that phrase in bold.
- **The section that only brought the question card in** for the catch. Two sections are left: The strike, and Check A, Check R, Link.
- **Long praise and the long ending.** After a right answer: one word and the reason (11 words). The end is the one trap (test "A because R" even when both are true) and the tip to write the option's words: 25 words.

**What stays**
- The true or false round as the first ask (14 s): the student judges A, the tempting wrong idea ("the charge passes through the person") and R before anything is written. These are Check A and Check R of the teachers' answer.
- The last ask is the paper's own card (`"paper": true`): the four standard options (A) to (D), in order. Sir says "option A, dono true, aur R correct explanation hai": the letter with its words.
- The end board shows the model answer (`"end": {"answer": true}`).

**The copy:** Check A: true · Check R: true · the red line "Both true? Now test 'A because R'" · Link: R explains A · Answer: (A) with its words [1].

**Changes on 21 December (third pass: the outsider test, figures, taps)**
- **Outsider test (R7):** both asks stay. The true or false round needs the chapter (the charge of a conductor runs over its outer surface; the field inside a closed conducting shell is zero); the last ask is the paper's own card and needs "R explains A".
- **Figure rule (nothing decorative, nothing behind a label):** the rain is no longer shown (its streaks ran behind "lightning" and "outer surface"); the hills, trees, tufts of grass, the two side clouds and the splashes were taken out of `fig_car.py`. Left: the storm cloud, the stroke, the car with the person inside (the question's own picture), the road and "ground". The cloud and the road are there from the first moment, so the figure never shows an empty box.
- No word of the voice changed: the 14 clips recorded earlier stay.

**Changes on 21 December (fourth pass: ask review 1, `review/ask-review-1.md`)**
- **Order (fix 1):** the paper's four options now come first, before anything on the board says "true". The board shows only A and R as the question prints them; the student decides A, R and the link, as in the exam. Then the strike and the true or false round; Check A, Check R, Link and the answer line are written last, as the proof. This replaces "What stays" above.
- **Nudges (fix 2):** (C) and (D) give the physics (closed conducting shell with no charge inside, electrostatic shielding; the metal body is a conductor and the charge goes over its outer surface), not "read the board". The idle hint no longer says the answer.
- **The three statements (fixes 3, 4, 5):** "The rubber tyres are what keep the person safe." (false) · "The charge flows only over the outer surface of the metal body." (true) · "The field inside is zero only if the car is earthed." (false). They separate option (A) from (B). Prompt: "3 statements. Tap True or False for each." Sir says "check karo", not "parkho".
- **Option (B) (fix 6):** "Both A and R are true but R is not the correct explanation of A." (it read "and R is not"). The bank prints no options for this question; the four are the standard ones.
- **Not done:** a one-line reason after each wrong tap of the round. The player's true or false round has no line for a single card; Sir gives the reason once, after the round ("the charge went to the ground over the outer surface: the tyres play no part").
- By its words: 64 s of 75 s; first ask at 16 s; 2 asks (mcq with the paper's options, true or false).
