# Guided lessons from board questions (CBSE Class 12, all subjects)

Give this pipeline a board question with the teachers' model answer. It makes a **guided lesson**: "Sir" explains in
Hinglish, a white board fills in with the student's exam copy, and the student answers a few small questions on the way.
A lesson is data (`lesson.json`) played by one shared player; a video is a recording of it.

Subjects: Physics, Chemistry, Maths, Biology, Accountancy, Business Studies, Economics, History, Geography, Political Science.

## If you have just been given this repository

Read these four, in this order. Half an hour, and you will know what to do.

| # | File | What it tells you |
|---|---|---|
| 0 | **`docs/FULL-PROCESS.md`** | **Start here.** The whole process in one place: what we made so far, where the data is, every step with its commands and prompts, a worked example (Chemistry chapter 1), figures and NCERT pictures |
| | `docs/SUBJECTS.md` | Each of the 10 subjects: what is special, what its teachers said and why, what changed, which lessons to copy |
| | `lessons/CATALOGUE.md` | Every lesson made so far: chapter, marks, pattern, asks, length, final-check verdict (`pipeline/tools/build_catalogue.py`) |
| | `docs/PRODUCTION-PLAN.md` | How to make this production-grade and streamlined: cloud runs, CI, storage, voice, data gaps, phases, roles |
| 1 | `docs/teacher-review-2026-12.md` | What the subject teachers said about the first lessons (lengthy, boring, faults), **why** each thing happened, and what was changed |
| 2 | `pipeline/rules/teacher-review.md` | The rules that came out of it ("rules version 2") and the checks that enforce them |
| 3 | `data/sme-cbq/chapters/README.md` and `data/DATA-REQUIREMENTS.md` | The teachers' question bank lessons are made from, and what data the pipeline needs |
| 4 | `docs/HOW-TO-MAKE-A-CHAPTER.md` | Step by step, with the prompts to type into Claude Code, to make the lessons of a chapter |
| 5 | `docs/CODE-STRUCTURE.md`, `docs/CHANGELOG.md` | How the code is organised, file by file, and what changed when (read when you need to change the pipeline itself) |

Using Claude Code? Open this folder in it. `CLAUDE.md` gives Claude the working instructions, `.claude/agents/` the small
specialised agents (analyst, planner, writer, examiner, reviewers) and `.claude/commands/` the slash commands.
Then type: *"Read docs/HOW-TO-MAKE-A-CHAPTER.md and make the lessons for <subject> chapter <N>."*

## Where things stand (22 December 2026)

- **32 lessons**: 3 per subject from the teachers' earlier bank, plus 2 model lessons from the chapter-wise bank
  (`c12-bio-biotech-principles-01`, `c12-chem-electrochemistry-01`).
- **Subject teachers reviewed 24 of the first lessons** (8 subjects). Their verdict: the answers are correct, but the lessons were
  too long for the marks, had too many questions in between, a flat tone, and several faults (a wrong guess labelled
  "Correct!", Sir naming a different option letter than the screen, voice cut at the wrong place, tap spots that did
  not work, steps spoken but not written, answers not point-wise, no way to go back).
- **Everything they said is now a rule and a check** (`pipeline/rules/teacher-review.md`), and all lessons were reshaped to it.
- **Then the owner's own test, "the outsider test"**: no ask that someone who never studied the chapter could answer from the
  screen ("divide by 3", "4 × 12", the only sensible option), and no ask whose answer is already on the board, in a hint or in
  a nudge. Every ask was reviewed against it by an agent that did not write the lesson.
- **Every lesson then had an independent final check** (`pipeline/steps/step09_review/final-check.md`): asks, every screen
  at three sizes, every number. Fixes went back to a writer and a new reviewer checked again. `PLAY.html` marks the lessons
  that passed as **checked**; their `review/final-check.md` ends `Verdict: PASS`. **All 32 passed (22 December 2026)**; the list,
  with each lesson's asks, length and verdict, is `lessons/CATALOGUE.md`. Online: https://claude.ai/artifact/D73wX3Fuh7Wv67VZX9kQjt.
- **Years are said in English** ("nineteen ninety-one"), never in Hindi number words: `validate.py` fails a Hindi year.
- **The teachers' chapter-wise question bank** (8,273 questions, 129 chapters) is in `data/sme-cbq/chapters/`. Future
  lessons are picked from it.
- Open shared-player items (none blocks a lesson) are in `pipeline/KNOWN-ISSUES.md`.

History of the work is in the commits: the first commit is the state before the teachers' review.

## Why the teachers found the lessons lengthy and boring, in one table

The full analysis, comment by comment and subject by subject, is `docs/teacher-review-2026-12.md`.

| What they said | Why it happened | What changed | Check that stops it coming back |
|---|---|---|---|
| Lengthy; too many questions in between | The old rule asked for 3 to 7 asks in every lesson. A 1-mark question got 3 asks and 2 minutes of voice | Length and asks follow the marks: 75 s and 1 or 2 asks for 1 mark, 300 s and 4 or 5 asks for 6 marks | `validate.py`: length budget (C6) |
| Boring; lack of engagement | The student waited 32 to 96 s before doing anything; Sir talked up to 120 s at a stretch; every right answer was followed by a 14 s speech; half the asks were plain choices | First ask within 20 s; no talk over 45 s; praise in 6 s; every ask is a step that earns a mark; at most one ask in three is choose-one | `validate.py`: engagement gate (C11) |
| Tone not engaging | One voice instruction for every line; long sentences | A direction for each kind of line (hook, question, praise, nudge, exam tip); sentences of 16 words at most; a Class 12 teacher's register | `validate.py` (C11), voice step |
| Wrong answer but it shows "Correct!" | The player gave every closing line a green heading; a far-off guess was never told apart | Only a right answer gets "Correct!"; the student always makes the final tap | `test.js --wrong` (C1) |
| Sir said option C, the screen showed A | The answer card re-worded and re-lettered the paper's options | A part that is an MCQ shows the paper's own options and letters | `validate.py`: option letters (C3) |
| Voice glitch, audio cut, jumped ahead, word fumble | Clips were recorded five at a time and cut at the pauses; some cuts landed a sentence late. The check only warned | A sentence in the wrong clip, or a silence over 1.5 s, is an error; that clip is recorded again alone | `check_speech.py` (C2, C5) |
| Tap not working; tap on figure confusing; "dashboard" not working | Tap spots were small and invisible; marking a copy needed a hidden second tap | Tap spots of 48 px with a marker; a tick and a cross on every line; the prompt names what to tap | `test.js` (C4) |
| Steps spoken but not written; answers not point-wise | Lessons kept the board light | Every calculation Sir speaks is a written line; each part ends with its exam answer in points | `validate.py` (C7, C8) |
| Over-simplifying caused confusion | Everyday wording replaced the book's terms | The book's term first, in the book's words | teacher sign-off (C12) |
| It does not go back | The player could only repeat the current line | A previous-step control; part headings jump | `test.js` controls (C9) |

Two rules make sure a new problem is caught early: **one lesson of a subject goes to its teacher before the rest are
made** (`docs/teacher-review/review-form.md`), and **a teacher's fault report becomes a check in the same week.**

## See and play what exists

Nothing needs to be installed to look at the work.

| You want to | Open |
|---|---|
| Play a lesson (voice, board, the asks) | `PLAY.html` in Google Chrome: one page that lists every lesson; click one and press Start |
| Play one lesson directly | `lessons/<subject>/<lesson id>/index.html` (its voice is in the `audio/` folder beside it) |
| Watch a lesson as a video | `reference-videos/` (mp4 with sound; its `README.md` says what each one shows) |
| Read a lesson as text | `lessons/<subject>/<lesson id>/lesson.json` (what Sir says, what the board writes, every ask), and `script.md` beside it where it exists |
| Read the question a lesson came from | `lessons/<subject>/<lesson id>/question.json`, and the bank: `data/sme-cbq/chapters/INDEX.md` |
| See every screen of a lesson without playing it | run step 8 (below); it writes `lessons/<subject>/<id>/test/<size>/sheet*.png` |

After lessons are rebuilt, run `python3 pipeline/tools/build_index.py` so `PLAY.html` lists what is on disk.

## The map

```
README.md  CLAUDE.md          start here; the instructions Claude Code reads
docs/                         the teachers' review and analysis, the review form, how to make a chapter
data/                         what comes in (start at data/README.md and data/DATA-REQUIREMENTS.md)
  sme-cbq/chapters/           THE QUESTION BANK: 8,273 teachers' questions, 129 chapters, 10 subjects
  sme-cbq/raw, pages/         the earlier bank the first 30 lessons came from
  picks/                      the questions chosen for lessons, copied exactly from the bank
  pyq-bank/                   19,468 past-year questions, parsed and marked by pattern
  maps/                       country outlines, rivers, India's official boundary
subjects/<subject>/           how THAT subject's answers are written: settings, guide (with its teacher's comments), checks, board blocks
pipeline/                     what every subject shares
  steps/stepNN_name/          the 11 steps; each folder has a README and its script
  player/                     the lesson player: board, voice, asks
  rules/                      the rules; teacher-review.md is the newest and wins
  tools/                      importer of the question bank, NCERT look-up, maps, the review page
  tests/                      silent lessons that exercise every ask and every board block
lessons/<subject>/<id>/       one working folder per lesson: question, analysis, plan, lesson.json, voice, reviews
reference-videos/             recordings of lessons, to see what a lesson is
output/                       packaged lessons and the catalogue
```

## The 11 steps

| Step | Folder in `pipeline/steps/` | What happens | By |
|---|---|---|---|
| 1 | `step01_intake` | a question is picked from the teachers' bank and gets a lesson folder | script |
| 2 | `step02_analyse` | the full-marks answer line by line, the trap, the real mistakes | agent |
| 3 | `step03_plan` | scene by scene: what Sir says, what the board writes, where the student answers | agent |
| 4 | `step04_write` | the lesson itself (`lesson.json`), figures included | agent |
| 5 | `step05_validate` | rule checks, including the teachers' rules (length, option letters, written steps) | script |
| 6 | `step06_voice` | Sir's voice for every line, and the check that every clip says exactly its words | script (Gemini TTS) |
| 7 | `step07_build` | the playable page | script |
| 8 | `step08_test` | the page plays itself at three screen sizes, right answers and wrong answers; every screen is photographed | script |
| 9 | `step09_review` | an examiner, a content reviewer and a screen reviewer, none of whom wrote it; after voice and tests, the **final check** by one more fresh agent (`final-check.md`) | agents |
| 10 | `step10_video` | an optional recording, measured and reviewed | script + agent |
| 11 | `step11_package` | the numbered output folder | script |

Run the code steps for a lesson: `python3 pipeline/run.py <lesson id> --to test`. Review comes before voice, so no voice
is spent on words that will change.

## Set-up

- python3, node, Google Chrome, macOS. Then, once:
  ```
  cd pipeline && npm install && cd ..
  python3 -m venv pipeline/.venv && pipeline/.venv/bin/pip install rdkit pymupdf
  ```
- Voice: your own Gemini API key in `~/.config/physics-pipeline/gemini.key` (a file on your computer, **never** in this repository).
- NCERT look-up: the aws CLI, signed in to the company account (read only). Optional.
- Not in the repository, made again by the pipeline: `node_modules`, the Python environment, test screenshots, recordings, built pages (`.gitignore`).

## Rules for working here

- No key or token in any file, commit or chat. No personal details in files sent to outside services.
- Never change a teacher's question or model answer silently. Never invent an exam year or source.
- The agent that wrote a lesson never reviews it.
- `pipeline/player/` and `subjects/` are shared: never changed to fix one lesson.
- On screen everything is English; Sir speaks Hinglish with everyday English words. No timers; the player never answers for the student.
- The question bank and the lessons belong to the company. The owner made this repository public on 22 December 2026 so it can be shared; never add personal details (emails, phone numbers) or keys.
