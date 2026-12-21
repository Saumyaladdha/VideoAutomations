# Step 9 · Review

**Who:** three reviewer agents that did NOT write the lesson, run in parallel. Fresh agents every round.
- `examiner`: marks the board copy against the teachers' model answer and the subject's format rules;
- `content-reviewer`: correctness, script, pedagogy, language, variety;
- `screen-reviewer`: looks at every contact sheet.

Add `variety-checker` too when the chapter already has other lessons.

**Before:**
- Run `python3 pipeline/steps/step09_review/export_script.py <id>`.
- Make sure `test/` holds exactly the three fresh runs (`390x844`, `360x640-wrong`, `1280x720`), newer than `index.html`. Delete any older test folders.

**In:**
- `question.json`, `lesson.json`, `script.md`
- `analysis.md`, `plan.md`
- `validate.json`, `compare.json`
- `test/*/report.json`, `test/*/sheet*.png`
- `pipeline/rules/review-checklist.md`

**Out:**
- **Each reviewer writes its own file:** `review/round-<N>-examiner.md`, `review/round-<N>-content.md` and `review/round-<N>-screen.md` (plus `round-<N>-variety.md`). Each ends with `Examiner verdict:` / `Content verdict:` / `Screen verdict:` PASS or FIX and numbered fixes. Two reviewers never write the same file.
- **The orchestrator (you) then appends to `review.md`:**

  ```
  ## Round <N>
  - Examiner: PASS/FIX: one-line summary (review/round-<N>-examiner.md)
  - Content: PASS/FIX: one-line summary (review/round-<N>-content.md)
  - Screens: PASS/FIX: one-line summary (review/round-<N>-screen.md)
  Fixes for the writer:
  1. …
  Verdict: PASS | FIX
  ```

  The **last** `Verdict:` line in `review.md` is the one that counts (`run.py` and `package.py` read it). PASS only when all reviewers say PASS.

**Loop** (at most 3 rounds; after that, stop and show the user what is left):
1. Give the numbered fixes to the `lesson-writer`. It applies them and appends `## Changes made (round <N>)` to `review.md`.
2. Run `python3 pipeline/run.py <id> --to test`. This reruns validate, compare, voice (only changed clips), build and the three tests.
3. Review again with fresh reviewers (round N+1). They read the earlier rounds, check that every earlier fix landed, and look for new problems.

A lesson goes to video only with `Verdict: PASS`.
