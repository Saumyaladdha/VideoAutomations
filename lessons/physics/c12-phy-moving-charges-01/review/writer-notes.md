# Writer notes

## 21 Dec 2026, about 19:35: fixes from `review/final-check.md`

All changes made in `reshape_rules2.py` and `fig_loop-axis.py`, then the scripts were run, so `lesson.json` matches them. No spoken words changed; no clip recorded.

1. End card: `"answer": true` added to the eight copy lines named (s04 cos θ; s05 B = ∮dB cos θ and the direction line; s07 B_0 formula and substitution; s08 the ratio = 1/8; s09 the 2R line and x = √3 R). The model answer now shows part (b) as formula, substitution, B_0, ratio, 2R line, x = √3 R, x ≈ 17.3 cm, and part (a) has the cos θ line, the integral and the direction line.
2. Figure, part `cancel`: both crosses now sit 65 % of the way from P to the tips of dB⊥ and dB′⊥ (y 59.2 and 180.8), symmetric about the axis; the lower one is 12.3 units clear of the x dimension line's ticks. New checks in `fig_loop-axis.py`: symmetric, at least 6 units clear of the dimension line, clear of both arrowheads.
3. Polish, figure: dB_x is now dashed like dB_⊥ (same width and dash), so neither component is singled out before the s02 ask.
4. Polish, s02 card: the option texts are now `dBₓ` and `dB⊥` (Unicode subscript x; ⊥ written close). The player builds the list of choices as plain text and dropped the `_x` subscript ("dB x"); now it reads "dBₓ, dB⊥ or the whole dB". A true subscript ⊥ needs the player to keep `<sub>` in `pickNote` (runtime.js); reported, not changed.
5. Shared player notes (not changed here): the card slicing the last line of a board point at 360x640 at an ask, and the XP chip / first remember line under the end card when the model answer is tall.

Checks: `validate.py` 0 errors, 2 warnings (s07 board[6] a/b written on one line: it renders stacked; C8 16 lines for 2 marks: the written working). Three screen tests (19:26–19:29) finished with errors, overflow, hidden, sizeChanges, figure empty.
The model answer is now taller than the view: at 360x640 and 390x844 the end screen shows it down to "Marks: 5 of 5" and the first remember line sits under the card; at 1280x720 (`27_end.png`) the view stops in part (b), at the substitution line. The board scrolls, so nothing is lost, but this is the player's end-board placement for a long answer.

## 22 Dec 2026: rule T3, marks spread over the working (teachers' second review)

The Maths teacher (22 Dec): "Bas first or last step likhne ke full marks kar rakhe hai, jabki overall calculation par marks distributed hone chahie". `validate.py` failed part (a) (4 unmarked working lines before the × 2πR line) and part (b) (5 before B_0, 6 before x). Changed in `reshape_rules2.py`, then run. No spoken words changed (Sir names no mark in these scenes); no clip recorded.

- (a), 3 marks: dB ½ · the cancelling point 1 · `= μ0I/4π(x²+R²) · R/(x²+R²)^{1/2} ∮dl` ½ (new; was unmarked, so the end card's model answer also gains this line) · `B = … × 2πR` 1 → ½ · `B = μ0IR²/2(x²+R²)^{3/2}` ½.
- (b), 2 marks, the teachers' split kept (B_0 1, x 1), each spread: the substitution `= 4π × 10^−7 × 100 × 2 / 2 × 0.1` ½ (new) · `B_0 ≈ 1.26 × 10^−3 T` 1 → ½ · `x² + R² = 4R²` ½ (new: the line every right method writes after the cube root, past the 2R-is-r trap) · `x ≈ 17.3 cm` 1 → ½.
- One screen-text change, beyond the marks: the heading "Point where B = B_0/8:" now reads "Point where B falls to B_0/8:" (the question's words). With "=" in it, validate counted the heading as a working line, and the x working then had 6 counted lines before the answer; with ½ marks and 1 mark for x, no placement passes (one ½ in the middle can cover at most 2 + 1 + 2 lines). No timing, voice or answer text changed.
- Not changed: part (b) is still 16 copy lines for 2 marks (R10 warning, as before).
- Checks: `validate.py` 0 errors (2 old warnings). Three screen tests (19:34–19:38) clean. `copycheck.js`: the totals are right (all 5, none 0, half 4.5), but 6 overflow on step 2, the 1-mark "Resolve dB" point (not changed): at 360x640 its long text (shown as "Resolve dB dB has …", head and text run together) pushes the three choices out of the card. That is the shared copy-check card; reported, not changed here.
