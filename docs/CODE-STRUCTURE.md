# How the code is structured

One idea runs through everything: **a lesson is data, not code.** Agents and people write `lesson.json`; scripts check it,
voice it, build it and test it; one shared player plays every lesson of every subject. To change one lesson, edit its
`lesson.json`. To change how all lessons behave, change the shared code, and run the test lessons.

## The flow of one lesson

```
data/sme-cbq/chapters/<subject>/chNN-*.json       the teachers' question and model answer
        │  pick.py --draft / --make                (step 1)
        ▼
lessons/<subject>/<id>/question.json
        │  agent: analyst → analysis.md            (step 2)   reads subjects/<subject>/guide.md, pipeline/rules/
        │  agent: planner → plan.md                (step 3)   reads lessons/VARIETY.md
        │  agent: writer  → lesson.json            (step 4)
        ▼
validate.py + rules2.py + compare.py + the subject's checks.py     (step 5)   errors stop the lesson
        │  agents: examiner, content reviewer, screen reviewer → review.md   (step 9, done BEFORE voice)
        ▼
voice.py → audio/*.mp4, dur.json ; check_speech.py + clipcheck.py   (step 6)
        ▼
build.py → index.html (lesson + player + voice lengths, one file)   (step 7)
        ▼
test.js at 390x844, 360x640 with wrong answers, 1280x720            (step 8)
        ▼
build_hub.py → the review page ; optional record.js → a video      (steps 10, 11)
```

`pipeline/run.py <id> --from <step> --to <step>` runs the script steps in order. `status.json` in the lesson folder records each step.

## Folders

| Folder | What is in it | Change it when |
|---|---|---|
| `pipeline/steps/stepNN_name/` | one folder per step: a `README.md` (the guide of that step) and its script | the step itself must work differently |
| `pipeline/shared/` | `common.py` (folders, loading a lesson, the list of voice clips), `subjects.py` (subject settings, answer formats, the 16 question patterns) | every step needs a new helper |
| `pipeline/player/` | the lesson player, plain JavaScript and CSS, no framework | every lesson must look or behave differently |
| `pipeline/rules/` | the rules agents and reviewers read | a rule changes (then change its check too) |
| `pipeline/tools/` | importer of the question bank, NCERT look-up, maps, scene drawings, the review page | a tool is missing |
| `pipeline/tests/` | `all-asks` and `all-blocks`: silent lessons that use every ask and every board block; three sample lessons | after ANY change to the player: these must pass at the three screen sizes |
| `pipeline/voice-common/` | the lines every lesson shares, recorded once (nudges, the answer-check lines) | a shared line changes |
| `subjects/<subject>/` | `profile.json` (settings the code reads: the teacher persona, formats, lengths), `guide.md` (how this subject's answers are written, and its teacher's comments), `playbook.md` (research), `checks.py` (rules only this subject has), `blocks.js` (board blocks only this subject has), `tools/` | one subject needs something of its own |
| `.claude/agents/` | the instructions of each small agent | an agent keeps making the same mistake |
| `.claude/commands/` | slash commands (`/make-lessons`, `/review-lesson`, `/pipeline-status`, `/audit-pipeline`) | a routine should be one command |

## The scripts, one line each

| File | What it does |
|---|---|
| `pipeline/run.py` | runs the script steps for one or more lessons, in order; stops a lesson at its first failure |
| `steps/step01_intake/pick.py` | lists, shows and picks questions from the teachers' bank; makes the lesson folders |
| `steps/step01_intake/intake.py`, `import_bank.py` | the older ways in: a pasted batch file; the earlier single-file bank |
| `steps/step03_plan/variety.py` | writes `lessons/VARIETY.md`: what every lesson uses and what is least used |
| `steps/step05_validate/validate.py` | checks `lesson.json` against the schema and the lesson rules |
| `steps/step05_validate/rules2.py` | the checks from the teachers' review: length by marks, engagement, option letters, spoken steps, exam answer |
| `steps/step05_validate/compare.py` | makes sure a lesson is not a copy of the others in its chapter |
| `steps/step06_voice/voice.py` | records Sir's voice (Gemini TTS); only changed clips are recorded again |
| `steps/step06_voice/check_speech.py`, `clipcheck.py` | transcribes each clip and compares it with the script; finds cuts at the wrong place, silences, wrong pace |
| `steps/step07_build/build.py` | turns `lesson.json` + voice lengths into one playable `index.html` |
| `steps/step08_test/test.js` | plays the page by itself in headless Chrome, answers every ask (right and wrong), photographs every screen, reports what is cut off, overlapping or mislabelled |
| `steps/step09_review/export_script.py` | writes `script.md`: the lesson as a readable script for reviewers and teachers |
| `steps/step10_video/record.js`, `videocheck.py` | optional: records the lesson as a video in real time, then measures it |
| `steps/step11_package/package.py` | puts a finished lesson into `output/` as a numbered folder |
| `tools/import_cbq.py` | reads the teachers' Word files into `data/sme-cbq/chapters/` |
| `tools/build_hub.py`, `hub_changes.py` | builds the review page of all lessons; lists which pages changed since the last upload |
| `tools/ncert.py` | NCERT text and figures of a chapter (read only) |
| `tools/map.py`, `scene.py`, `qimage.py`, `render_svg.js`, `check_figures.js` | figures: accurate maps, scene drawings, a question's own picture, a preview of a figure, figures that run past their edge |
| `tools/check_subject.py` | checks a subject folder and its picks |
| `tools/check_paths.js` | checks that every path of a lesson has voice |
| `tools/status.py`, `voice_ready.py`, `ready_runner.py` | where every lesson stands; voicing many lessons |

## The player, file by file

| File | What it holds |
|---|---|
| `engine.js` | the screen, the voice (play, pause, repeat, speed), Sir's speech bubble, the answer card, plain choice asks |
| `runtime.js` | plays one `lesson.json`: scenes, the board items appearing in time with the voice, opening an ask |
| `asks.js` | the other kinds of ask: mark a copy, order, sort, estimate, circuit, aim, two, lightning, cell, the bet |
| `blocks.js`, `blocks.css` | board blocks every subject uses: points, tables, timelines, drawings |
| `kit.js` | small helpers and the maths markup (fractions, roots, vectors, matrices, reaction arrows) |
| `app.js` | the screens around a lesson: the question screen, parts choice, "I solved it" check, the end card |
| `player.css` | the look |

## Inside a lesson folder

```
lessons/<subject>/<id>/
  question.json      the teachers' question and model answer (never edited)
  analysis.md        the answer line by line with marks, the trap, real mistakes
  plan.md            scene by scene
  lesson.json        THE LESSON: sections → scenes → what Sir says (hi, dev, en), what the board writes, the ask
  fig_*.svg / .py    figures and what drew them
  validate.json  compare.json  status.json
  review.md  review/ every review round; the last "Verdict:" line counts
  script.md          the lesson as a readable script
  audio/  dur.json  voice-meta.json    Sir's voice, clip lengths, what each clip was recorded from
  index.html  test/  video/            built page, test screenshots, recording: made again by the pipeline, not in git
```

## What to run after a change

| You changed | Run |
|---|---|
| one `lesson.json` | `validate.py <id>`, `compare.py <id>`, `build.py <id>`, the three `test.js` runs; a fresh review; then `voice.py <id>` |
| the player | `build.py` and the three `test.js` runs on `pipeline/tests/all-asks` and `pipeline/tests/all-blocks`, then on a few lessons |
| a rule | its check in `validate.py` / `rules2.py`, then `validate.py` on every lesson to see what it now flags |
| a subject folder | `python3 pipeline/tools/check_subject.py <subject>` |
| the teachers sent new files | `python3 pipeline/tools/import_cbq.py "<folder>"` |
