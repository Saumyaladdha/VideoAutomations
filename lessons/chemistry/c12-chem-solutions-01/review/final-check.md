# Final check · c12-chem-solutions-01

Class 12 Chemistry · Solutions · 5 marks (1 + 2 + 2) · rules version 2.
Checked: `lesson.json` and `index.html` saved 18:46 on 21 Dec 2026; screenshots made 18:58 to 19:00 (newer than the lesson, so they show it as it is). Independent check; nothing edited except this file.

**Result: FIX, 2 fixes.** All four asks pass, every number and formula is right, and no screen has anything covered or cut. The two faults are the end model answer (it leaves out lines the teachers' answer has) and one idle hint that hands over the count.

## A. The asks

| Scene | Kind | On the board and said before the ask opens | Verdict | Why |
|---|---|---|---|---|
| s01 | mcq (3 options) | One ethanoic acid molecule; question (i); note "i = particles after / particles before". Sir: i is less than 1, what do the molecules do in benzene? | pass | "Fewer particles" leaves two dimer options; hydrogen bond or covalent bond needs the chapter, and it is the word the mark is for. "Ionise, as a weak acid does" is the real confusion with water. The word "association" appears only after the answer. |
| s03 | tiles 2 / 3 / 7 | Beaker "2 litres", K_2SO_4 crystal, 25 °C; question (ii); Given (T = 25 °C). Sir: completely dissociated, how many particles from one K_2SO_4? | pass, but its idle hint fails | Needs K_2SO_4 → 2K^+ + SO_4^{2−}; 2 (kinds of ion) and 7 (atoms) are real slips; the equation is written only after the answer. The hint "K carries the subscript 2, and sulphate is one ion" leaves only 2 + 1 to add (fix 2). |
| s04 | examine (3 lines) | Figure with 3 ions, "25 °C", "2 litres"; "K_2SO_4 → 2K^+ + SO_4^{2−} , so i = 3"; "Formula : π = i × w/M × 1/V × RT" [½]. Nothing about kelvin or C = n/V yet. | pass | ✓ ✗ ✗ is the only right marking. The two wrong lines are the real mistakes (C not divided by 2 L; T left at 25). "C = n/V, in mol L^{−1}; T in kelvin" and "298 K" appear only after the ask. Two buttons on every line, 48 px. |
| s06 | sort (5 terms to Top / Bottom) | Beaker with thermometer "↓ 0.512 K"; question (iii); Given; "ΔT_f = K_f × m (m : molality)". Sir: M_2 sits inside the molality, how is the formula built? | pass | Needs m = (w_2 / M_2) × 1000 / w_1, which is not on the board. One right arrangement (K_f, w_2, 1000 on top; ΔT_f, w_1 below). Each nudge gives the reason for that term. The formula line [½] is written after the ask. |

- No confidence step (`bet` is not used), no estimate ask, no "guess" line. Wrong answers show "No problem!" and the nudge; nothing wrong is shown as correct (`360x640-wrong` run, screens 04, 16, 27, 38).
- Words: praise 11 to 15 words, nudges 13 to 15 words, all 12 nudges end "phir socho"; longest sentence 16 words. Hinglish uses the book's terms; everything on screen is English; no Devanagari, no draft tag.
- Earlier review (`ask-review-1.md`): fix 1 applied (as a sort of the five terms, the same step as the proposed tiles); fix 2 applied; fix 3 applied (Given shows "T = 25 °C", no "T hamesha kelvin me", "C = n/V" after the ask); fix 4 was optional, not taken; fix 5 applied in the lesson (the built figure has only m1, m2, hb, lbl), though `fig_dimer.py` still carries the shoes code.

### Numbers recomputed in Python from `question.json`

| Line | Value | On the board |
|---|---|---|
| n = 2.32 × 10^−2 ÷ 174 | 1.3333 × 10^−4 mol | 1.333 × 10^−4 mol ✓ |
| C = n ÷ 2 | 6.667 × 10^−5 mol L^−1 | 6.67 × 10^−5 mol L^−1 ✓ |
| π = 3 × 6.67 × 10^−5 × 0.082 × 298 | 4.8896 × 10^−3 atm (4.887 × 10^−3 unrounded) | 4.89 × 10^−3 atm ✓ |
| ΔT_f = K_f × m, so m = 0.512 ÷ 5.12 | 0.1 mol kg^−1 | relation as written ✓ |
| M_2 = 5.12 × 25.6 × 1000 ÷ (0.512 × 1000) | 256 g mol^−1 | 256 g mol^−1 ✓ |
| x = 256 ÷ 32 | 8 | S_8 ✓ |
| Student's wrong line 2 (C = n) | 1.333 × 10^−4 | as shown ✓ |

Formulas and subscripts as typeset on the screenshots (K_2SO_4, 2K^+, SO_4^{2−}, 10^{−2}, 10^{−4}, 10^{−5}, 10^{−3}, mol L^{−1}, K kg mol^{−1}, M_2, w_1, w_2, ΔT_f, K_f, S_x, S_8, the stacked fractions): all correct.

### The three points the writer declared

1. **Given shows "T = 25 °C"; "T = 25 + 273 = 298 K" is a working line.** Accepted. It keeps the s04 ask honest, and the conversion is still written on the copy. It must also reach the end answer (fix 1).
2. **Part (i) marked ½ + ½.** Accepted. The two points add up to the teachers' 1 mark and Sir says "dono points, 1 mark". A teacher may prefer one "1"; it does not mislead.
3. **First ask at 19 s of speech (20.7 s with clip padding).** Accepted. The validator measures 19 s; the extra is silence at the clip edges.

One more for the owner to rule on: R4 allows one panel-style ask for every 3 marks. This 5-mark lesson has two (examine in s04, sort in s06). Both are steps the marks are for and both read clearly on the phone, so I have not failed it; if R4 is read strictly, s06 becomes the four formula tiles of `ask-review-1.md` fix 1.

## B. The screens

Looked at: all sheets of `360x640-wrong`, `1280x720` and `390x844`, and single screenshots for every ask as it opens, the Given boxes and the end.

Faults:

1. **The end model answer is not the whole answer** (`360x640-wrong/46_end.png`, `390x844/27_end.png`, `1280x720/27_end.png`). It shows only the marked lines. Part (ii) reads: formula, C, "∴ Osmotic pressure = 4.89 × 10^{−3} atm". Missing: "K_2SO_4 → 2K^+ + SO_4^{2−} , so i = 3", the n line, "T = 298 K" and the substitution. Part (iii) goes from "M_2 = 256 g mol^{−1}" straight to "= S_8" without "32 × x = 256, x = 8". These are the lines the lesson itself says the marks hang on, and the teachers' answer has every one of them.
2. **Shared player, not this lesson:** at 1280x720 the model answer block is narrower than the board, so units break across lines: "6.67 × 10^{−5} mol / L^{−1}", "256 g / mol^{−1}", "Molecular formula of sulphur = / S_8" (`1280x720/27_end.png`). At 360 and 390 wide each fits on one line.
3. **Shared player, not this lesson:** the "XP in this question" chip is half hidden under the end card at all three sizes (`360x640-wrong/46_end.png`, `390x844/27_end.png`, `1280x720/27_end.png`).

Checked and clean:

- **Given box and subtitles on small phones:** never under the subtitles. `13_1-0-s03.png` and `22_1-1-s04.png` (part ii) and `35_2-0-s06.png` (part iii) show the Given fully above Sir's line. `36_2-0-ask.png` is the half-second while the card slides up: the last Given line is clipped by the rising card, with no text on text.
- Nothing covers anything in the three figures; the dimer shows two O–H···O hydrogen bonds, the beaker carries "2 litres" and "25 °C" (then "298 K"), the S_8 ring has eight atoms. No clip-art, no empty box.
- Every option of every card is fully visible at 360x640 (`03_ask-s01.png`, `15_ask-s03.png`, `25_ask-s04.png`, `37_ask-s06.png`). What can be tapped looks like a button; nothing else does.
- The question is on screen or one tap away (the page icon) when each ask opens; each prompt repeats what is needed.
- Each part ends with its answer line and marks; "Marks: 5 of 5".

## C. The checks

- `validate.py`: **0 errors, 2 warnings** (s07 line with three "=", which is the teachers' own line; "opens with an ask", which is the 16 s of talk before the s01 card). Voice 152 s of 240 s; 4 asks; first ask 19 s; longest talk 42 s; 1 choose-one ask of 4.
- `test/*/report.json`, all three sizes: finished, errors 0, overflow 0, hidden 0, sizeChanges 0, figure 0, tapWarnings 0; tap spots 48 × 48.
- Screen tests and the voice step were not run again, as instructed.

## Fixes

1. **Put the unmarked copy lines into the end answer.** Add `"answer": true` to these board items (no other change, no voice):
   - s03: `K_2SO_4 → 2K^{+} + SO_4^{2−} , so i = 3`
   - s05: `n = {2.32 × 10^{−2}/174} = 1.333 × 10^{−4} mol`
   - s05: `T = 25 + 273 = 298 K`
   - s05: `π = 3 × 6.67 × 10^{−5} × 0.082 × 298`
   - s05: `= 4.89 × 10^{−3} atm`
   - s07: `For S_x : 32 × x = 256 , so x = {256/32} = 8`

   Leave out the red caution "Asked : formula S_x, not just M_2" and the small note "C = n/V , in mol L^{−1} ; T in kelvin". Then build and run the three screen tests, and look at the end block at 1280x720, where it is narrowest. The two Given boxes cannot be shown there: the player's end block does not draw a `given` item (for the owner of the player, with screen faults 2 and 3).
2. **s03 idle hint: ask, do not tell.** Replace the hint with:
   - hi: `Ions likho: K ke kitne ions, aur sulphate ke kitne?`
   - dev: `आयन्स लिखो, के के कितने आयन्स, और सल्फ़ेट के कितने?`
   - en: `Write the ions: how many of K, and how many of sulphate?`

   One clip to record again: `s03_hint`.

Polish, not needed for a pass:

- Hook: "Marks are lost on the particle count, on C per litre and on stopping one step early" names the s04 trap before the lesson starts. Safer: "Three parts, five marks. Each part has one place where the mark is usually lost." (screen text only).
- s06 prompt: "Build M_2 : tap a term, then tap top or bottom" never says fraction. Clearer without Sir: "M_2 is a fraction : tap a term, then Top or Bottom".
- S_8 figure label "S_x = 256" equates a formula with a number; "S_x : 256 g mol^{−1}" is the careful form.
- s04 nudges and hint say "Given me … dekho", but the Given is scrolled off while the copy is marked; the same values are on the figure ("2 litres", "25 °C"), so "figure me" would point at something visible.
- At 360 wide the Given line "R = 0.082 L atm K^{−1} mol^{−1}" wraps and leaves "mol^{−1}" alone on a second line (`13_1-0-s03.png`).
- `fig_dimer.py` still contains the "2 shoes → 1 pair" drawing code; delete it from the generator so it cannot come back.

Verdict: FIX

## Re-check after the fixes (independent check, 21 December 2026, about 19:45)

By a fresh checker who neither wrote nor reviewed the lesson. Checked `lesson.json` (19:30), `index.html` (19:31, built after the shared player's last change, `runtime.js` 19:22) on the screenshots of 19:32 to 19:34, so the pictures show this build. `writer-notes.md` was checked, not trusted. Nothing was edited except this section. The screen tests and the voice step were not run.

**Both fixes are in `lesson.json` and on the screens. The four asks pass again, judged fresh. No screen fault.**

### The two fixes

1. **Fix 1, done.** `"answer": true` is on exactly the six lines named: s03 `K_2SO_4 → 2K^{+} + SO_4^{2−} , so i = 3`; s05 the n line, `T = 25 + 273 = 298 K`, `π = 3 × 6.67 × 10^{−5} × 0.082 × 298`, `= 4.89 × 10^{−3} atm`; s07 `For S_x : 32 × x = 256 , so x = {256/32} = 8`. The red caution and the small "C = n/V" note are not flagged. On `390x844/27_end.png` part (ii) of the model answer reads in lesson order: the ion line, Formula ✓½, n, C ✓½, T = 298 K, the substitution, = 4.89 × 10^{−3} atm, the ∴ line ✓1; part (iii): Formula ✓½, M_2 ✓½, For S_x … x = 8, ∴ S_8 ✓1; "Marks: 5 of 5". Every line of the teachers' answer is there except the two Given boxes, which the shared player's end block does not draw (already noted for the owner; the T conversion and every value are in the lines). The no-break spaces the writer added are only in board text, never in spoken text; at 1280x720 no unit is split (`1280x720/27_end.png`).
2. **Fix 2, done.** The s03 idle hint is "Write the ions: how many of K, and how many of sulphate?" (hi and dev as given). It asks; the student still has to know that K_2 gives two K^+ and that sulphate is one ion. Clip `s03_hint.mp4` recorded at 19:24, 10 words, which matches the new Hinglish line.

The polish the writer also applied is on screen: the hook no longer names the traps; the s06 prompt reads "M_2 is a fraction : tap a term, then Top or Bottom" (`360x640-wrong/31_ask-s06.png`, `1280x720/22_ask-s06.png`); the lens reads "S_x : 256 g mol^{−1}" (`37_2-1-s07.png`); the Given keeps "L atm K^{−1} mol^{−1}" together (`18_1-1-s04.png`); "shoes" no longer appears anywhere in the lesson folder.

### The asks, judged fresh

| Scene | Kind | On the board and said before the ask opens | Verdict | Why |
|---|---|---|---|---|
| s01 | mcq: ionise / dimers through hydrogen bonds / dimers through covalent bonds | One ethanoic acid molecule; question (i); note "i = particles after / particles before". Sir: i is less than 1, what do the molecules do in benzene? | pass | The note gives "fewer particles", nothing more; hydrogen bond against covalent bond is the chapter's point and the word the mark is for. "Ionise" is the real confusion with water. "Association" is written only after the answer. |
| s03 | tiles 2 / 3 / 7 | Beaker "2 litres", K_2SO_4 crystal, "25 °C"; question (ii); Given. Sir: completely dissociated, how many particles from one K_2SO_4? | pass | Needs K_2SO_4 → 2K^+ + SO_4^{2−}, written only after the answer. 2 (kinds of ion) and 7 (atoms) are real slips. The new hint does not hand over the count. |
| s04 | examine, 3 lines, ✓ and ✗ on each | Figure with the three ions, "2 litres", "25 °C"; the ion line; "Formula : π = i × w/M × 1/V × RT" ½. No kelvin and no C = n/V on the board. | pass | ✓ ✗ ✗ is the only right marking; the two wrong lines are the trap of the part (C not per litre, T left in °C). "298 K" and "C = n/V" appear only after the ask. |
| s06 | sort, 5 terms to Top / Bottom | Beaker "↓ 0.512 K"; question (iii); Given; "ΔT_f = K_f × m (m : molality)". Sir: M_2 sits inside the molality; how is the formula built? | pass | Needs m = (w_2/M_2) × 1000/w_1, which is not on the board. One right arrangement. The formula line ½ is written after the ask. |

- No `"bet"` key, no estimate ask, no "guess" line. Each wrong tap shows "No problem!" and the nudge; nothing wrong is shown as right (`360x640-wrong` 04–06, 14–16, 22–25, 32–34).
- Words, counted again: every nudge 18 words or fewer and ends "phir socho"; every praise 15 words or fewer. Everything on screen is English; no Devanagari, no draft tag.
- `ask-review-1.md`: fixes 1, 2, 3 and 5 applied (5 now also in `fig_dimer.py`); fix 4 was optional.
- R4 (one panel-style ask for every 3 marks): this 5-mark lesson has two (examine, sort), as the earlier check already told the owner. I read 5 marks as allowing two, by the same rounding up the validator uses for "one ask in three" (C11), and both are steps the marks are for. Not counted as a fault.

### Numbers, recomputed in Python

n = 2.32 × 10^{−2} ÷ 174 = 1.3333 × 10^{−4} mol · C = n ÷ 2 = 6.667 × 10^{−5} mol L^{−1} · T = 298 K · π = 3 × 6.67 × 10^{−5} × 0.082 × 298 = 4.890 × 10^{−3} atm (4.887 × 10^{−3} unrounded), so 4.89 × 10^{−3} atm · m = 0.512 ÷ 5.12 = 0.1 · M_2 = 5.12 × 25.6 × 1000 ÷ (0.512 × 1000) = 256 g mol^{−1} · x = 256 ÷ 32 = 8, S_8 · the student's wrong line C = 1.333 × 10^{−4}. All as on the board and in `question.json`.

### Screens

Looked at all four sheets of `360x640-wrong` and the three of `1280x720`, and singly `360x640-wrong/13_ask-s03.png`, `16_ask-s03.png`, `38_2-1-end.png`, `39_end.png`, `1280x720/10_ask-s03.png`, `15_ask-s04.png`, `22_ask-s06.png`, `27_end.png`, `390x844/27_end.png`.

- Nothing covers anything once a card has settled; every option, tile, ✓/✗ button and sort card is whole at 360x640 and 1280x720; the question is on screen or one tap away (page icon) at each ask.
- End: the model answer is complete (above); at 360x640 and 1280x720 the last screenshot shows its lower half with the three remember points, and its top is one swipe up, as the owner accepted for a long model answer. No end line is cut at the right edge.
- Shared player, not this lesson: the "XP in this question" chip is half under the end card (`39_end.png`, `1280x720/27_end.png`, `390x844/27_end.png`); the "Earlier boards" pill sits on the top edge of the board while it glides (`28_1-2-ask.png`, `38_2-1-end.png`), covering nothing that is being read.

### Checks

- `validate.py c12-chem-solutions-01`: PASS, 0 errors, 2 warnings (the teachers' own S_x line with three "="; Sir talks before the first card), pattern A:mcq T A:tiles A:examine T A:sort T, 29 voice clips.
- `report.json` at 360x640-wrong (wrong answers first), 390x844 and 1280x720: finished; errors, overflow, hidden, sizeChanges, figure, figcut and tapWarnings all 0.

Polish, not needed (does not mislead):

- At 1280x720 the end block breaks the M_2 line after "=", so "256 g mol^{−1}" starts the next line (`1280x720/27_end.png`). If wanted, join "=" and "256" with a no-break space as was done for the other lines.
- The s04 nudges and hint still say "Given me … dekho" while the Given is scrolled off; the figure shows the same "2 litres" and "25 °C" (writer chose not to re-record four clips).

Verdict: PASS

## Final check, 22 December 2026 (after the teachers' second review)

By a fresh checker who did not write or earlier review this lesson. Judged: `lesson.json` (saved 19:41:21), `index.html` (built 19:43:46), the copy check `test/copy-check/` (19:43:50 to 19:44:30, made with that build), and the three screen tests (390x844 19:35, 360x640-wrong 19:37, 1280x720 19:38). The screen tests are 3 to 6 minutes older than `lesson.json` and the build, but they already show the new marks (see B). The shared player's `app.js` and `runtime.js` changed again at 19:50 to 19:51, after every picture here; when I looked (19:57) the coordinator's queue had not yet re-run the three screen tests, so I judged what is there. `writer-notes.md` was checked, not trusted. Nothing was edited except this section; no test or voice step was run.

**Since the last PASS only the marks of part (ii) and Sir's s05 sentence changed. Both are right. The asks pass again, the copy check marks like an examiner, and there is no lesson fault on screen.**

### The change: marks on the whole calculation (R13, T3)

| Part | Marked lines now (board and copy check) | Sum | Judgement |
|---|---|---|---|
| (i) 1 mark | point 1 "Ethanoic acid molecules associate … nearly half." ½ · point 2 "Hence, the van't Hoff factor is close to 0.5." ½ | 1 | Unchanged, the teachers' split. The points have no heading, so no half is offered: right or wrong. |
| (ii) 2 marks | Formula π = i × w/M × 1/V × RT ½ · C = 1.333 × 10^−4 / 2 = 6.67 × 10^−5 mol L^−1 ½ · **π = 3 × 6.67 × 10^−5 × 0.082 × 298 ½ (new)** · ∴ Osmotic pressure of the solution = 4.89 × 10^−3 atm **½ (was 1)** | 2 | Fair and CBSE-like: formula, concentration, substitution, answer at ½ each. Only ½ moved, from the answer to the substitution. The unmarked lines are inside marked ones: i = 3 and T = 298 K sit in the marked substitution (a student with i = 1 or T = 25 loses that ½ and the answer ½, as an examiner would cut), n sits in the marked C line, "= 4.89 × 10^−3 atm" is repeated in the ∴ line. |
| (iii) 2 marks | Formula M_2 = K_f × w_2 × 1000 / ΔT_f × w_1 ½ · M_2 = … = 256 g mol^−1 ½ · ∴ Molecular formula of sulphur = S_8 1 | 2 | Unchanged, the teachers' split. Formula, substitution and answer each carry marks; one unmarked line (x = 8) before the 1-mark line; no line over 1. Passes T3. |

Total 5. No MCQ or assertion–reason line in this question; no OR.

**Sir's sentence matches the board.** s05 now says "Therefore wali line unit ke saath: half mark, aur values wali line par bhi half." (en: "The 'therefore' line with its unit: half a mark, and the values line earns half too."). On the board both lines carry ✓ ½, and the values line is already written when he says it (`1280x720/19_1-2-ask.png` shows the subtitle with both ✓ ½ on screen; `360x640-wrong/27_1-2-s05.png`, `28_2-0-s06.png`). Every other spoken mark still matches: s02 "dono points, 1 mark" (½ + ½), s07 "S_8, 1 mark". Clip `s05.mp4` recorded 19:34:27 (54 words, 18.45 s, 3.05 words a second); `status.json` speech: 0 wrong, 0 cut; `validate.py` counts 29 of 29 clips recorded for the current words.

### A. The asks (unchanged; judged fresh)

| Scene | Kind | On the board and said before the ask opens | Verdict | Why |
|---|---|---|---|---|
| s01 | mcq: ionise / dimers through hydrogen bonds / dimers through covalent bonds | One ethanoic acid molecule; question (i); note "i = particles after / particles before". Sir: i is less than 1; what do the molecules do in benzene? | pass | "Association", "dimer" and "hydrogen bond" appear only after the answer. Hydrogen against covalent bond is the chapter's point; "ionise" is the real slip from water. |
| s03 | tiles 2 / 3 / 7 | Beaker "2 litres", K_2SO_4 crystal, "25 °C"; question (ii); Given. Sir: completely dissociated; how many particles from one K_2SO_4? | pass | Needs K_2SO_4 → 2K^+ + SO_4^2−, written only after the answer. 2 (kinds of ion) and 7 (atoms) are real slips; the hint asks, it does not count. |
| s04 | examine, 3 lines, ✓ / ✗ each | The ion line; Formula π = i × w/M × 1/V × RT ½. No "C = n/V", no kelvin on the board. | pass | ✓ ✗ ✗ is the only right marking; the two wrong lines are the marks this part loses (C not per litre, T in °C). |
| s06 | sort, 5 terms to Top / Bottom | Beaker "↓ 0.512 K"; question (iii); Given; ΔT_f = K_f × m (m : molality). Sir: M_2 sits inside the molality. | pass | Needs m = (w_2/M_2) × 1000/w_1, not on the board. One right arrangement; the formula line is written after the ask. |

No confidence step. Praise 11 to 15 Hinglish words, a word and the reason; every nudge 13 to 15 words and ends "phir socho". Everything on screen is English. `ask-review-1.md` fixes 1, 2, 3, 5 applied (checked in the earlier sections; nothing about them changed).

### B. Screens

Looked at the four sheets of `360x640-wrong/`, the three of `1280x720/`, sheet 2 of `390x844/`, and singly `360x640-wrong/39_end.png`, `40_end-answer.png`, `1280x720/19_1-2-ask.png`, `27_end.png`, and every copy-check picture.

- The new marks are on the board where Sir writes them and in the model answer: part (ii) reads the ion line, Formula ✓½, n, C ✓½, T = 298 K, the substitution ✓½, = 4.89 × 10^−3 atm, ∴ … ✓½; part (iii) Formula ✓½, M_2 ✓½, x = 8, ∴ S_8 ✓1; "Marks: 5 of 5" (`39_end.png`, `1280x720/27_end.png`, `390x844/27_end.png`). The end view now starts at "MODEL ANSWER" (`40_end-answer.png`). No end line is cut at the right edge.
- Every option, tile, ✓/✗ button and sort card is whole at 360x640 and 1280x720; the question is on screen or one tap away at each ask; no Devanagari, no draft tag; nothing covers anything once a card has settled.

**The copy check (point 9), `test/copy-check/`:** 9 steps, in lesson order, each "Did you write this in your copy?" with exactly "Yes, I wrote it" and "No, or it is wrong"; no half anywhere (no headed point, no `"half"`), no "Half / wrong" (`00` to `08_line-*.png`). The steps carry ½ ½ | ½ ½ ½ ½ | ½ ½ 1 and the list shows each line's own maths. Runs: all 5 of 5, none 0 of 5, half 5 (nothing to halve); `report.json` errors, overflow, hidden, sizeChanges, figure all empty. The whole question is the lesson's question ("Answer the following :" with (i), (ii), (iii)).

Shared player, not this lesson (for the owner):
- At 360x640 the copy-check box is capped at 84 px (`player.css` line 1076) and scrolls; step 1's long point shows three lines and the fourth ("reduced to nearly half.") is sliced by the box edge, with no sign that the box scrolls (`copy-check/00_line-1-line.png`). Readable here, and nothing hangs on it; the same cap hides a mark-carrying sentence in Physics moving charges.
- "YOU SCORED 0 / 5 · A few steps were missed" when every step was missed (`copy-check/10_main-none-end.png`).
- The "XP in this question" chip is half under the end card (`39_end.png`, `1280x720/27_end.png`).

### C. The numbers

- Recomputed in Python: n = 2.32 × 10^−2 ÷ 174 = 1.3333 × 10^−4 mol · C = n ÷ 2 = 6.667 × 10^−5 mol L^−1 · π = 3 × 6.67 × 10^−5 × 0.082 × 298 = 4.890 × 10^−3 atm (4.887 × 10^−3 unrounded) · M_2 = 5.12 × 25.6 × 1000 ÷ (0.512 × 1000) = 256 g mol^−1 · x = 256 ÷ 32 = 8, S_8 · marks (i) ½ + ½ = 1, (ii) 4 × ½ = 2, (iii) ½ + ½ + 1 = 2, total 5. All as on the board and in `question.json`.
- `validate.py c12-chem-solutions-01`: PASS, 0 errors, 2 warnings (the teachers' own S_x line with three "="; "the lesson should open with Sir talking, not with an ask", the same as at the last PASS), 4 asks for 5 marks, 1 choose-one, first ask about 19 s, voice 155 s of 240.
- `report.json` at 360x640-wrong, 390x844, 1280x720 and copy-check: finished; errors, overflow, hidden, sizeChanges, figure (and figcut, tapWarnings) all empty; every ask found.

Polish, not needed for a pass (does not mislead):
- At 1280x720 the end block still breaks the M_2 line after "=" (`1280x720/27_end.png`).
- The s04 nudges and hint say "Given me … dekho" while the Given is scrolled off; the figure shows the same values.

Verdict: PASS
