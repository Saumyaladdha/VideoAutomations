# Writer notes

## 21 Dec 2026, about 19:30: fixes from `review/final-check.md`

All changes made in `reshape_rules2.py` and `fig_v0nu.py`, then the scripts were run, so `lesson.json` matches them. No spoken words changed; no clip recorded.

1. Graph label: "slope = h/e" now stands above the line, left of the triangle (ink box x 189.7 to 268, baseline y 62), 14.6 units from the line and 14.7 from the triangle. New check in `fig_v0nu.py`: the label's box, taken as tall as the full 19 px font plus its descent, must be at least 8 units from `line` and `tri`.
2. End: `"figure": "photons"` removed from `end`. The model answer is whole from "MODEL ANSWER" to "Marks: 4 of 4" at 360x640, 390x844 and 1280x720; both `remember` lines kept (they fit).
3. Graph height: `H_VIEW` 230 → 229. The intercept label "−φ_0/e" moved up 1 unit so it keeps 8 units of margin inside the shorter view box. The 390x844 test now has `sizeChanges` empty.
- Polish done: s04 shows `line` at sentence 1.2, before the card (the paper says the graph is a straight line); `nu0` still comes with the answer, `tri` and `trl` after it.
- Polish not done: photons figure size "m" in s06 (layout risk at the ask; the labels are readable), and the three clips a little over the R8 times (would need new voice).

Checks: `validate.py` 0 errors, 1 warning (C8 on part (i), the written working R9 asks for). Three screen tests (19:24–19:26) finished with errors, overflow, hidden, sizeChanges, figure empty.
