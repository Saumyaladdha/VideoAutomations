# Review checklist

The reviewers (step 9) go through every line below and write `lessons/<subject>/<id>/review.md`. Each item gets ✓, ✗ (with what is wrong and where: scene id, screen file), or n/a. Any ✗ in **Blocking** means the verdict is FIX.

## Blocking: physics

- [ ] The final answer is correct and matches the official answer in `question.json` (if given). Recompute it yourself (run Python).
- [ ] Every number, unit and sign on the board and in the voice is correct; sign conventions are stated where used.
- [ ] Each wrong option is a real mistake, and its feedback names that mistake correctly without giving the answer.
- [ ] Figures are physically right (angles, ray rules, scale) and agree with the numbers.
- [ ] Every part of a multi-part question is covered and appears in the exam sheet.

## Blocking: the student's experience

- [ ] No ask has its answer visible on the board or figure before it is asked.
- [ ] Sir explains or demonstrates before each ask; no ask comes straight after another without a bridge.
- [ ] The student does the formula / calculation steps; Sir does not solve everything himself.
- [ ] Nothing on screen is in Devanagari; board, options and cards are English.
- [ ] Every screen is readable on 390×844 and 360×640: no text cut off, overlapping or too long (look at every contact sheet).
- [ ] Nothing jumps or vanishes: rays and objects move by states, the figure keeps its size when the card opens, lines are never wiped.
- [ ] The lesson reaches the end in all three test runs (`test/*/report.json`: finished, no errors).
- [ ] No invented exam year or source.

## Important: quality

- [ ] What Sir says is written on the board at the moment he says it; no long stretch of talk with an empty board.
- [ ] Sir's Hinglish sounds like a teacher, not a translation; everyday English words are used where a Hinglish teacher would (see lesson-rules §1).
- [ ] Each ask is the last sentence of a short scene; the card prompt is one short line; options are short.
- [ ] Praise is a word plus the reason; wrong nudges end "phir socho".
- [ ] Ask kinds vary; the correct option's position varies; 3 to 7 asks.
- [ ] Bridging after answers (recall / bank / next step / doubt / caution).
- [ ] The trap is told in context, in red, once.
- [ ] The exam sheet shows the marking steps in order with a sample marks split.
- [ ] Length fits the marks: 3 to 8 minutes.

## Important: variety (same chapter and the whole library)

- [ ] `compare.json` has no errors; its warnings (including `variety:` ones) are addressed or justified in `plan.md`.
- [ ] `style` and every ask's `device` are honest: they say what the lesson really does (`pipeline/rules/variety.md`).
- [ ] A slider, pick or catch is there because it teaches, not as a habit; the part titles are named for this question.
- [ ] The hook, opening, closing and real-life connection differ from the other lessons in the chapter.
- [ ] The explanation device (demo, what-if, slider, catch, examiner…) is chosen for this question, not copied from the last one.

## Verdict

End `review.md` with exactly one of:
- `Verdict: PASS`
- `Verdict: FIX`, followed by a numbered list of fixes for the writer, most important first.

## Student playthrough (the user's own findings, 2026-12-18): check every lesson as a student who plays it
Play the lesson's screens in order (test/<size>/sheet*.png from test.js, and the script from export_script.py) and fail it on any of these:
1. Opening: without the start-screen intro, is it clear what the question is about? Is every person, card, claim and copy introduced before it is used ("who is Aman here")?
2. Sir says nothing that then does not happen ("pehle ek quick challenge" and then silence), and never goes quiet while the screen waits.
3. Asks are worth a Class-12 student's tap: each sits on a step where marks are lost. Fail an ask whose answer is visible on the board or figure, is plain arithmetic, or repeats the word Sir just said ("r² = ?" right after the right triangle).
4. Nothing gives the answer away before "phir socho": no highlighted wrong line, no option left that is obviously the only one (the player settles a two-option ask itself), no board item showing the answer before the ask.
5. No timers, no clock talk, nothing answered for the student, no praise ("Right!") after a wrong or missing answer.
6. Pictures: one figure per part where possible, changed inside; a different picture never swaps in place. Each picture is about what Sir is saying at that moment.
7. Hinglish uses the English word students use (storm, rain, air, land), never toofan, baarish, hawa, zameen; subtitles say the same as the voice.
8. Every answer is followed by a bridge; no jump into a new topic.
9. Nothing cut off, covered or crowded at 360×640, 390×844 and 1280×720.
Report each failure as: scene id · what the student sees or hears · the fix.

## Teachers' review (rules version 2)

Every review also goes through `rules/teacher-review.md`, R1 to R12. A lesson that a subject teacher would call lengthy, padded with asks, looser than the textbook, or unclear to tap gets `Verdict: FIX`, even when every script check passes.
- [ ] The outsider test (R7): no ask can be answered from the screen by someone who never studied the chapter (plain arithmetic, reading the board, the option that repeats the last line).
