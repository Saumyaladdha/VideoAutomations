# Review: c12-geo-world-population-01

Round 1 reviews: `review/round-1-examiner.md` (PASS), `review/round-1-content.md` (PASS, 3 Important fixes), `review/round-1-screen.md` (FIX, 3 fixes).

## Changes made (round 1)

All edits are in `make_lesson.py`, which writes `lesson.json` (run it again after any change).

**Content fix 1: natural Hinglish (s02 sentence 2, s04 sentence 1).** Applied.
- s02: now "Population tabhi badhti hai jab births deaths se zyada hon, isliye growth lines ke beech ka gap hai." This is the suggested line without "dono", cut to keep the main path within 100 s. The status line still lands at 1.7, on "gap".
- s04: now "To ab copy: Country Z last stage me hai, fertility aur mortality dono kaafi gir chuke hain, aur population stable hai ya slowly badhti hai." The indented copy line ("and the population …") moved from 0.8 to 0.7, onto "aur population".

**Content fix 2: unit on copy line 3.** Applied, combined with screen fix 2 (below). The line now reads "At S, both rates are low (about 15 per 1000) and almost equal." The voice keeps "lagbhag 15"; Sir already says "per thousand" in s01.

**Content fix 3: intro and end openers.** Applied.
- Intro: now "Ye curve dada-dadi ki big family se aaj ki small family ki kahani hai." I did not use "badi/chhoti" from the suggested line: validate.py rejects the Hindi word in `dev` and wants "big/small", and I shortened the line for length.
- End sentence 1: now "Position tumne khud curve se padhi, bina stage naam ke."

**Screen fix 1: the "Ans. (D) S" line must be seen before the end.** Applied.
- The Ans line is now written at 3.0, at the start of Sir's last sentence, not at 3.5. That sentence is now "Answer: option D, position S, ek mark." instead of "Answer: D, S.", so it is longer.
- Checked with a timed capture at 360x640, rate 1, no audio. "Ans. (D) S ✓1" is on the board from about 22 s to 25 s of s04, at y ≈ 392 px. That is above Sir's bubble, and above where the end card's top edge comes.
- Once the end card opens, it still covers the lower copy at 360x640 and at 390x844. That is the player's end mode (the board is not scrolled to its last line), so I logged it under "Needs" in `plan.md` as [player].
- At 1280x720 the Ans line stays visible above the end card (`test/1280x720/12_1-0-end.png`).

**Screen fix 2: copy crowded at 360x640; remove or shorten line 3.** I shortened the line but did not remove it.
- I kept it because the guide (section 2, "MCQ with a table or the diagram") makes the copy "the rule; the cells or the position it picks; the answer line". Line 3 is "the position it picks", and the examiner lists it as the reason read on the figure. If the fixes disagree, the examiner and the guide win.
- Shortened from 80 to 62 characters, with the unit added: "At S, both rates are low (about 15 per 1000) and almost equal."
- At 360x640 the copy now glides up cleanly while the last two lines are written. The whole first line scrolls under the pinned figure, so no orphan word is left showing. The model-answer continuation, line 3, the red R line and the Ans line are all on screen together (timed capture, final second of s04).

**Screen fix 3 [player]: the figure grows in end mode.** Not lesson data, so I cannot fix it here. Writers must not edit `pipeline/`, so I did not log it in `pipeline/KNOWN-ISSUES.md`. I recorded it under "Needs" in `plan.md` for the orchestrator to log or fix in the player.

**Examiner notes (non-blocking).**
- s02 status timing: left as is. Content review also counts it as the teaching step, not the answer.
- Unit on line 3: done (see content fix 2).

**Length.** The new wording pushed the main path past 100 s, so I trimmed:
- s01 "Poocha hai," and "line" in "dashed red death rate"
- "hi" in the s03 praise
- "Almost" in the end recap
- "chapter me bhi" → "me phir" in the end link

The main path is now 230 words, about 100 s, within the 40 to 100 s limit for 1 mark.

**Checks rerun:**
- validate.py: PASS, 0 errors, 0 warnings, 16 clips.
- compare.py: PASS, 0 errors, 0 warnings.
- build.py: built.
- test.js 390x844, 360x640 --wrong and 1280x720: all PASS (finished, 0 errors, overflow, hidden or size changes).
- export_script.py: `script.md` rewritten.

## Round 1
- Examiner: PASS: copy is the bank's reason word for word, plus the S line, the red R trap line and "Ans. (D) S" [1]; numbers check; unit on line 3 suggested (review/round-1-examiner.md)
- Content: PASS: correct and well built; 3 Important fixes (stiff Hinglish in s02/s04, unit on copy line 3, stock intro/end openers) (review/round-1-content.md)
- Screens: FIX: "Ans. (D) S" never seen before the end card; copy crowded at 360x640; [player] figure re-fits in end mode (review/round-1-screen.md)
Fixes for the writer:
1. s02 sentence 2 and s04 sentence 1: natural Hinglish (content 1).
2. s04 line 3: give the rate its unit, "about 15 per 1000" (content 2).
3. Intro and end sentence 1: new openers (content 3).
4. s04: write "Ans. (D) S" at 3.0 on a longer last sentence so it is seen before the end card (screen 1).
5. s04: shorten or remove line 3 so the copy fits under the figure at 360x640 (screen 2).
6. [player] keep the pinned figure's size in end mode (screen 3).
Verdict: FIX

## Round 2
- Final review: PASS: all lesson fixes landed. Line 3 was shortened, not removed, a good call by guide §2, and it fits at 360. The 390 sheets were older than index.html, so I rebuilt and reran the three tests: all PASS, every sheet looked at. Copy = bank answer + position line + trap line + "Ans. (D) S" [1]. Curve values recomputed (P 35.0/34.5, Q 34.7/24.2, R 18.7/15.1, S 15.5/15.0). Two [player] notes remain for KNOWN-ISSUES: the end card covers the lower copy at 390/1280, and the pill covers "Stage II" in end mode (review/round-2-final.md)
Fixes for the writer: none.
Verdict: PASS

## Visual rework

Rule: `pipeline/rules/visual-first.md`. All changes are in `make_lesson.py`, `fig_story.py` (new) and `fig_curve.py`. Run them again to rebuild `lesson.json`.

**Opening: guess first, checked at the end.** This opening is different from the other two Geography lessons.
- A new first section, "Meet Country Z", has two scenes.
- s01: Sir no longer reads the question. He tells the case in two short sentences while the new story picture draws itself part by part: city ("Urbanised"), school with a book ("Literate"), a family of three ("Small family"), and a population card with a level arrow ("Almost stable"). As he names each clue, he highlights the matching phrase on the question card (urb, fam, stb).
- s02: about 9 s after the intro, an `estimate` ask: "Guess first: Country Z's birth rate (births per 1000 people in a year)". Range 5 to 45, answer 15, close 5, with `ok_say` and `far_say`.
- s05 checks the guess on the curve. Sir says "Ab apna guess check karo", column S pulses, and the status line reads "Check your guess: at S, both about 15". The end opens with "Pehle guess, phir curve ne check kiya."

**Visual anchors.**
- Story picture: the case clues.
- New `gapQ` part on the curve: an orange bracket marked "gap" at Q, shown as Sir says "growth = gap". It anchors "almost stable = the lines almost meet".
- s04: a status line "Family size control = low birth rate", the birth line pulses, then the four columns pulse.
- After the right pick, the ring on S and the stage bands appear (unchanged).
- s05: column S pulses and the status line checks the guess.
- None of the new parts gives the answer away. `fig_story.py` checks that the picture has no rate, stage or number. `question_copy()` also strips `gapQ` from the question-screen figure.

**Hands busy.** There are now 3 asks, in this order: estimate (s02), mcq "almost stable" (s03), pick the position (s04). Before, there were 2 (mcq, pick). The mark-earning mcq and pick are kept. No kind repeats, and there is no slider.

**Kept.**
- The teachers' copy word for word, with "Ans. (D) S" [1].
- The S line, the red R trap line, the curve values (P 35.0/34.5, Q 34.7/24.2, R 18.7/15.1, S 15.5/15.0) and the copy section.
- The old s02/s03/s04 talk was cut to make room: the diagram reading is now one line, and the "urbanised and literate" aside is shorter.

**Main path.** Before: 229 words, about 99.6 s. After: 224 words, about 97.4 s. The limit is 100 s.

**Checks.**
- validate PASS, 0 errors, 1 warning. The warning is "3 asks for 1 mark (expected 1 to 2)": the Geography profile still says 1 to 2, while visual-first.md, which wins, sets 2 to 3 for 1 mark.
- compare PASS, 0 errors, 2 warnings: pick and where-on-figure are now in 2 of 3 Geography lessons, because a peer lesson added a pick. The guide sets `pick` for the transition curve, so this lesson keeps it.
- build: built.
- test.js PASS at 390x844, 360x640 --wrong and 1280x720, with 0 errors, 0 overflow, 0 hidden and 0 size changes. The story figure was cropped to 400x150 so that its labels stay above the ask card at 360x640.
- export_script: done.
- Figures rendered and checked with render_svg.js.

**[player] notes.**
- On a far guess, the estimate card's header still says "Correct!" over Sir's "Guess thoda door reh gaya".
- The end card still covers the lower copy at 390.

## Visual rework check
Checker: fresh final checker (not the writer or the visual reviewer).
- Visual review round v1 (review/round-v1-visual.md): PASS with no required fixes; its two optional polish items and two [player] notes are non-blocking. Rework changes in "Visual rework" above are present in lesson.json (story figure, estimate s02, gapQ bracket, guess checked at S in s05).
- validate.py: PASS, 0 errors, 1 warning ("3 asks for 1 mark"; visual-first.md sets 2 to 3 and wins). Pattern T estimate mcq pick T.
- Contact sheets 390x844 and 360x640-wrong (and 1280x720) are newer than index.html (18:22-18:25 vs 18:21:19), so not rerun. All reports: finished, 0 errors, 0 overflow, 0 hidden, 0 size changes.
- Picture first: the story picture (Urbanised, Literate, Small family, Almost stable) draws from the first second; no rate, stage or number on it. Guess (estimate) comes within about 10 s.
- No reading aloud: Sir tells the case in his own words and highlights the three phrases on the question card.
- Student busy: estimate, mcq "almost stable", pick the position on the curve; each wrong path gives a nudge (seen at 360x640-wrong).
- Copy and marks unchanged: "Country Z is in the last stage, where both fertility and mortality have declined considerably / and the population is either stable or grows slowly." word for word; "Ans. (D) S" [1]; marks 1. Curve values as in round 2.
- No give-away: ring on S and stage bands appear only after the right pick; gapQ is stripped from the question-screen figure.
- Screens: figure readable at 360, copy glides under the pinned figure, nothing cut off in the lesson. Known [player] items only (far guess header says "Correct!", end card covers lower copy at 390).
Verdict: PASS
