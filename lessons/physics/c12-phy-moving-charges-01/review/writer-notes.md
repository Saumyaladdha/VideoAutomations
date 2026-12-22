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
