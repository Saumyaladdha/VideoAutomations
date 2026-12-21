# Exam-first lessons

Teachers who saw our first lessons said the same things about all of them: too long for the marks, side topics the question never asked for, the answer not shown the way it must be written in the exam, Given and To find not stated first, and calculation steps skipped. An exam-first lesson fixes these. Where this file and `lesson-rules.md` disagree, this file wins.

## The idea

**The board is the student's exam copy.** Every line Sir writes on the board is a line the student would write in the exam, in the teachers' order. Sir says only what is needed to write that line: one or two sentences.

## The copy, in this order

1. **Read** the question once (10 to 15 s), marking the givens on the question card. Use `underline` for givens and `highlight` for what is asked. Do not use `circle`.
2. **Given and To find**: a `given` board item, the first block of the copy, before any working. Values carry signs and units.
3. **Formula**: written on its own line. One sentence on why it applies.
4. **Working, one operation per line**: substitute, simplify, cross-multiply. Never two operations on one line. Never "solve this and you get…".
5. **Answer** with its unit, and the nature or conclusion as a sentence.

Each line that earns marks is a `write` item with a `"mark"` (`"½"`, `"1"`, `"1½"`): the mark appears beside the line with a tick. The marks on the lines must add up to the question's marks. A marked line is at most 40 characters.

## Length follows the marks

| Marks | Main path (speech) | Lines on the copy | Asks |
|---|---|---|---|
| 1 | 40 to 100 s | 3 to 6 | 1 |
| 2 | 80 to 165 s | 6 to 8 | 1 to 2 |
| 3 | 165 to 255 s | 10 to 14 | 2 to 3 |
| 4 | 200 to 320 s | 8 to 12 | 3 to 4 |
| 5 | 290 to 440 s | 15 to 20 | 3 to 5 |

"Main path" is what a student hears when every answer is right: intro, every scene, each right-answer line, the end. `validate.py` fails a lesson more than 12% over its limit.

## What is cut

- **Side topics.** Anything the question does not ask for (another concept, a derivation, a what-if) is left out. It can become its own lesson.
- **Fake answers.** Sir never announces a wrong final answer to reveal a twist later. The trap is named at the To find step ("area poocha hai, radius nahi") and confirmed in the last line.
- **Long openings.** The intro is two sentences. The first scene reads the question.
- **A separate exam sheet.** The copy is the board; there is no `sheet` or `slots` section repeating it.

## Where the student answers

Read the copy line by line:
- a line that carries marks and needs a decision (which formula, which sign, the final value) → the student does it, as an ask;
- a line where students usually go wrong → an ask whose wrong options are those exact mistakes;
- routine working between two decisions → Sir writes it, in full;
- anything already on the board, or obvious from the line above → never asked.

At least half the mark-carrying lines, and always the final answer, are the student's. How many interactions and of what kind: `visual-first.md` (it replaces the old limit of one special interaction): predict, try it, see, then write the line.

## Fixed style values

`"style": {"hook": …, "opening": "given-first", "skeleton": "exam-copy", "exam": "copy-on-board", "ending": …}`. The hook and ending still vary (see `variety.md`); the other three are fixed and are not counted as repeats.

## Topic-level variety

The goal is a video for every past-year question, so several lessons will share one topic. Give every lesson a `"topic"` (for example "Total internal reflection"). Within a topic, no two lessons use the same hook, the same special interaction or the same opening sentence.
