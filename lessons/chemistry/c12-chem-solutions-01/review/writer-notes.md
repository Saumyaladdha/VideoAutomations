# Writer notes · c12-chem-solutions-01

## 21 December 2026, 19:35 · fixes of final-check.md (Verdict FIX, 2 fixes)

Changed in `make_lesson.py` (then run, so `lesson.json` matches it), `fig_visual.py` and `fig_dimer.py`.

- Fix 1, done: `"answer": true` on the six board lines named (s03 K_2SO_4 → 2K^+ + SO_4^2− , so i = 3; s05 n, T = 298 K, the π substitution, = 4.89 × 10^−3 atm; s07 For S_x : 32 × x = 256, x = 8). The red caution and the small "C = n/V" note are left out. The end block now runs in lesson order with every line of the teachers' answer.
- Fix 1, end block at 1280x720: the block is about 237 px wide (shared player), so three lines broke inside a unit. I joined the units with no-break spaces (`mol L^−1`, `256 g mol^−1`, `= S_8`), as the osmotic-pressure line already did. On the board, at 360 wide, they are unchanged on one line. Now no unit is split at 1280x720 or 360x640.
- Fix 2, done: the s03 hint is "Ions likho: K ke kitne ions, aur sulphate ke kitne?" (dev and en as given). Clip `s03_hint` recorded again (speech check: pass).
- Polish, done (screen text only): the hook text is now "Three parts, five marks. Each part has one place where the mark is usually lost."; the s06 prompt is now "M_2 is a fraction : tap a term, then Top or Bottom"; the S_8 lens label is now "S_x : 256 g mol^−1" (fits inside the lens); the Given line for R keeps "L atm K^−1 mol^−1" together, so it no longer leaves "mol^−1" alone on a line; the shoes code is deleted from `fig_dimer.py` (`fig_dimer.svg` comes out byte-identical).
- Polish, not done: the s04 nudges and hint that say "Given me … dekho". Changing them changes spoken words (four clips), and the review marks it as polish only.
- Seen and not changed (shared player): the part headings in the end block wrap "· 2 / MARKS" at 1280x720. The pre-existing slow `s06_hint` (1.9 words a second) is flagged by voice.py; its words did not change, so I did not record it again.
