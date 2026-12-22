# Final check: c12-math-integrals-01 (1 mark, Assertion–Reason)

Checked 21 Dec 2026, 19:10. `lesson.json` of 17:47, `index.html` built 19:02, screenshots of 19:02 to 19:07 (all three runs are newer than the lesson). The reviewer did not write the lesson.

## A. The asks

| Scene | Kind | On the board and said before it | Verdict | Why |
|---|---|---|---|---|
| s02 | tiles (3) | Number line 2 to 8 with a point x; "Assertion (A) : Let I = ∫₂⁸ … dx …(1)"; note "(by (R) : x is replaced by a+b−x)". Sir: the property turns x into a+b−x. Nothing says a = 2, b = 8 or a+b = 10 (those appear only after the right tap). | pass | The student must read a and b off the limits and substitute; that is the step of the chapter. Right answer √x is correct. Wrong tiles are real mistakes: √(2+x) is x → b−x (10−(8−x) = 2+x, checked), √(10−x) is no change. Hint asks "what are a and b", it does not give them. |
| s04 | mcq, the paper's 4 options, with the bet | Equations (1) and (2), "Adding (1) and (2)", the sum line, "2I = ∫₂⁸ 1 dx", "= 8−2", "= 6". "⇒ I = 3" and "Hence, Assertion (A) is true" are written only after the right tap. | pass (narrow), with screen fault 1 | It is the paper's own MCQ and the 1 mark. The student must halve 2I (option D is the trap of 6 against 3) and decide whether R explains A. Letters, order and wording match `question.json`; keyed (A) matches the teachers' answer; Sir names it by its words and letter. The bet is allowed in Maths. |

Every step written (the Maths teacher's complaint): yes. s02 after the tap: "(limits : a = 2, b = 8)", "(x → a+b−x = 2+8−x = 10−x)". s03: the substituted integral, "(10−(10−x) = 10−10+x = x)", equation (2), the reason in brackets. s04: the sum line `2I = ∫ (√(10−x)+√x)/(√x+√(10−x)) dx`, "(numerator = denominator : fraction = 1)", "2I = ∫ 1 dx", "(∵ ∫ 1 dx = [x]₂⁸)", "= 8−2", "= 6", "(2I = 6, so I = 6/2)", "⇒ I = 3". s05: the teachers' four closing lines in the teachers' order. Nothing Sir says in a calculation is missing from the board.

Numbers (plain Python, sympy is not installed): ∫₂⁸ = 3.0 (midpoint rule, 200,000 strips); f(x)+f(10−x) = 1 at three points; b−x mistake gives √(2+x).

Wording: praise is a word and the reason (10 and 14 words), nudges at most 13 words, all end "phir socho"; no sentence over 16 words; screen text is English, no Devanagari on any screen.

`ask-review-1.md`: fix 1 (write the sum line) applied. Fix 2 (prompt says the action and the count) applied: "Replace x by a+b−x: tap what √(10−x) becomes (one of 3)".

## B. The screens

All 20 + 14 + 14 screens looked at on the contact sheets; asks, s03, s05 and the end opened singly. Figures are clean (a number line with x → 10−x; the A/R verdict strip), nothing overlaps, nothing is cut, tiles and options look like buttons, the end lines fit the width, no draft tag.

Screen faults:

1. `test/360x640-wrong/12_ask-s04.png` (also `13_after-s04.png`, `15_ask-s04.png`; `test/390x844/09_ask-s04.png` and `test/1280x720/09_ask-s04.png` show one line more): while the option card is open the only line of working left in view is "= 6" (at the larger sizes "= 8−2", "= 6"). The line that says the 6 is **2I** is behind the card, and the Assertion's "= 3" is in the folded question. The whole ask turns on "6 is 2I, not I", and the nudge for option D sends the student to "the 6 on the board: is it I or 2I?", a line he cannot see. A student is pushed into option D by the screen, not by a misconception.
2. `test/360x640-wrong/19_end.png`, `test/1280x720/13_end.png` (polish): the Model answer block is only "Answer : (A)". The Maths guide asks an Assertion–Reason answer to end with the option's full sentence; the board has it, the end block does not.

## C. The numbers

- `validate.py c12-math-integrals-01`: PASS, 0 errors, 1 warning (C8: 24 lines on the copy for 1 mark; expected here, the teacher asked for every step). Rules 2: voice 73 s of 75 s, 2 asks, first ask at 19 s, longest talk 28 s.
- `test/360x640-wrong`, `test/390x844`, `test/1280x720` `report.json`: finished true; errors, overflow, hidden, sizeChanges, figure, figureNotes, tapWarnings, figcut all empty.
- Note only: `status.json` voice says "speed far off: s01" (13 words in 7.7 s, about 1.7 words a second, just under the 1.8 floor of R2); the speech check reports 0 wrong. Listen to s01 once; no change asked.

## Fixes

1. (required, board text only, no voice) s04 board: replace the item `{"at": 2.8, "type": "write", "indent": 1, "text": "= 6"}` with `{"at": 2.8, "type": "write", "text": "⇒ 2I = 6", "color": "blue"}`. The one line that stays visible above the card then reads "⇒ 2I = 6" at every size, and the D nudge points at a line the student can see. Keep the two lines written on the right tap as they are. Rebuild and run the 360x640 `--wrong` test; open the s04 ask screen and confirm "2I = 6" is above the card.
2. (polish) s05 board: add `"answer": true` to the line "Hence, both (A) and (R) are true and (R) is the correct explanation of (A)." so the end Model answer block reads that sentence and then "Answer : (A)".

Verdict: FIX

---

## Final check, round 2 (2026-12-21, after the writer's fixes of 19:35)

Checked 21 Dec 2026 by a fresh reviewer who neither wrote nor reviewed this lesson. `lesson.json` and `index.html` of 19:28; screenshots of 19:28 to 19:30, so they show this `lesson.json`.

### Earlier fixes
- Round 1 fix 1 ("⇒ 2I = 6", blue, in s04): **applied** (board item s04/6).
- Round 1 fix 2 (`"answer": true` on "Hence, both (A) and (R) are true …"): **applied**. The end block now reads that sentence and then "Answer : (A)".
- `ask-review-1.md` fix 1 (the sum line `2I = ∫ (√(10−x)+√x)/(√x+√(10−x)) dx`): applied. Fix 2 (the s02 prompt names the action and the count): applied.
- Writer: the bet is removed from s04 (checked: no `bet`, no `sure_say`), so no confidence step is left. The writer's own open item is real: the B nudge points at "the bracket under equation (2)", and that line is behind the card at every size (`360x640-wrong/13_after-s04.png`, `390x844/09_ask-s04.png`, `1280x720/09_ask-s04.png`).

### A. The asks

| Scene | Kind | On the board and said before it | Verdict | Why |
|---|---|---|---|---|
| s02 | tiles (3) | Number line 2 to 8 with x at 3 (no 10−x yet); "Assertion (A) :", "Let I = ∫₂⁸ √(10−x)/(√x+√(10−x)) dx …(1)", "(by (R) : x is replaced by a+b−x)". Sir: "The property in the Reason turns x into a+b−x." a = 2, b = 8, 10−x appear only after the right tap. | pass | The student has to see that a and b are the limits and substitute twice: the step of the chapter. √x is right (10−(10−x) = x). Wrong tiles are real mistakes: √(2+x) is x → b−x (10−(8−x) = 2+x), √(10−x) is no change. Praise 9 words, nudges 15 and 14 words ending "phir socho"; the hint asks for a and b, it does not give them. |
| s04 | mcq, the paper's 4 options | Everything: (1), (2) with "(∵ ∫ f(x) dx = ∫ f(a+b−x) dx)", the sum line, "(numerator = denominator : fraction = 1)", "2I = ∫₂⁸ 1 dx", "(∵ ∫₂⁸ 1 dx = [x]₂⁸)", "= 8−2", "⇒ 2I = 6". Sir: "Put in the limits: 8 minus 2, that is 6." Prompt: "The board says 2I = 6. Tap the correct option (one of 4)". The question card (one tap away) says the integral "= 3". | **fail** | Outsider test and "answer on the screen". Once the prompt itself says 2I = 6, the student's only work on (A) is 6 ÷ 2 = 3 against the "= 3" in the question: finishing arithmetic Sir set up, the same fault the owner rejected in vectors ("Divide by 3"). The praise says exactly that ("2I is 6, so I is 6 by 2"). Whether (R) is true and explains (A) is also already on the board: Sir used R's own formula as the "∵" reason for equation (2) and said "the property in the Reason" (s02) and "the same property" (s03). A person who never studied integrals reads the prompt, halves 6, sees R written as the reason, and taps (A). The prompt change also removes the only trap the ask had (option D, 6 taken as I). No chapter step is left to the student. |

Numbers (plain Python): ∫₂⁸ √(10−x)/(√x+√(10−x)) dx = 3.0000 (midpoint rule, 200,000 strips); f(x)+f(10−x) = 1 at x = 2, 3.3, 5, 7.9; 10−(10−x) = x; b−x slip gives 2+x; ∫₂⁸ 1 dx = 6, I = 3; the slip [x]₂⁸ = 8+2 gives I = 5. Option letters, order and wording match `question.json`; keyed (A) matches the teachers' answer. Every number Sir says is on the board in its scene. All sentences ≤ 16 words; no Devanagari on any screen.

### B. The screens

Looked at: both `360x640-wrong` sheets and singly `03_ask-s02.png`, `11_0-3-ask.png`, `19_end.png`; the `1280x720` sheet and singly `08_0-3-ask.png`, `13_end.png`; the `390x844` sheet. The figure is clean (number line with x → 10−x, a = 2, a+b = 10, b = 8; the A/R verdict strip); nothing overlaps; tiles and options look like buttons and are fully visible; no draft tag.

Screen faults:
1. `test/360x640-wrong/19_end.png`, `test/1280x720/13_end.png`: the **Model answer** block is only "Hence, both (A) and (R) are true and (R) is the correct explanation of (A)." and "Answer : (A)". The Maths teacher asked for every step written, and the end card's model answer must be the whole solution a student can copy: here the working of (A) (I, equation (2), adding, 2I = 6, I = 3) and the check of (R) are missing.
2. `test/360x640-wrong/11_0-3-ask.png`, `12_ask-s04.png` (also `1280x720/08_0-3-ask.png`): the four-option card covers all the working except "= 8−2"; that is why the writer moved "2I = 6" into the prompt (the cause of the s04 fail). `13_after-s04.png`: the B nudge sends the student to "the bracket under equation (2)", which is behind the card. Fix 1 below removes both.
3. Polish, shared player, no lesson fix: the xl answer card has about 80 to 100 px of empty space under option D at every size (R12). Put it in `pipeline/KNOWN-ISSUES.md` if it is not there.

### C. The numbers
- `validate.py c12-math-integrals-01`: PASS, 0 errors, 1 warning (C8: 24 lines on the copy for 1 mark; expected, the teacher asked for every step). About 2.0 min of speech in 16 clips.
- `report.json` at 360x640-wrong, 390x844, 1280x720: finished true; errors, overflow, hidden, sizeChanges, figure, figureNotes, tapWarnings, figcut all 0.
- Note only: `compare.py` warns "no signature interaction" since the bet was removed. Not a fault a teacher would see.

### Fixes

1. **(required) s04: open the paper's MCQ before the value of the integral is on the board**, so the student evaluates ∫₂⁸ 1 dx (the step of the chapter), halves it and judges. In `make_lesson.py` / `lesson.json`, scene s04:
   - `say`: keep sentences 0 and 1. **Delete** sentence 2 ("Limits lagao: 8 minus 2, yaani 6." / "Put in the limits: 8 minus 2, that is 6."). **Replace** sentence 3 with
     hi: "Ab 2 se 8 tak 1 ka integral nikalo, I nikalo, phir option chuno."
     en: "Now find the integral of 1 from 2 to 8, find I, then pick the option."
   - `board`: items 0 to 3 stay as they are ("Adding (1) and (2),", the sum line, "(numerator = denominator : fraction = 1)", "2I = ∫_{2}^{8} 1 dx"). Change `"at"` of "(∵ ∫_{2}^{8} 1 dx = [x]_{2}^{8})", "= 8−2" and "⇒ 2I = 6" from 2.2 / 2.45 / 2.8 to `"ans"`, so they are written on the right answer, in this order, before "(2I = 6, so I = {6/2})" and "⇒ I = 3" (both already `"ans"`). "Hence, Assertion (A) is true." stays at `"ok:1.6"`.
   - `prompt`: "2I = ∫_{2}^{8} 1 dx. Find I, then tap the correct option (one of 4)"
   - option A praise, second line:
     hi: "1 ka integral x: 8 minus 2, yaani 6; to I 3, A true."
     en: "The integral of 1 is x: 8 minus 2 is 6, so I is 3: A is true."
   - option B nudge (it pointed at a line behind the card):
     hi: "Equation 2 kis property se bana, aur Reason me kaunsi property likhi hai, phir socho."
     en: "Which property made equation (2), and which property does the Reason state; think again."
   - option D nudge (the 6 is no longer on the board when the card opens):
     hi: "Left side 2I hai: integral ki value ko half karke hi I milta hai, phir socho."
     en: "The left side is 2I: halve the integral's value to get I; think again."
   - option C nudge and the hint stay.
   - Voice: record only the changed clips (s04 new sentence 3, option A praise line, B and D nudges); drop the clip of the deleted sentence. Then `validate.py` (0 errors; C7 is met because 8−2 and 6 are written on the right answer), `build.py`, the three `test.js` runs. Check `360x640-wrong` s04 ask screen: the prompt shows the integral readably and no line of the working says 6 before the tap; after the right tap all six lines appear.
2. **(required) End card: the model answer is the whole solution.** Add `"answer": true` to these board items (they then appear in the end Model answer in lesson order, above "Hence, both …" and "Answer : (A)"):
   s01 "Assertion (A) :", s01 "Let I = ∫_{2}^{8} … dx …(1)";
   s03 "I = ∫_{2}^{8} {√{10−(10−x)}/…} dx", s03 "= ∫_{2}^{8} {√{x}/√{10−x}+√{x}} dx …(2)", s03 "(∵ ∫_{a}^{b} f(x) dx = ∫_{a}^{b} f(a+b−x) dx)";
   s04 "Adding (1) and (2),", s04 "2I = ∫_{2}^{8} {√{10−x}+√{x}/√{x}+√{10−x}} dx", s04 "2I = ∫_{2}^{8} 1 dx", s04 "= 8−2", s04 "⇒ 2I = 6", s04 "⇒ I = 3", s04 "Hence, Assertion (A) is true.";
   s05 the point "Reason (R)", s05 "Hence, Reason (R) is true.", s05 "Since Assertion (A) has been obtained by applying this property, Reason (R) is the correct explanation of Assertion (A)."
   No voice. Rebuild and test; open `360x640-wrong/*_end.png` and `1280x720/*_end.png`: every line is present, none is cut at the right edge, the block scrolls cleanly above the "Lesson complete" card, "Marks: 1 of 1" stays.

After these, a fresh final check.

Verdict: FIX

---

## Re-check 2

Checked 22 Dec 2026 by a fresh reviewer who neither wrote nor reviewed this lesson. `lesson.json` and `make_lesson.py` of 21 Dec 22:06, voice of 22:28, `index.html` of 22:29; screenshots of 22 Dec 11:04 to 11:06, so they show this lesson. The writer's note of 01:10 that the screen tests "cannot finish" is out of date: all three runs say `finished: true`.

### The two fixes of round 2
1. **s04 opens before the integral's value is on the board: applied, passes.** Before the card opens the board ends at "2I = ∫₂⁸ 1 dx" (`360x640-wrong/10_0-3-s04.png`, `11_0-3-ask.png`); Sir's last sentence is "Now find the integral of 1 from 2 to 8, find I, then pick the option"; "(∵ ∫₂⁸ 1 dx = [x]₂⁸)", "= 8−2", "⇒ 2I = 6", "(2I = 6, so I = 6/2)", "⇒ I = 3" are all `"at": "ans"` and "Hence, Assertion (A) is true." is `ok:1.6`. No 6 and no 3 for I is on the screen, in the prompt, the hint or a nudge before the right tap. The prompt "2I = ∫₂⁸ 1 dx. Find I, then tap the correct option (one of 4)" renders readably at every size (`12_ask-s04.png`, `1280x720/08_0-3-ask.png`). New praise, B and D nudges are word for word as asked; the voice for s04, s04_ok, s04_w1, s04_w3 is new (22:28) and the speech check reports 0 wrong.
2. **End card is the whole solution: applied, passes.** All 15 items carry `"answer": true`. The Model answer block reads, in lesson order: Assertion (A) :, Let I = … …(1), I = ∫ √(10−(10−x))/… dx, = ∫ √x/… dx …(2), (∵ ∫ f(x) dx = ∫ f(a+b−x) dx), Adding (1) and (2), 2I = ∫ (√(10−x)+√x)/(√x+√(10−x)) dx, 2I = ∫₂⁸ 1 dx, = 8−2, ⇒ 2I = 6, ⇒ I = 3, Hence, Assertion (A) is true., Reason (R) … standard property of definite integrals., Hence, Reason (R) is true., Since Assertion (A) has been obtained …, Hence, both (A) and (R) are true …, Answer : (A) ✓1, Marks: 1 of 1. That is every line of the teachers' model answer in `question.json`; only the small side notes stay out. Seen on `360x640-wrong/19_end.png`, `390x844/13_end.png`, `1280x720/13_end.png`: no line cut at the right edge; long sentences wrap inside the box. The top five lines are scrolled above the view in the end shots; the widest of them (the s03 line) is 195 px wide on the 360 board, and the end block writes about 0.74 of board size in a box about 220 px wide, so it fits (and the test's width check, which also measures end lines, is empty).

### A. The asks (judged again from the start)

| Scene | Kind | On the board and said before it | Verdict | Why |
|---|---|---|---|---|
| s02 | tiles (3) | Number line 2 to 8 with only x at 3; the question card; "Assertion (A) :", "Let I = ∫₂⁸ √(10−x)/(√x+√(10−x)) dx …(1)", "(by (R) : x is replaced by a+b−x)". Sir: "The property in the Reason turns x into a+b−x. Apply it to I: what does the numerator, root 10 minus x, become?" a = 2, b = 8, a+b = 10 and 10−x appear only after the right tap. | pass | The student must apply (R) to (A): take a and b as the limits 2 and 8 and substitute, twice over (10−(10−x)). That is the chapter's step. One right tile, √x. √(2+x) is the real b−x slip (10−(8−x) = 2+x, as with ∫₀ᵃ f(a−x)), √(10−x) is "nothing changes". The idle hint asks "what are a and b, and what is a plus b?": it points at the limits, which the Reason's own ∫ₐᵇ already shows, and gives no number or tile. Praise "Sahi! a plus b, yaani 2 plus 8, 10 hai." (9 words); nudges 15 and 14 words, both end "phir socho". |
| s04 | mcq, the paper's 4 options | (1); (2) with "(∵ ∫ₐᵇ f(x) dx = ∫ₐᵇ f(a+b−x) dx)"; "Adding (1) and (2),"; the sum line; "(numerator = denominator : fraction = 1)"; "2I = ∫₂⁸ 1 dx". Sir: add (1) and (2), same denominator, fraction is 1, "now find the integral of 1 from 2 to 8, find I, then pick the option". | pass | This is the paper's own 1 mark. Whether (R) is true and used is visible (it is written as the reason for (2), as the exam copy must), so it does not decide the letter; what decides (A) against (D) is ∫₂⁸ 1 dx = [x]₂⁸ = 6 and then I = 3, which needs the chapter. An outsider cannot evaluate a definite integral; the traps are real: forgetting to halve (I = 6) or [x]₂⁸ = 8+2 (I = 5) both give D. Letters, order and wording match `question.json`; keyed (A) is the teachers' answer. Praise (spoken) "Shabaash! 1 ka integral x: 8 minus 2, yaani 6; to I 3, A true." is 15 words, and every step it says is written on the right tap. Nudges: B 15 words (asks which property made (2) and which the Reason states, no letter), C 15, D 16; all end "phir socho"; none states the value. Hint "Find I first, then see which property gave A." gives no value. |

Numbers (plain Python): ∫₂⁸ √(10−x)/(√x+√(10−x)) dx = 3.0 (midpoint rule, 200,000 strips); f(x)+f(10−x) = 1 at x = 2, 3.3, 5, 7.9; 10−(a+b−x) = x and 10−(b−x) = 2+x checked at x = 3; ∫₂⁸ 1 dx = 6, I = 3; slips 8+2 → I = 5, no halving → 6.

Every step Sir says is written: s02 → "(by (R) …)", and on the tap "(limits : a = 2, b = 8)", "(x → a+b−x = 2+8−x = 10−x)"; s03 → the substituted integral, "(10−(10−x) = 10−10+x = x)", (2), the "∵" reason; s04 → the sum line, the "fraction = 1" note, "2I = ∫ 1 dx", and on the tap "[x]₂⁸", "= 8−2", "⇒ 2I = 6", "I = 6/2", "⇒ I = 3", "Hence, Assertion (A) is true."; s05 → the four closing lines; the end's two sentences are the two remember lines. No Devanagari and no draft tag on any screen.

### B. The screens
Looked at: both `360x640-wrong` sheets and singly `03_ask-s02.png`, `09_0-2-s03.png`, `11_0-3-ask.png`, `12_ask-s04.png`, `16_after-s04.png`, `19_end.png`; the `1280x720` sheet and singly `08_0-3-ask.png`, `13_end.png`; `390x844/13_end.png`. The figure is a clean number line (x → 10−x, a = 2, a+b = 10, b = 8) and the A/R verdict strip; tiles and the four options look like buttons and are fully visible; the question is one tap away (header icon, "Full question"); the end lines fit the width and the block ends "Answer : (A) ✓1, Marks: 1 of 1".

No screen fault. Polish only (does not mislead a student):
- `360x640-wrong/07_after-s02.png`: the player capitalises the praise subtitle "a plus b, …" to "A plus b, …"; in an Assertion–Reason lesson "A" reads as the Assertion for a moment. Optional: en "So a+b = 2+8 = 10." (subtitle only, no voice).
- `1280x720/08_0-3-ask.png`: while the card is open the sum line's numerator sits under the pinned figure's fade and "(numerator = denominator : fraction = 1)" is half under the card. The line the ask needs is in the prompt; at 360x640 (`11_0-3-ask.png`) both lines are seen before the card rises. Shared player glide; no lesson fix.
- Shared player (from round 2, still true, not yet in `pipeline/KNOWN-ISSUES.md`): the four-option card leaves about 80 to 100 px empty under option D at every size (`12_ask-s04.png`, `1280x720/08_0-3-ask.png`).
- The s04 praise subtitle (en) is 18 words; the spoken Hinglish, which C11 counts, is 15.

### C. The numbers
- `validate.py c12-math-integrals-01`: PASS, 0 errors, 2 warnings: C8 (24 lines on the copy for 1 mark; the teacher asked for every step) and "the last spoken sentence before an ask should be the question itself" (Sir's last s04 sentence is the instruction "find the integral … find I, then pick the option", which is the ask). About 2.1 min of speech in 16 clips.
- `report.json` at 360x640-wrong, 390x844, 1280x720: finished true; errors, overflow, hidden, sizeChanges, figure, figureNotes, tapWarnings, figcut all empty. The wrong-first run tapped √(2+x) then √x, and B then A.
- `status.json`: speech check 0 wrong, 0 without a current recording; voice still notes "speed far off: s01" (unchanged since round 1, note only).

### Fixes
None required.

Verdict: PASS
