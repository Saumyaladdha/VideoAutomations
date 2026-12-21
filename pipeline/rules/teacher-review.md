# Rules from the teachers' review (rules version 2)

Subject teachers reviewed the first 24 lessons on 21 December 2026 (Biology, Chemistry, Physics, Maths, Political Science,
Accountancy, Business Studies, Economics). This file holds what they said, why it happened, and the rules and checks that came out of it.
Where this file and an older rules file disagree, this file wins. A lesson written to these rules declares `"rules": 2`
in `lesson.json`; `validate.py` then treats every rule below as an error. A lesson without it gets the same findings as warnings.

The full analysis, comment by comment: `docs/teacher-review-2026-12.md`.

## What the teachers said, in short

| Cause | What they saw | Rule | Check |
|---|---|---|---|
| A far-off guess was labelled "Correct!" | "wrong answer but shows correct" (Biology, Chemistry) | R1 | C1 |
| Voice clips cut at the wrong sentence | voice glitch, audio cut, jumped ahead, word fumble | R2 | C2, C5 |
| Sir named a different option letter than the card | "teacher said C, the correct one is A" (Physics) | R3 | C3 |
| Tap spots small and unmarked; marking a copy unclear | "tap not working", "tap on figure confusing", "dashboard not working" (Political Science) | R4 | C4 |
| No way to go back; lag | "not going back", "lag" | R5 | C9, C10 |
| Too long for the marks, too many asks | "lengthy", "too many questions in between" | R6 | C6 |
| Low engagement, flat tone | "boring", "tone not engaging", "lack of student engagement" | R7, R8 | C11 |
| Spoken steps not written; answer not point-wise | "write every step", "point-wise format" | R9, R10 | C7, C8 |
| Loose everyday wording for a book term | "over-simplifying caused confusion" (Accountancy) | R11 | C12 |

## The rules

### R1. Feedback says what happened
- The green "Correct!" heading appears only after an answer that was right.
- A guess that was far off, or an ask the student did not get right, gets a neutral heading (no "Correct!").
- The player never fills in an answer for the student. When one option is left, the student still taps it.

### R2. Every voice clip says exactly its own words
- A clip starts with the first words of its script and ends with its last words. A sentence missing, or spoken in the
  neighbouring clip, is an error, and that clip is recorded again alone (`voice.py <id> --only <clip> --force --batch 1`).
- No silence longer than 1.5 s inside a clip. Pace between 1.8 and 3.6 words a second.

### R3. The paper's own options
- When a part of the question is itself an MCQ (or Assertion and Reason), the answer card shows the paper's own options,
  with the paper's letters, in the paper's order.
- Sir names an option by its words and its letter ("option C, no electrons are emitted"), never by a letter alone.
- A letter Sir speaks must be the same text as that letter on the card.

### R4. Taps a first-time student understands
- Every tappable spot on a figure is at least 48 px on a 360 px wide screen and carries a visible marker.
- The card names the choices ("Tap Morning, Afternoon or Evening on the picture").
- Marking a copy shows two buttons on every line, a tick and a cross. No hidden second tap.
- What to tap is obvious: everything tappable looks like a button while the ask is open, nothing else does, and the card says what to tap and how many choices there are ("Tap one of the 4 highlighted phrases").
- A phrase to tap in the question (catch) is a filled, bordered button; when it is on a crowded line or hidden behind the card, the same phrases are also buttons in the card. After the ask nothing in the question looks tappable.
- A lesson has at most one panel-style ask (examine, sort, order, cell) for every 3 marks, so the student is not learning a new control at every step.

### R5. The student controls the pace
- The player has: hear this line again, previous step, pause, and part headings that jump to a part.
- A lesson page stays light: voice is loaded line by line, not all at the start, wherever the host allows it.

### R6. Length follows the marks

| Marks | Voice, at most | Asks | First ask within |
|---|---|---|---|
| 1 | 75 s | 1 or 2 | 20 s |
| 2 | 120 s | 2 | 20 s |
| 3 | 150 s | 2 or 3 | 20 s |
| 4 | 210 s | 3 or 4 | 20 s |
| 5 | 240 s | 4 | 20 s |
| 6 | 300 s | 4 or 5 | 20 s |
| 8 | 360 s | 5 | 20 s |

- Voice is counted on the main path: intro, every scene, the line after each right answer, the end.
- This replaces "3 to 7 asks per lesson". A 1-mark question never has three asks.
- Before a clip is recorded, length is estimated from the words: 2.6 words a second.

### R7. The student acts early, and every ask earns a mark
- The first ask comes within 20 s. It is a prediction or a decision the lesson then proves or breaks.
- An ask stays only if it is a step the marking scheme rewards, or the trap of the question. No warm-up asks.
- At most one ask in three is choose-one (mcq, two, lightning). The others make the student build, order, mark, tap or fill.
- No guessing ask on a plain fact (a fact cannot be reasoned out). Use the figure or the question's words instead.
- **The outsider test (added 21 December 2026, from the user, on the Maths vectors lesson: the board showed (9i+0j+9k)/3 and the ask was "Divide by 3").** A person who has never studied the chapter must not be able to answer an ask from what is on the screen. Not allowed: finishing arithmetic Sir has already set up (divide, add, multiply two numbers), reading a value off the board, picking the option that repeats the last line. The student does the step that needs the chapter: which formula or principle, where each term goes, the sign, the unit, the reason, the next line of the method. When the mark is for a calculation, Sir writes the set-up and the student produces the result; every wrong option is the result a real mistake gives (the ratio swapped, external for internal division, a dropped sign), each one computed. An ask that fails this test is removed or replaced, even if the lesson then has fewer asks than the table allows.
  - **Ask before the answer is on the screen** (what the first independent review found in 17 of 41 asks, 21 December 2026). The three ways an ask gets given away: (1) it comes after Sir has written the set-up or said the rule: ask before that line or rule appears, and let the working be the proof; (2) the hook, the intro or the prompt itself names the answer or the method; (3) the wrong options are words already on the board, or a nudge points at the place where the answer is written. A part that is answered straight from the source or the table gets no ask: Sir writes it and says why it earns the mark.
- Sir talks at most 45 s at a stretch; after every three sentences something appears on the board or is asked.

### R8. Short feedback, a voice with direction, Class 12 register
- After a right answer: one word of praise and the reason, at most 6 s (about 15 words). The mark appears on the board.
- After a wrong answer: one nudge, at most 7 s (about 18 words), that points to a place on the board, ending "phir socho".
- Sentences of at most 16 words. One idea a sentence.
- Each kind of line has its own voice direction (hook, teaching, question, praise, nudge, exam tip); see `voice.py`.
- The student is 17 and a few weeks from the board exam. Examples, people and pictures fit that age: a firm's accounts,
  a lab reading, a news item, a past paper. No childish stories, no cartoon framing, no "younger sibling" tone.
- The end is at most 10 s of speech: the one trap to remember. The end card shows the answer; Sir does not repeat the lesson.

### R9. Everything Sir works out is written
- Every calculation Sir speaks is a written line or a side working in the same scene: each multiplication, each addition.
- Every reason he gives for a step is a short note beside the line ("internal division, so +").

### R10. The board is the exam answer, in points
- Each part ends with its exam answer: numbered points (or the numerical layout: Given, To find, Formula, Working,
  Answer with unit), with the marks beside the lines, sized to the marks (about two lines a mark).
- The end card shows the complete model answer in points.

### R11. The book's words first
- A term is first stated in the textbook's own words (NCERT, or the prescribed book in Accountancy and Business Studies),
  then one example. Everyday wording never replaces the term.

### R12. A clean screen
- At any moment: the figure, the lines being written, one card. Nothing overlaps or is cut off at 360x640, 390x844, 1280x720.
- The answer card is no taller than its content needs.

## The checks

| Check | Catches | Where |
|---|---|---|
| C1 wrong-answer label | "Correct!" after a wrong or far answer; an answer filled in for the student | `test.js --wrong` |
| C2 clip boundary | a sentence missing from a clip or spoken in the next one | `check_speech.py` (error) |
| C3 option letters | a spoken letter that is not that option on the card; an MCQ part without the paper's options | `validate.py` |
| C4 tap spots | tap spots under 48 px at 360 wide, or without a marker; a phrase to tap that does not look like a button, is off screen or under 44 px with no button for it in the card; a card without the count of choices | `test.js` |
| C5 silence and pace | pauses over 1.5 s inside a clip; pace outside 1.8 to 3.6 words a second | `check_speech.py` (error) |
| C6 length budget | voice time and ask count against the table in R6 | `validate.py` |
| C7 spoken steps | a number Sir says in a calculation that is not on the board in that scene | `validate.py` |
| C8 exam answer | a part that does not end with its exam answer; an end card without the model answer | `validate.py` |
| C9 controls | previous step, hear again, part jump missing or broken | `test.js` on `tests/all-asks` |
| C10 slow phone | page weight; delay before each line on a throttled connection | `test.js --slow` |
| C11 engagement gate | first ask after 20 s; talk over 45 s; praise over 6 s; sentences over 16 words; too many choose-one asks | `validate.py` |
| C12 teacher sign-off | wrong terms, confusing explanations | one teacher per subject reviews one lesson before the rest are made |
| C13 figure: nothing covered | text or a label covered by another element of the figure, labels overlapping, a label outside its figure | `test.js` |

## Three standing rules
1. A teacher's fault report becomes a check in the same week. The fix is not finished until a check would have caught it.
2. One lesson per subject goes to a teacher first. The rest of that subject is made after it is approved.
3. Every rewrite gets a fresh review. The agent that wrote a lesson never reviews it; a changed lesson is voiced only after it passes.
