---
description: Make guided lessons from the teachers' question bank (a subject and chapter, a picks file, an input file, or lesson ids). Any subject.
argument-hint: <input file in input/ | lesson ids…> [--no-video]
---
Run the lesson pipeline end to end for: $ARGUMENTS

Rules version 2 applies (`pipeline/rules/teacher-review.md`): every new lesson declares `"rules": 2`. Make ONE lesson of a subject first and stop for the teacher's approval before the rest (`docs/HOW-TO-MAKE-A-CHAPTER.md`).

Follow `CLAUDE.md` § "Running a batch" exactly:
1. Intake (`python3 pipeline/steps/step01_intake/intake.py <file>`); list the new lesson ids and their chapters.
2. For each lesson, in parallel:
   - `pyq-analyst` → `analysis.md`
   - `lesson-planner` → `plan.md`
   - `lesson-writer` → `lesson.json` (passes validate + compare)
   Plan lessons of the SAME chapter one after another, so each planner sees the others' plans.
3. `python3 pipeline/run.py <ids> --to test`
4. `export_script.py`, then `content-reviewer` + `screen-reviewer` in parallel → `review.md`. Fix loop: at most 3 rounds.
5. Video, one lesson at a time (it records in real time):
   - `python3 pipeline/run.py <id> --from video --to videocheck`;
   - then a fresh `video-reviewer`, and append `Video verdict:` to `review.md` (pipeline/steps/step10_video/README.md); at most 2 video rounds;
   - then `python3 pipeline/run.py <id> --from package`.
6. Report:
   - a table (video number, title, chapter, asks, length, verdicts, folder)
   - anything that stopped and why
   - voice requests left today

Respect the voice quota (about 25 lessons a day). If it runs out, finish everything else and say which lessons still need voice.
