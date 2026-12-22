# Final check · c12-phy-electric-charges-01

1 mark · Assertion–Reason · "Lightning and a closed car" · checked 21 Dec 2026, 19:20.
Judged: `lesson.json` as saved at 17:46 (rules version 2) and the screenshots of the 19:11–19:13 test run (newer than `lesson.json` and `index.html`). Nothing was edited except this file.

## The asks

| Scene | Kind | On the board and said before it opens | Verdict | Why |
|---|---|---|---|---|
| s02 | mcq, the paper's four options (A) to (D) | Board: only A and R, copied from the question. Sir: read both, "Dono ko check karo: kaunsa option sahi hai?" Hook and intro ask "stay inside or get out?" and name no verdict. No figure yet. | **pass** | Nothing says "true" before the card. The student makes all three decisions (A, R, the link), as in the exam. Key (A) agrees with `question.json`. Options are the paper's words, letters and order; (B) now reads "but R is not". Nudges give physics, 9 to 11 words, each ends "phir socho". Praise is 10 words. |
| s03 | lightning, 3 true/false cards | Board: figure (cloud, road, car, person, stroke), status "roof → ? → ground". Sir: "lightning car ki metal roof par giri. Teen statements check karo." The s02 praise has said the zero field is why the person is safe. | **fail (card 2 only)** | Cards 1 and 3 are good: the tyre idea is the real trap and "only if earthed" needs the chapter. Card 2, "The charge **stays** on the outer surface of the metal body", is keyed True, but the charge does not stay: it runs to the ground, as the status line above it ("roof → ? → ground") and the next board line ("charge runs over the outer surface") say. A careful student taps False and is told "It was true" (`test/360x640-wrong/11_after-s03.png`). |

No confidence step ("Sure / Think so / Guessing") anywhere. Two asks for 1 mark, first ask at 18.1 s. Both asks are choose-one; that is accepted here because the question itself is the paper's MCQ and the validator passes it.

### Earlier review (`review/ask-review-1.md`)

| Fix | State |
|---|---|
| 1. Ask the four options before any verdict is written | applied: the options are s02, Check A / Check R / Link are s04 |
| 2. Nudges for (C) and (D) give the physics | applied, word for word |
| 3. Replace the three cards, place them after the options | applied. "Each wrong tap gets its one-line reason" is not possible: a `lightning` card holds only `t` and `true` (`rules/schema.md`). See fix 2 below |
| 4. Prompt "3 statements. Tap True or False for each." | applied |
| 5. "parkho" → "check karo" | applied |
| 6. Option (B) "but R is not" | applied on the card and in the question |

### Facts and numbers

- Answer (A): the metal body is a closed conducting shell, the charge flows over its outer surface to the ground, the field inside is zero (electrostatic shielding), and that is why the person is safe. Matches the teachers' model answer line by line (Check A, Check R, Link, Answer [1]).
- Card 3 is rightly False: a cavity in a conductor is shielded whether or not the conductor is earthed (NCERT, electrostatic shielding).
- Sir names the answer by letter and words: "option A, dono true, aur R correct explanation hai."
- No numbers in the question. Voice on the main path, added in Python from `dur.json`: 6.0 + 9.11 + 3.03 + 5.09 + 6.93 + 4.48 + 23.46 + 8.52 = **66.6 s** of 75 s. Longest stretch 23.5 s. Praise 5.1 s, longest nudge 6.65 s, end 8.5 s. Longest sentence 16 words.

## The screens

Looked at: both contact sheets of `test/360x640-wrong/` and `test/1280x720/`, every ask as it opens, the after-answer screens and the end screens at 360x640 and 1280x720, and three screens at 390x844.

Faults that belong to this lesson: **none**.

- Asks: at s02 the whole of A and R stays above the card and all four options are in view (`03_ask-s02.png` at 360x640 and 1280x720). At s03 the figure and its status line are clear of the card, and the True and False buttons are the only things that look tappable (`10_ask-s03.png`).
- Figure: the two labels ("lightning", "ground"), then "outer surface" and the dashed path, sit on free space; nothing is covered (`13_after-s03.png`, `390x844/08_after-s03.png`).
- Wrong run: neutral headings ("No problem!", "It was false"), "2 of 3 right", and no "Correct!" (`04_after-s02.png`, `13_after-s03.png`). Right run: "Correct!", "3 of 3 right".
- End: the model answer block is whole, "Answer: (A) Both A and R are true and R is the correct explanation of A ✓ 1 · Marks: 1 of 1", no line cut at the right edge (`360x640-wrong/17_end.png`, `1280x720/12_end.png`).
- No Devanagari, no "draft" tag.

Shared player, already in `pipeline/KNOWN-ISSUES.md`, not this lesson:

- The "Earlier boards · 3" pill lies on a board line while the end is spoken: beside "Check A: true" at 360x640 (`test/360x640-wrong/16_2-0-end.png`) and over the words "lightning flows over" at 390x844 (`test/390x844/12_2-0-end.png`).
- In the same two screenshots the end card cuts the second line of the green answer line for a few seconds; the finished end screen shows it whole.

## The numbers

- `python3 pipeline/steps/step05_validate/validate.py c12-phy-electric-charges-01`: **PASS, 0 errors, 1 warning** (C8: 7 lines on the copy for 1 mark; they are the teachers' Check A / Check R / Link / Answer layout, keep them). 13 voice clips.
- `test/360x640-wrong/report.json`, `test/390x844/report.json`, `test/1280x720/report.json` (19:12–19:13): finished true; errors, overflow, hidden, sizeChanges, figure, figcut and tapWarnings all empty; both asks found at each size.
- Screen tests and voice were not run again.

## Fixes

1. **s03, card 2 (holds the lesson back; text on screen only, no new voice).** In `lesson.json`, `sections[1].scenes[0].ask.cards[1].t`, replace
   "The charge stays on the outer surface of the metal body."
   with
   "The charge flows only over the outer surface of the metal body."
   Keep `"true": true`. Make the same change in `plan.md` (the line listing the three statements) and `reshape_rules2.py` if it writes the cards. Rebuild and rerun the three screen tests; the card must still fit on two lines at 360x640.

2. **s03, the line after the round (recommended; one clip, `s03_ok`, recorded again).** A student who taps True on card 3 sees only "It was false" and is never told why: neither Sir nor the board mentions earthing. Change `ok_say` to
   hi: "Dekho, charge outer surface se ground me gaya: tyres ya earthing ka role nahi."
   en: "See, the charge went to the ground over the outer surface: tyres and earthing play no part."
   (14 words, about 5.4 s, inside the 6 s limit; the main path becomes about 67.5 s.) If no voice is to be recorded, leave this line as it is: the lesson is still correct.

Polish (does not hold the lesson back):

- Figure: the person is the question's own subject and may stay, but the face is the scene kit's "surprised" cartoon face with an open mouth. In `fig_car.py` line 320 drop `mood='surprised'` (plain face), rerun the script and rebuild.
- 1280x720 end screen: the answer line breaks with a lone "A" on its third line (`test/1280x720/12_end.png`). Cosmetic.

Verdict: FIX

## Re-check after the fixes

Fresh reviewer, 21 Dec 2026, about 19:45. Judged: `lesson.json` saved 19:22, `index.html` 19:23, screenshots of the 19:23–19:24 run (newer than `lesson.json`, the build and the shared player's last change, `runtime.js` 19:22). `review/writer-notes.md` was checked against the files and the screens, not taken on trust. Nothing was edited except this file.

### The earlier fixes

| Fix | State | Seen in |
|---|---|---|
| 1. s03 card 2 → "The charge flows only over the outer surface of the metal body." (true) | **applied** in `lesson.json`, `plan.md`, `reshape_rules2.py`, `script.md`; the card fits on two lines at 360x640 | `360x640-wrong/12_ask-s03.png` |
| 2. s03 `ok_say` → "Dekho, charge outer surface se ground me gaya: tyres ya earthing ka role nahi." | **applied**; clip `s03_ok` recorded again (19:22), 5.56 s, 14 words (limit 15 words / 6 s). Shown as two subtitle bubbles split at the colon, both whole | `13_after-s03.png`, `14_1-0-ask.png` |
| Polish: plain face for the person | **applied**: no open-mouthed "surprised" face now | `10_ask-s03.png` |
| Polish: lone "A" on the third answer line at 1280x720 | not done (player line-breaking); cosmetic, stays as polish | `1280x720/13_end.png` |

### The asks, judged fresh

| Scene | Kind | On the board and said before it opens | Verdict | Why |
|---|---|---|---|---|
| s02 | mcq, the paper's (A)–(D) in the paper's order (`paper: true`) | Board: A and R only, copied from the question. Sir reads A and R, then "Dono ko check karo: kaunsa option sahi hai?" Hook "Stay inside or get out?" names no verdict. No figure yet. | **pass** | Nothing on the screen says "true" or "explains". The student makes all three decisions (A true, R true, R explains A), which need the chapter (electrostatic shielding). Key (A) = `question.json`. Wrong options are the real AR mistakes. Praise "Exactly! The field inside is zero, which is why the person is safe." (11 Hinglish words). Nudges 9–10 words, each ends "phir socho", none names the option. Hint gives the method (A, then R, then "A because R"), not the answer. |
| s03 | lightning, 3 true/false cards | Figure: cloud, road, car, person, bolt; status "roof → ? → ground"; the flow path and "outer surface" label are hidden until the answer (`at: "ans"`). Sir: "lightning car ki metal roof par giri. Teen statements check karo." | **pass** | Card 1 (tyres keep you safe, false) is the question's trap: common sense says True, physics says False. Card 2 (charge flows only over the outer surface, true) now matches the model answer's Check A and the board's later line; the status shows only "?". Card 3 (zero field only if earthed, false) needs the chapter: shielding does not need earthing. One right answer per card. Hint "Metal is a conductor: the charge flows on it." points the way without naming "outer surface". After the round, the student who tapped True on card 1 or 3 now hears why (tyres and earthing play no part). |

- No confidence step ("Sure / Think so / Guessing") anywhere.
- 2 asks for 1 mark (R6 allows 1 or 2). Choose-one: s03 only; s02 is the paper's own MCQ, which `rules2.py` does not count, so 1 of 2 ≤ ceil(2/3) = 1.
- On screen every word is English; the `dev` fields never reach the screen.

### The numbers (recomputed in Python from `dur.json`)

- Main path: intro 6.0 + s01 9.11 + s02 3.03 + s02_ok 5.09 + s03 6.93 + s03_ok 5.56 + s04 23.46 + end 8.52 = **67.7 s** (limit 75 s).
- First ask at 6.0 + 9.11 + 3.03 = **18.1 s** (limit 20 s). Longest stretch s04, 23.5 s (limit 45 s). End 8.5 s (limit 10 s). Longest nudge 6.65 s (limit 7 s).
- No numbers in the question. Facts checked against `question.json` and NCERT (electrostatic shielding: the field inside a cavity of a conductor is zero, whether or not it is earthed).
- `python3 pipeline/steps/step05_validate/validate.py c12-phy-electric-charges-01`: **PASS, 0 errors, 1 warning** (C8, 7 copy lines for 1 mark: the teachers' Check A / Check R / Link / Answer layout; keep it).
- `test/360x640-wrong`, `test/390x844`, `test/1280x720` `report.json`: finished true; errors, overflow, hidden, sizeChanges, figure, figcut, tapWarnings all empty; both asks found at every size (wrong run: B then A at s02, a wrong plan then a right plan at s03).

### The screens

Looked at: both sheets of `360x640-wrong/` and of `1280x720/`, `390x844/sheet0.png`; singly `360x640-wrong/03_ask-s02`, `10_ask-s03`, `12_ask-s03`, `13_after-s03`, `14_1-0-ask`, `17_2-0-end`, `18_end`, and `1280x720/07_ask-s03`, `13_end`.

Faults that belong to this lesson: **none**.

- Asks: at s02 A and R stay whole above the card and all four options are fully visible (`03_ask-s02`). At s03 the figure and its status line are clear of the card; True and False are the only things that look tappable (`10_ask-s03`, `1280x720/07_ask-s03`).
- Figure: "lightning", "ground", then "outer surface" and the dashed path sit on free space; nothing is covered; the person is the question's own subject with a plain face, no other decoration (`13_after-s03`, `390x844` 08).
- Wrong run: neutral headings ("No problem!", "It was false · Not quite."), "2 of 3 right", no "Correct!" (`04_after-s02`, `12_ask-s03`, `13_after-s03`). Right run: "Correct!", "3 of 3 right" (`390x844` 08).
- End: the board glides back to the end block; the title "Safe inside the car: option (A)" and the whole model answer show, "Answer: (A) Both A and R are true and R is the correct explanation of A ✓ 1 · Marks: 1 of 1", with the two remember points; nothing cut at the right edge (`360x640-wrong/18_end`, `1280x720/13_end`). For a 1-mark Assertion–Reason, the letter with its words is the complete answer a student copies; Check A, Check R and Link are on the board just above.
- No Devanagari, no "draft" or "being fixed" tag.

Shared player, already in `pipeline/KNOWN-ISSUES.md` (lines 22, 46, 71), not this lesson: while the end is spoken, the "Earlier boards · 3" pill sits over the part heading "CHECK A, CHECK R, LINK" and the end card covers the green answer line (`360x640-wrong/17_2-0-end`); 1.4 s later the finished end screen shows the answer whole (`18_end`). `14_1-0-ask` is a frame of the card sliding away.

### Fixes

None.

Polish (does not mislead a student, does not hold the lesson): the lone "A" on the third line of the answer at 1280x720 (`1280x720/13_end.png`); the player's line-breaking, not the lesson's words.

Verdict: PASS
