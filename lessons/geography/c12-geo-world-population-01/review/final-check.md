# Final check: c12-geo-world-population-01 (Geography, Class 12, 1 mark, MCQ with a diagram)

Checked: `lesson.json` (17:41), `index.html` (17:50) and the screenshots in `test/` (17:51 to 17:53), all of 21 December 2026. Independent reviewer; nothing was edited except this file.

## A. The asks

Before the ask opens, the board shows: the curve as the paper prints it (axis CBR/CDR with 35 and 15, Time, the labels "Birth rate" and "Death rate", the dotted positions P, Q, R, S) and the status line "Z: family size controlled · almost stable". Sir has said which line is which and has repeated two clues of the case. He has not said what either clue means on the graph. The stage bands, the stage names, the ring on S and the gap mark at R are hidden until after the answer.

| Scene | Kind | On the board before it | Verdict | Why |
|---|---|---|---|---|
| s02 | mcq, the paper's own options (A) P, (B) Q, (C) R, (D) S | The paper's curve and the two clue phrases. No rule, no stage names, no mark on S | pass | It is the paper's question, asked before any proof. The student must turn "family size controlled" into a low birth rate and "almost stable" into births about equal to deaths, and find where both hold. P (lines meet, but high) and R (birth rate low, gap still open) are real mistakes |

Other checks on the ask:

- **Key and facts.** (D) S is the teachers' answer. Read off the figure in Python: P 35.0 and 34.5, Q 34.8 and 24.3, R 18.7 and 15.1, S 15.5 and 15.0 (birth, death). So "both high" at P, "births far more than deaths" at Q, "birth rate still above death rate" at R and "low and almost equal" at S are all true. The death rate falls before the birth rate (below 30 at x = 123 against x = 195).
- **NCERT** (Fundamentals of Human Geography, chapter 2, pages 10 and 11, Reprint 2026-27, read from the chapter PDF): "three-staged model"; "In the last stage, both fertility and mortality decline considerably. The population is either stable or grows slowly. The population becomes urbanised, literate and has high technical know- how and deliberately controls the family size." The copy line is this sentence with the tense changed, the same as the model answer in `question.json`. Fig. 2.2 has Stage I, II, III, the axis CBR/CDR with 35 and 15, and Stage III begins where the two lines meet again, so R in Stage II and S in Stage III is right. No fourth stage anywhere. The word cards for demographic transition and CBR/CDR are NCERT's wording.
- **Hook, intro, titles, prompt, hint.** None names the answer or the method. The hint ("Link each clue to a line") points, it does not tell.
- **Wording.** Prompt: "Which position best represents Country Z? Tap one option." Clear without the voice. Praise 11 words ("Bilkul! Option D, position S: dono rates low aur almost equal."). Nudges 16, 16 and 17 words, each ends "phir socho" and points to a place. Longest sentence 14 words. Sir names the option by letter and words. Everything on screen is English.
- **Length.** 57 s of voice for 1 mark (limit 75 s), one ask, first ask at about 16 s.

`review/ask-review-1.md`: fix 1 (the Q nudge should say where "almost stable" is written) is applied: "Figure ke neeche 'almost stable' padho, phir socho." Fix 2 (one more line about P in the proof) is not applied. That is acceptable: the P nudge and the status line "Low and almost equal: only at S" already rule P out, and it was marked optional.

## B. The screens

All 13 screens of `test/360x640-wrong/`, all 10 of `test/1280x720/` and 4 of `test/390x844/` were opened.

Screen faults: **none.**

- Nothing covers anything. The ring on S is hollow and sits on the crossing; the gap mark at R sits between the two lines; the stage names have their own strip above P, Q, R, S.
- Nothing is cut off. With the card open at 360x640 the whole figure, the clue line and all four options are visible (`03_ask-s02.png`).
- Only the four option rows look tappable. The figure is not tappable in this ask.
- The figure is a clean textbook graph: two lines, two colours with a purpose, no decoration.
- The question is one tap away (the page icon in the top bar), and the clue line stays under the figure while the ask is open.
- The exam copy part ends with the reason in NCERT's words, the trap line for R in red, and "Ans. (D) S" with its mark. The end card shows the model answer "Ans. (D) S", 1 of 1.
- No draft tag. No Devanagari on screen (it is only in the voice data of the page).

Not seen: the question screen has no screenshot in `test/`. Its figure (`curve_q`) was checked in `lesson.json`: the bare curve, with no bands, ring or gap mark.

## C. The numbers

- `validate.py c12-geo-world-population-01`: PASS, 0 errors, 0 warnings. Pattern T A:mcq T T, 11 voice clips.
- `test/360x640-wrong/report.json`, `test/390x844/report.json`, `test/1280x720/report.json`: finished true; errors, overflow, hidden, sizeChanges, figure, figcut and tapWarnings all empty.
- `compare.json`: 0 errors, 1 warning (no signature interaction). Accepted: the only ask a 1-mark MCQ can carry is the paper's own options (R3).
- `status.json` notes the voice speed of `intro` (1.93 words a second) and `s02_ok` (1.85). Both are inside the allowed 1.8 to 3.6.

## Fixes

None required.

Optional polish (none of these misleads a student):

1. Word card "Deliberately": the example line "People choose small families, so the birth rate is low." states the step the ask tests, and the card can be opened from the "Aa" button before the ask. Change it to: "The case says the people of Country Z control the family size deliberately."
2. `fig_curve.py`, label "Stage III": at 360 wide the label is about 4 px wider than its green band on each side (`test/360x640-wrong/11_1-0-s04.png`). Draw it at 11 px, or anchor it in the middle of the band at x = 309.2.
3. Shared player, not this lesson: with the card open at 360x640 the letters P, Q, R, S sit flush under the top edge of the board (`test/360x640-wrong/03_ask-s02.png`). They are whole and readable. A few pixels of space above the figure would look better; add it to `pipeline/KNOWN-ISSUES.md` if wanted.

Verdict: PASS
