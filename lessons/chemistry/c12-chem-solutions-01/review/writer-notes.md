# Writer notes · c12-chem-solutions-01

## 21 December 2026, 19:35 · fixes of final-check.md (Verdict FIX, 2 fixes)

Changed in `make_lesson.py` (then run, so `lesson.json` matches it), `fig_visual.py` and `fig_dimer.py`.

- Fix 1, done: `"answer": true` on the six board lines named (s03 K_2SO_4 → 2K^+ + SO_4^2− , so i = 3; s05 n, T = 298 K, the π substitution, = 4.89 × 10^−3 atm; s07 For S_x : 32 × x = 256, x = 8). The red caution and the small "C = n/V" note are left out. The end block now runs in lesson order with every line of the teachers' answer.
- Fix 1, end block at 1280x720: the block is about 237 px wide (shared player), so three lines broke inside a unit. I joined the units with no-break spaces (`mol L^−1`, `256 g mol^−1`, `= S_8`), as the osmotic-pressure line already did. On the board, at 360 wide, they are unchanged on one line. Now no unit is split at 1280x720 or 360x640.
- Fix 2, done: the s03 hint is "Ions likho: K ke kitne ions, aur sulphate ke kitne?" (dev and en as given). Clip `s03_hint` recorded again (speech check: pass).
- Polish, done (screen text only): the hook text is now "Three parts, five marks. Each part has one place where the mark is usually lost."; the s06 prompt is now "M_2 is a fraction : tap a term, then Top or Bottom"; the S_8 lens label is now "S_x : 256 g mol^−1" (fits inside the lens); the Given line for R keeps "L atm K^−1 mol^−1" together, so it no longer leaves "mol^−1" alone on a line; the shoes code is deleted from `fig_dimer.py` (`fig_dimer.svg` comes out byte-identical).
- Polish, not done: the s04 nudges and hint that say "Given me … dekho". Changing them changes spoken words (four clips), and the review marks it as polish only.
- Seen and not changed (shared player): the part headings in the end block wrap "· 2 / MARKS" at 1280x720. The pre-existing slow `s06_hint` (1.9 words a second) is flagged by voice.py; its words did not change, so I did not record it again.

## 22 Dec 2026: rule T3, marks spread over the working (teachers' second review)

The Maths teacher (22 Dec): "Bas first or last step likhne ke full marks kar rakhe hai, jabki overall calculation par marks distributed hone chahie". `validate.py` failed part (ii): 3 unmarked working lines (T = 298 K, the π substitution, = 4.89 × 10^−3 atm) before the "∴ Osmotic pressure" line. Changed in `make_lesson.py`, then run.

- (ii), 2 marks: formula ½ · C ½ (both as before) · `π = 3 × 6.67 × 10^−5 × 0.082 × 298` ½ (new) · `∴ Osmotic pressure of the solution = 4.89 × 10^−3 atm` 1 → ½. Moving ½ off the answer line was the only way: with the answer at 1, every other placement either breaks the sum of 2 or leaves 3 unmarked lines before C or the substitution.
- Sir named the moved mark ("Therefore wali line unit ke saath: poora 1 mark."), so the s05 sentence is now "Therefore wali line unit ke saath: half mark, aur values wali line par bhi half." (en: "The 'therefore' line with its unit: half a mark, and the values line earns half too."). Clip `s05` recorded again.
- (i) and (iii) unchanged (they pass T3; (iii) keeps the teachers' ½ + ½ + 1, and Sir says "S_8, 1 mark").
- Checks: `validate.py` 0 errors (2 old warnings). Speech check 29 of 29. Three screen tests (19:35–19:38) clean. `copycheck.js`: the totals are right (all 5, none 0, half 5), but 2 overflow on step 1, the long part (i) point (not changed): at 360x640 its text pushes "Yes, I wrote it" / "Not written, or wrong" under the bottom bar. That is the shared copy-check card (no scroll or cap for a long point); reported, not changed here.
