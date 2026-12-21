# Guided lesson videos from board questions (all subjects)

Give it a board question with the teachers' model answer; it makes a guided lesson: "Sir" explains in Hinglish, a white board fills in with the student's exam copy, and the student answers small questions on the way. The lesson is data (`lesson.json`) played by one shared player; a recording of it is the video.

Subjects: Physics, Chemistry, Maths, Biology, Accountancy, Business Studies, Economics, History, Geography, Political Science (CBSE Class 12). The folder is named `physics/` because it started there.

## The map

```
data/        what comes in: the teachers' question bank (sme-cbq), the 19,468 past-year questions (pyq-bank), the picks
subjects/    one folder per subject: how THAT subject's answers are written (settings, guide, checks, its own board blocks)
pipeline/    what every subject shares: the 11 steps, the lesson player, the rules, the tools
lessons/     one working folder per lesson: lessons/<subject>/<lesson id>/
output/      finished videos and the pages published for review
```

Open any of these and read its README first: `data/README.md`, `pipeline/rules/subjects.md`, `pipeline/steps/stepNN_name/README.md`.

## The 11 steps

| Step | Folder in `pipeline/steps/` | What happens | By |
|---|---|---|---|
| 1 | `step01_intake` | questions are picked from the teachers' bank and get a lesson folder | script |
| 2 | `step02_analyse` | the pattern, the full-marks answer line by line, the trap, the real mistakes | agent |
| 3 | `step03_plan` | scene by scene: what Sir says, what the board writes, where the student answers | agent |
| 4 | `step04_write` | the lesson itself (`lesson.json`), figures included | agent |
| 5 | `step05_validate` | rule checks: the shared ones and the subject's own | script |
| 6 | `step06_voice` | Sir's voice for every line | script (Gemini TTS) |
| 7 | `step07_build` | the playable page | script |
| 8 | `step08_test` | the page plays itself at three screen sizes; every screen is photographed | script |
| 9 | `step09_review` | an examiner, a content reviewer and a screen reviewer, none of whom wrote it | agents |
| 10 | `step10_video` | the recording, measured and reviewed | script + agent |
| 11 | `step11_package` | the numbered output folder | script |

Run the code steps for a lesson: `python3 pipeline/run.py <lesson id> --to test`.

## What is shared and what is per subject

| Shared (`pipeline/`) | Per subject (`subjects/<slug>/`) |
|---|---|
| the steps and their scripts | `profile.json`: the teacher persona for the voice, answer formats, length by marks, what never to write on screen |
| the player: board, voice, asks, points, tables, maths markup (fractions, roots, integrals, matrices, vectors, reaction arrows) | `guide.md`: the nuances, pattern by pattern and chapter by chapter; every agent reads it |
| the rules: exam-first copy, formats, variety, the lesson format | `checks.py`: rules only this subject has (an account must tally; a formula needs its subscripts) |
| tools: NCERT text and figures, figure rendering | `blocks.js`: board blocks only this subject has (Accountancy: journal, account); `tools/` (Chemistry: structures from SMILES) |

## Set-up

- python3, node (`npm install` in `pipeline/` once), Google Chrome, macOS.
- Figure and PDF tools: `python3 -m venv pipeline/.venv && pipeline/.venv/bin/pip install rdkit pymupdf`.
- Voice: a Gemini API key in `~/.config/physics-pipeline/gemini.key` (never in this folder).
- NCERT look-up: the aws CLI, signed in (read only).

`CLAUDE.md` holds the full working instructions for Claude.
