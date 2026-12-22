# Plan · c12-math-integrals-01

Mathematics, Class 12 · Chapter 7 Integrals · 1 mark · Assertion–Reason (teachers' bank, Chapter 7 · Assertion–Reason Q1)
Pattern `misconception-check` · format `assertion-reason` · topic "Properties of definite integrals" · answer of record: **Answer : (A)**

**In one line:** the examiner reads one letter. Sir does the replacement x → 10−x himself (saying why: a+b = 2+8 = 10). The student makes the two decisions behind the letter: what the two fractions add up to once (1) and (2) are added (tiles), and which option, with a confidence bet, at the moment the board shows "= 6" and the Assertion says 3.

- **Figures:** none (analysis, section 8). Nothing for the figure artist.
- **Special interaction:** the **bet** (`mcq` with `"bet": true`) on the final option. The other ask is plain `tiles`.
- **Length:** 252 words, about 110 s of speech on the main path (limit for 1 mark in Mathematics: 40 to 110 s, 1 or 2 asks).

## 1. Marks table

The bank puts the whole mark on the last line. The examiner gives it for the letter alone.

| Mark step | Marks | Who | How |
|---|---|---|---|
| `Answer : (A)` (block 16) | 1 | **Student** | Ask 2 (s05), an mcq with a bet |

The decisions behind that one mark (no marks of their own):

| Decision | Block | Who | How |
|---|---|---|---|
| x is replaced by a+b−x = 10−x, not 8−x | 3 | Sir | s02, with the reason spoken: "a plus b, 2 plus 8, 10 hai"; he names the 8−x trap |
| The two integrands add up to 1 | 7 | **Student** | Ask 1 (s04), tiles ½ / ✓1 / 2; block 7 is written at `"ans"` |
| ∫_{2}^{8} 1 dx = 8−2 = 6 | 8, 9 | Sir | s05, routine, written in full on "8 minus 2, yaani 6" |
| 2I = 6 means I = 3, so (A) is true | 10, 11 | **Student** | inside Ask 2: the board stops at "= 6" |
| (R) is true | 12, 13 | **Student** | inside Ask 2 |
| (R) is the correct explanation of (A) | 14, 15 | **Student** | inside Ask 2 |

The student does the only mark step and 4 of the 6 decisions, including the insight of the working (the sum is 1) and the final answer.

## 2. The copy on the board

The teachers' 13 lines as 16 blocks, exactly as in `analysis.md` section 3. Order and wording are not changed. Pens: blue for working, green for the two verdicts, the mark on the last line.

| # | Block | Text | Scene · when it is written |
|---|---|---|---|
| 1 | `write` | `Assertion (A) :` | s02 · 0.15 |
| 2 | `write`, id `e1` | `Let I = ∫_{2}^{8} {√{10−x}/√{x}+√{10−x}} dx …(1)` | s02 · 1.25 (on "equation 1") |
| 3 | `write` | `I = ∫_{2}^{8} {√{10−(10−x)}/√{10−x}+√{10−(10−x)}} dx` | s02 · 2.6 (on "10 minus x banao") |
| 4 | `write` + `indent`, id `e2` | `= ∫_{2}^{8} {√{x}/√{10−x}+√{x}} dx …(2)` | s03 · 0.5 |
| 5 | `write` + `size: "sm"` | `(∵ ∫_{a}^{b} f(x) dx = ∫_{a}^{b} f(a+b−x) dx)` | s03 · 1.4 |
| 6 | `write` | `Adding (1) and (2),` | s04 · 0.3 |
| 7 | `write` | `2I = ∫_{2}^{8} 1 dx` | s04 · `"ans"` (never before Ask 1) |
| 8 | `write` + `indent` | `= 8−2` | s05 · 0.3 |
| 9 | `write` + `indent` | `= 6` | s05 · 0.65 |
| 10 | `write` | `⇒ I = 3` | s05 · `"ans"` (never before Ask 2) |
| 11 | `write` green | `Hence, Assertion (A) is true.` | s05 · `"ok:1.6"` |
| 12 | `point` | head `Reason (R)` · text `∫_{a}^{b} f(x) dx = ∫_{a}^{b} f(a+b−x) dx is a standard property of definite integrals.` | s06 · 0.5 |
| 13 | `write` green | `Hence, Reason (R) is true.` | s06 · 0.85 |
| 14 | `write` + `wrap` | `Since Assertion (A) has been obtained by applying this property, Reason (R) is the correct explanation of Assertion (A).` | s06 · 1.3 |
| 15 | `write` + `wrap` | `Hence, both (A) and (R) are true and (R) is the correct explanation of (A).` | s06 · 2.0 (on "Dono true") |
| 16 | `write`, `"mark": "1"` | `Answer : (A)` | s06 · 3.0 (its own sentence, "Answer A, poora 1 mark.") |

- No `given` block: an `assertion-reason` copy has none (`formats.md`).
- No `+ C` anywhere (every integral is definite). Every ∫ has its `dx`.
- Widths are in `analysis.md` section 9: every line fits 44; block 14 is 120 characters (over the 110 the schema suggests, under the validator's 130). Keep the teachers' wording.
- The copy has 16 blocks where `exam-first.md` expects 3 to 6 for 1 mark. The guide allows it ("the lesson shows the bank's full check"). The speech still fits the 1-mark length because Sir writes the routine lines in a few words each (section 6).

## 3. Question card

Shown as printed, with the four options. Mark pieces must be whole markup units, because the player typesets each `[[key|words]]` piece on its own (`runtime.js`, `segHTML`): a piece cannot sit inside a fraction or a root.

```
Assertion (A) : [[lim|∫_{2}^{8}]] {√{10−x}/√{x}+√{10−x}} dx [[val|= 3]]
Reason (R) : ∫_{a}^{b} f(x) dx = ∫_{a}^{b} [[prop|f(a+b−x)]] dx
```

| Piece | Style | When Sir marks it |
|---|---|---|
| `lim` (the limits 2 and 8) | highlight (an underline does not show under ∫ with limits, Needs 3) | s01 · 0.5, "2 se 8 tak" |
| `val` ("= 3") | highlight | s01 · 0.85, "equal to 3" |
| `prop` ("f(a+b−x)") | highlight | s01 · 1.65, "a plus b minus x" |

- The "10−x" inside the root cannot be marked by itself. Sir says where the 10 comes from in s02 ("a plus b, 2 plus 8, 10 hai").
- If the integral sign looks wrong when it is split from its integrand, make `lim` the whole `∫_{2}^{8} {…} dx`. Check it on the test sheets.
- The value 3 on the card is the claim under test. Sir calls it "the claim", never "the answer", before block 10.

## 4. Scenes

Three sections, six scenes: tell · tell · tell · ask · ask · tell.

| Section | Scene | Tell / ask | What Sir explains or does | Written on the board | Ask kind + prompt | Options (✓ / the mistake each catches) | Why this ask, here |
|---|---|---|---|---|---|---|---|
| (question screen) | intro | tell | Hook `examiner`: the examiner reads one letter; the right letter is the full 1 mark, a wrong one is zero. "To chalo, wo letter pakka karte hain." | Hook card: "Class 12 · Integrals · 1 mark" · "The examiner reads one letter. Right letter: 1 mark. Wrong letter: 0." | | | |
| 1 · Read the claim | s01 Read | tell | The Assertion's claim: this integral, 2 se 8 tak, equals 3. The Reason is a property: x becomes a+b−x. Two sentences. | `question` card at 0; `mark` lim (highlight) 0.5; val (highlight) 0.85; prop (highlight) 1.65 | | | |
| 2 · Test the claim | s02 Replace x | tell | Method named: the fraction cannot be integrated directly, so the Reason's property is used. Calls the integral I, equation (1). "a plus b, 2 plus 8, 10 hai; to x ko 10 minus x banao, 8 minus x nahi." Three sentences. | Blocks 1, 2, 3 | | | |
| 2 · Test the claim | s03 Equation (2) | tell | "Ab simplify karte hain": 10 − (10 − x) is x again; this is equation (2). "Neeche bracket me likhte hain kyun: wahi property jo Reason me hai." | Blocks 4, 5 | | | |
| 2 · Test the claim | s04 Add (1) and (2) | **ask 1** | "To ab equation 1 aur 2 add karo." Both have the same denominator, √x + √(10−x). Last sentence is the question: what do the two fractions add up to? | Block 6 before the ask; block 7 at `"ans"` | `tiles` · device `compute` · "(1) + (2): the two fractions add up to ?" | `½`: adds the denominators too · **✓ `1`** · `2`: takes each fraction as 1 | The insight of the working: the numerators add up to the common denominator. 2I = ∫ 1 dx is not on the board until the student answers. |
| 2 · Test the claim | s05 Put in the limits | **ask 2** | "To ab limits lagao: 8 minus 2, yaani 6." Then: "Ab A aur R judge karo: kaunsa option, aur kitne sure ho?" He does not say what 6 means. | Blocks 8, 9 before the ask; block 10 at `"ans"`, block 11 at `"ok:1.6"` | `mcq` + `"bet": true` · device `confidence-bet` · "Which option gets the 1 mark?" | **✓ (A) Both true; R explains A** · (B) Both true; R does not explain A: "R is only a formula" · (C) A true, R false: reads R as f(x) = f(a+b−x) · (D) A false, R true: stops at 6 and forgets the left side is 2I | The final answer, and the only mark. The board stops at "= 6", one step before I = 3, where students stop. |
| 3 · The letter | s06 Write the answer | tell | "To ab copy poori karte hain": the Reason is a standard property, so true. The Assertion came from this property, so R is its correct explanation. "Dono true, aur R explain karta hai." "Answer A, poora 1 mark." Four sentences. | Blocks 12 to 16; the mark "1" lands on block 16 | | | |
| (end) | end | tell | Ending `recap-trap`: the two places where this mark is lost, in the order of the points. Two sentences. | End title "Where this mark is lost" · remember 1 at 0.5, remember 2 at 1.5 · `end.card`: "Find a+b first. Halve 2I last." | | | |

**Ask 1 in full (`tiles`, s04).** Correct option in position 2.
- Tiles: `½` (the single character: `{1/2}` shows its braces on a tile, see Needs 1), `1`, `2`.
- Praise (2 sentences): "Bilkul!" + "Numerators add karo to wahi denominator ban jaata hai, isliye 1."
- Nudges, each ending "phir socho.": `½`: when the denominator is the same, only the numerators are added. `2`: each fraction is smaller than 1.
- Hint: "Dono numerators add karo, phir denominator se milao."

**Ask 2 in full (`mcq` + bet, s05).** Correct option in position 1 (the printed order of the options cannot change).
- Praise (2 sentences): "Shabaash!" + "2 I equal to 6 hai, to I equal to 3, yaani Assertion true." Block 10 is written at `"ans"`, block 11 during the second sentence.
- `sure_say` (one sentence, names no mistake): "Itne sure the, isliye board ko ek baar aur dhyan se dekho."
- Nudges, each ending "phir socho.": (B): look at what is written in brackets under equation (2). (C): the property says the two integrals are equal, not f(x) and f(a+b−x). (D): on the board, 6 is the value of what: I or 2I?
- Hint: three checks: how much is I, is the property true, and how was the Assertion obtained.
- The card shows short forms of the options (the full sentences are on the question card, and the full sentence of (A) is written as block 15). The four options are not read aloud (guide, section 4).

**Remember (2 points, in the order Sir says them):**
1. `Limits a to b: replace x by a+b−x, not b−x`
2. `Adding gives 2I: halve it, then judge (A)`

**Word cards** (analysis, section 10): Definite integral · Limits of integration · Integrand · Property of definite integrals · f(a+b−x) · Correct explanation. The card for f(a+b−x) says "every x replaced by a+b−x" and must not contain "10−x". No card contains "I = 3".

## 5. Explain-before-ask

- **Ask 1 (s04).** Before it: Sir has written (1) and (2) and said that (2) is the same integral with x replaced by 10−x. In s04 he says to add them and names the common denominator √x + √(10−x). The student then decides what the numerators add up to. `2I = ∫_{2}^{8} 1 dx` is not on the board until the answer.
- **Ask 2 (s05).** Before it: the student has seen the property used as the reason for equation (2) (block 5), has decided that the sum is 1, and sees 2I = ∫ 1 dx = 8−2 = 6 on the board (blocks 8 and 9 are written during sentence 1, so they are there before the card opens). In s01 Sir said the claim is about the integral itself. So each of the three checks rests on something shown: I from 2I = 6, R from the property line, the link from block 5. Sir does not write ⇒ I = 3 and does not say "true" or "false" before the ask.

## 6. Variety

| Choice | Value | Reason |
|---|---|---|
| hook | `examiner` | Assigned. It fits: a 1-mark assertion–reason is marked on one letter, with no step marks. |
| opening | `given-first` | Fixed for exam-first lessons (not counted as a repeat). This format has no Given block; the first scene reads the claim. |
| skeleton | `exam-copy` | Fixed for exam-first lessons. |
| exam | `copy-on-board` | Fixed for exam-first lessons: the board is the bank's full check. |
| ending | `recap-trap` | Assigned. It fits: the mark is lost at two exact places (8−x, and stopping at 6). |
| Ask 1 device | `compute` (tiles) | A calculation decision: the student works out what the two fractions add up to. (Round 1 replaced `choose-formula`: the 10−x tile was half-visible in the integrand.) |
| Ask 2 device | `confidence-bet` (mcq + bet) | The special interaction. Unused in Mathematics so far. |

- **Special interaction: bet**, the first choice given to this lesson. `variety.md`: use a bet for "a formula or rule students half-remember: confidence matters". Here the half-remembered rules are "add and get the answer" (stops at 6) and "both true usually means not the explanation". `order` was the second choice and does not fit: an `order` ask needs a `slots` sheet that repeats the copy (cut by `exam-first.md`) and would show the lines 10−x and I = 3 as cards.
- **Ask kinds and positions:** scene 4 `tiles`, scene 5 `mcq` (bet). Pattern T · T · T · A · A · T (s05 opens with a bridge and two board lines, so the asks are not back to back). Two asks, two kinds, correct options in positions 2 and 1. No slider, pick or catch: nothing here moves, and there is no figure.
- **Against the other Mathematics lessons** (`c12-math-determinants-01`, `c12-math-vectors-01`): they are being planned at the same moment, so no `plan.md` of theirs exists yet. They are in other chapters and were given pick, sort, estimate and examine as their interactions; this lesson uses none of those. `lessons/VARIETY.md` (5 Physics lessons): `examiner` is used once and `recap-trap` once, both inside their budgets; `variety.py` counts a subject by itself, so the bet is 1 of 3 in Mathematics.
- **Check:** `python3 pipeline/steps/step05_validate/compare.py` after the first draft of `lesson.json`.

## 7. Length

Main path = intro + every scene + the two praise lines + the end. The validator warns above 110 s (253 words) and fails above 123 s (283 words). As built: 252 words, about 110 s at 2.3 words per second.

| Part | Sentences | Words |
|---|---|---|
| intro | 2 | 22 |
| s01 Read | 2 | 25 |
| s02 Replace x | 3 | 41 |
| s03 Equation (2) | 2 | 27 |
| s04 set-up | 3 | 28 |
| s04 praise | 2 | 12 |
| s05 set-up | 2 | 21 |
| s05 praise | 2 | 15 |
| s06 | 4 | 37 |
| end | 2 | 24 |
| **Total** | 24 | **252** |

Sir does not read the whole fraction aloud after s01: he says "ye fraction" or "equation 1". The 16 blocks are written mid-sentence, on the words that say them.

## 8. Notes for the writer

1. **Tile text.** The tiles are `½`, `1`, `2` (round 1). The earlier `x → 10−x` tiles were dropped.
2. **Block 7 and block 10 are the two hidden lines:** each is written at `"ans"` of its own ask, never earlier. Blocks 11 to 16 come only after Ask 2.
3. **Tags.** `…(1)` is written with block 2 and `…(2)` with block 4. `tick` both lines (ids `e1`, `e2`) as Sir says "(1) aur (2) add karo". If the tick looks like a "right answer" mark on the test sheet, drop it and let Sir name the two equations.
4. **Sir never says** "solve karke aa jayega", never calls 6 the answer, and never reads the four options aloud. He reads symbols in English: "integral two se eight", "root ten minus x", "two I", "dx".
5. **Minus and markup:** the real minus "−" everywhere, stacked fractions, roots with the bar, `∫_{2}^{8} … dx` (guide, section 3). `subjects/maths/checks.py` runs with the validator.
6. **Praise openers** differ: "Bilkul!" (Ask 1), "Shabaash!" (Ask 2).
7. **`lesson.json` fields:** `"pattern": "misconception-check"`, `"format": "assertion-reason"`, `"topic": "Properties of definite integrals"`, `"marks": 1`, `"title": "Is this integral really 3?"`, `"source": {"label": "Competency-based question · teachers' bank"}`, `"style": {"hook": "examiner", "opening": "given-first", "skeleton": "exam-copy", "exam": "copy-on-board", "ending": "recap-trap"}`.

## Needs

Written by the lesson-writer after the first build (the lesson passes every check; these are the places where the player could not show what this plan asked for, and what was used in its place).

1. **A stacked fraction in a tile shows its braces.** A `tiles` option written `{1/2}` (which `validate.py` requires in Mathematics) is drawn as "{1" over "2}". Used: the single character `½`, which `validate.py` accepts and the tile shows cleanly. (The earlier note about an "x → 10−x" tile no longer applies: after review round 1 the tiles ask is on the sum of the two fractions, with tiles ½, 1, 2.)
2. **A written line cannot be pointed at.** `tick` only changes a `row` item (and shows a ✓, which reads as "right answer"); on a `write` line it does nothing. So equations (1) and (2) are not marked when Sir says "equation 1 aur 2 add karo"; their tags …(1) and …(2) are on the board and Sir names them. Wanted: a "pulse" or underline for a written line by its `id`.
3. **An underline does not show under an integral sign with limits** on the question card (the wavy underline is a text decoration and skips the stacked limits). The limits piece `lim` is highlighted, not underlined; the highlight band covers the ∫ sign but not the small 2 and 8 above and below it.
4. **The question card's header.** With the source label "Competency-based question · teachers' bank" the marks chip is pushed out of the card at 390 px, and it reads "1 marks". The `question` board item therefore carries `"label": "Competency-based question", "sub": "1 mark"`. The opening question screen (before "Solve with Sir") still builds its header from the source label and cannot be changed from the lesson.
5. **The bet card prints its own letters A to D**, so the option texts are the short forms without "(A)": "Both true; R explains A", "Both true; R does not explain A", "A true, R false", "A false, R true". The full sentences are on the question card and the full sentence of (A) is written on the copy.

6. **At 3x the handwriting lags Sir.** `test.js` plays silent at 3x, but the pen animation of a `write` line runs at 1x (blocks.css), so at 3x a line written late in a short scene is still being drawn when the next card opens (seen in s05 and s06 of the round-1 screen review). At 1x every line is on the board before its card (checked at 360x640 and 390x844 with `test.js --rate 1` and a frame-by-frame capture; frames in `test/realspeed-1x/`). Wanted: the pen speed follows RATE in tests, or the screen review reads 1x frames for timing.

Sections 1 to 7 of this plan describe the lesson as built after review round 1 (second pass): six scenes, Sir does x → 10−x with "a plus b, 2 plus 8, 10 hai", Ask 1 is the tiles "the two fractions add up to ?" in s04, Ask 2 is the bet in s05, the letter in s06.


## Reshaped for rules version 2 (21 December 2026)

After the teachers' review (`pipeline/rules/teacher-review.md`; Maths: "solutions are all correct, but many things spoken were not written; every step of the solution should be written"). The lesson declares `"rules": 2`. This section replaces what sections 4 to 7 above say about the scenes, the asks and the figures.

| | Before | Now | Limit for 1 mark |
|---|---|---|---|
| Voice on the main path | 119 s | 73 s recorded (73 s by its words) | 75 s |
| Asks | 3 (two, tiles, mcq with bet) | 2 (tiles, the paper's own MCQ with bet) | 1 or 2 |
| First ask | after 36 s | after 19 s | 20 s |
| Longest talk | 36 s | 28 s | 45 s |

What was cut, and why:
- **The exam-hall story of Riya and Aman and the `two` ask** ("who replaced x correctly?"): a story and a warm-up for one mark (R6, R8, R12).
- **The tiles ask "what does the fraction add up to?"** It earned no mark of its own (R7). Sir now writes the sum as lines of the copy.
- **Praise and nudges** cut to one word and the reason (at most 15 words) and one nudge ending "phir socho" (R8). The end is the one trap: a+b−x, and halve 2I.

The asks (each passes the outsider test: nothing to read off the board, no arithmetic that Sir has set up):
1. **s02, tiles (next-step), 19 s in.** Sir marks the Reason and says "apply it to I". Prompt: "Replace x by a+b−x: tap what √(10−x) becomes (one of 3)". Tiles: √x (right); √(2+x) (the b−x mistake: 10−(8−x)); √(10−x) (nothing replaced). The limits a = 2, b = 8 and the replacement x → 10−x are written only after the answer. The earlier version asked "x → ?" with 10−x on a tile, which the Reason on the board already gave away.
2. **s04, the paper's own MCQ with the bet** (`"paper": true`): the four options (A) to (D) in the paper's words and order; Sir names the answer by its words and its letter (R3).

What was added to the board (R9: every step Sir speaks is written): the limits a = 2, b = 8; x → a+b−x = 2+8−x = 10−x; 10−(10−x) = 10−10+x = x; the property in brackets under equation (2); the sum line 2I = ∫ (√(10−x)+√x)/(√x+√(10−x)) dx and "(numerator = denominator : fraction = 1)" before the teachers' line 2I = ∫ 1 dx; ∫ 1 dx = [x] from 2 to 8; 2I = 6, so I = 6/2. The copy holds every line of the teachers' model answer, in their order and words (`make_lesson.py` asserts it). `end.answer` shows the model answer on the end board.

After the final check (`review/final-check.md`): the line above the option card now reads "⇒ 2I = 6" (it was "= 6", which pushed the student to the wrong option), and the sentence "Hence, both (A) and (R) are true and (R) is the correct explanation of (A)." is flagged `"answer": true`, so the end Model answer shows it before "Answer : (A)".

Figures (redrawn for the figure rule: nothing covers anything, no decoration, every shape carries information from the question):
- `mirror`: a plain number line from 2 to 8 with x, a+b−x and the mid-point 5. The desk, ruler and paper of the old drawing are gone.
- `verdict`: text only. "Assertion (A): I = 3, true", "Reason (R): x → a+b−x, true", an arrow "explains", and "Answer : (A)" in its own free place. The cork board, pins and stamps are gone.
- `fig_desk.svg` is no longer used and was removed from the folder.

Style: hook `examiner`, opening `predict-first`, ending `recap-trap`; asks `tiles` (next-step) and `mcq` with bet (confidence-bet). `validate.py` 0 errors, `compare.py` passes, the three screen tests pass.
