# Visual review, round v1 · c12-math-integrals-01 (Maths, 1 mark, assertion-reason)

Fresh reviewer; I did not write this lesson.

## What I checked

- Read `pipeline/rules/visual-first.md`, `figure-guide.md`, `schema.md`, `subjects/maths/guide.md`, and the lesson's `lesson.json`, `question.json`, `review.md` and `fig_integrals.py`. I also compared it with its two Maths peers (`c12-math-determinants-01`, `c12-math-vectors-01`).
- `validate.py`: PASS, 0 errors and 1 warning ("3 asks for 1 marks", which visual-first.md allows: 2 to 3). Speech is about 2.8 min including every branch. The main path is 245 words, about 107 s, under the 110 s limit. `compare.json` has 1 warning: pick is used in 3 of 3 Maths lessons, over the budget of 1 in 2.
- Main-path timing (words ÷ 2.3/s): intro to the s02 pick about 23 s; s02 pick to the s05 tiles about **40 s with no student action** (s03, s04, s05); tiles to the s06 bet about 14 s; s06 to the end about 30 s.
- Screens: `test/390x844`, `test/360x640-wrong` and `test/1280x720` were made 18:19 to 18:23, after `index.html` (18:18:57). I looked at every sheet and the full-size frames 360x640 #07 and #11. Nothing overlaps, and the cards do not cover the deciding lines.
- Copy against `question.json` model_answer: all 13 lines appear in order and word for word. Line 1 is split as "Assertion (A) :" + "Let I = … …(1)". The (∵ …) reason has its own `sm` line, as the Maths guide asks. The Reason paragraph is a `point` followed by "Hence, Reason (R) is true.". The 1 mark is on "Answer : (A)". Maths re-checked: a+b = 10; 10−(10−x) = x; the numerators add to the common denominator, so (1)+(2) = ∫1 dx; 8−2 = 6; I = 3; answer (A). The figure geometry is asserted in `fig_integrals.py` (x = 3 maps to 7; r1+r2 = 1).
- Giveaways: the OMR bubbles on the desk are empty. The verdict card's "✓ true" marks and the (A) bubble come only after the bet. **One giveaway:** the mirror figure before the tiles (fix 3).
- Hinglish: natural and short; symbols are read in English ("a plus b minus x"). Sir does **not** read the question aloud: s01 tells it as a scene in two sentences and highlights the limits, "= 3" and f(a+b−x). Good.
- Opening: the desk picture (paper, clock "1 min left", OMR bubbles) is pinned at 0 s of s01, right after the intro. It passes the "within 10 s" rule.
- Props in a row: pick, then tiles, then mcq+bet. No repeat, no slider.

## Findings

- **Not different from the subject's other two lessons.** Both peers also do: s01 a scene figure with the question card, then s02 a `pick` on that figure. This lesson has the same shape. Its declared `opening: predict-first` is only a label. The s02 pick also teaches nothing: the Reason printed on the card already names the move, and "Integrate head-on" and "Guess a letter" are strawmen nobody picks. And the lesson's real trap, which is its first `remember` point ("a+b−x, not b−x"), is only **told** by Sir in s03 sentence 1. The student never acts on it, against visual-first §3: "each ask replaces something Sir would otherwise just say".
- **A 40 s stretch with no student action**, from s02 to the s05 tiles. That is over the 20 to 30 s rule.
- The mirror figure's bars show the answer "= 1" before the tiles ask.
- The mirror figure is 224 high, so on phones it is pinned small. Its `lb sm` labels show at about 8 to 9 css px at 360x640 (tick numbers, "(1) √(10−x)", "same denominator: …"), below the 15 px minimum.
- There is no named character. visual-first.md 0b asks for one story and one person carried through.

## Fixes

1. **s02 / s03: replace the "move" pick with a `two` ask on the trap.**
   - Delete scene s02: its sentence, the `omr`/`cards`/`okmove` reveals and the pick ask. Show `omr` in s01 at 1.3 instead, and remove the `cards` and `okmove` parts from `desk` in `fig_integrals.py`.
   - In s03, keep sentence 0 ("Is integral ko I bolo, ise equation 1 maan lo.") and replace sentence 1 with "Ab x ko kya banaye? Riya aur Aman alag-alag likhte hain."
   - Add a board item `{"type": "students", "at": 1.3, "students": [{"name": "Riya", "lines": ["b = 8, so x → 8−x", "I = ∫_{2}^{8} {√{10−(8−x)}/√{8−x}+√{10−(8−x)}} dx"]}, {"name": "Aman", "lines": ["a+b = 10, so x → 10−x", "I = ∫_{2}^{8} {√{10−(10−x)}/√{10−x}+√{10−(10−x)}} dx"]}]}`.
   - Add the ask: `{"kind": "two", "device": "compare-answers", "prompt": "Who changed x correctly?"}`.
     - Options: Riya, Aman (ok), and Both.
     - Riya's nudge: "Limits 2 se 8 hain, sirf 8 nahi; property me a plus b aata hai, phir socho."
     - Both's nudge: "Dono ka integral alag ban raha hai, dono sahi nahi ho sakte, phir socho."
   - Aman's `say`: "Sahi! a plus b, 2 plus 8, 10 hai, isliye x ko 10 minus x banao."
   - Move the existing "I = ∫_{2}^{8} {√{10−(10−x)}…} dx" write to `"ans"`.
   - Asks stay at 3 (two → tiles → mcq+bet), and the kind order now differs from both peers. The main path gets shorter (−20 words from s02 and −16 from the old s03 sentence 1, +about 25 new). Set `style.opening` to a value that is true.
2. **s03 mirror figure: hold the answer parts until the new ask is answered.** Show only `nl` and `x` (at 1.0). Move `ab`, `mid` and `mx` (a+b = 10, the mid line, the 10−x point) to `"ans"`. As it stands, the figure would show 10−x before the student chooses between Riya and Aman.
3. **s05: remove the giveaway bars.** Before the ask, p1 (green) and p2 (purple) sit side by side over the dashed denominator box and together span it. That shows "= 1" before the tiles.
   - Delete parts `p1` and `p2` from `mirror()` in `fig_integrals.py`, and their two `show` items in s05.
   - Keep `den` at 1.4.
   - On `"ans"` keep the swap `den → j1, j2, one`, so the numerators fill the denominator only after the tap.
4. **Mirror figure size and labels (all three screens).**
   - With the p row gone, close up the layout so the viewBox is about 400 × 170 (number line at y about 50, labels at about 100, the den/j row at about 120).
   - Change the labels "a = 2", "b = 8", "a + b = 10", "√(10−x)", "√x" and "same denominator: √x + √(10−x)" from `lb sm` to `lb`. If the denominator text then no longer fits in one line, shorten it to "√x + √(10−x)".
   - Check at 360x640 that the smallest text on the figure is at least 15 css px. Run `node pipeline/tools/render_svg.js` first.
5. **s01: give the story a person.** Change sentence 0 to "Riya exam hall me hai, ek minute bacha hai; paper kehta hai: ye integral, 2 se 8 tak, 3 hai." (with dev and en to match). Then Riya carries into fix 1, so the main character's trap is the question. Keep the main path ≤ 110 s, then rerun `validate.py`, `compare.py`, the build and the three `test.js` runs.
   - After fixes 1 to 5 the gaps are about 21 s (intro to the two ask), about 28 s (to tiles), about 15 s (to the bet) and about 25 s (to the end).
   - Not a fix: at 360x640, frame #23, "Hence, both (A) and (R)…" is half under Sir's bar during the glide. The earlier 1x check showed it settles. Look at it again in the video.

Visual verdict: FIX
