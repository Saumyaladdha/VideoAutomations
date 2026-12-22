# Final check: c12-bst-nature-of-mgmt-03 (6 marks, explain three characteristics of management)

Checked 21 Dec 2026. Reviewer did not write the lesson. Files judged: `lesson.json` (18:31), `index.html` (19:03), screenshots of the three runs (19:03 to 19:06, so newer than the lesson file). Rules version 2.

## A. The asks

| Scene | Kind | On the board and said before the ask | Verdict | Why |
|---|---|---|---|---|
| s02 | mcq, 2 options | Board: the target "Goals" alone (individuals appear only after the answer). Sir: "the company exists for its basic goals. What does management do for these goals?" | pass | An outsider says "Sets the organisation's goals"; the book's keyword "unites the efforts of different individuals" decides, and it is the core of point (i). Nothing on the screen shows it. Nudge 16 words, ends "phir socho"; praise 11 words. Two options only, so it is a weak pass, as the first review already said. |
| s04 | order, 4 lines | Board: an empty sheet headed "Planning, then …" with rows 1 to 4. Sir: "a series of functions; the book gives five in an order; the first is Planning." | pass | The order organising, staffing, directing, controlling is recall from the chapter (it is the bracket of point (ii)); nothing on the board gives it. Each wrong tap has its own true reason, 12 words or fewer, ending "phir socho". |
| s05 | tiles, 2 | Board: the ordered sheet and five chips Plan, Organise, Staff, Direct, Control in a row. Sir: "Continuous means these functions never come to an end. How does a manager perform these five?" | pass | The trap of the part: the student has just put them in an order, so common sense says "One after another". "Simultaneously" is NCERT's word and the underlined keyword of point (ii). "One day of manager Meera" appears only after the right answer. |
| s07 | mcq, 3 options | Board: Management over Firm, School, Hospital, Party; heading "A student wrote under (iii) All pervasive"; the line "Management means management of work, people and operations." Sir: "common to all organisations … a student wrote this line. What is the slip?" | pass | The chapter's own trap (multi-dimensional for all pervasive). Choosing between multi-dimensional and group activity needs the list of characteristics. The prompt can be understood without the voice, and the line stays visible above the card at 360 px. "No slip" is weak because Sir has said there is a slip, but its nudge is true and useful. |

Facts checked: the three points on the board and in the end card are word for word the teachers' model answer in `question.json` (compared in Python, underline marks removed). Multi-dimensional = work, people, operations; firm economic, school and hospital social, party political; five functions in the order of the model answer: all right. No sentence over 13 words.

Earlier review (`review/ask-review-1.md`), fix by fix:
1. s08 ask removed: applied. Sir states the line and it is written in point (iii).
2. s07 card says where the line was written: applied ("This line is under '(iii) All pervasive'. What is the slip?", and the board heading says the same).
3. s02 third option dropped, individuals shown only after the answer: applied.
4. s05 "Level-wise": the tile was dropped, "Simultaneously" kept. Good reason (three tiles broke words at 360 px) and the pair left is the real trap.
5. s04 "Planning" given as the start, four lines to place: applied.

The writer's declared deviations:
- **s05 with two tiles:** accepted. Both tiles are fully visible and readable at 360 px (`18_ask-s05.png`).
- **s07 options on one line each:** accepted. "It belongs to multi-dimensional / It belongs to group activity / No slip: NCERT's line for (iii)" are clear and none is cut.
- **One long point for each 2-mark part:** accepted. The copy reads as a proper 6-mark answer in points: three headed points with the question's own headings, each with a three-sentence explanation and an example, ✓ 2 beside each heading, "Marks: 6 of 6" at the end, about 185 words in all. A characteristic is marked as heading plus explanation, so splitting one into sub-points would look like more points than asked. See polish 2 for the one thing that would make it look more like the copy.

Note, not a fault under this check: two asks are mcq and the tiles ask has two tiles, so three of the four asks are a choice between two or three options. The validator accepts it (0 errors).

## B. The screens

Opened: all four contact sheets of `test/360x640-wrong/`, both sheets of `test/1280x720/`, and single screens for every ask as it opens, the copy of each part, and the end, at 360, 390 and 1280.

No screen fault that belongs to this lesson:
- Nothing cut off or overflowing; all options of every card fully visible at 360 px. `17_2-1-ask.png` shows the tiles half behind the controls only while the card is rising; `18_ask-s05.png` is the settled screen.
- "Tap on figure" is gone: every ask is answered on card buttons, and nothing on a figure looks tappable.
- Figures are clean: target and coloured lines, five function chips, a four-box chart. No person icons, no empty boxes. Labels readable at 360 px.
- Each part ends with "The exam answer", the point and ✓ 2. The end card shows all three points with part headings and "Marks: 6 of 6"; no end line is cut at the right edge (`36_end.png`, `26_end.png` at 390, `24_end.png` at 1280).
- No "draft" tag and no Devanagari on screen. The question is one tap away ("Earlier boards", and the page icon in the header).

Two things seen that come from the shared player, not from this lesson (for KNOWN-ISSUES, not for the lesson-writer):
- The "Earlier boards" tab sits over the top label of the pinned figure for a moment when a part changes and when the end begins: over "Organise / Staff / Direct" in `25_3-0-s07.png`, over "Management" in `35_3-2-end.png` (also 390 `25_3-2-end.png`, 1280 `23_3-2-end.png`). It clears when the board moves on.
- On the end screen the "XP in this question" pill is half behind the "Lesson complete" card (`36_end.png`, all three sizes).

## C. The numbers

- `validate.py`: PASS, 0 errors, 3 warnings (two "tile text is long" for s05; C8 "only 1 line on the copy for 2 marks" for part (i), which is the declared deviation above).
- Rules 2: voice 135 s of 300 s allowed; 4 asks (4 or 5 allowed); first ask at 13 s; longest talk 43 s; 26 of 26 clips recorded with their words unchanged.
- `test/*/report.json`, all three sizes: finished true; errors, overflow, hidden, sizeChanges, figure, tapWarnings, figcut all empty. The wrong-first run at 360 px took a wrong answer on every ask and still finished.
- Speech check (status.json): 0 wrong, 0 cut.

## Fixes

None required.

Polish (optional; none misleads a student):
1. s02, first sentence: say "organisation" where Sir says "company" ("Pehla point, goal-oriented: organisation basic goals ke liye hi bani hai."). It is the book's word and the card's word; Meera's company is introduced only in s03. One clip (s02) to record again.
2. In the three exam points (and so in the end card), start "Example:" on a new line, and in (iii) start "The basic functions are the same everywhere…" on a new line, as the teachers' bank prints them. The copy would then match the picture in s01 (heading, 2–3 lines, Example) and the C8 warning would go. Only if the point block allows a line break without changing a word.
3. s08, the India and Japan picture: India's five circles are in a straight line and Japan's in a ring. A line can read as "one after another", which the lesson has just taught is wrong. Draw the same ring of P, O, S, D, C in both boxes and carry the difference with the box colours (India orange, Japan teal) under the caption "different way: culture, conditions".
4. s07, nudge for "No slip": "Line NCERT ki hi hai." The words are NCERT's, the sentence is the student's. "Words NCERT ke hi hain." is exact. One clip (s07_w2).

Verdict: PASS
