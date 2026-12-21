# Round v1 — visual-first review (fresh reviewer)

Lesson: c12-phy-moving-charges-01 · 5 marks · derivation (3) + numerical (2)

## What I checked

- Rules read: pipeline/rules/visual-first.md, figure-guide.md, schema.md, formats.md (length table), subjects/physics/guide.md; lesson.json, question.json, plan.md, review.md, fig_loop-axis.py, fig_field-graph.py.
- validate.py: PASS, 0 errors, 1 warning (s10 fraction: on screen it renders stacked, so it is harmless). 8.7 min is all speech including wrong-answer branches. **Main path: about 375 s** (intro 10 s, end 30 s), inside 290 to 440 s for 5 marks. 8 asks (two, tiles, pick, mcq, lightning, tiles, mcq, tiles): the maximum for 5 marks; no kind repeats back to back.
- Rhythm (main-path seconds at each ask): 27 · 76 · 117 · 155 · 185 · 238 · 272 · 326, then about 50 s to the end. Gaps: 49, 41, 38, 30, **53**, 34, **54** s. Three gaps go well past the 20 to 30 s the rule asks for.
- Opening: the intro, then s01 (8 s): Sir **paraphrases the question** ("Ek loop me current I hai; Biot-Savart law se uske axis par, centre se x door, field nikalna hai") over a board that is only the question card. Then s02 shows two text-only copies (Riya, Aman). The `two` ask counts as a playable moment within about 8 s of the intro. But there is **no picture of the situation for about 37 s**: the loop first appears in s03. Both other reworked Physics lessons (dual-nature, electric-charges) open on a figure, so the opening style is different from theirs, which is good. `two` is over its budget across the library (compare.py warning, 3 of 8).
- Every main idea has something to see: element field (figure built part by part, right-angle triangle on the answer); cancelling (dB′ from the opposite element, swap to ✗ marks and 2dB_x, which is the lesson's "try it"); cos θ (θ marked at the element); ∮ (the loop pulses); direction (B arrow); part (b) (B against x graph, B₀ and the B₀/8 level with "?"); last step (r = 2R labelled on the figure, then x = √3 R). Good.
- Physics of the figures: dB direction checked by hand. Top dl ⊙ with r = (x, −R) gives dl × r along (R, x): up and right, as drawn. Bottom dl ⊗ gives down and right, as drawn. The front half of the loop carries the current downward, consistent with ⊙ at the top and ⊗ at the bottom. B at P points away from the loop, matching the thumb rule. θ at the element lies between R and r, so cos θ = R/r is right. fig_field-graph.py asserts B/B₀ = (1 + x²/R²)^(−3/2) and puts the "?" at √3 R. The "?" gives no number away before s12. Correct.
- Copy against model_answer: all teacher lines are present with the same marks (½ + 1 + 1 + ½ + 1 + 1 = 5). The long ∮ line is split with an indent, which the challenge asked for. Added helper lines (r² = x² + R² on its own line, "N turns: N × the field of one loop", "= 4π × 10^{−4} T", the {1/2} step, x² + R² = 4R², the red "2R is r (dl to P), not x") are additions, not rewordings. Accepted in earlier rounds.
- Screens (sheets are newer than index.html): 390×844, 360×640-wrong and 1280×720 show nothing cut off or overlapping. Figure labels are readable. "2 dB_x" sits close to θ at 360 px but still reads. The stacked fractions in s07, s10 and s11 render correctly.
- Hinglish is natural; praise is a word plus a reason; every wrong option ends "phir socho".

## Fixes

1. **s01 + section "read" (opening is text only, and Sir reads the question).** Pin the figure in the first section: in s01 add `{"type":"fig","fig":"loop-axis","size":"s","at":0}` and `show` `loop` (at 0.2), `axis` (0.5) and `P` (0.7). Replace s01's sentence with a story line over the picture, not the question: hi "Dekho, is loop me current ghoom raha hai, aur ye point P uske axis par hai: yahan field kitna hoga?" (dev/en to match). Keep the three `mark`s on the card, timed to the words. In s03, change `show` of loop and P to `pulse`, since they are already visible; O, R, I, xdim, dl and r are still shown part by part. The student then sees the loop within the first 10 s, and the Riya/Aman cards refer to something visible.
2. **s10 → s11 (the step students skip is done by Sir; the gap is 54 s).** Move the ask from s10 to s11, so the count stays 8.
   - s10: drop the mcq. It only tests the calculator step from 4π × 10^{−4} to decimal. Sir says it as s10's last sentence ("4 pi lagbhag 12.56, to B naught lagbhag 1.26 into 10 ki power minus 3 tesla.") and writes `B_0 ≈ 1.26 × 10^{−3} T` (mark 1) on those words. Also cut s10[0], which reads the substitution line aloud while it is on the board; keep s10[1].
   - s11: cut sentence [3]. Add an mcq (device next-step), prompt "8 = 2^3. Take the cube root: (x^2 + R^2)^{1/2} = …", with these options:
     - 2R: ok, say "cube root se 8 ka 2, aur 3/2 power ka 1/2".
     - 8R: wrong, say "8 ka cube root lena chhoot gaya, phir socho".
     - 4R: wrong, say "8 ko 2 se divide kiya, cube root nahi liya, phir socho".
   - Move the `{R/(x^2 + R^2)^{1/2}} = {1/2}` and `(x^2 + R^2)^{1/2} = 2R` lines to "ans" / "ok:…".
   - The kind order becomes tiles (s09) → mcq (s11) → tiles (s12): no repeat in a row.
3. **s08–s09 (the gap from s07 to s09 is 53 s).** Cut s09[0], where Sir reads the Given data aloud even though the Given block shows it. Replace it with "Ab part (b): 100 turns ki coil." and put the `given` at 0.3. In s07 `ok_say`, drop the third sentence ("Aur do powers, 1 aur half, milkar 3 by 2"): the × 2πR line already shows it. This brings the gap to about 42 s. A further ask is not possible, because 8 is the maximum for 5 marks.
4. **s04 (the gap from s02 to s04 is 49 s).** Cut s04[0] ("Ab is element ka field, Biot-Savart law se."), because the "Field of one element" point says it. Put that point at 0.1 of the new s04[0].
5. **end (the analogy has nothing to see).** Set `"figure": "field-graph"` on `end`, so the wireless-charger line ("phone thoda uthao to charging ruk jaati hai") plays over the steep fall of the B against x curve. That gives the daily-life analogy something to see, as visual-first §0b asks.

Visual verdict: FIX
