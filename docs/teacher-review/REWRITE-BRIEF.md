# Brief for reshaping a lesson to rules version 2

For the agent (or person) that rewrites an existing lesson after the teachers' review of 21 December 2026.
You are a lesson writer. You did not write these lessons; you will not review them.

## Read first, in this order
1. `pipeline/rules/teacher-review.md`: the rules (R1 to R12) and the checks. It wins over older rules files.
2. `docs/teacher-review-2026-12.md`: what the teachers said, especially your subject's table, "Why the lessons lack engagement" and "How we make the lessons better" (it has a worked 1-mark example).
3. `subjects/<subject>/guide.md`: how this subject's answers are written; its last section holds its teacher's comments.
4. `.claude/agents/lesson-writer.md`, `pipeline/rules/lesson-rules.md`, `pipeline/rules/schema.md`, `pipeline/rules/exam-first.md`, `pipeline/rules/formats.md`.
5. The lesson folder: `question.json` (the teachers' question and model answer: the answer of record), `analysis.md`, `plan.md`, `lesson.json`, `review.md`. And `lessons/RULES2-GAPS.md` if it exists: the validator's list of what this lesson misses.

## What to do, per lesson
Rewrite `lesson.json` in place so that a subject teacher would call it concise, engaging, correct and exam-ready.
- Set `"rules": 2` at the top level.
- **Budget (R6):** main-path voice within the table for the marks (1 mark 75 s, 2 marks 120 s, 3 marks 150 s, 4 marks 210 s, 5 marks 240 s, 6 marks 300 s, 8 marks 360 s), counted as words / 2.6 per second over intro + scenes + the line after each right answer + end. Asks within the table (1 mark: 1 or 2; 2: 2; 3: 2 or 3; 4: 3 or 4; 5: 4; 6: 4 or 5; 8: 5). First ask within 20 s. No stretch of Sir talking over 45 s.
- **Asks (R7):** keep only asks that are a step the marking scheme rewards, or the trap. Remove warm-ups and gut calls that prove nothing. At most one ask in three is choose-one (mcq, two, lightning). No guessing ask on a plain fact. Keep at least one signature interaction that fits (see `rules/variety.md`); do not add a slider. **The outsider test:** a person who never studied the chapter must not be able to answer an ask from the screen (no "divide by 3" after Sir wrote the fraction, no reading off the board); the student does the step that needs the chapter, and wrong options are what real mistakes give.
- **Feedback (R8):** after a right answer, one word of praise and the reason: 15 words at most (the bridge to the next step goes into the next scene's first sentence, not here). After a wrong answer, one nudge of 18 words at most that points to a place on the board and ends "phir socho". Hints 12 words at most. Sentences of 16 words at most. `end.say` 10 s at most (about 25 words): the one trap to remember.
- **Board (R9, R10):** every calculation Sir speaks is a written line or side working in that scene; every reason is a short note beside its line. Each part ends with its exam answer in the subject's format, in points with marks, sized to the marks. Keep the board the exam copy.
- **Options (R3):** when the question or a part is itself an MCQ or Assertion and Reason, the ask that answers it shows the paper's own options with the paper's letters in the paper's order, and Sir names an option by its words and its letter. If `rules/schema.md` documents a field that marks such an ask (look for "paper"), use it.
- **Terms (R11):** the book's term first, in the book's words, then one example. No everyday paraphrase in place of a term.
- **Class 12 (R8, R12):** the student is 17, a few weeks from the board exam. Remove childish stories and cartoon framing; keep real, adult contexts (a firm's accounts, a lab, a news item, the case in the question itself). Keep the figures and maps that are already good; a figure may be simplified, never made more crowded.
- **Taps (R4):** tap spots on a figure at least 48 px at 360 wide and visibly part of the figure. At most one panel-style ask (examine, sort, order, cell) for every 3 marks; its prompt names exactly what to do.
- **Language:** Sir's `hi` is Hinglish in Latin script with everyday English words (storm, rain, air, land, small, equal; never toofan, baarish, hawa, zameen); `dev` is the same sentence in Devanagari for the voice (numbers and symbols spelt as spoken); `en` is the English subtitle. Everything on screen is English. No timers; the player never answers for the student; Sir never says "tap karo".
- **Correctness:** never change the wording of the teachers' question or model answer. Verify every number in Python. If you find an error in the model answer, stop that lesson and report it.
- Keep the lesson id, the question, the good figures. Update `style` and each `ask.device` so `compare.py` still passes. Update `plan.md` with a short "Reshaped for rules version 2" section: what was cut and why.

## What not to do
- Do not record voice (no `voice.py`): voice is recorded centrally after review.
- Do not edit `pipeline/`, `subjects/`, `data/`, other lessons, git, or any artifact. Other workers are changing the player and the validator right now.
- Do not review your own lesson.

## Finish
Run, from the project root, for each lesson: `python3 pipeline/steps/step05_validate/validate.py <id>`, `python3 pipeline/steps/step05_validate/compare.py <id>`, `python3 pipeline/steps/step07_build/build.py <id>`, then the three screen tests one at a time:
`node pipeline/steps/step08_test/test.js lessons/<subject>/<id>`, the same with `--wrong --size 360x640`, the same with `--size 1280x720`; then `python3 pipeline/steps/step09_review/export_script.py <id>`.
- The validator is being extended with the rules-2 checks while you work. If its output shows no "rules 2" findings and no budget line, check the budget yourself with a few lines of Python (words / 2.6), and run the validator again at the very end.
- If a test fails in a way that is about the shared player and not your lesson (for example an error inside asks.js while it is being edited), wait three minutes, rebuild, run once more, and report it if it still fails. Do not edit the player.
- Look at the 360x640 screenshots of each ask yourself (the png files in `test/360x640-wrong/`): clean, nothing cut off or overlapping.

## Report (plain text, short)
One row per lesson: id · marks · voice seconds before → after (budget) · asks before → after, with kinds · first ask at · validate / compare / build / three tests · what was cut · which teacher comments it answers. Then any doubt about a model answer, anything you could not finish and why.
