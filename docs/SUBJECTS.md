# Subjects: what is special, what the teachers said, what to copy

22 December 2026

This file is for whoever makes the next lessons in any of the 10 Class 12 subjects without having been part of the work so far. Read `CLAUDE.md` and `README.md` first for the 11 steps and the folders.

How this file relates to the others:

- **`subjects/<slug>/guide.md` stays the full prompt** for a subject: who Sir is, the exam copy with the bank's model answers as board blocks, pattern by pattern, chapter by chapter, figures, the reviewer's list and the teacher's comments. Every agent that analyses, plans, writes or reviews a lesson reads it. This file is a summary of it. Where they differ, the guide wins.
- **[`teacher-review-2026-12.md`](teacher-review-2026-12.md) has the full teachers' review**: every comment, the cause found, the fix and the check. The teachers' own words are in [`teacher-review/teachers-notes-2026-12-21.txt`](teacher-review/teachers-notes-2026-12-21.txt). The rules that came out of it are [`../pipeline/rules/teacher-review.md`](../pipeline/rules/teacher-review.md) (rules version 2, R1 to R12 and checks C1 to C13).
- Each subject below has the same five parts: what is special, what the teachers said and why it happened, what we changed, lessons to copy, and what is still open.

Numbers in the lesson tables ("voice 62 s of 75 s", first ask) are from `python3 pipeline/steps/step05_validate/rules2.py <id>` run on 22 December 2026. The final-check verdict is the last `Verdict:` line of the lesson's `review/final-check.md`. Lessons are still being fixed while this is written, so run both again before you rely on them.

Question numbers in the review (Q1, Q2, Q3) follow the order on the teachers' review page. The mapping to lesson ids is given in each subject's table.

---

## Rules every subject shares

| Rule | In one line | Where it is |
|---|---|---|
| Budget by marks (R6) | 1 mark: 75 s of voice, 1 or 2 asks. 2: 120 s, 2. 3: 150 s, 2 or 3. 4: 210 s, 3 or 4. 5: 240 s, 4. 6: 300 s, 4 or 5. 8: 360 s, 5. First ask within 20 s. | `pipeline/rules/teacher-review.md` (R6), checked by `rules2.py` (C6) |
| Short talk (R7) | Sir talks at most 45 s at a stretch; something is written or asked after every three sentences. | `teacher-review.md` (R7), `rules2.py` (C11) |
| Every ask earns a mark (R7) | An ask is a step the marking scheme rewards, or the trap. No warm-ups. At most one ask in three is choose-one (mcq, two, lightning). | `teacher-review.md` (R7), `rules2.py` (C11) |
| The outsider test (R7) | Someone who never studied the chapter must not be able to answer an ask from the screen: no finishing arithmetic Sir set up, no reading off the board, no option that repeats the last line. Ask before the answer is on the screen. | `teacher-review.md` (R7), `CLAUDE.md`, `rules2.py` ("outsider arithmetic", under C11) |
| No guessing a plain fact (R7) | A fact cannot be reasoned out; use the figure or the question's words. | `teacher-review.md` (R7) |
| Short feedback (R8) | After a right answer: one word and the reason, 15 words / 6 s at most. After a wrong answer: one nudge, 18 words / 7 s at most, pointing to a place on the board, ending "phir socho". End: 10 s at most. | `teacher-review.md` (R8), `rules2.py` (C11) |
| Short sentences (R8) | At most 16 words a sentence, one idea each; each kind of line has its own voice direction. | `teacher-review.md` (R8), `pipeline/steps/step06_voice/voice.py` |
| Everything spoken is written (R9) | Every calculation Sir says is a written line or side working in that scene; every reason is a short note beside its line. | `teacher-review.md` (R9), `rules2.py` (C7) |
| The board is the exam answer (R10) | Each part ends with its exam answer in points with the marks, about two lines a mark; the end card shows the full model answer (`"end": {"answer": true}`). | `teacher-review.md` (R10), `rules2.py` (C8), `pipeline/rules/schema.md` |
| The paper's own options and letters (R3) | An MCQ or Assertion–Reason part is answered on a card with the paper's options, letters and order (`"paper": true`). Sir names an option by its words and its letter. | `teacher-review.md` (R3), `pipeline/rules/schema.md`, `rules2.py` (C3) |
| The book's words first (R11) | A term is first stated in NCERT's words (or the prescribed book's), then one example. | `teacher-review.md` (R11) |
| Class 12 tone (R8, R12) | The student is 17, a few weeks from the board exam. No childish stories, cartoons or "younger sibling" tone. | `teacher-review.md` (R8), `voice.py` (persona) |
| Clear taps (R4) | Tap spots at least 48 px at 360 px wide, visibly marked; the card names the choices and their number; tick and cross buttons for marking a copy; at most one panel ask (examine, sort, order, cell) per 3 marks. | `teacher-review.md` (R4), `pipeline/steps/step08_test/test.js` (C4) |
| A clean screen (R12) | The figure, the lines being written, one card. Nothing cut off or overlapping at 360x640, 390x844, 1280x720. | `teacher-review.md` (R12), `test.js` (C13) |
| English on screen, Hinglish voice | Everything written on screen is English, never Devanagari. Sir speaks Hinglish with everyday English words ("small", "equal"). | `pipeline/rules/lesson-rules.md` (language table), `CLAUDE.md` |
| No timers | No ask runs against a clock; no line says "in twenty seconds". | `pipeline/rules/lesson-rules.md` ("No timers, nothing answered for the student") |
| Never answer for the student (R1) | "Correct!" only after a right answer. The player never fills in an answer: the last option left glows and waits. After about 15 s Sir nudges once, then waits. | `teacher-review.md` (R1), `lesson-rules.md`, `pipeline/player/engine.js` |
| Voice clips say exactly their words (R2) | A clip starts and ends with its own words; no silence over 1.5 s; pace 1.8 to 3.6 words a second. | `teacher-review.md` (R2), `check_speech.py`, `clipcheck.py` (C2, C5) |
| A teacher first (C12) | One lesson of a subject goes to its teacher on the review form before the rest are made. | `teacher-review.md` ("Three standing rules"), `docs/teacher-review/review-form.md` |
| Fresh eyes | The agent that wrote a lesson never reviews it; an independent final check (`review/final-check.md`) must end `Verdict: PASS` before anyone sees the lesson. | `CLAUDE.md`, `pipeline/steps/step09_review/final-check.md` |

---

## Physics

Guide: [`../subjects/physics/guide.md`](../subjects/physics/guide.md) · settings: `profile.json` · checks: `checks.py`. No subject `blocks.js` or `tools/`.

### What is special

- **The copy, by type:** MCQ (deciding idea, relation, why the other options fail, answer line); Assertion–Reason (Check A, Check R, Link, answer line); numericals with Given once, Formula used, working, result; a case-based study of 4 marks with a short working and an answer line per sub-part; a 5-mark derivation with the law, the figure and bold step labels.
- **Where the mark sits:** on the last line of a step. Given and Formula used rarely carry marks. In Physics a law in words, a reason sentence or the figure of a derivation may carry a mark (`profile.json`, `formats`).
- **One operation per line**, and the last line has the unit and, where asked, the nature or direction. The bank writes only "Answer: (C)"; the lesson writes the letter and the option's words.
- **Before any number:** say what stays constant (Q after "disconnected", frequency on refraction) and which way a thing points.
- **Signs and symbols:** u is negative for a real object; f, v, m and charges carry signs. One meaning per symbol in a lesson (I, m, e, ν against v).
- **Screen:** × for multiply, powers of ten in braces (10^{−6}, never 3e8), units in index form (m s^{−1}), the degree sign on sin 45°. eV to J is written where the change is made.
- **Typical traps** (guide, section 5): intensity changes the current, not K_max; "disconnected" fixes Q, not V; same kinetic energy is not same speed; the sign of u.
- **No calculator:** every step can be done by hand or from a table. The bank's known doubts (Ch 7 Q6, Ch 13 Q2, Ch 8 Q3) are not copied.

### What the teachers said, and why it happened

Q1 = `c12-phy-electric-charges-01`, Q2 = `c12-phy-dual-nature-01`, Q3 = `c12-phy-moving-charges-01`.

| The Physics teacher said | Why it happened (from the review) |
|---|---|
| "The solution is lengthy and little boring. (common)" | Voice alone ran 1.8, 4.6 and 6.5 minutes. In Q3 Sir talked for 93 s without an ask. |
| "Here option A is correct but in the audio teacher said option C is correct … He should say option A.) No electron comes out is correct." | Part (iv) of the paper has four options (A) to (D), and (C) is right. The card showed three re-worded options in a new order, lettered A to C by the player. Sir's "option C" meant the paper's letter; he also said "option D bhi galat hai" when the card had no D. |
| "Tone is not so engaging" | Every clip was recorded with one style note, so hook, question, praise and correction sounded alike. Sentences averaged 14 words; 113 of 728 ran over 18. |

### What we changed

- **R3 and the `"paper": true` card:** a part that is an MCQ shows the paper's own options, letters and order; Sir says the letter with the words ("option C, no electrons are emitted"). Checked by C3 in `pipeline/steps/step05_validate/rules2.py`. Field in `pipeline/rules/schema.md`.
- **R6 budget and R7 short talk** (C6, C11), and **R8**: a voice direction for each kind of line and the Class 12 persona in `voice.py`; sentences of 16 words at most.
- **`subjects/physics/checks.py` enforces:** every Given value has its unit; u, v and f carry their sign in ray optics; a marked result line ends with a unit, not a bare number; MCQ, case and Assertion–Reason copies have "Answer: (B)" followed by the option's words; Assertion–Reason cards print the four options and the copy has Check A, Check R and Link; compound units in index form; sin, cos and tan of a number carry the degree sign.

### Lessons to copy

| Lesson | Chapter | Marks · pattern | Asks (kind / device) | What it shows well | Final check |
|---|---|---|---|---|---|
| [`c12-phy-electric-charges-01`](../lessons/physics/c12-phy-electric-charges-01/) | 1 Electric Charges and Fields | 1 · misconception-check (Assertion–Reason) | mcq / why, the paper's four options; lightning / quick-recall (3 true or false cards) | The student makes all three decisions (A, R, the link) on the paper's options before any verdict is written; Sir names "option A" with its words. Voice 62 s of 75 s, first ask at 16 s. | PASS (after one FIX: a true/false card was keyed True for a statement the board contradicts) |
| [`c12-phy-dual-nature-01`](../lessons/physics/c12-phy-dual-nature-01/) | 11 Dual Nature of Radiation and Matter | 4 · situation-application (case) | mcq / compute (paper); tiles / next-step (graph slope); mcq / predict-then-see (paper); mcq / why (paper) | The lesson the Physics teacher complained about, rebuilt: one ask per sub-part, three on the paper's own cards; the V_0–ν graph is computed from real numbers. Voice 132 s of 210 s. | PASS (after one FIX: a graph label read as ħ, the end figure covered the model answer, a 1 px height jump) |
| [`c12-phy-moving-charges-01`](../lessons/physics/c12-phy-moving-charges-01/) | 4 Moving Charges and Magnetism | 5 · standard-derivation-or-proof | pick / predict-then-see (which part of dB cancels, on the figure); tiles / next-step (cos θ); mcq / compute (B_0); tiles / compute (x) | A derivation where the student does the steps that carry marks: the cancelling component, the ratio, the results. Voice 155 s of 240 s. | PASS (after one FIX: the end model answer lacked the formula lines; a cross sat on a dimension line) |

**Older Physics lessons (before rules version 2).** `c12-tir-bulb-tank-01` (named in `CLAUDE.md` as the exam-first numerical to copy), `c10-electricity-parallel-01` and `c12-prism-min-deviation-01` (finished videos), `c12-lens-real-double-01` and `c12-tir-three-liquids-01` do not declare `"rules": 2` and have no final check. `rules2.py` finds them over budget today: for example the prism lesson has 252 s of voice for 120 s and its first ask at 92 s; the Class 10 lesson has 6 asks for 3 marks. Copy their board layout, figures and signature interactions (`circuit`, `aim`, `order`, `two`), not their length or feedback.

### Still open

- From `pipeline/KNOWN-ISSUES.md`: the "XP in this question" chip half under the end card (moving-charges, dual-nature); the answer card still says "Tap to answer" after a right answer (dual-nature); the pick card's list of choices loses subscripts (moving-charges); a card can slice the last line of a long point at 360x640 (moving-charges).
- `aim` is prism-only; `circuit` handles one series group and one parallel group only.
- The dual-nature final check notes three clips still a little over R8 seconds (`s08_ok` 6.6 s, `s02_w3` and `s08_w3` 7.4 s), though inside the word limits.

---

## Chemistry

Guide: [`../subjects/chemistry/guide.md`](../subjects/chemistry/guide.md) · `profile.json` · `checks.py` · tool: [`../subjects/chemistry/tools/smiles.py`](../subjects/chemistry/tools/smiles.py) (draws organic structures from SMILES with RDKit; `--check` prints the formula and molar mass to verify a drawn structure).

### What is special

- **The bank's shape:** ten chapters with the same six questions: Q1 MCQ (1), Q2 Assertion–Reason (1), Q3 (2), Q4 (3), Q5 and Q6 (5). There is no 4-mark passage question. Step marks are printed at line ends.
- **The copy, by type:** a numerical is `given`, "Formula :", values put in, "∴ answer with unit". "Identify A, B, C" is one line per compound, "(A) = formula (name)", ½ each, then one equation per line. A conversion earns 1 mark even with three steps. A complex has labelled lines (structural formula, IUPAC name, hybridisation, magnetic behaviour).
- **Sir counts before he calculates:** ions for i, electrons for n, written on the board ("K_2SO_4 → 2K^{+} + SO_4^{2−}, so i = 3"), never announced.
- **Screen:** every formula has its subscripts and every ion its charge; the arrow is →, with the reagent and condition on it; units in index form; kelvin in every formula, never °C.
- **Reviewer's list:** equations balanced in atoms and charge (count in Python); the right reagent and condition (aqueous or alcoholic KOH, 413 K or 443 K); the right colours (chromate yellow, dichromate orange); the answer ends at what is asked (S_8, not 256 g mol^{−1}); E°_{cell} = E°_{cathode} − E°_{anode}.
- **Typical traps:** the wrong i; °C in π = iCRT; stopping early; iodoform without CH_3CO–; an order written in the wrong direction (pK_b against basic strength).
- **Asks:** never `circuit` or `aim`. Since 21 December, no confidence step (`"bet": true`) and no guessing asks (`estimate`) in Chemistry: every ask is a step of the answer.

### What the teachers said, and why it happened

Q1 = `c12-chem-d-block-01`, Q2 = `c12-chem-carbonyl-01`, Q3 = `c12-chem-solutions-01`.

| The Chemistry teacher said | Why it happened |
|---|---|
| "Lack of student engagement." | In Q2 the first ask came after 82 s of Sir talking. In Q3 one stretch of talk ran 77 s. |
| "Answers and explanations should be concise, clear, and presented in a point-wise format to help students … frame appropriate answers in examinations." | The board grew as Sir spoke (92 items in Q3). The exam answer was spread over the whole board and never shown as one clean answer. |
| "Marked answer is wrong but still showing correct in question 3 part (ii)" (screenshot `docs/teacher-review/chemistry-q3-wrong-guess-shows-correct.png`) | The player gave the closing line of every ask a green "Correct!" heading, and the guess ask never told the player the guess was far off. One line of code, shared by 5 lessons. |

### What we changed

- **R1 and C1:** a far-off estimate now shows "Your guess … · Answer …" (`pipeline/player/asks.js`); the `--wrong` screen test fails if "Correct" appears after a wrong answer.
- **R10 and C8:** each part ends with numbered points with the marks; the end card shows the full model answer.
- **R7:** first ask within 20 s, no talk over 45 s.
- **Chemistry guide, from the project owner on 21 December** (after the reshaped d-block lesson): no confidence step and no guessing asks.
- **`subjects/chemistry/checks.py` enforces, on everything written on screen:** subscripts in formulas; charges as superscripts; markup the player can render; units not flat or with slashes; equations with → (no ASCII arrows, no "=" as the arrow, conditions on the arrow) and a "reaction" answer that has an equation; cell notation with states, concentrations and the salt bridge; complex names (ammine, -ido ligands, oxidation state); numericals with the temperature in kelvin and a "∴" answer line with its unit.

### Lessons to copy

| Lesson | Chapter | Marks · pattern | Asks (kind / device) | What it shows well | Final check |
|---|---|---|---|---|---|
| [`c12-chem-d-block-01`](../lessons/chemistry/c12-chem-d-block-01/) | 4 The d- and f-Block Elements | 1 · situation-application (MCQ in a lab story) | mcq / why, the paper's card | A 1-mark lesson with one ask that decides the answer; voice 54 s of 75 s, first ask at 12 s. | PASS (after one FIX: option D cut at 360x640, a test tube drawn empty, an unbalanced note line) |
| [`c12-chem-carbonyl-01`](../lessons/chemistry/c12-chem-carbonyl-01/) | 8 Aldehydes, Ketones and Carboxylic Acids | 3 · identify-from-case | sort / given-or-asked (does A have the group); tiles / next-step (which product is the yellow precipitate B); tiles / compute (molecules of I_2) | Clue-to-compound reasoning where each ask is a mark. Lesson learned: lettered options A, B, C clashed with compounds named A, B, C, so the ask became letter-less tiles. | PASS (after one FIX) |
| [`c12-chem-electrochemistry-01`](../lessons/chemistry/c12-chem-electrochemistry-01/) | 2 Electrochemistry | 4 · source-analysis (case) | tiles / units-or-sign (anode and its sign); pick / predict-then-see (where the salt-bridge anions go); cell / where-in-grid (when the cell runs backwards); mcq / compute (E°_{cell}) | A model lesson made from the chapter-wise bank (`chem-ch02-q016`); a grid ask that replaced one which failed the outsider test; the E° data is put on the figure so it is on screen at the ask. | PASS (verdicts FIX, PASS, FIX, PASS) |
| [`c12-chem-solutions-01`](../lessons/chemistry/c12-chem-solutions-01/) | 1 Solutions | 5 · multi-step-numerical | mcq / why (what i = 0.5 means); tiles / compute (particles from K_2SO_4); examine / be-the-examiner (tick or cross each line of a copy); sort / choose-formula (top or bottom of the fraction) | The lesson where the teacher saw the false "Correct!", rebuilt with no guess; i is counted on the board; the student builds the formula. | PASS (after one FIX: the end answer lacked unmarked working lines; a hint told instead of asking) |

### Still open

- `KNOWN-ISSUES.md`: the model answer card is narrower than the board at 1280x720, so units break across lines (solutions); section headings are upper-cased, which reads oddly with formulas; the "Earlier boards" pill can sit over a figure label while the board glides (carbonyl).

---

## Maths

Guide: [`../subjects/maths/guide.md`](../subjects/maths/guide.md) · `profile.json` · `checks.py`. No subject `blocks.js` or `tools/`.

### What is special

- **The bank has two types only:** Assertion–Reason of 1 mark (39) and case-based of 4 marks, split 1 + 1 + 2 with an OR in (iii), or 2 + 2. It prints no marks on any step; the split inside a part is our working rule. Teach one OR path.
- **The copy:** a "Let …" or "Given that …" line; each part label alone on its line; one step per line starting "=" or "⇒"; each part ends "Hence, …" in the story's words, with the unit. An Assertion–Reason copy checks A, checks R, says whether R explains A, then the option's full sentence and "Answer : (D)".
- **Sir names the method before he uses it** ("pehle type pehchano"). Choosing the method is the lesson; the arithmetic is still written in full.
- **Reviewer's list:** + C on every indefinite integral and dx on every ∫; log|x|; a principal branch; cofactor signs and adj A as the transpose; |kA| = k^n|A|; an arrow or cap on every vector; exact values kept; "sq. units".
- **Screen:** the minus sign −, not a hyphen; powers in braces (A^{−1}); matrices in `\mat{}` and determinants in `\det{}`; vectors with `\hat{}`.
- **Typical traps:** |2A| = 2|A|; adj A not transposed; + C dropped; which vector takes the 2 in a 2:1 split; limits not changed after a substitution.
- **Asks:** never `circuit` or `aim`. The student chooses the formula or property and gives the final value; Sir does not ask for arithmetic.

### What the teachers said, and why it happened

Q1 = `c12-math-integrals-01`, Q2 = `c12-math-determinants-01`, Q3 = `c12-math-vectors-01`.

| The Maths teacher said | Why it happened |
|---|---|
| "Questions ke solutions saare theek the but … kaafi baate jo muh se boli gayi wo likha nhi to solutions ke sabhi step likhne chahiye baki overall kafi accha tha." (All solutions were right, but much that was spoken was not written; every step should be written; otherwise quite good.) | Confirmed. In Vectors Sir added the three columns aloud (8 + 1, −2 + 2, 10 − 1) and only the result was written. The rule "internal division, so plus" was spoken, not written. The lessons had been written to keep the board light. |

The engagement measurements also found the longest talk without an ask in Maths Determinants: 120 s.

The **outsider test** came from Maths too, from the project owner on 21 December: the vectors board showed (9i+0j+9k)/3 and the ask was "Divide by 3".

### What we changed

- **R9 and C7:** every number Sir says in a calculation must be on the board in that scene; every reason is a short note beside its line ("internal division, so +"). The Maths guide's teacher section: Sir never does arithmetic only aloud.
- **R7, the outsider test:** `rules2.py` reports an ask that only finishes arithmetic Sir has set up.
- **`subjects/maths/checks.py` enforces:** markup that typesets (balanced braces, signed powers in braces, no plain a/b); dx on every integral; + C on an indefinite integral's answer; matrices in `\mat{}` with even rows and square determinants; vectors with `\hat{}`; no "x" or "*" for multiply outside copy lines; probabilities from 0 to 1 and distributions that add to 1; a warning on a decimal where exact values are kept.

### Lessons to copy

| Lesson | Chapter | Marks · pattern | Asks (kind / device) | What it shows well | Final check |
|---|---|---|---|---|---|
| [`c12-math-integrals-01`](../lessons/maths/c12-math-integrals-01/) | 7 Integrals | 1 · misconception-check (Assertion–Reason) | tiles / next-step (what √(10−x) becomes after x → a+b−x); mcq / why, the paper's four options | The paper's MCQ opens before the integral's value is on the board, so the student evaluates it; the end card shows all 15 lines of the solution. Voice 73 s of 75 s. | PASS (after two FIXes: the value was on the board before the MCQ; the end answer was one line) |
| [`c12-math-determinants-01`](../lessons/maths/c12-math-determinants-01/) | 4 Determinants | 4 · situation-application (case) | cell / where-in-grid (where a bill's number goes in A); mcq / compute (|A|, worked on paper); tiles / units-or-sign (cofactor A_{23}); mcq / next-step (row 1 of adj A, with the transpose trap) | Every minor's products written; asks on the guide's named traps; hints that ask for a definition without giving it. | PASS (after one FIX: two hints gave the method away) |
| [`c12-math-vectors-01`](../lessons/maths/c12-math-vectors-01/) | 10 Vector Algebra | 2 · formula-numerical | mcq / predict-then-see (R's position vector, worked on paper, one of 4); examine / be-the-examiner (tick or cross each line of a student's answer) | The lesson behind the teacher's comment and the outsider test, rebuilt: side workings as bracketed notes "(î : 8+1 = 9, ĵ : −2+2 = 0, k̂ : 10−1 = 9)". | PASS (after one FIX: a hint named the line; the end answer was two lines) |

### Still open

- `KNOWN-ISSUES.md`: the four-long-options card (`data-sz="xl"`) is taller than its content and at 360x640 covers the working above it (integrals); headings are upper-cased, so "(iii) (a)" shows as "(III) (A)".

---

## Biology

Guide: [`../subjects/biology/guide.md`](../subjects/biology/guide.md) · `profile.json` · `checks.py`. No subject `blocks.js` or `tools/`.

### What is special

- **Sir teaches from the diagram**, in NCERT's words ("template strand", "corpus luteum" stay English). He stays inside the question's story (the patient, the farmer, the family in the pedigree). In the reproduction chapters his tone is a doctor's.
- **Marks:** the bank gives marks per part only ([1], [1] + [1], [1] + [1] + [2]); a finer split is a sample. Every answer opens with the name or the verdict, then the reason. MCQ and Assertion–Reason end "Correct option: (B) full text".
- **Screen:** scientific names in italics; strand ends as 5′ and 3′ (the prime mark) with an arrow, 5′→3′; a cross is followed by its ratio or probability.
- **Reviewer's list:** swapped pairs (B- and T-lymphocytes, template and coding strand); pedigree evidence that names the people (II-2, I-1); the carrier chance of an unaffected child is 2/3, not 1/2; a stop codon is not an amino acid; "any two" means two; no label visible before the ask that needs it; a redrawn figure matches the bank's page.
- **Where asks sit:** on a mark-carrying line: the name line, the answer line of an MCQ, the ratio of a cross, a label of the figure. Sir writes the reason sentences.
- **Asks:** never `circuit` or `aim`. No guessing ask on a plain fact (how many chains, how many chromosomes): count or tap it on the figure.

### What the teachers said, and why it happened

Q1 = `c12-bio-molecular-basis-01`, Q2 = `c12-bio-health-disease-01`, Q3 = `c12-bio-inheritance-01`.

| The Biology teacher said | Why it happened |
|---|---|
| "Its a bit lengthy and lacks engagement, it can be concise." | Voice alone ran 2.1, 2.8 and 5.2 minutes, with 3, 4 and 6 asks. After every right answer Sir talked for about 14 s. |
| "Some glitch in voice while tapping on some options." | A tap while Sir spoke a nudge stopped his voice mid-word (built on purpose, so fast students could move on). Two clips in Q1 were also cut at the wrong sentence. |
| "Explanation in Q 1 and 3 is correct." | Nothing to fix. |
| Q2: "jab antibody ki number of chains guess karne ka pucha h tab wrong answer par correct bol ra h but explanation correct dera h" (on a wrong guess of the number of chains it says correct, though the explanation is right) | The same player fault as Chemistry: a green "Correct!" on every closing line. And a fact cannot be reasoned out by guessing. |

### What we changed

- **R1 and C1** (no "Correct!" after a wrong or far answer); **the voice fades over 0.2 s** on a tap instead of a hard cut (`engine.js`); **C2** checks every clip's first and last words.
- **R7:** no guessing ask on a plain fact. In the health-and-disease lesson the guess became a tap on the antibody figure.
- **R6:** budget by marks; praise cut to one short line.
- **`subjects/biology/checks.py` enforces:** scientific names in italics; no stray "*"; DNA and RNA sequences with their ends (5′– GAATTC –3′); a cross followed by its result; NCERT pictures with parts drawn on top and labels shown one by one; Assertion–Reason answer line with letter and full text, and three asks at most; MCQ answer line with letter and full text; every sub-part (a), (b), (c) labelled on the copy.

### Lessons to copy

| Lesson | Chapter | Marks · pattern | Asks (kind / device) | What it shows well | Final check |
|---|---|---|---|---|---|
| [`c12-bio-molecular-basis-01`](../lessons/biology/c12-bio-molecular-basis-01/) | 5 Molecular Basis of Inheritance | 1 · misconception-check (Assertion–Reason) | pick / where-on-figure (the template strand built continuously); mcq / next-step, the paper's card | A 1-mark lesson cut from 3 asks to 2: a tap on the replicating-fork figure, then the paper's option. Voice 61 s of 75 s. | PASS (after two FIXes: a board row's text was cut off; the screen test now fails a cut-off row) |
| [`c12-bio-health-disease-01`](../lessons/biology/c12-bio-health-disease-01/) | 7 Human Health and Disease | 2 · standard-diagram | pick / where-on-figure (where the antigen binds: P, Q or R); examine / be-the-examiner | The lesson with the false "Correct!", rebuilt without any guess: the student taps the figure and marks a copy. Voice 71 s of 120 s. | PASS (verdicts PASS, FIX, PASS: two hints rewritten) |
| [`c12-bio-inheritance-01`](../lessons/biology/c12-bio-inheritance-01/) | 4 Principles of Inheritance and Variation | 4 · graph-or-data-interpretation (pedigree case) | mcq / why (which fact proves recessive); tiles / what-if (if the gene were on X); sort / next-step (people into genotype boxes); mcq / compute (carrier probability) | A pedigree read by named people, with the 2/3 trap as the last ask. | PASS |
| [`c12-bio-biotech-principles-01`](../lessons/biology/c12-bio-biotech-principles-01/) | 9 Biotechnology: Principles and Processes | 2 · identify-from-case | tiles / compute (another palindromic sequence, 5′→3′); two / compare-answers (whose cuts are EcoRI's) | A model lesson made from the chapter-wise bank (`bio-ch09-q019`); passed at the first final check. | PASS |

### Still open

- The biotech final check leaves a question for the Biology teacher: whether "Eco" of EcoRI should be in italics (the teachers' model answer prints it plain).
- The health-and-disease final check expects a teacher may query the ¼ marks inside part (b); it is the only lesson with a ¼.

---

## Accountancy

Guide: [`../subjects/accountancy/guide.md`](../subjects/accountancy/guide.md) · `profile.json` · `checks.py` · board blocks: [`../subjects/accountancy/blocks.js`](../subjects/accountancy/blocks.js) (`journal`: Date, Particulars, L.F., Debit, Credit, with "Dr.", "To" and the narration; `account`: a T-account with "Dr." and "Cr.", totals level; with `partners` it becomes the Partners' Capital Accounts with a column per partner, the debit side above the credit side on a phone. Both can be revealed piece by piece as Sir speaks).

### What is special

- **The format is the answer.** In the bank 5 of 6 marks (Q6), 2½ of 4 (Q4) and 2 of 3 (Q3) sit on the journal, account or statement. Working notes come first; they earn ½ or nothing. There is no Given / To find block.
- **Sir rules the format first**, then fills it row by row and gives the reason for each side ("salary appropriation hai, isliye Appropriation Account ke debit me"). He never calls debit "minus" or credit "plus", and says amounts the Indian way.
- **Format conventions:** "To" on debit rows, "By" on credit rows; title and "for the year ended …"; narration starting "Being"; "A/c" after every account name; Indian commas (2,00,000); "₹" with a space.
- **Typical traps:** a charge (interest on a partner's loan, rent) put inside the P&L Appropriation Account; 6% used where the deed gives a rate; interest on capital allowed in a loss year; a wrong average period of drawings; commission on the wrong base.
- **Asks:** not on plain addition, the narration, or something the question never asked; watch for totals that give away closing balances. Never `circuit` or `aim`.
- **Pattern mix:** procedure-or-format is 42% of past-year questions.

### What the teachers said, and why it happened

Q1 = `c12-acc-partnership-basics-01` (1 mark), Q2 = `-02` (4 marks), Q3 = `-03` (6 marks).

| The Accountancy teacher said | Why it happened |
|---|---|
| Q1: "The video length is not appropriate and is too lengthy." "There are too many questions placed between the videos." | 1.8 minutes of voice and 3 asks (mark a copy, sort, choose) for a 1-mark Assertion and Reason. |
| Q1: "Over-simplifying the explanation caused confusion." | Sir used loose everyday wording for a term; the book's terms (charge against profit, appropriation of profit) came late. The clip before the last ask also lost its question, which played inside the wrong-answer line. |
| Q2: "The tap feature is not working." | Two tap spots were invisible boxes of about 34 by 29 px on a phone (the usual minimum is 44); nothing on the figure marked them. |
| Q2: "It is not playing/running properly." | Two of Sir's lines held silences of 3.7 and 3.2 s; the lesson looked stuck. |
| Q3: "There is a word fumble." | One clip held a sentence that belonged to the next line: Sir said the result before it was asked. |
| Q3: "It is not going back (rewind/back navigation is not working)." | The player could only repeat the current line. |

### What we changed

- **R11:** the book's term first, in the book's words (charge against profit, appropriation of profit, interest on capital, guarantee of profit), then one example with figures.
- **R4 and C4:** tap spots of 48 px with a pulsing ring and dot (`runtime.js`, `blocks.css`); the card names the choices. **C2 and C5** for clip boundaries and silences. **R5:** a previous-step button and "Steps so far" from the title (`app.js`).
- **R6:** 1 or 2 asks for 1 mark. The review doc's worked "1-mark lesson, before and after" is this Q1.
- **`subjects/accountancy/checks.py` enforces:** accounts whose sides add up to equal totals with "To" and "By"; journal entries with Dr. = Cr., a "Being" narration and "A/c"; Indian commas in every amount; Dr./Cr. statements that balance; no charge inside the P&L Appropriation A/c, each item on its side, the period line; drawings on the debit side of Capital A/cs; most marks on the format in a "table" answer, no Given block; ₹ on all amounts offered in an ask, or on none.

### Lessons to copy

| Lesson | Chapter | Marks · pattern | Asks (kind / device) | What it shows well | Final check |
|---|---|---|---|---|---|
| [`c12-acc-partnership-basics-01`](../lessons/accountancy/c12-acc-partnership-basics-01/) | 1 Accounting for Partnership: Basic Concepts | 1 · misconception-check (Assertion–Reason) | sort / choose-formula (each payment to a partner into its box); mcq / why, the paper's card | The answer to "too long, too many questions": 2 asks, voice 59 s of 75 s, first ask at 17 s; the book's terms before the judgement. | PASS |
| [`c12-acc-partnership-basics-02`](../lessons/accountancy/c12-acc-partnership-basics-02/) | 1 (same) | 4 · situation-application (case with four MCQs) | mcq / compute, mcq / next-step, mcq / what-if, each the paper's card | The paper's own options for a case of four MCQs. Part (iv) is written by Sir, not asked, because it follows straight from the rule of part (i). | FIX (final check of 22 December; the fix was being applied when this was written) |
| [`c12-acc-partnership-basics-03`](../lessons/accountancy/c12-acc-partnership-basics-03/) | 1 (same) | 6 · procedure-or-format (two accounts) | mcq / compute (interest on a partner's loan); tiles / compute (average period of drawings); tiles / compute (commission); sort / given-or-asked (sides of the Appropriation A/c); mcq / compute (Balance c/d) | The `account` block with partners' columns, built row by row; the hidden charge (loan interest) as the trap. | FIX (22 December: ask the sort before the divisible-profit working, and replace the Balance c/d ask so the loan trap stays open) |

Until these two are fixed and pass, copy -02 and -03 for the board and the format only.

### Still open

- A question to the teacher: which sentence of Q1 caused the confusion?
- The final checks of -02 and -03 (22 December) end FIX. The -02 check also asks the coordinator to make `validate.py` stop counting paper MCQs in its "every ask is the same kind" rule, which is shared.
- `KNOWN-ISSUES.md`: the speech check matches numbers said in Hindi words loosely, so a wrong amount spoken is not caught; a reviewer should listen to number-heavy clips.

---

## Business Studies

Guide: [`../subjects/business-studies/guide.md`](../subjects/business-studies/guide.md) · `profile.json` · `checks.py`. No subject `blocks.js` or `tools/`.

### What is special

- **CBSE's marking:** heading ½ + explanation ½; "identify and explain" ½ + 1½; "quoting lines" ½ for the quote, ½ for the concept, ½ for the explanation; "state" 1 mark a statement. No marks for an introduction or conclusion. Words: 3 marks 50 to 75, 4 marks about 150, 6 marks about 200.
- **A point's heading is NCERT's term**, the keyword alone; "explain" has a sentence under every heading; "state" is not paragraphs.
- **"Identify" opens with the concept alone**, carrying its mark. A quote is word for word from the case; the case stays as printed (names, places, figures).
- **Two statements get no Link step**; an MCQ answer line has the letter and the option's own words.
- **Typical traps:** the neighbour concept (efficient for effective, all pervasive for multi-dimensional, unity of command for unity of direction, delegation for decentralisation); points from the wrong list (features for importance); more points than asked.
- **Sir** tells the case as a short story, stops at the clue line, and dictates in NCERT's words. He never does sums on clue figures: the ₹ figures are clues, not a calculation.
- **Asks:** `catch`, `mcq`, `sort`, `order`, `examine`, `two`, `lightning`; never `circuit`, `aim`, `slider` or `estimate`.

### What the teachers said, and why it happened

Q1 = `c12-bst-nature-of-mgmt-01` (1 mark), Q2 = `-02` (3 marks), Q3 = `-03` (6 marks).

| The Business Studies teacher said | Why it happened |
|---|---|
| Q1: "The video skipped/jumped ahead." "The audio cut out in between." | Not reproduced: the speech check was clean for all 22 clips. Two player behaviours fit: a tap during a nudge cut Sir's voice, and in an ask with few options, after a wrong tap the player marked the last remaining option itself and moved on. |
| Q1: "Video length issue (too lengthy)." | 1.8 minutes of voice and 3 asks for 1 mark; the lesson opened with a "gut call" before anything was taught. |
| Q2: "Good (looks fine / no issues)." | Nothing to fix. |
| Q3: "Overall fine, but the 'Tap on figure' part is slightly confusing." | The card said only "Tap it on the figure on the board"; the three tappable parts were not outlined. In the same lesson Sir's question before the order ask played inside the praise, followed by 4.6 s of silence. |

### What we changed

- **The student always makes the last tap:** the last option left glows and waits (`engine.js`, `mcq`). The voice fades instead of stopping mid-word.
- **R4:** the card names what can be tapped ("Tap Morning, Afternoon or Evening on the picture"); pick cards say "Tap one of the N marked spots" (`asks.js`, `app.js`).
- **R6:** one or two asks for 1 mark; no gut call unless it is the prediction the lesson then proves. **R11:** the book's term first.
- **`subjects/business-studies/checks.py` enforces:** a point heading is the keyword alone and "explain" has a sentence under it; "identify" names the concept first; quotes are word for word from the case; ₹ with a space and Indian commas; no more points than asked; MCQ and statement answers end "Answer: (C) full text"; sub-part labels in order; the copy inside CBSE's word limit.

### Lessons to copy

| Lesson | Chapter | Marks · pattern | Asks (kind / device) | What it shows well | Final check |
|---|---|---|---|---|---|
| [`c12-bst-nature-of-mgmt-01`](../lessons/business-studies/c12-bst-nature-of-mgmt-01/) | 1 Nature and Significance of Management | 1 · situation-application (MCQ) | mcq / next-step, the paper's card | The paper's MCQ asked cold; the two definitions come after it as the proof, as in the teachers' answer. Voice 48 s of 75 s, first ask at 11 s. | PASS (after two FIXes: a nudge and the hook gave the answer away) |
| [`c12-bst-nature-of-mgmt-02`](../lessons/business-studies/c12-bst-nature-of-mgmt-02/) | 1 (same) | 3 · identify-from-case | tiles / next-step (which objective a quoted line shows); two / compare-answers (who gets the full mark for point 1) | The lesson the teacher called good; one ask removed in the final check so Sir writes point 2 and names the trap. | PASS (after one FIX) |
| [`c12-bst-nature-of-mgmt-03`](../lessons/business-studies/c12-bst-nature-of-mgmt-03/) | 1 (same) | 6 · definition-or-statement (explain three) | mcq / why; order / order-the-copy (the five functions in the book's order); tiles / next-step; mcq / spot-the-slip (the slip under "All pervasive") | A 6-mark theory answer in headed points, with asks on the heading and the slip. Passed the first final check. | PASS |

### Still open

- A question to the teacher: at which moment did Q1 jump ahead, and what was tapped just before?
- `KNOWN-ISSUES.md`: an order ask with 5 lines cuts the fifth option at 360x640 while a nudge is open (-03); an ask card does not wait for a copy or "students" block to finish writing (-02); after a right answer the four-option card sits lower and option (D) is half under the control bar (-01); the pinned figure overlaps the case for a moment while it grows (-01).

---

## Economics

Guide: [`../subjects/economics/guide.md`](../subjects/economics/guide.md) · `profile.json` · `checks.py`. No subject `blocks.js` or `tools/`.

### What is special

- **Sir** starts from a small story (a farmer, a mill, a bakery), says the formula in words, puts the figures in, and ends with the unit ("paanch sau pachaas crore rupaye"). For theory: the verdict or term first, then the reason as a chain.
- **CBSE's marking:** a numerical earns ½ a line (formula with item numbers, figures, answer with unit); theory earns ½ for the term and 1 or 1½ for its meaning; "defend or refute" opens with the verdict; an introduction or conclusion earns nothing.
- **The copy:** Given and To find for a numerical; the formula in words before any figure; aggregates with their subscripts (GDP_MP, NNP_FC); a ratio as a stacked fraction; every result with ₹ and the table's unit (crore or lakh).
- **Identities hold:** C + S = Y, APC + APS = 1, MPC + MPS = 1; a statement has a total row equal to its rows.
- **Assertion and Reason:** a Link only when both are true; "Statement 1 / Statement 2" items have no Link.
- **Typical traps:** NFIA or net indirect taxes with the wrong sign; domestic for national, market price for factor cost; MPC for MPS; an item not needed used in the working.
- **Asks:** never `circuit` or `aim`.

### What the teachers said, and why it happened

Q1 = `c12-eco-national-income-01` (1 mark), Q2 = `-02` (4 marks), Q3 = `-03` (6 marks).

| The Economics teacher said | Why it happened |
|---|---|
| "1 - Thik (Okay / Fine)", "3 - Thik" | Nothing to fix. |
| "Q. 3 - Thik (Tap on fig / confusion)" | Q3 had an ask where the student taps words in the question, and the card only said "Tap the words in the question on the board". |
| "2 - Lag play kar rha (Experiencing playback lag)" | Not reproduced on a laptop. Two possible causes: all the voice was stored inside the page (4.6 MB), so a slow phone had to load it all before the first line; and one clip started with the tail of the previous line and lost its own last sentence. |

### What we changed

- **The tap-the-words ask (catch):** each phrase is a filled, bordered button, the rest of the text dims, the card says "Tap one of the N highlighted phrases" and repeats them as buttons when crowded or off screen (`runtime.js`, `asks.js`, `blocks.css`); `test.js` checks they are in view and large enough.
- **R5 and C10:** voice loaded line by line where the host allows; `test.js --slow` measures page weight and delay. **C2** for the clip cut.
- **`subjects/economics/checks.py` enforces:** aggregates with their subscript and ratios stacked; results with ₹ and the question's unit, a Given block with units; the formula in words before figures, Given and To find; total rows that add up; the schedule identities and the multiplier; the verdict alone on the first marked line of "defend or refute"; MCQ and Assertion–Reason answers with the full option text, agreeing with the A and R lines; sub-part labels and marks that add up.

### Lessons to copy

| Lesson | Chapter | Marks · pattern | Asks (kind / device) | What it shows well | Final check |
|---|---|---|---|---|---|
| [`c12-eco-national-income-01`](../lessons/economics/c12-eco-national-income-01/) | 1 National Income and Related Aggregates | 1 · misconception-check (Assertion–Reason) | mcq / spot-the-slip, the paper's card | One ask that decides the mark; voice 48 s of 75 s. | PASS (after one FIX: a nudge; room above the figure for the "Earlier boards" pill) |
| [`c12-eco-national-income-02`](../lessons/economics/c12-eco-national-income-02/) | 1 (same) | 4 · multi-step-numerical | examine / be-the-examiner (each line of a student's Step 1, GVA); mcq / choose-formula (output of firm X); tiles / compute (domestic sales of X); mcq / next-step (domestic sales of Y) | The lesson with the lag comment: a numerical where the student marks a copy, chooses the formula and produces the results. | PASS (after two FIXes: ask before the equal-GVA step is said or written; a nudge that pointed instead of answering) |
| [`c12-eco-national-income-03`](../lessons/economics/c12-eco-national-income-03/) | 1 (same) | 6 · opinion-or-evaluation | sort / predict-then-see (counted in national income or not); tiles / why (left out for the same reason as a pension); mcq / next-step (the first line of defend or refute); mcq / what-if (pollution and GDP) | The lesson with the tap comment, rebuilt with no tap-the-words ask; a wrong option chosen so an outsider would pick it. | PASS (after two FIXes: an ask came after its reason; praise over 6 s) |

### Still open

- A question to the teacher: which phone and connection showed the lag, and was it at the start or between lines?
- The guide flags a doubt on the bank's Q1 MCQ (the past-year solution gives (A), not (D)): ask the teachers before it becomes a lesson.
- `KNOWN-ISSUES.md`: copy lines in an examine ask never wrap (-02); the end glide leaves 8 px above the model answer at 1280x720 (-02); spoken numbers in Hindi words are matched loosely by the speech check.

---

## History

Guide: [`../subjects/history/guide.md`](../subjects/history/guide.md) · `profile.json` · `checks.py`. No subject `blocks.js` or `tools/`; maps come from the shared `pipeline/tools/map.py` (pins that appear when named and can be tapped in a `pick` ask).

### What is special

- **The paper (027):** 80 marks: 21 MCQs of 1, 6 short answers of 3, 3 long answers of 8, 3 source-based of 4 (1 + 1 + 2), one map question of 5.
- **One mark, one point.** The bank writes 6 points for 3 marks and 12 for 8, numbered (I), (II) …, one sentence each (32 words at most). An 8-mark answer has two opening sentences and a closing that starts "Thus,". Words: 60 to 80 for 3 marks, 300 to 350 for 8. A finer mark split is labelled "sample".
- **A point is the bank's sentence, word for word**, split into `head` and `text` at a natural break.
- **Source-based:** (x.1) and (x.2) are answered from the passage, in its words; (x.3) needs outside knowledge. Quotes are word for word, with the source's "…" and brackets.
- **Dates and words:** BCE / CE, never BC / AD; "c." for an early date; NCERT spellings; NCERT's careful words kept ("suggests", "may", "probably"; "proves" only where the bank says so).
- **Sir** treats every source as a witness (who made it, for whom, what it leaves out) and never takes a side on caste, religion or a leader beyond the textbook's words.
- **Asks:** `catch`, `sort`, `order`, `examine`, `two`, `mcq`, `lightning`; never `tiles`, `slider`, `circuit` or `aim`. At 1 mark, the checks before the option, never the option first.

### What the teachers said, and why it happened

No teacher has reviewed History yet. The review doc and the teachers' notes have nothing for this subject. The guide's teacher section says: one lesson goes to a subject teacher before more are made (C12).

### What we changed

- All of rules version 2 applies. Nothing subject-specific came from a teacher.
- **`subjects/history/checks.py` enforces:** BCE / CE and "c." on early dates; points numbered (I), (II) … in order, one sentence each, no "etc."; enough points for the marks, and an 8-mark opening and a "Thus," closing; a stand and a turn in words ("However,") for two-view questions; source quotes word for word, labels in order, 1-mark parts in the source's words, a clue marked in the source; no "proves" where the evidence only suggests; MCQ and Assertion–Reason answers with the full option text; the copy near CBSE's word limit.

### Lessons to copy

| Lesson | Chapter | Marks · pattern | Asks (kind / device) | What it shows well | Final check |
|---|---|---|---|---|---|
| [`c12-hist-peasants-zamindars-01`](../lessons/history/c12-hist-peasants-zamindars-01/) | 8 Peasants, Zamindars and the State | 1 · misconception-check (Assertion–Reason) | sort / given-or-asked (3 statements under True or False) | One ask for 1 mark that does the checks before the option; voice 45 s of 75 s. | PASS |
| [`c12-hist-colonialism-countryside-01`](../lessons/history/c12-hist-colonialism-countryside-01/) | 9 Colonialism and the Countryside | 4 · source-analysis (1 + 1 + 2) | mcq / why (the ryots' complaint about receipts), asked as a prediction | Fewer asks than the table when any further ask would fail the outsider test: one ask for 4 marks, the rest written by Sir from the source. `rules2.py` gives the expected advice for it. | PASS (after one FIX: a sum ask was removed) |
| [`c12-hist-kinship-caste-class-01`](../lessons/history/c12-hist-kinship-caste-class-01/) | 3 Kinship, Caste and Class | 8 · opinion-or-evaluation | sort / predict-then-see (did practice match the texts' rule); mcq / why; pick / compare-answers (whose gotra); pick / where-on-figure (a map pin); examine / be-the-examiner (a student's point) | An 8-mark two-view answer with five asks, a map from `map.py`, and a copy to mark. Passed the first final check. | PASS |

### Still open

- No teacher review yet (C12).
- `KNOWN-ISSUES.md`: a wrongly tapped figure part stays faded after a `pick` is solved (peasants-zamindars); the "Earlier boards" pill over a heading while the board glides (colonialism); spoken dates in Hindi words are matched loosely by the speech check.

---

## Geography

Guide: [`../subjects/geography/guide.md`](../subjects/geography/guide.md) · `profile.json` · `checks.py`. No subject `blocks.js` or `tools/`; maps as figures come from `pipeline/tools/map.py`.

### What is special

- **The paper:** 70 marks: 17 MCQs of 1, 2 source-based of 3, 4 short of 3, 5 long of 5, 2 maps of 5. Only three marks exist: 1, 3 and 5. Almost every bank question is a small story.
- **One point, one mark.** The bank's point is a heading, then a textbook sentence, then a sentence that ties it to the case. The teachers write a spare point that carries no mark. Words: 3 marks 80 to 100, 5 marks 120 to 150.
- **A comparison is a table:** Basis first, then the two things compared, one row per mark.
- **Numbers and words:** "per cent" in words (a difference is "percentage points"); commas from five digits, Indian commas for Indian data; NCERT spellings (Hooghly, Paradip) never "corrected".
- **Map questions are not made into lessons** (`checks.py` rule 1), even though maps as figures are built.
- **Two-view answers** keep both views and continue the numbering under the second sub-heading.
- **Asks:** no recall of a figure, no opinion; Sir does not read a table aloud cell by cell. Never `circuit` or `aim`.

### What the teachers said, and why it happened

No teacher has reviewed Geography yet. The review doc and the teachers' notes have nothing for this subject.

### What we changed

- All of rules version 2 applies. Nothing subject-specific came from a teacher.
- **`subjects/geography/checks.py` enforces:** no map question as a lesson; a comparison as a three-column "compare" table starting "Basis"; "per cent" on the copy and "percentage points" for a difference; commas and Indian commas; at least as many value points as marks, a whole mark a point; NCERT spellings; MCQ and Assertion–Reason answers with the full option text; source-based sub-part labels (4.1, 4.2, 4.3).

### Lessons to copy

| Lesson | Chapter | Marks · pattern | Asks (kind / device) | What it shows well | Final check |
|---|---|---|---|---|---|
| [`c12-geo-world-population-01`](../lessons/geography/c12-geo-world-population-01/) | 2 The World Population | 1 · identify-from-case (MCQ with a diagram) | mcq / next-step, the paper's card (a position on the transition curve) | A 1-mark MCQ on the question's own diagram, with one ask; voice 57 s of 75 s. Passed the first final check. | PASS |
| [`c12-geo-human-settlements-01`](../lessons/geography/c12-geo-human-settlements-01/) | 10 Human Settlements | 3 · graph-or-data-interpretation (source-based table) | tiles / compute (rise in percentage points); mcq / why (is a student right, and which column decides) | Reading two columns, not one (towns fell, people rose); asks on the question's own table. | PASS (after one FIX: options that proved themselves) |
| [`c12-geo-primary-activities-01`](../lessons/geography/c12-geo-primary-activities-01/) | 4 Primary Activities | 5 · compare-or-differentiate (table) | mcq / choose-formula (which types the two cases show); tiles / next-step (the missing word); two / compare-answers (whose row earns the mark); pick / where-on-figure (A, B or C on a world map) | A Basis table built row by row and a map pick from `map.py`. | PASS (after one FIX: table heads as the guide writes them; pin timing) |

### Still open

- No teacher review yet (C12).
- `KNOWN-ISSUES.md` (mostly from human-settlements): a `mark` on a table cell does not move the collapsed card window; the ask card hides the marked cells of a tall question card; the pinned figure glides up after the praise at 360x640; the "Earlier boards" pill covers text at 360x640; the end card opens before the `remember` tips are written; `test.js` warns "figure may be cut off" on full-width maps (a false alarm).

---

## Political Science

Guide: [`../subjects/political-science/guide.md`](../subjects/political-science/guide.md) · `profile.json` · `checks.py`. No subject `blocks.js` or `tools/`.

### What is special

- **The paper:** 80 marks in sections A to E: 12 MCQs of 1, 6 of 2, 5 of 4, 3 of 4 (cartoon, passage, map), 4 of 6. Words: 2 marks 50 to 60, 4 marks 100 to 120, 6 marks 170 to 180. The teachers' bank holds one chapter (The End of Bipolarity), six questions.
- **Marks:** 2 = 1 + 1; 6 = 2 + 2 + 2. No mark on an opening, verdict or closing line.
- **A point** is numbered, with a heading of 2 to 6 words ending in a colon and sentences under it. The teachers' sentences are never cut or reworded; a long one is split, with the mark on the last line.
- **"Can … be called", "Do you agree"** open with the verdict (Yes, No, "I agree").
- **Time-order MCQs** carry the full string, "(B) (ii), (i), (iii), (iv)", with each year beside its event; the order is asked before the years are shown.
- **Words and years:** NCERT's years; "USSR", "UN" without dots, never "UNO"; not "Russia" for the USSR before December 1991; quoted phrases keep their quote marks; no number sharpened or softened.
- **Sir** takes no side on a party, a leader or a present-day dispute. Maps and cartoons are not made into lessons yet.
- **Asks:** `catch`, `order`, `sort`, `mcq`, `examine`, `two`, `lightning`; never `slider`, `circuit` or `aim`.

### What the teachers said, and why it happened

Q1 = `c12-pol-bipolarity-01` (1 mark), Q2 = `-02` (2 marks), Q3 = `-03` (6 marks, India and Russia).

| The Political Science teacher said | Why it happened (to be confirmed with the teacher) |
|---|---|
| "Glitch in the 3rd question. The Dashboard is not working properly." | Q3 had 8 asks, four of them panels: mark each line of a copy, tap the figure, tap words in the question, sort cards into boxes. Most likely the marking panel: its instruction read "Tap each line: tick, then cross", the boxes were empty, and nothing showed that a second tap turns a tick into a cross. One tap on each line then gave "One line is marked wrong: find it". |

### What we changed

- **Marking a copy (examine):** a tick and a cross button on every line, 48 px, no hidden second tap (`asks.js`, `ASKX.examine`, `player.css`).
- **R4:** at most one panel-style ask for every 3 marks, with a prompt that names exactly what to tap. Q3 now has 3 asks.
- **`subjects/political-science/checks.py` enforces:** numbered points with a short heading ending in a colon; MCQ, time-order and statement answers with the full option text, no Link for two statements; NCERT's year beside a known event; as many points as asked; a verdict first in judgement questions; quote marks kept; the teachers' model answer on the copy word for word, within the word limit; no map question, no American spellings.

### Lessons to copy

| Lesson | Chapter | Marks · pattern | Asks (kind / device) | What it shows well | Final check |
|---|---|---|---|---|---|
| [`c12-pol-bipolarity-01`](../lessons/political-science/c12-pol-bipolarity-01/) | 1 The End of Bipolarity | 1 · direct-fact (time-order MCQ) | order / order-the-copy (four events, oldest first) | The order is built before the years appear; the answer line carries the full string. Passed the first final check. | PASS |
| [`c12-pol-bipolarity-02`](../lessons/political-science/c12-pol-bipolarity-02/) | 1 (same) | 2 · opinion-or-evaluation ("Can … be called the best way?") | mcq / next-step (the opening verdict line); examine / be-the-examiner (tick only what is a result) | A verdict first, then a copy to mark with the new tick and cross buttons. | PASS (after one FIX: the verdict line in the model answer; a person introduced at first mention; the prompt says what both buttons mean) |
| [`c12-pol-bipolarity-03`](../lessons/political-science/c12-pol-bipolarity-03/) | 1 (same) | 6 · conceptual-reasoning ("Examine any three reasons") | mcq / predict-then-see (which fact earns marks); tiles / choose-formula (the shared vision of world order); sort / given-or-asked (who benefits: India or Russia) | The "dashboard" lesson, cut from 8 asks to 3 with one panel; a long answer mostly written by Sir in the examiner's format. `rules2.py` advises 4 or 5 asks, allowed only when another ask would fail the outsider test. | PASS (after one FIX: the figure's spacing hinted the answer; fact boxes looked tappable; the model answer lacked its opening and closing) |

### Still open

- A question to the teacher: what was the "dashboard" that did not work? A screenshot would settle it.
- `KNOWN-ISSUES.md`: the subject's year check ignores the `timeline` block (-01); a month can break from its year when a line wraps at 360x640.

---

## Cross-subject lessons learned

What kept going wrong, in more than one subject, and what now catches it.

| What went wrong | Seen in | What catches it now |
|---|---|---|
| **Asks an outsider could answer**: finishing arithmetic Sir had set up ("Divide by 3"), reading a value off the board, an option that repeats the last line, an ask after Sir has written the set-up or said the rule. The first independent ask review found it in 17 of 41 asks. | Maths vectors and integrals, Economics -02 and -03, Chemistry electrochemistry, History colonialism, Accountancy -03 | R7 (the outsider test and "ask before the answer is on the screen"); `rules2.py` "outsider arithmetic"; `review/ask-review-1.md` per lesson; the final check judges every ask. Fewer asks than the table is allowed when another ask would fail the test. |
| **Sir says steps the board never shows**: arithmetic aloud, a rule spoken but not written. | Maths (the teacher's comment) | R9; C7 in `rules2.py` (every number Sir says in a calculation is on the board in that scene). |
| **Long praise and long nudges**: 14 s on average after a right answer, up to 31 s; nudges up to 28 s. | All subjects (measured) | R8; C11 (praise 15 words / 6 s, nudge 18 words / 7 s, end 10 s, sentences 16 words). |
| **Hints, hooks and nudges that give the answer away.** | Maths determinants and vectors, Business Studies -01, Biology health-disease | R7 (the three ways an ask gets given away); the final check reads every hint and nudge. |
| **Option letters**: Sir names a letter the card does not show; lettered options that clash with names in the question (compounds A, B, C). | Physics dual-nature; Chemistry carbonyl | R3, `"paper": true`, C3 in `rules2.py`; letter-less tiles when the options are not the paper's. |
| **"Correct!" after a wrong or far answer; the player answering for the student.** | Biology, Chemistry, Business Studies | R1; C1 (`test.js --wrong` answers every ask wrongly); `engine.js` waits for the last tap. Chemistry dropped guessing asks altogether. |
| **Voice cut at the wrong sentence, silences, a hard stop on a tap.** | Biology, Accountancy, Business Studies, Economics | R2; C2 and C5 (`clipcheck.py`, `check_speech.py` fail the build); `voice.py --verify`; a 0.2 s fade. |
| **Taps nobody could find**: tiny invisible spots, a card that does not name the choices, a hidden second tap, a lesson full of panels. | Accountancy, Business Studies, Economics, Political Science | R4; C4 in `test.js` (48 px, a marker, in view); catch phrases as buttons; tick and cross buttons; at most one panel ask per 3 marks. |
| **Too long for the marks, too many asks.** | Biology, Physics, Accountancy, Business Studies | R6; C6 in `rules2.py`. The old rule "3 to 7 asks per lesson" is gone. |
| **The exam answer spread over the board; an end card without the full answer.** | Chemistry (the teacher's comment); final checks of Physics moving-charges, Chemistry solutions, Maths integrals and vectors, Political Science -02 and -03 | R10; C8; `"end": {"answer": true}` and `"answer": true` on unmarked lines (verdict, working) so the model answer is complete. |
| **The screen at 360x640**: option D cut off, a card covering the working, a figure over the model answer, a board row cut off, labels under the "Earlier boards" pill. | Chemistry d-block, Maths integrals, Physics dual-nature, Biology molecular-basis, several figures | R12; `test.js` at three sizes, C13 (nothing covered in a figure), a failure for a cut-off board row; the final check looks at every 360x640 screen itself. Figures leave about 18 units free above the top label. |
| **No teacher saw a lesson before 30 were made**, and the reviewers were agents that do not feel boredom or a confusing tap. | All | C12 and the standing rule: one lesson per subject goes to its teacher (`docs/teacher-review/review-form.md`) before the rest; a teacher's fault report becomes a check in the same week; every rewrite gets a fresh review and a final check. |

When the same fix keeps coming back in reviews, add it to `pipeline/KNOWN-ISSUES.md` or turn it into a check, and offer `/audit-pipeline`.
