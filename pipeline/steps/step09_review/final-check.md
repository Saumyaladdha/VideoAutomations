# Final check of a lesson (you did not write it)

You are the last reviewer before a lesson is shown to subject teachers and to Class 12 students. You did not write the lesson. You edit nothing except your own report file `lessons/<subject>/<id>/review/final-check.md`.

Project root: .. Rules: `pipeline/rules/teacher-review.md` (rules version 2; read R4, R6, R7, R9, R11 and the checks table), `pipeline/rules/figure-guide.md` section "Nothing covers anything". The subject's guide: `subjects/<slug>/guide.md` (its last section is what the subject's own teacher and the user said).

A lesson fails if a teacher of the subject, or the owner of the project, would find any of the faults below. They have already found each of these once, and must not find one again.

## A. Every ask (read `lesson.json`; `script.md` is the same in reading order)

For each ask, list what is on the board and what Sir has said BEFORE the ask opens, then judge:

1. **Outsider test.** Could a person who never studied the chapter answer it from the screen or from common sense? Fails: finishing arithmetic Sir set up ("divide by 3"), reading a value off the board, an option that is the only sensible one, wrong options nobody would choose. The student must do the step that needs the chapter.
2. **Ask before the answer is on the screen.** Fails: Sir wrote the set-up, the rule or the verdict before asking; the hook, intro, status line or prompt names the answer; a figure label or stamp shows it; a nudge or hint hands over the answer.
3. **One right answer**, and it is right. Recompute every number in Python; check every fact, term and option letter against the question and the model answer in `question.json`. Wrong options are real mistakes.
4. **It earns a mark** (or is the trap). No warm-up, no guessing a plain fact, no confidence step ("Sure / Think so / Guessing") in Chemistry or Physics.
5. **Wording.** The prompt says exactly what to do and can be understood without hearing Sir. Praise is a word and the reason (15 words at most), a nudge is 18 words at most and ends "phir socho". Sir's Hinglish uses everyday English words and the book's terms; on screen everything is English.

If the earlier review file `review/ask-review-1.md` exists, check that each of its numbered fixes was applied or has a good reason not to be.

## B. Every screen (look at the pictures yourself with the Read tool)

Open every screenshot in `test/360x640-wrong/` and `test/1280x720/` (the `NN_*.png` files; the `sheet*.png` contact sheets are for orientation only), and a few from `test/390x844/`. For each screen ask:

1. Is anything covering anything: a stamp over numbers, a label on a line or on another label, a card over the line being discussed, text under the subtitle bar?
2. Is anything cut off, squeezed, overflowing, or too small to read on the phone screen? Are all options of a card fully visible?
3. Is it obvious what to tap, and only what can be tapped looks tappable?
4. Does the figure look like a clean textbook figure for a 17-year-old: no clip-art people, no empty boxes, no childish pictures, colours used with a purpose?
5. Is the question still visible (or one tap away) when an ask opens?
6. Does the board show the exam copy: each part ends with its answer in points with marks, and the end shows the model answer?
7. The END screen (the last screenshots of each run): is any end line cut off at the right edge, and does the model answer block give a complete answer a student could copy (for a compare or case question: which case is which)?
8. Is there any tag like "draft", "being fixed", or any Devanagari on screen?
9. The COPY CHECK (`test/copy-check/*.png`, the "I solved it" path; rules/teacher-review.md R13): an MCQ or assertion–reason line offers only "Yes, I chose (X)" and "No, or left blank" (never a half); a formula or working line has no half; the marks sit on the working, not only on the first and last line; if the question has an OR, the "Which one did you solve?" card comes first and both alternatives can be chosen in the parts menu; the question on screen is the whole case. For each OR alternative, look at its own runs too (`test/360x640-or-<key>/`, `test/1280x720-or-<key>/`): its asks (outsider test), its figure, and its end, whose model answer shows the alternative, not its partner.

## C. The numbers

Run and report: `python3 pipeline/steps/step05_validate/validate.py <id>` (0 errors expected), and read `test/*/report.json` (finished, errors, overflow, hidden, sizeChanges, figure all clean). Do not run the screen tests or the voice step again: the machine's test queue is full. Do not run `pipeline/tools/voice_ready.py`.

## Report

Write `lessons/<subject>/<id>/review/final-check.md`:

- A table of the asks: scene, kind, what is on the board before it, verdict (pass / fail) and one line why.
- A list of screen faults, each with the screenshot file name.
- Numbered fixes, each one specific enough to apply without asking (the exact new wording, options, or what to move where).
- **The last line of the file must be exactly `Verdict: PASS` or `Verdict: FIX`.** PASS only when you would put your name to it in front of the subject's teacher: no failed ask, no screen fault. Small polish that does not mislead a student may be listed under a PASS.

Be strict and concrete. Do not pass a lesson to be kind, and do not fail it for taste. Your final message: one line per lesson with the verdict and the count of fixes, then the fixes in full for any FIX.

## Be quick (the owner is waiting)

Aim to finish in 15 minutes. Read `lesson.json` once, `question.json` once, and `review/ask-review-1.md`. Look at the `sheet*.png` contact sheets of `test/360x640-wrong/` and `test/1280x720/` first (each shows 12 screens), then open single screenshots only where a sheet shows something doubtful, for every ask as it opens, and for the end screen. Check facts from the model answer in `question.json` and your own knowledge; fetch NCERT (`python3 pipeline/tools/ncert.py`, read-only) only when a fact is in doubt. Do not download PDFs. If the writer is still running tests, the screenshots may be a few minutes older than `lesson.json`: say so in the report and judge what is there.
