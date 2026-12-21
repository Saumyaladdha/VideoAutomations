# Step 3 · Plan

**Who:** the `lesson-planner` agent.
**In:** `analysis.md`, `question.json`, `rules/lesson-rules.md`, `rules/physics-coach-model.md`, `rules/variety.md`, the ledger `lessons/VARIETY.md` (run `python3 pipeline/steps/step03_plan/variety.py` first), and the `plan.md` / `lesson.json` of the other lessons in the same chapter.
**Out:** `lessons/<subject>/<id>/plan.md`.

First, a **marks table**: one row per mark step the examiner gives marks for, with its marks and who does it ("student", as an ask, or "Sir", told). At least half the mark steps, and always the final calculation, are the student's. Both example reviews failed first time because Sir did these steps himself.

Then the scene table, one row per scene:

| section | scene | tell / ask | what Sir explains or demonstrates | what is written on the board | ask kind + prompt | options (✓ / mistake each one catches) | why this ask, here |

Then three short paragraphs:
- **Explain-before-ask:** for every ask, what Sir shows first.
- **Variety:**
  - a table of the five style choices (hook, opening, skeleton, exam form, ending) and each ask's device, chosen from `rules/variety.md`. Prefer the least-used options in `lessons/VARIETY.md` that fit this question, and give a reason for any choice the ledger shows as already common;
  - the ask kinds and their positions (a slider, pick or catch only where it really teaches; see the budgets);
  - how this lesson differs from each other lesson in the chapter (hook, opening, device, ask points);
  - the run of `python3 pipeline/steps/step05_validate/compare.py` after the first draft is the check.
- **Length:** an estimate of minutes (aim 3 to 8; about 2.3 words per second).

Rules:
- 3 to 7 asks, only where marks are won or lost.
- The student does the formula steps.
- Never the same ask kind twice in a row (except mcq). Vary the correct option's position.
- No ask whose answer, or its substituted working, is already visible: on the board, in a word card, a slider label or the figure.
- Every ask is set up; bridge after every answer.
- Use the trap from the analysis at the moment it bites ("catch what Sir missed" works well when students stop early).
- Multi-part questions cover every part.
- End with the exam sheet and 2 to 3 remember points.

**Done when:** `plan.md` exists and lists every scene and ask with a reason.
