# Visual-first review, round v1: c12-geo-world-population-01

Reviewer: fresh visual reviewer (not the writer). Rule: `pipeline/rules/visual-first.md`.

## What I checked

**Files read:** visual-first.md, figure-guide.md, schema.md, subjects/geography/guide.md, question.json, lesson.json, plan.md, review.md, script.md, make_lesson.py, fig_story.py, fig_curve.py.

**Opening (within 10 s after the intro): PASS.**
- s01 draws the story picture part by part from 0 s (city, school with a book, a small family, a level "almost stable" card) over two short story sentences.
- The three deciding phrases (urb, fam, stb) are highlighted on the question card as Sir names them.
- The `estimate` guess comes at about 6 s after the intro (s01 is 13 words, s02 is 8 words).
- Sir never reads the question aloud.

**Different from the other Geography lessons: PASS.**
- The two other lessons open with `lightning` (human-settlements) and `examine` (primary-activities). This one opens with predict-first `estimate`.
- compare.py warns that `pick` and "where-on-figure" are each in 2 of 3 lessons. That is acceptable here: the question itself is "which position on the diagram", and the guide sets `pick` for the curve.

**Discovery loop: PASS.**
1. Predict: guess the birth rate.
2. Try: "growth = gap" (orange bracket at Q), then the mcq "how does almost stable look".
3. Find: tap the position on the curve.
4. Surprise: four letters but only three NCERT stages; the bands appear after the right pick.
5. Exam line: the guess is checked at S ("both about 15"), then the copy is written.

**Every main idea has a picture: PASS.**
- Clues: the story picture.
- Growth = gap: the gapQ bracket.
- Low birth rate: the birth line pulses.
- Position: the P/Q/R/S columns pulse, then the ring on S and the stage bands.
- Trap R: gapR on the figure plus the red copy line.
- validate.py shows no stretch of more than 20 s with nothing new on the board.

**Hands busy: PASS, with a note.**
- validate: PASS, 0 errors, 1 warning. The warning is "3 asks for 1 mark", against the profile's 1 to 2. visual-first.md sets 2 to 3 and wins.
- The main path is about 224 words, about 97 s, within the 40 to 100 s limit. (The "2.8 min" printed by validate counts every branch.)
- Asks fall at about 10 s (estimate), 34 s (mcq) and 48 s (pick).
- After the pick, about 36 s of speech run before the end card with no action (praise about 10 s, then s05 about 26 s). That is slightly over the 30 s aim. The marks-limited 3-ask ceiling for 1 mark explains it.

**Correctness: PASS.**
- The copy is word for word the teachers' model answer: "Country Z is in the last stage, where both fertility and mortality have declined considerably" / "and the population is either stable or grows slowly."
- It also has the S line, the red R trap line and "Ans. (D) S" [1].
- The curve values match guide section 6: P 35.0/34.5, Q 34.7/24.2, R 18.7/15.1, S 15.5/15.0.
- Three stages, as in NCERT Class 12 Ch 2. R sits in late Stage II.
- No stage names, ring or bands appear before the pick.
- The story picture carries no rate, stage or number (fig_story.py asserts this).
- gapQ is stripped from the question-screen figure.
- Estimate answer 15, close 5, is reasonable for the last stage.

**Screens: PASS.** The sheets (18:22 to 18:25) are newer than index.html (18:21:19).
- 360x640-wrong, 390x844 and 1280x720 all looked at.
- The story picture is readable and its labels sit above the estimate card.
- The curve is readable at 360: solid blue and dashed red are distinct, and the P/Q/R/S columns pulse clearly.
- The copy glides cleanly under the pinned figure.
- Nothing is cut off or overlapping inside the lesson. The only exceptions are the known [player] items below.

**Hinglish and props: PASS.**
- The Hinglish is natural and short, with everyday English words.
- The ask kinds are estimate → mcq → pick, with no repeat and no slider.

## Fixes

None required. Optional polish, not blocking:

1. (optional) s04 pick praise / end: "Chaar letters, par NCERT ke stages teen, S last stage me." (s04 praise sentence 3) and "Stages sirf teen, S last stage me." (end sentence 3) say the same thing about 35 s apart.
   - Drop the end sentence 3, which shortens the recap. The `remember` tip "Three stages only" stays on the board.
   - Or drop the praise sentence and move `bands` from praise 2.5 to 1.4 (with ringS). This shortens the ask-free tail after the pick to about 32 s.
2. (optional) fig_story.py "Literate": the purple building reads as a house. Give it a flag or a "school" sign, or a board with ABC, so that it reads as a school at 360 px.

[player] notes for the orchestrator (not lesson data):
- On a far estimate guess the card header still says "Correct!" over Sir's "Guess thoda door reh gaya" (360x640-wrong, 04_after-s02). This is not yet in KNOWN-ISSUES.md.
- The end card covers the lower copy at 390x844 (15_2-0-end): "At S", the R line and "Ans. (D) S" are hidden in end mode. This is the same family as KNOWN-ISSUES line 19.

Visual verdict: PASS
