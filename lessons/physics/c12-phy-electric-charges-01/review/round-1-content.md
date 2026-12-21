# Content review · round 1 · c12-phy-electric-charges-01

Lightning and a closed car · Physics, Class 12 · Ch 1 Electric Charges and Fields · Assertion–Reason · 1 mark
Reviewer: content-reviewer (fresh agent, did not write the lesson). Earlier rounds: none (`review.md` and `review/` did not exist).

Read: `review-checklist.md`, `lesson-rules.md`, `exam-first.md`, `subjects/physics/guide.md` (§1, §2, §7), `question.json`, `analysis.md`, `plan.md`, `lesson.json`, `script.md`, `validate.json` (0 errors, 0 warnings), `compare.json` (7 peers, 0 errors, 0 warnings), `dur.json`, `voice-meta.json`, `video/check/speech.json`, the 390×844 contact frames 08, 10, 11, 12, and `fig_car.py` (run: "all checks passed").

## Re-solving the question

- **A is true.** The car body is a closed metal (conducting) shell; the charge of the stroke stays on the outer surface and flows to the ground. NCERT Class 12, §2.10 (electrostatic shielding), Fig. 2.18.
- **R is true.** In a charge-free cavity of a conductor, E = 0 at every point, whatever the charges outside.
- **Link.** "The person is safe because the field inside the shell is zero" reads true, so R explains A.
- **Answer: (A).** Same as the teachers' answer of record.

Checked in Python:
- The question text on the card, with the `[[…]]` pieces removed, equals `question.json` word for word.
- Check A (157 characters), Check R (115) and Link (70) are in the teachers' model answer word for word.
- The answer line equals "Answer: " plus card option (A), without its full stop (71 characters).
- The only marked line carries 1 mark, which equals the question's marks.
- No Devanagari anywhere except the `dev` fields.
- Main path = intro 10.43 + s01 9.85 + s02 14.86 + s02_ok 11.96 + s03 18.64 + s03_ok 19.45 + end 12.89 = **98.1 s**. The target is 40 to 100 s; the fail limit is 112 s.
- There are no other numbers in the lesson.

## Checklist

### Blocking: physics
- ✓ The final answer, (A), is correct and matches the teachers' "Answer: (A)". The answer line gives the letter and the option's words (guide §7.11).
- ✓ Numbers, units and signs: there are none apart from "E = 0", which is right. Direction is stated: the charge goes over the outer surface **to the ground**.
- ✓ Each wrong option is a real mistake, and its nudge names it without giving the answer:
  - (B): the rubber-tyres belief;
  - (C): "a charged car must have a field inside";
  - (D): "metal conducts, so the charge reaches the person".
  - The catch distractors are "electrostatic field" (the quantity, not a body) and "is zero" (R's claim, not a body).
- ✓ The figure is physically right (`fig_car.py` checks it and passes):
  - the outline is closed;
  - the stroke ends on the roof;
  - every flow arrow runs outside the outline and goes on to the ground;
  - the person and "E = 0" are inside;
  - "E = 0" stays hidden until the praise for R.
- n/a Multi-part question.

### Blocking: the student's experience
- ✓ No ask has its answer visible first:
  - "shell" is never marked before the catch, and no word card names it;
  - Check R, the Link and "E = 0" appear only in the s03 praise.
- ✓ Sir explains before each ask, and the two asks have a bridge between them. In s02 he says the metal body covers the person on every side. In s03 he shows the charge on the outer surface and says no charge is inside. The two asks are separated by the s02 praise and "Ab R dekho".
- ✓ The student does the deciding steps: the shell catch, R's verdict and the Link (inside the final mcq), and the final answer.
- ✓ Nothing on screen is in Devanagari.
- ✓ Readability, from the frames seen (the screen reviewer owns this item): the figure, status line and red line fit at 390×844.
- ✓ Nothing jumps. The figure is built by `show` parts and its size is fixed (`size: "s"`).
- ✓ All three test runs finished with no errors (`test/*/report.json`).
- ✓ No invented exam year: the source reads "Competency-based question · teachers' bank".

### Important: quality
- ✓ What Sir says is written when he says it. s02's set-up (about 15 s) adds no new line, but the question card he is talking about is on screen, so this is acceptable.
- ✓ Hinglish sounds like a teacher, with everyday English words: "har side se cover", "small gap", "outer surface". (The optional "saath me dekhte hain" in the intro is a matter of taste only.)
- ✗ **s02: the ask is not the last sentence that is *heard*.** The script is right, but the recorded clips are cut at the wrong place (`video/check/speech.json`; status `speech: failed, 2 wrong`; the audio dates from 17:54 and has not been recorded again since):
  - `s01` stops after A; R's sentence ("Reason R: closed conducting shell ke andar…") is missing.
  - `s02` *starts* with R's sentence and drops its own question, "kaunse words hain wo?". Its 14.86 s for 29 words (2.06 words per second) confirms the extra sentence.
  - `s02_w0` starts with "Kaunse words hain wo?".

  So the board highlights "zero" (s01, at 1.8) while Sir is silent, and the catch opens with no spoken question. A student who answers right first time never hears the question. → Fix 1.
- ✓ Praise is a word plus the reason ("Sahi pakda!", "Bilkul!"). Every wrong nudge ends "phir socho".
- ✓ Asks: 2, of different kinds (catch, then mcq). That is within the 1 to 2 allowed for 1 mark. The right answer is 2nd of 3 in the catch; the mcq keeps the printed order (A) to (D).
- ✓ Bridging: "Ab R dekho" (next step) and "To yaad rakho" (recall).
- ✗ **The trap is in red once, but red is no longer used only for the trap.** With the new colourful figure, the charge-flow arrows, the dashed jumps and the label "outer surface" are all red: the player's `.ray` and `.lb.r` both use `--pr`. On the s03 screen they sit directly above the red trap line, "Even if both are true: test 'A because R'" (frames 08 and 10 at 390×844). `lesson-rules.md` §2 keeps red for traps and mistakes. Showing the lightning's charge in red tells the student this path is a mistake, and it weakens the one red line. → Fix 2.
- ✓ The exam sheet is the copy on the board: the Check A, Check R and Link heads come in the teachers' order, then the answer line with [1].
- ✓ Length is 98 s for 1 mark.

### Important: variety
- ✓ `compare.json`: 0 errors, 0 warnings.
- ✓ The `style` values are honest: hook `real-life`, ending `exam-tip`, the other three fixed. The ask devices are honest: `trap-word` (the student catches the phrase that settles the question) and `why` (the decision is whether R is the reason).
- ✓ The catch is there because it teaches: matching "closed car" in A to "closed conducting shell" in R is the competency being tested. Part titles name this question.
- ✓ The hook, opening, closing and real-life connection are new. This is the only lesson in Chapter 1, and it differs from c12-tir-bulb-tank-01, which shares its hook and ending ids (`plan.md`, Variety).
- ✓ The explanation device is picked for this question: a figure of the charge on the outer surface, then a "read 'A because R'" test.

## Notes (no change required)
- The red line "Even if both are true: …" (s03, 2.3) and Sir's "Dono true hon tab bhi…" lean slightly towards "R is true" before the student judges R. Being a conditional, it is acceptable as the standard Assertion–Reason trap where it bites. If s03 is ever recorded again, "Pehle R check karo, phir 'A because R' padhkar Link test karo" / "Check R, then test 'A because R'" (32 characters) would be neutral.
- s03 speech check: "hon" was heard as "ho" (score 0.995). The meaning is the same, so this is fine.
- The four options are still to be confirmed by the teachers (`analysis.md` point 2). This is an open item for the user, not a lesson fix.

Content verdict: FIX

1. **[voice] Record s01, s02 and s02_w0 again; the clips are cut at the wrong sentence.** Run `python3 pipeline/steps/step06_voice/voice.py c12-phy-electric-charges-01 --only s01,s02,s02_w0 --force`. Then rerun the speech check (`videocheck.py … --redo-speech`) and confirm:
   - s01 ends "…electrostatic field zero hota hai";
   - s02 starts "Car ki body metal ki hai" and ends "kaunse words hain wo?";
   - s02_w0 starts "'Electrostatic field' to wo quantity hai".

   Then `build`, `test`, and record the video again. `lesson.json` does not change.
2. **[lesson, figure] Take red off the charge flow in `fig_car.py`, so that red stays the trap colour and the figure gets a colour of its own.** The `flow` part is the lightning's charge, so give it a warm orange in the bolt's family:
   - each `<path class="ray dr" …>` and `<path class="ray dash" …>` of `flow` gets `style="stroke:#DD6B20"`;
   - each `<path class="arrow" …>` of `flow` gets `style="fill:#DD6B20"`;
   - the label becomes `<text class="lb" …><tspan style="fill:#C05621">outer surface</tspan></text>`, the same way "lightning" is styled.

   Leave the bolt amber (#E0A800 / #B7791F), the body light blue, "E = 0" green, and the geometry unchanged. Run `fig_car.py --write`, then `validate`, `compare`, `build` and the three test runs. Check frames 08 and 10 at 360×640 to see that the only red on the s03 screen is the trap line. No voice changes.
