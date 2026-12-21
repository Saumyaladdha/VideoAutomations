# Step 5 · Validate (and 5b · Compare)

**Who:** scripts.

- `python3 pipeline/steps/step05_validate/validate.py <id>` checks:
  - the schema;
  - the three languages, sentence by sentence;
  - banned phrases and Hindi words that have an English replacement;
  - board line length, and the share of items timed mid-sentence;
  - figure parts and picks;
  - ask rules: options, feedback lines, the correct position varying, kinds not repeating;
  - the answer not visible before its ask:
    - error if it is on the board in the same section;
    - warning if it shows earlier in the lesson (an earlier board line, a slider label or status, a word card);
  - the source label: it must come from `question.json`. With no exam source given, it must be "Practice question" (never "CBSE pattern", "Sample" or a year);
  - length;
  - that no other lesson asks at the same points.
- `python3 pipeline/steps/step05_validate/compare.py <id>` checks overlap with the other lessons of the same chapter (strict: errors block; `--all` makes every lesson strict). Lessons of other chapters are always checked for copied wording, as warnings:
  - the same tell/ask pattern or ask positions;
  - the same opening, closing or hook;
  - repeated sentences;
  - the same remember points;
  - copied figures.

Both write a JSON report beside the lesson and mark `status.json`. **Errors block** the pipeline. **Warnings** must be fixed or justified in `plan.md`; the reviewer reads them.
