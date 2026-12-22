# Teacher review of the guided lessons: causes, fixes and prevention

21 December 2026

The teachers' own notes, as they wrote them: `docs/teacher-review/teachers-notes-2026-12-21.txt`. The rules and checks that came out of this review: `pipeline/rules/teacher-review.md`.

## Second review (22 December 2026)

The teachers used the reworked lessons, including **"I solved it → Check your copy"**, where the student marks each marked line of the
exam copy as written or not. Their new notes, in their own words: `docs/teacher-review/teachers-notes-2026-12-22.txt`; screenshots in
`docs/teacher-review/2026-12-22/`. Biology wrote "Everything is good now just one thing". Every new note was about that marking screen,
or about the Maths questions behind it. The rule that came out of it is **R13** in `pipeline/rules/teacher-review.md`, with checks
**C14** (`validate.py`) and **C15** (`copycheck.js`, a new test that plays the copy check; before this, no test ever played it).

| # | Subject | What they said | Why it happened (found in the code and the lessons) | Fix | Check that stops it again |
|---|---|---|---|---|---|
| 1 | Biology | Half marks for an MCQ or assertion–reason answer when "Half / wrong" is chosen; it must be right or wrong | Every 1-mark line got three choices: "Yes, I wrote it", "Half / wrong", "Not written". "Half / wrong" gave ½, even for a wrong answer | An MCQ or A–R answer line is recognised (`Answer: (X) …`, `Correct option: (X) …`, or `"check": "mcq"`): only "Yes, I chose (X)" and "No, or left blank", with "1 mark · all or nothing" | C14: an MCQ answer worth anything but 1, or with a half, fails `validate.py`. C15: `copycheck.js` fails if an MCQ line offers more than two choices |
| 2 | Chemistry | CBQ MCQs are 1 mark: 1 or 0, never 0.5 | Same as 1 | Same as 1 | C14, C15 |
| 3 | Physics | MCQ: full mark or 0; writing only "Option C" is correct and gets the full mark, even if "half written" is chosen | Same as 1; the check showed the whole option text, so a student who wrote only the letter felt "half written" | Same as 1, plus the note "The letter alone gets the full mark" (also spoken by Sir) | C15 |
| 4 | Maths | MCQ gives half marks | Same as 1 | Same as 1 | C14, C15 |
| 5 | Maths | Solved the OR part of Q3; the check never asked about it and cut marks | The check covered the main run only; an OR alternative was never in it | The check first asks "(iii) had an OR. Which one did you solve?" and checks that one, out of the same total | C15 plays the check once for each OR choice; the score must be the full marks when every line is written |
| 6 | Maths | No option to choose 3(b) | The determinants lesson taught (iii)(a) only. Chemistry electrochemistry had the same gap (OR (c)), not reported | Both lessons now teach the OR part as its own part (`"alt"`), offered in the parts menu with "OR" | C14: a question with an OR and no `"alt"` part fails `validate.py` |
| 7 | Maths | Question incomplete: a 4-mark case, but (i) and (ii) are not in the question | The drone lesson was made from one 2-mark sub-part, (iii)(a), of the teachers' 4-mark case | The lesson is now the whole case: (i) vector PQ, (ii) mid-point M, (iii)(a) internal division OR (iii)(b) external division, 4 marks | C14: a question that starts at a later part ("(iii) …") fails |
| 8 | Maths | A formula written halfway must get 0, not half | "Half / wrong" again | No "half" on any line unless the line names what earns it (`"half": "…"`), never on a formula or working line. A headed theory point offers "Heading only" (half), as marking schemes give | C14: "half" on a formula or MCQ fails. C15: a half offered where the line does not name it fails |
| 9 | Maths | Full marks only for the first and last step; marks should be spread over the calculation | The drone lesson marked the formula (1) and the final sentence (1), with four working lines unmarked. The same pattern was found in Physics moving charges (a) and (b), Chemistry solutions (ii) and Maths determinants (i) and (iii)(a) | Marks spread: formula, substitution, main step and answer each carry their share, at most 1 a line, adding up to the part's marks | C14: three unmarked working lines before a marked answer fail in Maths, Physics and Chemistry (a warning in Accountancy and Economics, which mark amounts and entries); a part whose marked lines do not add up fails |
| – | (found by us) | The check's list showed "...... = ..." and "= 2…+1…/2+1" | The code stripped all maths from the short labels | Labels show the line's own maths on one line (a matrix as [a b; c d]) | C15: a label with raw markup or only dots fails |
| – | (found by us) | On a small phone a long theory line pushed the choices under the card's edge | The line was shown whole | The line scrolls inside a short box; the choices are always in sight | C15: a choice that is cut off or hidden at 360×640 fails |
| – | (found by our final checks) | A line the teachers' model answer does not have carried a mark (drone (iii)(b): an extra expanded line ½); a student who wrote the teachers' answer would lose ½ | We added a working line to spread the marks | Lines that are not in the teachers' answer carry no mark; where a check line differs in form from their answer (determinants: "Matrix of cofactors" against their nine cofactors), its check text accepts both | The final check compares every marked line with the model answer |
| – | (found by our final checks) | An OR part's own asks, figure and end had never been seen on a screen: the screen tests played only the main run | The test step knew nothing of OR parts | The test step plays every OR alternative's run at 360×640 (wrong answers first) and 1280×720 | C16: the review page needs the OR runs clean |
| – | (found by our final checks) | In the copy check a "= …" line after a bracketed side note "(∵ \|A\| = −22)" took the note's left side ("\|A\| = [matrix]") | The left-side rule read side notes | Side notes are skipped; lines that start a new part get a check text | C15 screenshots, read by the final check |

**First-round notes (21 December), checked again on 22 December.** The tabs still hold them:

| Subject | Note | Status |
|---|---|---|
| Biology | Lengthy, lacks engagement | Fixed: budget by marks (R6, C6), engagement gate (R7, C11) |
| Biology | Voice glitch while tapping | Fixed: clips cut at the right sentence (R2, C2, C5); a tap while Sir speaks fades his voice out instead of chopping a word |
| Biology | Q2: wrong answer said "correct" | Fixed: R1, C1 (the screen test fails on a green heading after a wrong or far answer) |
| Chemistry | Lack of engagement; answers point-wise | Fixed: R7, R10, C8, C11 |
| Chemistry | Q3 (ii): wrong but shows correct | Fixed: R1, C1 |
| Physics | Lengthy, boring, tone | Fixed: R6, R7, R8 |
| Physics | Option A correct but Sir said C | Fixed: the paper's own options and letters (R3, C3) |
| Maths | Spoken steps not written | Fixed: R9, C7 |
| Political Science | Q3: "the dashboard is not working" | Q3 was rebuilt under rules v2; the exact screen is still unknown (question below) |
| Accountancy | Q1 lengthy, over-simplified, too many questions | Fixed: R6, R11 |
| Accountancy | Q2 tap not working | Fixed: tap spots at least 48 px and marked (R4, C4) |
| Accountancy | Q3 word fumble; cannot go back | Fixed: clip re-recorded (C2); "previous step" and part jumps (R5, C9) |
| Business Studies | Q1 skipped, audio cut, lengthy | Fixed: R2, R6 |
| Business Studies | Q3 "tap on figure" confusing | Fixed: R4, C4 |
| Economics | Q3 "tap on figure" confusing | Fixed: R4, C4 |
| Economics | Q2 playback lag | Not reproduced. The page carries its voice inside it: Economics Q2 is 3.2 MB, all 32 pages 89 MB. A slow-phone test (C10) is still to be built |

## Summary

The teachers’ comments on eight subjects come down to eight causes. Five are faults that can be fixed in days. Three are design choices (length, engagement, what is written) that need the lessons reshaped.

The answers themselves were judged correct: Biology says so for two questions, and the Maths note says all solutions were right. No teacher reported a wrong final answer.

| # | Cause | What the teachers saw | Subjects | Status |
| --- | --- | --- | --- | --- |
| 1 | A far-off guess is labelled “Correct!” | “Wrong answer, but it shows correct” | Biology, Chemistry | Confirmed in the player code |
| 2 | Voice clips cut at the wrong sentence | Voice glitch, audio cut, video jumped, word fumble | Biology, Accountancy, Business Studies, Economics | Confirmed: 9 places in 8 lessons at the last speech check |
| 3 | Sir names a different option letter than the screen | “Teacher said C, the correct one is A” | Physics | Confirmed in the lesson script |
| 4 | Tap spots on figures are small and unmarked | “Tap feature not working”, “tap on figure confusing” | Accountancy, Business Studies | Confirmed |
| 5 | No way to go back; some playback problems | “Not going back”, “lag”, “not playing properly” | Accountancy, Economics | Back: confirmed missing. Lag: not reproduced |
| 6 | Too long for the marks, too many asks | “Lengthy”, “too many questions in between” | Biology, Physics, Accountancy, Business Studies | Measured |
| 7 | Low engagement | “Boring”, “tone not engaging”, “lack of student engagement” | Biology, Chemistry, Physics | Analysed below |
| 8 | Spoken steps not all written; answer not point-wise | “Write every step”, “point-wise format” | Maths, Chemistry | Confirmed |

Causes 1 to 5 passed our checks because no check looked for them. The section on prevention adds one check per cause, so each fault stops the build next time.

## How this was checked

Every comment in the [teachers’ review notes](https://docs.google.com/document/d/1UVfSPKU0AZgtECEDkayQVpfaXf0fh0aYbhzfJjJwHtI/edit) was traced to the lesson script, the player code or a measurement. Where a comment could not be reproduced, this document says so.

- **Scripts:** the 30 lesson files, line by line for the lessons named in the notes.
- **Voice:** the last speech check of 875 voice clips (18 December), which compares what was recorded with the script.
- **Screens:** the test screenshots at 360 x 640, 390 x 844 and 1280 x 720.
- **Length:** the recorded length of every voice clip, added up along the main path of each lesson.
- **Player:** the code that runs the asks, the voice and the controls.

Two things about the notes themselves:

- **Question numbers** follow the order on the review page. Biology Q2 is Health and Disease, Chemistry Q3 is Solutions, Physics Q2 is Dual Nature, Maths Q3 is Vectors, Political Science Q3 is India and Russia.
- **One tab per subject.** The notes have eight tabs: Biology, Chemistry, Physics, Maths, Political Science, Accountancy, Business Studies and Economics. Each comment here is taken from its own tab.

The teachers most likely used the open review link, which holds the pages from before the rework of 18 December. That rework removed 16 asks from 12 lessons and changed Sir’s wording. So “too many questions” is partly reduced already. Causes 1, 3, 4 and 5 are still present in the current files. All numbers in this document come from the current files.

## Every comment, subject by subject

Each row gives the teacher’s comment, what was found and why it happened, the fix, and the check that stops it next time. Check numbers (C1 to C12) are defined in the prevention section.

### Biology

Q1 Molecular Basis (1 mark), Q2 Health and Disease (2 marks), Q3 Inheritance (4 marks).

| Comment | What we found and why | What we will do | Check |
| --- | --- | --- | --- |
| A bit lengthy, lacks engagement, can be concise | Voice alone runs 2.1, 2.8 and 5.2 minutes, with 3, 4 and 6 asks. After every right answer Sir talks for about 14 seconds before the lesson moves. | Time and ask budget by marks. Praise cut to one short line. | C6, C11 |
| Glitch in voice while tapping some options | A tap while Sir is speaking a nudge stops his voice in the middle of a word. This was built on purpose, to let fast students move on, but it sounds like a fault. Two clips in Q1 were also cut at the wrong sentence; they were re-recorded on 18 December. | Fade the voice out over a fifth of a second instead of a hard stop. Re-check all clips. | C2 |
| Explanation in Q1 and Q3 is correct | Nothing to fix. | None |  |
| Q2: on a wrong guess for the number of chains in an antibody it says correct, but explains correctly | The player gives the closing line of every ask a green “Correct!” heading. The guess ask never tells the player the guess was far off. One line of code, shared by 5 lessons. | Far guess gets a neutral heading (“The answer is 4”). Also replace this guess with a tap on the antibody figure: a fact cannot be reasoned out by guessing. | C1 |

### Chemistry

Q1 d-Block (1 mark), Q2 Carbonyl (3 marks), Q3 Solutions (5 marks).

| Comment | What we found and why | What we will do | Check |
| --- | --- | --- | --- |
| Lack of student engagement | See the engagement section. In Q2 the first ask comes after 82 seconds of Sir talking. In Q3 one stretch of talk runs 77 seconds. | First ask within 20 seconds. No stretch of talk over 45 seconds. | C11 |
| Answers should be concise, clear and point-wise, so students can frame answers in the exam | The board grows as Sir speaks (92 items in Q3). The exam answer is spread over the whole board and never shown as one clean answer. | Each part ends with a “Write this in the exam” block: numbered points with the marks. The end card shows the full answer in points. | C8 |
| Q3 part (ii): marked answer is wrong but shows correct | Same fault as Biology Q2. The teacher’s screenshot shows “Correct! No problem, the guess went far off.” | Same one-line fix. | C1 |

### Physics

Q1 Electric Charges (1 mark), Q2 Dual Nature (4 marks), Q3 Moving Charges (5 marks).

| Comment | What we found and why | What we will do | Check |
| --- | --- | --- | --- |
| Solution is lengthy and a little boring (common to all) | Voice alone runs 1.8, 4.6 and 6.5 minutes. In Q3 Sir talks for 93 seconds without an ask. | Time budget by marks. Shorter stretches of talk. | C6, C11 |
| Option A is correct but Sir says option C | Part (iv) of the paper has four options, (A) to (D), and (C) is right. The answer card shows three re-worded options in a new order, lettered A to C by the player, with the right one at A. Sir’s line “answer hai option C” means the paper’s letter. He also says “option D bhi galat hai” when the card has no D. | When a part is itself an MCQ, the card shows the paper’s own options with the same letters and order. Sir names the option by its words and its letter. | C3 |
| Tone is not so engaging | Every voice clip is recorded with one style note (“warm, encouraging, conversational”). A hook, a question, praise and a correction all come out with the same energy. Sentences are long for speech: 14 words on average, and 113 of 728 run over 18 words. | A separate voice direction for each kind of line. Sentences of 16 words or fewer. Trial one lesson with a teacher’s recorded voice to compare. | C11 |

### Maths

Q1 Integrals (1 mark), Q2 Determinants (4 marks), Q3 Vectors (2 marks).

| Comment | What we found and why | What we will do | Check |
| --- | --- | --- | --- |
| Solutions are all correct, but many things were only spoken; every step should be written. Otherwise quite good | Confirmed. In Vectors, Sir adds the three columns aloud (8 + 1, -2 + 2, 10 - 1) and only the result is written. The rule “internal division, so plus” is spoken and not written. The lessons were written to keep the board light. | Every calculation Sir speaks becomes a written line or a side working. Every reason becomes a short margin note. | C7 |

### Political Science

Q1 (1 mark), Q2 (2 marks), Q3 India and Russia (6 marks), all from The End of Bipolarity.

| Comment | What we found and why | What we will do | Check |
| --- | --- | --- | --- |
| Glitch in the 3rd question; the dashboard is not working properly | Q3 has 8 asks, and four of them are panels, not plain choices: mark each line of a copy, tap the figure, tap words in the question, sort cards into boxes. The most likely one is “Mark each line of Zoya’s vision”. Its instruction reads “Tap each line: tick, then cross”; the boxes are empty and nothing shows that a second tap turns a tick into a cross. One tap on each line, then “Done marking”, gives “One line is marked wrong: find it”. To be confirmed with the teacher. | Each line gets two visible buttons, tick and cross. Q3 keeps at most one panel ask, with a prompt that names exactly what to tap. Asks cut from 8 to 4 or 5. | C4, C6 |

### Accountancy

Q1 (1 mark), Q2 (4 marks), Q3 (6 marks), all from Partnership.

| Comment | What we found and why | What we will do | Check |
| --- | --- | --- | --- |
| Q1: too lengthy | 1.8 minutes of voice and 3 asks for a 1-mark Assertion and Reason question. | 1 mark = at most 75 seconds and 1 or 2 asks. | C6 |
| Q1: over-simplifying caused confusion | Sir uses loose everyday wording, for example “what must be paid, profit or loss, is cut right here: a charge”. The book’s terms, charge against profit and appropriation of profit, come late. The voice clip before the last ask also lost its question (“is R the reason for A?”), which played inside the wrong-answer line. | State the book definition first, in the book’s words, then one example. Re-record the clip. | C2, C12 |
| Q1: too many questions in between | Three asks (mark a copy, sort, choose) for one mark. | Keep the one ask that earns the mark: does R explain A. | C6 |
| Q2: tap feature is not working | The ask “Tap where the interest allowed must stop” has two tap spots that are invisible boxes, about 34 by 29 pixels on a phone. The usual minimum is 44. Nothing on the figure marks them. | Tap spots at least 48 pixels, each with a visible pulsing marker. | C4 |
| Q2: not playing properly | Two of Sir’s lines in the true or false round contain silences of 3.7 and 3.2 seconds. The lesson looks stuck. | Re-record both clips. | C5 |
| Q3: there is a word fumble | One clip contains a sentence that belongs to the next line (“2:2:1 me Aarav aur Kabir ko 70,600...”). Sir says the result before it is asked. | Re-record the clip alone. | C2 |
| Q3: it is not going back | The player can repeat the current line only. There is no control to return to an earlier step. | Add a “previous step” button, and make part headings tappable to jump. | C9 |

### Business Studies

Q1 (1 mark), Q2 (3 marks), Q3 (6 marks), all from Nature of Management.

| Comment | What we found and why | What we will do | Check |
| --- | --- | --- | --- |
| Q1: video skipped or jumped ahead; audio cut out | Not reproduced; the speech check was clean for all 22 clips. Two player behaviours fit. A tap during a nudge cuts Sir’s voice. And in an ask with few options, after a wrong tap the player marks the last remaining option by itself and moves on. | Fade instead of cut. The student always makes the final tap. Ask the teacher at which moment it jumped. | C1, C2 |
| Q1: too lengthy | 1.8 minutes of voice and 3 asks for 1 mark. The lesson opens with a “gut call” before anything is taught. | Same budget as Accountancy Q1. | C6 |
| Q2: good | Nothing to fix. | None |  |
| Q3: “Tap on figure” is slightly confusing | The ask says “Tap the time she is controlling” and the card only says “Tap it on the figure on the board”. The three tappable parts are not outlined. In the same lesson Sir’s question before the order ask was missing from his voice (it played inside the praise), with a 4.6 second silence after. | Outline what can be tapped and name the choices on the card. Re-record both clips. | C4, C2, C5 |

### Economics

Q1 (1 mark), Q2 (4 marks), Q3 (6 marks), all from National Income.

| Comment | What we found and why | What we will do | Check |
| --- | --- | --- | --- |
| Q1 and Q3: fine. For Q3 the tab adds: tap on figure, confusion | Q3 has an ask where the student taps words in the question, and the card only says “Tap the words in the question on the board”. | The prompt names exactly what to tap, or the ask goes if it earns no mark. | C4 |
| Q2: playback lag | Not reproduced on a laptop. Two things can cause it. All the voice is stored inside the page (4.6 MB), so a slow phone must load everything before the first line plays. And one clip starts with the tail of the previous line and loses its own last sentence. | Load voice as separate files, one line ahead. Re-record the clip. Test on a low-cost Android phone. | C10, C2 |

## Why the lessons lack engagement

The student listens far more than they act, and acting is rewarded with more listening. Eight measured reasons follow, from the 32 lessons that have voice (144 asks, 728 spoken sentences).

| Marks | Lessons | Voice, minutes | Asks | Seconds before the first ask | Longest talk without an ask, seconds |
| --- | --- | --- | --- | --- | --- |
| 1 | 10 | 1.9 | 3.0 | 32 | 39 |
| 2 | 4 | 3.3 | 3.8 | 54 | 54 |
| 3 | 4 | 4.3 | 4.8 | 64 | 54 |
| 4 | 6 | 4.5 | 5.7 | 37 | 69 |
| 5 | 3 | 6.1 | 6.3 | 42 | 83 |
| 6 | 4 | 6.4 | 7.5 | 48 | 73 |
| 8 | 1 | 7.8 | 7.0 | 41 | 93 |

Averages per lesson. Voice time is Sir’s speech on the main path only; the student’s thinking and tapping time comes on top.

1. **The student waits too long to do anything.** The first ask comes after 32 seconds in a 1-mark lesson and after 82 to 96 seconds in three lessons (Chemistry Carbonyl, Economics Q3, the prism lesson).
2. **Sir talks in long stretches.** In 4-mark to 8-mark lessons the longest stretch without an ask is 69 to 93 seconds on average. In Maths Determinants it is 120 seconds.
3. **A right answer is followed by a speech.** The line after a right answer lasts 14 seconds on average and up to 31. A wrong-answer nudge lasts 9 seconds on average and up to 28. Answering does not move the lesson faster.
4. **Half the asks only need recognition.** 73 of 144 asks (51%) are choose-one: MCQ, two-way or true or false. The student picks an answer far more often than they build one.
5. **Many asks earn no mark.** Every 1-mark lesson has 3 asks. At most one of them is the step the examiner rewards. The others are warm-ups, and teachers read them as padding.
6. **The voice has one tone.** All clips are recorded with one style note, so a hook, a question, praise and a correction sound alike. Sentences average 14 words, and 113 of 728 run over 18 words, which is long for speech.
7. **The ending repeats the lesson.** The opening and the ending take 16% of the voice. The ending alone runs up to 48 seconds after the answer is already written.
8. **Faults break trust.** A “Correct!” on a wrong answer, a sentence cut in the middle, or a tap that does nothing makes a viewer stop trusting the lesson. Teachers met at least one of these in seven of the eight subjects.

One more reason is a reading of the scripts, not a measurement. Every lesson follows the same beat: explain, ask, praise, bridge. By the third ask the student can predict the rhythm.

### Why teachers call a 2-minute lesson “lengthy”

A board paper gives 3 hours for 70 or 80 marks, about 2.3 to 2.6 minutes a mark including reading and writing. A 1-mark lesson has 1.9 minutes of voice before the student’s own time is added. So the lesson takes longer than the exam allows for the question. A teacher explains a 1-mark answer in under a minute and expects the same here.

## How we make the lessons better

The lesson gets shorter, the student acts earlier and more often, and every ask earns a mark. Ten changes, each tied to a reason above.

### A budget by marks

| Marks | Voice, at most | Asks | First ask within |
| --- | --- | --- | --- |
| 1 | 75 seconds | 1 or 2 | 20 seconds |
| 2 | 2 minutes | 2 | 20 seconds |
| 3 | 2.5 minutes | 3 | 20 seconds |
| 4 | 3.5 minutes | 3 or 4 | 20 seconds |
| 5 | 4 minutes | 4 | 20 seconds |
| 6 | 5 minutes | 4 or 5 | 20 seconds |
| 8 | 6 minutes | 5 | 20 seconds |

These figures are a proposal for the teachers to confirm. They cut the present lengths by about a third.

### The ten changes

1. **Start with the student.** Open on the question, one sentence of hook, and the first ask within 20 seconds. The first ask is a prediction that the lesson then proves or breaks.
2. **Every ask earns a mark.** An ask stays only if it is a step the marking scheme rewards. Warm-up asks go.
3. **Build more, choose less.** At most one ask in three is choose-one. The rest make the student build a line, order steps, mark a copy, tap the figure or fill a cell.
4. **Short feedback.** A right answer gets one word and the reason in 5 seconds, and the mark appears on the board. A wrong answer gets one nudge of 6 seconds that points to a place on the board.
5. **Short talk.** Sir speaks for at most 45 seconds at a stretch, in sentences of 16 words or fewer. Something appears on the board or is asked after every three sentences.
6. **A voice with direction.** Each kind of line gets its own direction: curious and quick for the hook, slower with a pause for a question, bright and short for praise, calm for a nudge, firm for an exam tip. One lesson is also recorded by a teacher, to compare.
7. **The board is the full exam answer.** Every step Sir speaks is written. Each part ends with a “Write this in the exam” block in numbered points with the marks.
8. **The ending shows, it does not repeat.** The end card shows the complete model answer in points. Sir’s closing line is 10 seconds: the one trap to remember.
9. **Clear taps.** Every tappable spot has a visible marker and is at least 48 pixels. The card names the choices. Marking a copy uses two buttons, tick and cross.
10. **The student controls the pace.** A “previous step” button, part headings that jump, and the existing choice to skip a part the student already knows.

### Subject notes from the teachers

- **Accountancy and Business Studies:** the book’s definition first, in the book’s words, then one example. No loose everyday wording for a term.
- **Maths:** every line of working on the board, including the arithmetic Sir does aloud.
- **Chemistry:** the final answer in points, sized to the marks.
- **Physics:** when a part is an MCQ, use the paper’s own options and letters.
- **Biology:** no guessing asks on plain facts; use the figure.

### A clean screen, pitched at Class 12

- **One thing to look at.** At any moment the screen shows the figure, the lines being written and one card. Nothing overlaps, nothing is cut off, and the answer card takes no more room than its content needs.
- **Board-exam register.** The student is 17 and sitting a board exam. Examples and people in the lessons fit that age: a firm’s accounts, a lab reading, a news item, a past paper. No childish stories or cartoon framing.
- **Sir speaks to a senior student.** The voice note today says “like talking to a younger sibling”. It changes to a Class 12 teacher speaking to a student a few weeks before the board exam.
- **References a Class 12 student trusts.** NCERT wording, the CBSE marking scheme and the year of the paper where the source gives it.

### A 1-mark lesson, before and after

Accountancy Q1 (Assertion and Reason on partners’ salary) today: 1.8 minutes of voice and 3 asks. The first ask comes at 28 seconds.

1. **0 to 10 seconds:** the question is on screen. Sir reads A and R, and the key words light up.
2. **By 20 seconds, ask 1:** “In a year of loss, is a partner’s salary still paid?” The answer fixes the idea: it comes out of profit.
3. **20 to 45 seconds:** the two book terms are written side by side: charge against profit, appropriation of profit.
4. **Ask 2:** “Read A because R. Does R explain A?” This is the step that earns the mark.
5. **45 to 70 seconds:** the exam line is written: option (A) with its words, and the mark beside it. End card.

Result: about 70 seconds and 2 asks, both on the idea the examiner tests.

## So it never happens again

Each fault reached the teachers because no check looked for it. Twelve checks close those gaps; each one stops the lesson from being built or shared until it passes.

### Why the present checks missed these faults

- **The speech check only warned.** A clip that lost a whole sentence still scored 0.75 to 0.93 for similarity, and only a much lower score counted as an error.
- **Clips are recorded five at a time** and cut apart at the pauses. Nothing checked that each cut landed between the right two sentences.
- **The screen test taps by name, not by sight.** It finds a tap spot in the code, so it cannot notice that the spot is tiny or invisible to a student.
- **The screen test did not read the feedback.** It played a wrong answer, but never checked which heading came back.
- **No check compared Sir’s words with the answer card,** so “option C” against a card lettered differently passed.
- **Length had no limit.** The rules asked for 3 to 7 asks in every lesson, whatever the marks. That rule produced 3 asks for 1 mark.
- **No teacher saw a lesson before 30 were made.** The reviewers were other agents, which read scripts well but do not feel boredom or a confusing tap.

### The twelve checks

| Check | What it catches | How it works | Where |
| --- | --- | --- | --- |
| C1 Wrong-answer label | “Correct!” after a wrong or far answer; an answer filled in for the student | The screen test answers every ask wrongly and fails if a green heading or the word “Correct” appears | Screen test |
| C2 Clip boundary | A sentence missing from one clip or spoken in the next | The first and last three words of every clip must match the script. A miss is an error, and the clip is re-recorded alone | Speech check |
| C3 Option letters | Sir naming a letter the card does not show | Any “option X” in the script must be the same text as option X on the card. An MCQ part must use the paper’s options | Validator |
| C4 Tap spots | Tap spots that are small or unmarked; unclear marking controls | Every tappable spot is measured at 360 pixels wide: at least 48 pixels and visibly marked | Screen test |
| C5 Silence and pace | Silences inside a line; speech too fast or slow | A pause over 1.5 seconds inside a clip, or a pace outside 1.8 to 3.6 words a second, is an error | Speech check |
| C6 Length budget | Lessons too long, too many asks | Voice time and ask count are compared with the budget for the marks | Validator |
| C7 Spoken steps | Working that is said but not written | Every number Sir says in a calculation must appear on the board in that scene | Validator |
| C8 Exam answer | No clean point-wise answer | Each part must end with an exam-answer block sized to its marks | Validator |
| C9 Controls | Missing back, replay or part jump | The all-asks test lesson exercises every control at the three screen sizes | Screen test |
| C10 Slow phone | Lag at start or between lines | Page weight under a set limit, and the delay before each line measured on a throttled connection | Screen test |
| C11 Engagement gate | Late first ask, long talk, long praise, long sentences | First ask within 20 seconds, no talk over 45 seconds, praise under 6 seconds, sentences of 16 words or fewer | Validator |
| C12 Teacher sign-off | Wrong terms, confusing explanations, anything a machine cannot judge | One teacher per subject reviews 1 lesson on a fixed form before the other lessons of that subject are made | Process |

### Three standing rules

1. **A teacher’s fault report becomes a check in the same week.** The fix is not finished until a check would have caught it.
2. **One lesson per subject goes to a teacher first.** The rest of the batch is made only after that lesson is approved.
3. **Every rewrite gets a fresh review.** The agent that wrote a lesson never reviews it, and a changed lesson is voiced only after it passes.

## Plan

The faults are fixed first, then the rules, then two model lessons for the teachers, and only then the full set. Times are estimates.

1. **Fix the faults.** The “Correct!” label, the voice cut on a tap, the final tap left to the student, visible tap spots, two-button marking, the option letters in Physics Q2, and re-recording every wrongly cut clip. With checks C1 to C5. About one working day.
2. **New rules and checks.** The budget by marks, the engagement gate, spoken steps, the exam-answer block (C6 to C8, C11). The lesson rules and each subject’s guide get the teachers’ comments written in. About one working day.
3. **Two model lessons.** Made under the new rules from the teachers’ new question bank, and sent to the teachers on a fixed review form (C12). About one working day, plus the teachers’ time.
4. **Reshape the 30 lessons.** Rewrite to the new shape, fresh review, new voice, screen tests. The voice quota allows about 25 lessons a day, so two to three working days.
5. **Player work.** The “previous step” button, part headings that jump, voice loaded as separate files, and the slow-phone test (C9, C10). About one working day; it can run beside step 4.
6. **Teachers review again.** Same teachers, same form, so the two rounds can be compared.

Step 4 does not start until the teachers approve the two model lessons. That is the rule that stops 30 lessons being made on an untested shape again.

## Questions for the teachers

Six answers would settle what could not be confirmed.

- [ ] Political Science Q3: what is the “dashboard” that did not work? A screenshot would settle it.
- [ ] Business Studies Q1: at which moment did the lesson jump ahead, and what was tapped just before?
- [ ] Economics Q2: which phone and connection, and was the lag at the start or between lines?
- [ ] Accountancy Q1: which sentence caused the confusion?
- [ ] Is the proposed budget right: 75 seconds for 1 mark, 5 minutes for 6 marks?
- [ ] Which link and which device did each teacher use?
