# Visual review, round v1: c12-math-determinants-01 "Three bills, one matrix"

Fresh reviewer (did not write the lesson). lesson.json was not edited.

## What I checked

- Read: `pipeline/rules/visual-first.md`, `figure-guide.md`, `schema.md`, `subjects/maths/guide.md`, the lesson's `question.json`, `plan.md`, `review.md`, `fig_scene.py`, `fig_adj.py`, and the two other Maths lessons' `style` and first asks.
- `validate.py`: PASS, 0 errors, 4 warnings (the known "three = on one line" lines, which follow the bank's grouping). About 8.1 min of speech in all. Main path about 314 s (limit 320 s for 4 marks). 6 asks, which is the most the 4-mark table allows.
- `compare.json`: 0 errors. Warnings: `pick` is in 2 of 3 Maths lessons (budget 1 in 2), `cell` in 2 of 3 (budget 1 in 3), and the devices `where-on-figure` and `where-in-grid` are each in 2 of 3.
- I rendered every figure (`render_svg.js`): shop, bills, expand, minor, adj. All numbers are right. Rows 5 3 1 / 2 1 3 / 1 2 4 and totals 160, 190, 250 match the question. The expand minors 4−6, 8−3, 4−1 are right. The struck-out cells in the minor figure are right for every A_ij. The cofactor and adj A grids match the model answer. I recomputed |A| = −22 and all nine cofactors myself.
- The copy against `question.json` model_answer: every teachers' line is there, in their words and order. Only the line breaks differ, plus the one `sm` working line for A_21, which was accepted in earlier rounds. Part totals are 1 + 1 + 2 = 4, split ½ + ½ | ½ + ½ | 1 + ½ + ½ by the guide's working rule. All correct.
- Screens: all three test runs are newer than index.html (18:22) and finished with 0 errors, 0 overflow, 0 hidden and 0 size changes. I looked at every contact sheet: 390x844 (4), 360x640-wrong (5) and 1280x720 (4).

## Findings against visual-first.md

- **Opening (rule 1).** Good: the shop picture starts drawing at 0.1 s of s01, part by part (shelf, buyers with bills, items, totals, `₹ ?` tags). Sir tells it as a story and does not read the card. The bill phrases are underlined as he names each buyer.
- **Own game in its subject (rule 1).** This fails. `c12-math-vectors-01` also opens with a picture of the real scene (`route`), and its first ask is a `pick` on that picture in s02. This lesson has the same shape: scene picture, then a `pick` on it in s02. compare.py flags `pick` and `where-on-figure` for exactly this reason. Only the label differs ("draw-first" against "real-scene-first").
- **Something to see for each main idea (rule 2).** Mostly good: bills → grid, the expansion with strike-outs, the sign grid, and cofactors → adj A. The gap is s08. Sir speaks six cofactor sums (about 34 s: "12 minus 2 is 10, sign minus…"), but the `minor` figure shows only highlights and strike-outs. None of the arithmetic or results appears on the figure, and the copy line comes only at the end of each row. The student hears the numbers without seeing them.
- **Hands busy every 20 to 30 s (rule 3).** Main-path gaps between asks, with the praise line counted:
  - s02 → s03: about 25 s. OK.
  - s03 → s05: about 61 s (s04 is 26 s of talk).
  - s05 → s07: about 47 s (s06 is 30 s).
  - s07 → s09: about 71 s (s08 is 34 s of spoken arithmetic, s09 is 26 s). This is the worst stretch.
  - s09 → s10: about 37 s.
  The cap of 6 asks is used up, so the fix is to cut talk and move asks to where the student does a real step, not to add asks. The s07 `cell` ask ("which cell is +") is the weakest task in the lesson. A student taps a sign but computes no cofactor, even though the chapter's trap is the cofactor sign (guide §5).
- **Fun and discovery (rule 0).** The lesson has no prediction before the key idea, and nothing that the picture pays off at the end. The hook says "three prices", but the student never guesses or sees a price.
- **Answer given away.** The word card "instrument box" says "its price is ₹ z". That is the answer to the s02 pick, and the card can be opened before the ask. Colours give nothing away: the adj dashed cells are navy, and the green −5 appears only on `ans`.
- **Correctness of speech.** s01 sentence 2 says "aur OR me A inverse". A inverse is part (iii) (a). OR is the alternative to it, so the sentence names the parts wrongly.
- **Screens.** At 360 (`360x640-wrong/48_4-0-s09-ok.png`), the red stamp "Not moved = not adj A" runs off the right edge of the board ("A" is cut) and sits over the "adj A" title of the right grid. 390 and 1280 are fine. No other cut, crowded or overlapping screen. The known [player] item remains: the end card covers the lower rows of the final matrix as the end begins (390/39, 360/57). The finished answer is visible just before that.
- **Length and Hinglish.** Main path 314 s, within the 320 s limit. The Hinglish is natural. No ask kind repeats in a row.

## Fixes

1. **s02 (and s01/end): replace the scene `pick` with a guess-first `estimate`, so the opening differs from vectors-01 and pays off at the end.** Ask: `kind` "estimate", `device` "estimate-first", prompt "Guess: what does one instrument box cost?". Settings: `min` 0, `max` 100, `step` 5, `unit` "₹", `answer` 50, `close` 10. `far_say`, one sentence: "Ankur ke 4 boxes hi ₹ 250 se kam me aa gaye, to ek box kitne tak ho sakta hai, socho." On ok, Sir names x, y, z (respectively) and the Let line is written at "ok:…" as now, with `tz/tx/ty` shown at "ok:". Keep the figure's `data-pick` areas or drop them. End: add one sentence and a status or end-card line, "X = A^{−1}B: pen ₹ 10, bag ₹ 20, box ₹ 50: your guess?", and keep it off the copy. Check X = A^{−1}B = (10, 20, 50), and keep the main path ≤ 320 s, using the cuts in fix 3. Set `style.hook` to an estimate/predict hook not used by the other two Maths lessons, then rerun compare.py. This also clears the `pick` / `where-on-figure` budget warnings.
2. **s07/s08: replace the `cell` sign-tap with a cofactor the student computes, placed inside the long s08 stretch.** Split s08:
   - s08a: Sir does A_21 (the `sm` working line) and A_22. sr2 is shown with one spoken line, "row 2 ke signs minus, plus, minus".
   - The ask: `mcq` with `"bet": true`, `device` "units-or-sign", prompt "A_{23} = ?". Options: −7 (ok), 7 ("sign of the place lost… phir socho."), −13 ("wrong row and column struck out… phir socho."). One-sentence `sure_say`.
   - s08b: row 3. The copy line `A_{21} = −10, A_{22} = 19, A_{23} = −7` is written at "ok:", unchanged.
   Drop s07. That leaves 6 asks: estimate, mcq, tiles, mcq-bet, pick, mcq. It clears the `cell` budget warning, and the 71 s gap becomes about 25 s + 35 s.
3. **figure `minor` (fig_scene.py) + s06/s08 speech: put the arithmetic on the board, and cut what is now said twice.** In `minorfig()`, add to each `x{i}{j}` part a line under the two grids in the sign's colour (`t3` plus, `t4` minus): `A21 = −(12 − 2) = −10`, `A22 = +(20 − 1) = 19`, … `A33 = +(5 − 6) = −1`. Make H about 206. Assert each value against the cofactor matrix, then rerun with `--write`. Then shorten the s08 sentences to the results only ("A 2 2: 20 minus 1, 19.") and trim the row-1 recitation in s06 sentences 2–3. The expand figure already shows 4−6, 8−3 and 4−1, so one short sentence is enough there. The aim is to save about 12 to 15 s, which pays for fix 1's end line.
4. **s09 stamp: it is cut off at 360 and covers the "adj A" title.** Shorten the text to "Unmoved = no marks", or another text of 18 characters or fewer, or move it under the grids beside the status. Check `360x640-wrong` at the s09-ok screen.
5. **words → "instrument box": remove the giveaway.** Change the third field to "One of the three items on every bill." (no "₹ z").
6. **s01 sentence 2: fix the part names.** Use hi "…pehle AX equal to B banao, phir determinant A, aur teesre part me A inverse." Use matching dev "…फिर डिटर्मिनेंट ए, और तीसरे पार्ट में ए इनवर्स।" and en "…first AX = B, then |A|, and in part three A inverse."

After the fixes: validate.py, compare.py, build.py, and the three test.js runs, then look at s02, s08, the s09 stamp at 360, and the end.

Visual verdict: FIX
