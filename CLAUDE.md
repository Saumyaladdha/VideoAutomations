# Lesson pipeline (all subjects): instructions for Claude

This folder turns **board questions** (CBSE Class 12: Physics, Chemistry, Maths, Biology, Accountancy, Business Studies, Economics, History, Geography, Political Science; and Class 10 Physics) into **guided video lessons**. In each lesson:
- "Sir" explains in Hinglish voice;
- a white board fills in with the student's **exam copy** as he speaks;
- the student answers small asks along the way.

Every lesson is DATA (`lesson.json`), played by one shared player. You (Claude) do the thinking steps; scripts do the mechanical ones. The folder is still named `physics/` for historical reasons; it holds every subject.

**One shared core, one folder per subject.** `pipeline/` is what every subject uses. `subjects/<slug>/` holds what is special to one subject: `profile.json` (settings the code reads), `guide.md` (the subject's prompt: nuances pattern by pattern and chapter by chapter), `playbook.md` (the research), `checks.py` (its own rules), `blocks.js` (its own board blocks), `tools/`. Spec: `pipeline/rules/subjects.md`.

When the user says *"run for these questions"*, *"make lessons for <subject>"*, or `/make-lessons …`, follow **Running a batch** below.

## The 11 steps

Each step has a folder `pipeline/steps/stepNN_name/` with its guide (`README.md`) and its script.

| # | Step | Done by | Folder | Output in `lessons/<subject>/<id>/` |
|---|------|---------|--------|---------------------------|
| 1 | Intake | `pick.py --make` (bank picks) or `intake.py` (a batch file) | `step01_intake` | `question.json` |
| 2 | Analyse | agent `pyq-analyst` | `step02_analyse` | `analysis.md` |
| 3 | Plan | agent `lesson-planner` (+ `variety-checker`) | `step03_plan` | `plan.md` |
| 4 | Write | agent `lesson-writer` (+ `figure-artist`) | `step04_write` | `lesson.json` |
| 5 | Validate + compare | `validate.py`, `compare.py` (they run the subject's `checks.py`) | `step05_validate` | `validate.json`, `compare.json` |
| 6 | Voice | `voice.py` (Gemini TTS, the subject's teacher persona) | `step06_voice` | `audio/*.mp4`, `dur.json` |
| 7 | Build | `build.py` (adds the subject's board blocks) | `step07_build` | `index.html` |
| 8 | Test | `test.js` ×3 sizes (via `run.py`) | `step08_test` | `test/*/sheet*.png`, `report.json` |
| 9 | Review | agents `examiner` + `content-reviewer` + `screen-reviewer` | `step09_review` | `review.md` (Verdict) |
| 10 | Video + video check | `record.js`, `videocheck.py`, agent `video-reviewer` | `step10_video` | `video/<id>.mp4`, `video/videocheck.md`, `review.md` (Video verdict) |
| 11 | Package | `package.py` | `step11_package` | `output/Video NN - Class N Chapter - Title/` |

`python3 pipeline/run.py <ids…> [--from STEP] [--to STEP]` runs the code steps in order. `status.json` in each lesson folder records the state of every step.

## Running a batch

1. **Pick and intake.** Questions come from the teachers' bank: the chapter-wise bank `data/sme-cbq/chapters/` (8,273 questions; read its `README.md` for what each subject's data holds: `pick.py --bank <subject> --chapter N`, `--show <id>`, `--draft <id>`, then `--make data/picks/chapters/<subject>.json`) and the earlier bank `data/sme-cbq/` (competency-based questions with model answers). A picks file `data/picks/<subject>.json` copies them exactly; `python3 pipeline/steps/step01_intake/pick.py --make data/picks/<subject>.json` creates the lesson folders. To choose by pattern or marks, `pick.py --patterns <subject>` and `pick.py --subject … --pattern … --marks …` show what the 19,468 past-year questions in `data/pyq-bank/` contain. (A pasted batch still works: save it in `data/input/` and run `intake.py`.)
2. **Analyse.** One `pyq-analyst` per question, all in parallel. The teachers' model answer is the answer of record; the analyst re-verifies it. Stop any question the analyst flags as wrong or ambiguous, and tell the user.
3. **Plan.** `lesson-planner` for each lesson.
   - First run `python3 pipeline/steps/step03_plan/variety.py` to refresh the ledger `lessons/VARIETY.md`; every planner reads it.
   - Lessons of **different** chapters: plan in parallel. Lessons of the **same** chapter: one after another, so each planner reads the plans already made.
   - Give each lesson a different interaction; a slider or any other prop must not repeat from lesson to lesson.
4. **Write.** `lesson-writer` per lesson, in parallel (a `figure-artist` for a hard figure). Each must finish with `validate.py`, `compare.py`, `build.py` and the three `test.js` runs passing.
5. **Review (before voice, so no voice is wasted on words that will change).** `python3 pipeline/steps/step09_review/export_script.py <id>`, then `examiner`, `content-reviewer` and `screen-reviewer` in parallel (fresh agents, never the writer).
   - Each writes `review/round-<N>-<name>.md`. You append the round summary to `review.md`, ending `Verdict: PASS` or `Verdict: FIX` with numbered fixes. The last Verdict line counts.
   - On FIX: `lesson-writer` applies the fixes and reruns the checks; review again with fresh reviewers. **At most 3 rounds**, then stop and show the user the remaining issues.
6. **Voice, build, test:** `python3 pipeline/run.py <ids…> --from voice --to test`. Then the **final check**: a fresh agent that neither wrote nor reviewed the lesson follows `pipeline/steps/step09_review/final-check.md` and writes `review/final-check.md` (`Verdict: PASS | FIX`). On FIX a writer fixes (never writing a verdict) and a new fresh agent re-checks. You never write a verdict yourself. Only a PASS lesson goes to a teacher or the review page (`build_hub.py --finished`).
   - `voice.py` records up to 5 clips per request and cuts the take at the pauses, so the daily quota (about 90 requests) covers roughly 25 lessons. Only changed clips are recorded again.
   - If `voice` stops for quota, continue other lessons and tell the user which ones need voice tomorrow.
7. **Video.** `python3 pipeline/run.py <id> --from video --to videocheck`. One lesson at a time: recording runs in real time.
   - The Mac must stay awake with the lid open; the script runs `caffeinate`.
   - `videocheck.py` measures the video (sound, black or frozen picture, dead air, lines cut off) and a speech check compares every voice clip with the script.
   - Launch a fresh `video-reviewer`. It writes `review/video-round-<N>.md`. You append to `review.md`:

     ```
     ## Video review (round <N>)
     - Video check: PASS/FIX · <E> errors · <W> warnings (video/videocheck.md)
     - Video review: PASS/FIX: one-line summary (review/video-round-<N>.md)
     Video verdict: PASS | FIX
     ```

   - On FIX, apply each fix by its tag: `[lesson]` lesson-writer, then step 9 again; `[voice]` `voice.py <id> --only <clip> --force`; `[player]` fix the shared player, or add it to KNOWN-ISSUES.md; `[record]` record again. At most 2 video rounds.
8. **Package:** `python3 pipeline/run.py <id> --from package`. Needs `Verdict: PASS` and `Video verdict: PASS`.
9. **Report** a table: subject · title · chapter · marks · pattern · asks (kinds) · length · review rounds · folder. Then anything not finished and why. Then the next command.

**A new subject, or a subject whose bank grew:** write or refresh `subjects/<slug>/` (profile, guide, checks) from the teachers' bank and `data/pyq-bank/patterns.json`, check it with `python3 pipeline/tools/check_subject.py <slug>`. A new board block goes in `subjects/<slug>/blocks.js` (or `pipeline/player/blocks.js` if every subject needs it) and into `pipeline/tests/all-blocks/`, which must pass `test.js` at the three sizes.

After each batch (or when the same review fix keeps coming back), offer `/audit-pipeline`.

## Quality bar (summary: the full rules are in `pipeline/rules/`)

Read `pipeline/rules/lesson-rules.md` and `pipeline/rules/teacher-review.md` before writing or reviewing anything. The second file is **rules version 2**: what the subject teachers said about the first lessons (21 December 2026), and it wins where the two disagree. Every new lesson declares `"rules": 2`. The analysis behind it: `docs/teacher-review-2026-12.md`. The essentials:

- **Length follows the marks** (rules v2, R6). 1 mark: at most 75 s of voice and 1 or 2 asks. 2 marks: 120 s, 2 asks. 3 marks: 150 s, 2 or 3. 4 marks: 210 s, 3 or 4. 5 marks: 240 s, 4. 6 marks: 300 s, 4 or 5. 8 marks: 360 s, 5. The first ask comes within 20 s. Sir never talks more than 45 s at a stretch.
- **Every ask earns a mark** or is the trap. No warm-up asks, no guessing a plain fact, at most one ask in three is choose-one.
- **The outsider test.** Someone who has not studied the chapter must not be able to answer an ask from the screen: no finishing arithmetic Sir has set up ("divide by 3"), no reading off the board. The student does the step that needs the chapter (the formula, where each term goes, the sign, the reason); wrong options are what real mistakes give.
- **Short feedback.** After a right answer: one word and the reason, 15 words at most. After a wrong answer: one nudge of 18 words at most. The end is 10 s at most.
- **Marked like an examiner** (rules v2, R13: the teachers' second review). In "I solved it → Check your copy" an MCQ or assertion–reason answer is 1 or 0 and the letter alone earns it; a formula written halfway earns 0; marks are spread over the working (formula, substitution, main step, answer), at most 1 a line, adding up to each part's marks; every OR alternative is taught as its own part (`"alt"`) and the check asks which one the student wrote; the question on screen is the whole case. `validate.py` (C14) and `copycheck.js` (C15, part of the test step) enforce it.
- **Everything Sir works out is written**, and each part ends with its exam answer in points with the marks.
- **The paper's own options and letters** when a part is an MCQ; Sir names an option by its words and its letter.
- **Class 12.** The student is 17, a few weeks from the board exam: the book's term first, in the book's words; no childish stories or pictures; a clean screen (the figure, the lines being written, one card).
- **A teacher first.** One lesson of a subject goes to its teacher (`docs/teacher-review/review-form.md`) before the rest of that subject is made. A teacher's fault report becomes a check in the same week.

- **Voice Hinglish, screen English.**
  - Sir speaks Hinglish with everyday English words ("small", "double", "inverted", "equal", "position"), not their Hindi translations.
  - Years are said in English: 1991 is "nineteen ninety-one" (नाइनटीन नाइनटी वन in `dev`), never "unnees sau ikyaanve". `validate.py` fails a Hindi year.
  - Everything written on screen is English. No Devanagari on screen, ever.
  - Subtitles and Sir's speech bubble are English by default (each sentence's `en`); the student can switch them to Sir's own Hinglish words.
- **One continuous board** (`rules/physics-coach-model.md`):
  - Nothing vanishes, the board only grows and glides downward, and the figure stays pinned at the top.
  - What Sir says is written as he says it, mostly mid-sentence.
  - Part headings keep each screen light.
- **Teach, then ask.**
  - Explain or demonstrate before every ask, and never ask what is already on the board.
  - Students do the mark-winning steps.
  - Asks of different kinds, as many as the marks allow (rules v2, R6), each with real-mistake options and a reasoned answer.
  - Kinds: mcq, tiles, pick, catch, slider, plus the signature interactions examine, order, sort, estimate, circuit, aim, two, lightning and the bet.
  - Every lesson has at least one signature interaction that fits its question and differs from recent lessons (`rules/variety.md`, `rules/schema.md`).
  - Praise = word + reason; a wrong answer gets a nudge ending "phir socho".
- **Bridge every turn.** After each answer: recall, bank, next step, pre-empt a doubt, or caution. No abrupt jumps.
- **Every lesson differs** (`pipeline/rules/variety.md`).
  - The player, Sir, the board and the teach-ask-bridge habit stay the same.
  - The hook, opening, part structure, exam write-up, ending and the device behind each ask change. Each lesson declares them (`style`, `ask.device`).
  - `compare.py` checks them against the whole library, with budgets such as a slider in at most 1 of 3 lessons.
  - In the same chapter: never the same ask positions, kind order, hook or opening.
  - Planners pick from the least used in `lessons/VARIETY.md`.
- **Exact, in every subject.** Every number is verified in Python and every fact against NCERT; the subject's conventions (its `guide.md`) are followed; the trap of the question is named. The teachers' model answer is the answer of record.
- **The board is the exam copy** (`pipeline/rules/exam-first.md`, `formats.md`): Given and To find for numericals, headed points for theory, the journal or account format in Accountancy, sub-parts for a case; marks beside the lines; length follows the marks.
- **Screens.**
  - Nothing cut off, overlapping or crowded at 360×640, 390×844 and 1280×720.
  - Sizes never jump when a card opens; motion is smooth.
- **Video.**
  - The voice says exactly the script (speech check).
  - At every moment, the board shows what Sir has just said, and nothing he has not reached.
  - No dead air, no frozen picture while Sir talks.
  - It opens on the question and ends on the end card.

## Never

- Never print, log, commit or put into any page the Gemini API key. It lives in `~/.config/physics-pipeline/gemini.key` (or env `GEMINI_API_KEY`).
- Never invent an exam year or source. Use what the input says, or "Practice".
- Never make a lesson from a question you wrote yourself. Lessons come from the teachers' bank (`data/sme-cbq/chapters/`, guide in its `README.md`) or from a question the user gives. What a question must carry before it can become a lesson: `data/DATA-REQUIREMENTS.md`.
- Never let the agent that wrote a lesson review it.
- Never package a lesson whose `review.md` is not both `Verdict: PASS` and `Video verdict: PASS` (only `--force` for a demo draft, which is marked draft).
- Never overwrite another lesson's folder, and never edit `pipeline/player/` or a `subjects/` folder for one lesson: they are shared.
- Never change the wording of a teachers' bank question or model answer silently: report the error and the correction.
- Never write to the NCERT table or any AWS resource: `pipeline/tools/ncert.py` only reads.
- Never send personal details (names, emails) to outside services.
- Never write or delete anything in S3: access is read-only.

## Where things are

```
physics/                     (the project root; all subjects)
  CLAUDE.md  README.md
  PLAY.html                  one page that opens every built lesson and the reference videos (made by pipeline/tools/build_index.py; rebuild it after lessons are rebuilt)
  reference-videos/          a few lessons recorded as mp4 with sound
  docs/                      the teachers' review (what they said, causes, fixes, checks), the review form, how to make a chapter, how the code is structured, the change log
  data/                      everything that comes in
    sme-cbq/chapters/        THE QUESTION BANK (final data, 21 Dec 2026): 8,273 teachers' CBQs, 129 chapters, 10 subjects; per subject: source/, chNN-*.md, chNN-*.json, images/. Start at its README.md and INDEX.md
    sme-cbq/raw, pages/      the earlier bank the first 30 lessons were made from (source files, page images, text)
    pyq-bank/                19,468 past-year questions, parsed and marked by pattern (patterns.json, out/<subject>.json)
    picks/<subject>.json     the questions chosen for lessons, copied exactly from the teachers' bank
    input/                   pasted question batches (format: data/input/README.md)
    maps/                    country outlines and rivers for map.py (Natural Earth, public domain; India's official boundary)
  subjects/<slug>/           what is special to one subject: profile.json, guide.md, playbook.md, checks.py, blocks.js, tools/
  pipeline/                  what every subject shares
    run.py                   runs the code steps in order
    steps/stepNN_name/       one folder per step: its README (the guide) and its script
    shared/                  common.py (folders, lessons, clips), subjects.py (profiles, formats, the 16 patterns)
    player/                  the lesson player: engine, runtime, asks, blocks (points, tables), styles
    rules/                   lesson-rules, teacher-review (rules version 2), exam-first, formats, schema, subjects, figure-guide, variety, review-checklist
    tools/                   ncert.py (NCERT text and figures, also from a chapter PDF), map.py (accurate maps with pins), scene.py (scenes for
                             the opening), render_svg.js, check_subject.py, build_hub.py (the review page), build_index.py (PLAY.html), import_cbq.py (the chapter-wise bank), build_playbooks.py
    tests/                   silent lessons that exercise every ask (all-asks) and every board block (all-blocks)
    research/                CBSE papers, marking schemes, what a competency-based question is
    KNOWN-ISSUES.md          small open issues found in reviews (add new ones here)
  lessons/<subject>/<id>/    the working folder of one lesson (drafts, tests, audio)
  lessons/VARIETY.md         what every lesson uses and what is least used
  output/                    finished videos and the pages published for review
  .claude/agents/            pyq-analyst, lesson-planner, lesson-writer, figure-artist, examiner, content-reviewer,
                             screen-reviewer, variety-checker, video-reviewer, pipeline-auditor
  .claude/commands/          /make-lessons, /review-lesson, /review-video, /pipeline-status, /audit-pipeline
```

Examples to copy the quality of:
- `lessons/physics/c12-tir-bulb-tank-01` (exam-first numerical)
- `lessons/physics/c10-electricity-parallel-01`, `lessons/physics/c12-prism-min-deviation-01` (finished videos)
- `pipeline/tests/all-blocks/lesson.json` (every board block in use)

Lesson id format: `c<class>-<subject code>-<chapter-slug>-<NN>`, e.g. `c12-chem-haloalkanes-01` (codes: phy, chem, math, bio, acc, bst, eco, hist, geo, pol). Older Physics ids have no subject code.

Tools needed:
- python3 (standard library only for the steps; `pipeline/.venv` holds RDKit and PyMuPDF for the figure and PDF tools: `python3 -m venv pipeline/.venv && pipeline/.venv/bin/pip install rdkit pymupdf`)
- node + `pipeline/node_modules` (run `npm install` in `pipeline/` once)
- Google Chrome
- macOS `afconvert`, or the bundled ffmpeg
