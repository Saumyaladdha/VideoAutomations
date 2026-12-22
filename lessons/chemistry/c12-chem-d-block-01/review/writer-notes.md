# Writer notes · c12-chem-d-block-01

## 21 Dec 2026, about 19:25 (fixes from final-check.md)

1. Option D at 360x640: fixed in the shared player before this round; after the rebuild `hidden` is empty at all three sizes and row D shows whole (`360x640-wrong/02_ask-s01.png`).
2. Empty tube: `fig_tube.py` already drew `st1`/`st2` as the path `M176 82V128A24 24 0 0 0 224 128V82Z` with no clip-path, but `lesson.json` had been written before the new `fig_tube.svg` and still carried the clipped version. Ran `fig_tube.py` and `make_lesson.py` again; `lesson.json` and `index.html` now hold the new path (3 times) and no clipPath. The tube stays orange after the answer and in the "Earlier boards · 1" copy (`360x640-wrong/07_1-0-s02.png`, `06_after-s01.png`).
3. Copy line: now "CrO₄²⁻ and Cr₂O₇²⁻ interconvert : depends on pH" (no voice change). It fits on one line at 360x640.

Voice: nothing recorded again. The `intro` clip is 3.80 s for 9 words (2.95 words a second) in the last voice log; the earlier "too fast" flag is gone.
Not done: final-check fault 3 (half a line of the question card showing between the figure and the ask card at 360x640) is the shared player's layout; not listed as a fix.
validate 0 errors (warnings: a 47-character line, "open with Sir talking"); compare 0 errors; three tests PASS (hidden, overflow, figure all empty).
