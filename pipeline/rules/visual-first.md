# Visual first, hands busy, each lesson its own

Reviewers and the user found the lessons correct but boring: Sir read the question aloud, the board was mostly text, and the student answered once or twice. This rule fixes that. Where it disagrees with another rule file, this one wins. The length stays as `formats.md` sets it for the marks: the changes below replace talking, they do not add minutes.

## 0. Discovery, not dictation (what made the first Physics lessons good)

The first two Physics lessons (`lessons/physics/c12-prism-min-deviation-01`, `c10-electricity-parallel-01`) felt creative because the student **found** the idea: they predicted, played with something live (turned the ray, rebuilt the circuit), saw what happened, and only then did Sir name it and write the exam line. The exam-first lessons lost that and became dictation with quiz questions. Every lesson, in every subject, gets it back, inside the same length:

1. **Predict.** Before the key idea, the student commits to a guess (one tap).
2. **Try it.** Something on the board answers back when the student acts. Use what the player has: a figure with states the student steps through (profit ₹ 90,000 → ₹ 2,40,000 → a loss, and the bars of interest on capital change; a population curve stage by stage; a reagent added and the colour changes), tapping parts of a picture, moving cards, building an order, filling a cell, the circuit and ray tools in Physics. At least one such "try it" per lesson of 2 marks or more.
3. **See the surprise.** The result differs from the common guess, and Sir says why in one line.
4. **Then the exam line** is written, as the result of what the student just found.

Sir is a person: he tells the situation as a small story with stakes ("agar ye entry galat gayi, to Mala ko ₹ 420 ka loss"), is surprised with the student, and never sounds like a book being read.

## 0b. Feels like a real lecture (the explainer-video feel)

The user's reference is the animated explainer videos of Simplilearn and similar channels: a narrator tells a small story about a named person, simple animated pictures build as he speaks, one analogy makes the idea click, and a question checks it. A lesson here must feel like that, not like slides being read:

- **One story, one character, carried through.** The question's own people where it has them (Sana and Mihir, Mala and Vaibhav), else a named student or person ("Riya storm me car me baithi hai…"). The same character is on the board from the first scene to the last; what happens to them IS the question.
- **An animated scene, not a static figure.** The scene changes as the story moves: the lightning strikes, the charge runs over the car, the profit bar grows, the wall falls on the timeline. Built from the shared scene kit (`pipeline/tools/scene.py`: people, places, things in the board's style) so every lesson looks drawn by the same hand.
- **One analogy from daily life** for the main idea, shown as a picture beside the real thing (the metal car body is like a steel tiffin box around the food).
- **A lecture's rhythm:** hook (a question the student wants answered) → story → the idea found by the student → the exam answer written → a 10-second recap with the memory hook. No scene is only "now write this line".
- Sir's voice is a storyteller's: short sentences, a question now and then, a little surprise, a smile. Never "Assertion says… Reason says…".

## 1. Something to see or do before any reading, and each lesson its own

Every lesson opens, within 10 seconds after the intro, with ONE of these, and the lessons of a subject use different ones, so each feels like its own little game:
- **a picture of the situation**, drawn simply and in colour (`figure-guide.md`, "Colour" and "Effects"): the car in the storm, the test tube, the firm's partners with their capital as bars, the founders of the case, a timeline;
- **a quick challenge**: "Which would you choose?" on the situation, answered in one tap before any explaining;
- **two students disagree** (`two`): who is right, and the lesson finds out why;
- **guess first** (`estimate` or `bet`): a number or a verdict, checked at the end;
- **a true/false blitz** (`lightning`) on the claims in the question;
- **spot the mistake** (`examine`) in a student's copy;
- **what would you do**: the student takes a role in the case (the manager, the examiner, the partner).

A picture is not compulsory where nothing visual fits; a playable moment is. Examples by subject, when a picture fits:
- **Sir never reads the question aloud word for word.** The question card is on the board for the student to read; Sir tells the situation as a story over the picture in two or three short sentences, and highlights the two or three deciding phrases on the card as he mentions them.
- Assertion–reason and statement questions: A and R appear as two cards beside the picture; the student judges each (true / false) by looking at the picture, then the link.

## 2. Every main idea gets something to see

- Each mark-earning idea has a visual anchor on the board: a small diagram, a flow of boxes and arrows, a before/after, a timeline, a comparison, a highlighted part of the picture. Drawn with `draw` (in the copy) or as the section's pinned `fig`.
- A picture appears part by part as Sir names each part; a part he points at again glows.
- Text-only stretches of more than 20 seconds are not allowed.
- While Sir talks, something new appears on the board at least every 10 seconds (a line, a part of a picture, a mark on the question, a glow): in the video a still board for longer looks frozen. `validate.py` warns about each longer stretch.

## 3. Hands busy: the student does something every 20 to 30 seconds

- Count the interactions on the main path: one every 20 to 30 seconds of speech. They are QUICK (5 to 10 seconds): tap the part of the picture (`pick`), tap the phrase in the question (`catch`), true or false (`lightning`), tap the cell (`cell`), a value tile (`tiles`), put two or three things in order (`order`), sort three or four cards (`sort`), choose between two students (`two`), be the examiner (`examine`), guess first (`estimate`), how sure (`bet`).
- Each one replaces something Sir would otherwise just say: instead of "the light chain is the short one", the student taps the short chain.
- The big decisions that earn marks stay as they are (`exam-first.md`); the quick taps are added around them.
- Asks per lesson: 1 mark: 2 to 3 · 2 marks: 2 to 4 · 3 marks: 3 to 5 · 4 marks: 4 to 6 · 5 and 6 marks: 5 to 8 · 8 marks: 6 to 9.
- Still no repeated props in a row, and no slider unless something really moves (`variety.md`).

## 3b. Never a quiz: every lesson teaches something the student did not have

- **An easy question gets a level-up.** If a student could answer the question from memory (order four famous events, pick a definition), answering it is only the start: the lesson then asks ONE harder thing on the same idea (a new case, "what if 1985 had not happened?", the trap version the board likes to set), within the same length.
- **A memory hook for every fact-heavy answer:** one line or picture the student will still have in the exam hall (a pattern in the years, a story joining the events, a mnemonic from the keywords), written on the board in green.
- **The why before the what:** Sir gives the one-line reason or everyday example first; the fact is then written as its result.
- **History, Political Science, Geography:** dates and sequences go on a `timeline` block (events drop on a line of years with the gaps shown), never as a line of text with arrows.
- **A role:** where it fits, the student is someone: the examiner marking a copy, the manager deciding, the historian reading a source, the accountant closing the books.

## 4. The student chooses the part

A question with two or more parts always has `parts`: the student can solve all of them or jump straight to (ii) or (iv); a part played alone starts with its one-line carry-over (`schema.md`, `formats.md`). `validate.py` fails a lesson with parts in the question and none in the lesson.

## 5. Feels real

- The picture shows the story's people and things (Sana and Mihir at their laptops, the three partners at the table, the street light, the car), simply drawn, in colour, never as clip-art clutter.
- Sir talks to the student about what they see: "dekho, ye car ki metal body hai…", not "Assertion says…".

## Checks

`validate.py` warns when no figure is shown in the first section, when a scene talks for more than 20 seconds with nothing new on the board, and when the asks are fewer than this table asks for.
