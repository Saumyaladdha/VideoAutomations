# Visual review, round v1: c12-bio-health-disease-01

Reviewer: fresh (did not write the lesson). Rule: pipeline/rules/visual-first.md.

## What I checked

- Read visual-first.md, figure-guide.md, schema.md, subjects/biology/guide.md, question.json, script.md (export of lesson.json), review.md, make_lesson.py, fig_antibody.py, fig_army.py.
- validate.py: PASS, 0 errors 0 warnings. Pattern T A:estimate T A:pick T A:tiles A:mcq. About 4.1 min of speech in all branches. The main path is about 153 s (review.md), inside 80 to 165 s for 2 marks.
- compare.py: 1 warning. pick is used in 2 of the 3 Biology lessons. It is kept because the pick is this diagram question's mark decision. Accepted.
- Opening: works. The intro sets the trap. In s01, Sir tells a one-line story ("germ ghusa, blood ne antibody ki army bhej di") while the Y is drawn part by part, and the first chain shows about 6 s in. The s02 estimate guess is checked later in s06, and the end calls it back. Sir never reads the question aloud. The question card stays up, and "P and Q", "region R" and "cells that produce it" are highlighted as Sir names them.
- Different from the other two Biology lessons: yes. molecular-basis-01 opens with two students disagreeing. inheritance-01 opens by reading the case and the pedigree. This lesson opens with the drawing and the story, then a guess.
- Every main idea has something to see: P and Q on the Y (pulses and labels), R (green ring and label), the symbol (NCERT Fig 7.4, with outlines and labels appearing as Sir counts), and the cells (the new army picture, where "?" becomes "B-lymphocyte" at the answer).
- Asks: 4, the most allowed for 2 marks. All are different kinds and no prop repeats in a row. That is about one ask every 38 s, which is the most the cap allows.
- Correctness:
  - The copy has the teachers' four lines word for word. (a) carries 1 and (b) carries 1, total 2. The (b) mark sits on the B-lymphocytes line, not the R line as in question.json. This was a deliberate round-1 examiner choice and the part total is unchanged, so it is accepted.
  - H_2L_2 is right. B-lymphocytes is right, and so are the distractor reasons (T-cells help, macrophages phagocytose, mast cells release histamine and serotonin).
  - NCERT 7.4 labels: heavy is on the orange or blue long chain, light on the yellow or red short chain, and the binding sites are at the tips. All correct.
  - In the army picture, the Ys hold the pathogen with their arm tips. That is correct.
  - Nothing is given away: no chain names or label colours appear before the s04 pick, and "B-lymphocyte" appears only after the s07 answer.
- Screens: the sheets at 390x844, 360x640-wrong and 1280x720 are newer than index.html (built 18:19:46; screenshots from 18:19:52, 18:21:22 and 18:23:15). Overflow and hidden are empty in all three reports. Nothing is cut off or overlapping when settled. The NCERT labels can be read at 360. The H_2L_2 line in 390 frame 17 is a mid-write frame and is whole when settled. The army figure can be read at every size.
- Hinglish is natural, with short sentences.

## Fixes

1. **s05 (the trap, "R is a region"): the student must find it, not be told.** The intro promises that R is where the mark is lost, but in s05 Sir just says the answer and the student does nothing. Replace Sir's telling with a quick `lightning` of 2 cards over the Y, with pR pulsing:
   - "R is a third chain": false.
   - "R is the place at the arm's tip where the antigen fits": true.

   Then give a one-line why. Then show nS (the ring) and write "(b) R – Antigen-binding site." as now.

   Also reword sentence 2: "khaali region" ("open region") should become "dono chains ke tips jahan milte hain, wahi region" ("the region where the tips of the two chains meet"). The site is made by the ends of a heavy chain and a light chain, not by empty space. Keep the status "Pointer R touches no chain", because it is true of the drawing and the fig_antibody.py checks it. Keep s05 within about 15 s of speech.

2. **s06: drop the `tiles` ask to stay within 4 asks for 2 marks.** Fix 1 adds an ask. Also, the tiles prompt "Two heavy, two light: the symbol?" plus the green status "4 = 2 heavy + 2 light" right above it leave almost nothing to work out. Keep Sir's count on NCERT 7.4, which checks the student's own guess. Then give one line: "H for heavy, L for light, do-do, to H two L two" ("H for heavy, L for light, two of each, so H two L two"). Write the H_2L_2 line on the main path as the result of the guess. Something must still appear on the board at least every 10 s. After this, the asks are estimate, pick, lightning and mcq: 4 different kinds, about 30 to 40 s apart.

3. **s01 and s07 (nit, rule 0b "one character"): name the story's person.** For example, s01 becomes "Riya ko cold hua: uske body me germ ghusa, to blood ne Y shape ki army bhej di", and s07 calls back "Riya ke blood me ye army kaun bhejta hai?". This costs no time, and the bookend story is already there.

## Notes, not lesson fixes

- The voice is stale. dur.json (17:55) is older than lesson.json (18:19), and review.md says the changed lines are not recorded yet. After the fixes, run `python3 pipeline/run.py c12-bio-health-disease-01 --from voice --to test`.
- After fixes 1 and 2, run validate, compare, build and the three test.js runs again. At 360, check that the lightning card does not cover the R ring on the figure.

Visual verdict: FIX
