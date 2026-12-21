---
description: Review one or more built lessons with the content and screen reviewers and write review.md.
argument-hint: <lesson ids…>
---
Review: $ARGUMENTS

For each id:
1. `python3 pipeline/steps/step09_review/export_script.py <id>`
2. If `test/` is missing or older than `index.html`, run `python3 pipeline/run.py <id> --from test --to test`.
3. Launch `content-reviewer` and `screen-reviewer` in parallel, then `variety-checker` if the chapter has other lessons.
4. Each writes `review/round-<N>-*.md`. Append the round summary to `lessons/<subject>/<id>/review.md`, ending with `Verdict: PASS` or `Verdict: FIX` and the numbered fixes (see pipeline/steps/step09_review/README.md).

Do not fix anything in this command: report the verdicts and the top fixes.
