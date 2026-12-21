# Step 4 · Write

**Who:** the `lesson-writer` agent. Complex figures can go to a `figure-artist` agent in parallel; the writer integrates them.
**In:** `plan.md`, `analysis.md`, the subject's `guide.md`, `rules/schema.md`, `rules/exam-first.md`, `rules/formats.md`, `rules/figure-guide.md`, `rules/lesson-rules.md`, an example lesson and `pipeline/tests/all-blocks/lesson.json` (every block in use).
**Out:** `lessons/<subject>/<id>/lesson.json` (and optionally `lessons/<subject>/<id>/make_lesson.py`, a generator script when the figure needs computed geometry, as in `lessons/physics/c12-prism-min-deviation-01/fig_prism.py`).

How:
1. Start from the plan's scene table. Write Sir's sentences in Hinglish first (`hi`), one sentence per entry. Then the Devanagari for the voice (`dev`: English words as spoken, numbers in words, commas where he should pause), then the English subtitle (`en`).
2. For each sentence, decide what appears on the board and at which word (`at` = sentence + fraction). The board is the exam copy: a one-line `write` (at most 44 characters), a `point` for an answer point, a `table` (or the subject's `journal` / `account`) for anything in columns, filled row by row with `reveal`.
3. Make the figures (`rules/figure-guide.md`): a computed SVG, a structure from SMILES, or an NCERT picture with your own pointer parts; named parts in the order Sir mentions them. Look at each one with `node pipeline/tools/render_svg.js`.
4. Write the asks: one short prompt, options with real mistakes. Every option has its own feedback line (praise + reason; or a nudge ending "phir socho").
5. Run `python3 pipeline/steps/step05_validate/validate.py <id>` and fix every error and warning, or justify a warning in `plan.md`. Then run `python3 pipeline/steps/step05_validate/compare.py <id>` and fix every error.

6. Build and play it: `python3 pipeline/steps/step07_build/build.py <id>`, then `node pipeline/steps/step08_test/test.js <id>` at the three sizes (`steps/step08_test/README.md`), and look at the contact sheets.

**Done when:** validate, compare and the three test runs all PASS.
