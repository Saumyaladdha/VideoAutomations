# Production plan: from a working prototype to a lesson pipeline anyone can run

22 December 2026

**For:** the owner, and the product or engineering lead who will turn this prototype into a production-grade,
shareable and streamlined way of making guided lessons for all 10 CBSE Class 12 subjects: 129 chapters and 8,273
teachers' questions in the bank ([`data/sme-cbq/chapters/README.md`](../data/sme-cbq/chapters/README.md)).

**How to read the numbers.** Facts about the work so far come from the run that made the current 32 lessons
(16 to 22 December 2026) and from the files linked here. Anything about the future (effort, duration, size, cost) is
an **estimate** or a **target**, and says so. File paths are written from the repository root; the links work from
this file.

**Read first, if you have not:** [`README.md`](../README.md) (what a lesson is, the 11 steps), [`docs/HOW-TO-MAKE-A-CHAPTER.md`](HOW-TO-MAKE-A-CHAPTER.md) (how a
chapter is made today), [`docs/CODE-STRUCTURE.md`](CODE-STRUCTURE.md) (the code, file by file), [`docs/teacher-review-2026-12.md`](teacher-review-2026-12.md) (why the rules are
what they are).

---

## 1. Where we are

### What works

- **A lesson is data.** `lesson.json` is played by one shared player ([`pipeline/player/`](../pipeline/player/)). Agents write it; scripts
  check it, voice it, build it and test it.
- **The script steps are automated.** `pipeline/run.py <ids> --from … --to …` runs validate, compare, voice, build
  and test in order and stops a lesson at its first failure. Each lesson folder has a `status.json`.
- **The agent steps are defined.** Analyst, planner, writer, figure artist and the reviewers live in `.claude/agents/`.
  [`pipeline/tools/workflows/make-lessons.js`](../pipeline/tools/workflows/make-lessons.js) already chains analyse, plan, figures, write, review, fix and final check.
- **Quality is enforced by checks, not by memory.** Every teacher's fault report became a rule and a check (rules
  version 2, twelve checks C1 to C12: [`pipeline/rules/teacher-review.md`](../pipeline/rules/teacher-review.md)). The screen test plays every lesson at three
  sizes with right and wrong answers. An independent final check ([`pipeline/steps/step09_review/final-check.md`](../pipeline/steps/step09_review/final-check.md))
  runs last.
- **Anyone can look.** [`PLAY.html`](../PLAY.html) opens every built lesson from the repository, with no install.
- **32 lessons exist**, across all 10 subjects.

### What is still manual

- A person drives every chapter from one Claude Code session: starts agents, reads verdicts, restarts what stopped.
- Review rounds, final checks and re-checks are started by hand.
- Voice is scheduled by hand around the daily quota.
- Stalled tests are noticed and restarted by hand.
- The review page is uploaded by hand as a claude.ai artifact.
- Teacher comments arrive in Google Docs and are turned into fixes and checks by hand.
- When an agent stops, a person writes a handover note so the next one can continue.

### The bottlenecks of the last run

Making 32 lessons took about 6 days of wall time, with many agents in parallel. Most lessons needed 2 to 3 review
rounds and then 1 to 2 final re-checks.

| # | Bottleneck | What happened | Effect |
|---|---|---|---|
| 1 | **One laptop** | Tests drive local Chrome at 3x speed. On battery, overnight sleep, or a load average above about 10 with 4 test streams, tests stalled with "did not reach the end" | Every affected lesson was retested. Workarounds: `caffeinate` and a one-at-a-time test queue |
| 2 | **A shared player change** | Any change to `pipeline/player/` means every lesson is rebuilt and retested | 21 lessons were retested one by one, about 2 to 4 minutes each |
| 3 | **Agents stop** | Agents stopped mid-work on usage limits and on network resets | Work resumed from hand-written handover notes |
| 4 | **Voice quota** | Gemini TTS, about 90 requests a day, so about 25 lessons a day (5 clips a request). Clips are cached by a hash of their words | Voice stopped for quota several times |
| 5 | **Review rounds** | The final check caught faults the earlier rounds missed: asks an outsider could answer ("divide by 3"), the answer on screen before the ask, option D cut off at 360x640, model answers too tall at the end | Most of the 6 days. The final check is worth keeping; the faults it catches should be caught earlier |
| 6 | **Publishing** | The review page is a claude.ai artifact built from one-file pages with the audio inside; an upload takes about 4 files (about 12 MB) at a time | Slow, manual, tied to one account |
| 7 | **Repository size** | `.git` is about 1.2 GB; `lessons/` is 1.4 GB with about 2,358 audio files (329 MB); `data/` is 1.2 GB (the teachers' Word and PDF files, the past-year bank). Audio and built pages are committed so `PLAY.html` works | Slow to clone; grows with every lesson and every re-recording |
| 8 | **Data gaps** | Maths and Physics: no model answers. Accountancy, Business Studies, Economics: a summary and a paper reference only. Chemistry: formulas without subscripts. 75 Chemistry and 23 History answers blank | 5 of 10 subjects (Maths, Physics, Accountancy, Business Studies, Economics) need one more data step before a lesson can be made |
| 9 | **Teacher review** | By Google Docs comments; each fault report became a rule and a check by hand | Comments are not tied to a lesson version; the loop is slow |
| 10 | **Tied to one machine** | Keys live in `~/.config/physics-pipeline/`; the NCERT figure table needs read-only AWS access an outside person will not have; absolute paths to one person's home folder in `final-check.md` and `pipeline/tools/workflows/*.js`; macOS defaults (`caffeinate`, the Chrome path in `test.js`, `afconvert`) | An outside person cannot run it as is |
| 11 | **Video steps** | Video recording stopped on 18 December 2026; lessons are played as interactive pages. Steps 10 and 11 still exist, and `package.py` still asks for `Video verdict: PASS` | The "finished" state in the code no longer matches the real one |

Two facts the lead must know before sharing anything:

- The question bank and the lessons **belong to the company**. On 22 December 2026 the owner chose to make the whole
  repository **public**, bank included, so it can be shared without adding collaborators; personal details (emails, phone
  numbers) and keys stay out. Workstream 12 keeps it that way.
- `status.json` today records intake, validate, compare, voice, speech, build and test. It does **not** record the agent
  steps, the review rounds, the final check or a teacher's sign-off. Those live in `review.md` and `review/`.

---

## 2. The target: what "production grade" means here

| Property | Today | Target | How we will know |
|---|---|---|---|
| **Anyone can run it** | One set-up on one Mac; keys and AWS access by hand | A new person clones, runs one set-up script and a `doctor` check, and plays a test lesson within **an hour** | A person who has never seen the repo does it, timed |
| **One command a chapter** | A person drives each step | `/make-chapter <subject> <N>` takes a chapter from approved picks to teacher-ready lessons in **one day** (target) | The dashboard shows a chapter going from "picked" to "checked" within a day |
| **No laptop** | Tests stall when the Mac sleeps or is overloaded | Runs in containers in the cloud, with parallel test workers | Close the laptop mid-run; the run finishes |
| **Every lesson's state is visible** | `status.py` in a terminal, plus reading `review.md` | A status page built from every `status.json`: step, verdict, blocker, version | Anyone can answer "where is chapter 3?" without asking |
| **A player change cannot silently break old lessons** | Rebuild and retest by hand | Lessons pin a player version; a player change must pass a regression suite in CI before it merges | A broken player pull request turns red |
| **Teacher sign-off is built in** | Google Docs comments | A review form tied to a lesson id and version; sign-off is a file in the lesson folder; production shows only signed-off lessons | No lesson reaches production without one |
| **No secrets or personal data in the repo** | Kept out by rules and `.gitignore` | Also enforced: a secret scan before every commit and in CI; no personal names or home paths in files | The scan runs on every pull request and passes |
| **Resumable** | Hand-written handover notes | Every step can be run again safely and continues from `status.json` | Stop a run halfway, start it again: no handover note needed |

---

## 3. The streamlined process

### The flow

```
question database: questions marked "ready" (full wording, model answer, figures)
        │
        │  /make-chapter chemistry 3
        ▼
 PICK            script ranks ready questions; an agent proposes 3 with reasons ─────►  TOUCH 1: content lead approves the picks
        ▼
 ANALYSE, PLAN, WRITE        agents, in the cloud runner (same-chapter plans one after another)
        ▼
 VALIDATE, COMPARE, SUBJECT CHECKS        scripts; errors go back to the writer automatically
        ▼
 REVIEW         examiner, content and screen reviewers (fresh agents); at most 3 rounds
        ▼
 VOICE, SPEECH CHECK, BUILD, TEST ×3 SIZES        workers; voice queue; tests in parallel
        ▼
 FINAL CHECK    a fresh agent; on FIX, a writer fixes and a NEW agent re-checks
        ▼
 STAGING SITE   each lesson at its own address, with its version ─────►  TOUCH 2: content lead plays the chapter's first lesson
        ▼
 TEACHER FORM   tied to lesson id + version ─────►  TOUCH 3: teacher signs off (or comments → fixes and new checks)
        ▼
 PRODUCTION SITE
```

### Who does what

| Step | Done by | Writes | Human? |
|---|---|---|---|
| Pick | `pick.py` ranks the chapter's ready questions by marks and type; an agent proposes 3 with reasons | `data/picks/chapters/<subject>.json` as a pull request | **Touch 1:** content lead approves the pull request |
| Intake | `pick.py --make` | `question.json` | no |
| Analyse, plan, write | agents (`pyq-analyst`, `lesson-planner`, `lesson-writer`, `figure-artist`) | `analysis.md`, `plan.md`, `lesson.json` | Only if the analyst flags the model answer as wrong or unclear: then the lesson stops and the teacher is asked |
| Validate, compare | `validate.py`, `rules2.py`, `compare.py`, the subject's `checks.py` | `validate.json`, `compare.json` | no |
| Review | 3 fresh reviewer agents per round, at most 3 rounds | `review/round-N-*.md`, `review.md` | Only after round 3 fails: the content lead decides (simpler lesson or another question) |
| Voice, build, test | workers | `audio/`, `index.html`, `test/` | no |
| Final check | a fresh agent; re-check by another fresh agent | `review/final-check.md` | no |
| First play | the content lead, on a phone, right answers once and wrong answers once | a short note in `review/` | **Touch 2** |
| Teacher sign-off | the subject teacher, on the form | `review/teacher-<date>.md`, `signoff.json` | **Touch 3** |
| Publish | `publish.py` | the site | no |

Standing rule 2 still holds ([`pipeline/rules/teacher-review.md`](../pipeline/rules/teacher-review.md)): **one lesson of a subject goes to its teacher before
the rest of that subject is made.** So for a subject with no approved lesson yet, `/make-chapter` stops after the first
lesson and waits for sign-off. For a subject already approved, it runs the whole chapter.

### One command for a chapter

Two new entry points, built on what exists:

- **`run.py --chapter <subject> <N>`** (script steps). Reads the chapter's lesson ids from
  `data/picks/chapters/<subject>.json`, looks at each lesson's `status.json`, and runs the next script step of each.
  `--workers N` runs lessons in parallel; `--resume` (the default) skips steps whose output is newer than their input.
- **`/make-chapter <subject> <N>`** (a new file `.claude/commands/make-chapter.md`). Pick, wait for approval, then run
  the agent workflow (`pipeline/tools/workflows/make-lessons.js`) and `run.py --chapter` in turn, then the final check,
  then publish to staging. It ends with the report table that `CLAUDE.md` already asks for (step 9 of "Running a batch").

In the cloud, the same command runs in Claude Code without a terminal open (headless), inside the container of
workstream 2.

### The status dashboard

`pipeline/tools/status.py` already reads every lesson folder. Give it `--html` and it writes a status page
(`output/status/index.html`, and a copy on the staging site). It needs `status.json` to hold every step, so each step
writes its own entry:

| Field in `status.json` | Written by | Example |
|---|---|---|
| `analyse`, `plan`, `write` | the agent step, on finishing | `done`, with time |
| `review` | the orchestrator | round 2, `FIX`, 4 fixes |
| `finalcheck` | the final check | `PASS`, with the hash of `lesson.json` it checked |
| `player` | `build.py` | the player version the page was built with |
| `signoff` | the form importer | `PASS`, reviewer code (not a name), hash of `lesson.json` |
| `published` | `publish.py` | `staging` or `production`, with time |
| `blocked` | any step | `voice-quota`, `needs teacher answer`, `review round 3 failed` |

A state that was reached on an older `lesson.json` shows as **stale** (the same rule the final check already uses).

The page has one row per lesson: subject, chapter, marks, the state of each step, the last verdict, the blocker, the
player version, and links to the lesson, its script and its reviews. A row per chapter rolls them up.

---

## 4. The work

Effort is an **estimate** for one pipeline engineer: **S** up to 2 days, **M** up to a week, **L** 2 to 4 weeks.

| # | Workstream | Effort | Phase |
|---|---|---|---|
| 1 | Set-up and onboarding | S | 0 |
| 2 | Running in the cloud | M | 1 |
| 3 | CI on GitHub | M | 0 (first part), 1 |
| 4 | Storage: audio and built pages out of git | M | 1 |
| 5 | Voice | M | 1 |
| 6 | Player versioning and the regression suite | M | 1 |
| 7 | Data completion and one question database | L (mostly teachers' time) | 0 to 2 |
| 8 | The review loop and teacher sign-off | M | 2 |
| 9 | Publishing: a hosted lessons site | M | 1 (staging), 2 (production) |
| 10 | Observability | S to M | 0 (dashboard), 2 |
| 11 | Agent robustness | M | 0 to 1 |
| 12 | Security and public-repository hygiene | S, then ongoing | 0 |
| 13 | Retire the video gate | S | 0 |

### W1. Set-up and onboarding

- **Problem.** Set-up is a list of commands in [`README.md`](../README.md). Keys and AWS access are arranged by hand. Some files hold
  absolute paths to one person's home folder (`pipeline/steps/step09_review/final-check.md`,
  `pipeline/tools/workflows/*.js`, and the `video/*.record.json` files of the demo lessons in `pipeline/tests/`).
  macOS is assumed.
- **Change.**
  - `setup.sh`: installs the Node packages and the Python environment (`rdkit`, `pymupdf`), and creates
    `~/.config/physics-pipeline/` with the right permissions.
  - `pipeline/tools/doctor.py`: checks python, node, Chrome (the `CHROME` variable `test.js` already reads), ffmpeg or
    `afconvert`, the Python environment, `node_modules`, that the voice key file exists (never printing it), optional AWS
    access, and free disk. Each failure prints the one command that fixes it.
  - Replace absolute paths with paths relative to the project root.
  - `.env.example` with the names of the variables only (`GEMINI_API_KEY`, `CHROME`, `TEST_SLOTS`, `STT_CAP`).
  - NCERT figures without AWS: the official chapter PDFs from ncert.nic.in work for everyone
    ([`pipeline/rules/figure-guide.md`](../pipeline/rules/figure-guide.md), "NCERT's own figures, in every subject"). `doctor.py` says which way is
    available.
  - Linux support: the steps already fall back to ffmpeg; `run.py` already skips `caffeinate` where it does not exist.
    Make the Chrome path default per system.
- **Files.** new `setup.sh`, `pipeline/tools/doctor.py`, `.env.example`; `final-check.md`, `pipeline/tools/workflows/*.js`,
  `pipeline/steps/step08_test/test.js`, [`README.md`](../README.md), [`docs/HOW-TO-MAKE-A-CHAPTER.md`](HOW-TO-MAKE-A-CHAPTER.md) section 1.
- **Done when** a person new to the repo, on a clean Mac and on Linux, runs `setup.sh`, `doctor.py` and the three
  screen tests of `pipeline/tests/all-asks` within an hour, with no help.

### W2. Running in the cloud

- **Problem.** One MacBook ran everything. Sleep, battery and load stalled tests (bottleneck 1).
- **Change.**
  - A container image with Chrome, Python 3, Node, ffmpeg and the Python environment. The same image runs CI, the
    test workers and the agent runner.
  - **Test workers**: N containers, each running a few tests at once (`TEST_SLOTS`, which `test.js` already honours).
    `pipeline/tools/ready_runner.py` already runs voice, speech check, build and test for many lessons from a queue file;
    it becomes the worker loop, reading a shared queue instead of a file on one disk.
  - **Agent runner**: one long-running container per chapter run, with the repository checked out, running
    `/make-chapter` headless. It commits to a branch and opens a pull request at the end.
  - Test results (screenshots, `report.json`) go to object storage (W4); the lesson folder keeps a link.
- **Files.** new `Dockerfile`, `pipeline/tools/worker.py` (from `ready_runner.py`), `pipeline/run.py` (`--workers`).
- **Done when** a chapter's tests run in parallel on workers, the laptop can be closed mid-run, and a week of runs has
  no "did not reach the end" failure caused by the host.

### W3. CI on GitHub

- **Problem.** Nothing checks a change before it lands. A player change needed 21 lessons retested by hand.
- **Change.** GitHub Actions on every pull request, using the W2 image:

  | Trigger | What runs |
  |---|---|
  | any pull request | secret scan; a check that no file holds an absolute home path; `check_subject.py` for changed subjects |
  | a lesson changed | `validate.py`, `rules2.py`, `compare.py` on that lesson; `build.py`; `test.js` at the three sizes (wrong answers at 360x640) |
  | `pipeline/player/` or a subject's `blocks.js` changed | the regression suite of W6: `pipeline/tests/all-asks`, `all-blocks`, a sample of lessons, then every lesson that pins the new version |
  | a rule or check changed | `validate.py` on every lesson, reporting what it now flags |

  Branch protection on `main`: changes only by pull request, the checks above must pass, and one person approves.
  Screenshots are kept as build artifacts so a reviewer can open them from the pull request.
- **Files.** new `.github/workflows/*.yml`; small fixes so the steps exit non-zero on failure where they do not yet.
  `pipeline/tests/all-asks` needs `"test": true` so it is not failed by the budget checks meant for real lessons
  ([`pipeline/KNOWN-ISSUES.md`](../pipeline/KNOWN-ISSUES.md)).
- **Done when** a deliberately broken player change and a lesson over its length budget both turn a pull request red.

### W4. Storage: audio and built pages out of git

- **Problem.** About 1.2 GB of history, 2,358 audio files, and built pages in git (bottleneck 7). Every re-recording adds
  more. The teachers' Word and PDF files are company data (W12).
- **Change.**
  - **Keep in git:** `question.json`, `analysis.md`, `plan.md`, `lesson.json`, figure scripts and SVGs, `review/`,
    `status.json`, `voice-meta.json`, `dur.json`, `script.md`, and all code, rules and subject folders.
  - **Move to object storage behind a CDN:** audio clips, built `index.html` pages, test screenshots, the teachers'
    source files and the past-year bank's raw downloads.
  - **Address audio by content.** `voice-meta.json` already keeps a hash per clip. Store each clip under that hash, so
    a clip is uploaded once and never overwritten, and an old page keeps working. `build.py` writes the clip address
    into the page.
  - **`PLAY.html`** becomes the index of the hosted site (W9). For offline use, `pipeline/tools/fetch_assets.py`
    downloads a lesson's clips and page into the local folder, and `build_index.py` writes a `PLAY.html` that prefers
    local files when they exist.
  - **Option: Git LFS** instead of object storage. Simpler to start, keeps `PLAY.html` working from a clone, but the
    clips still travel with every clone and LFS storage and bandwidth are paid by size. Recommendation: object storage,
    because the site (W9) needs it anyway.
  - **History.** Rather than rewriting the existing history, start the shared repository from a clean snapshot
    (decision for the owner: W12).
- **Files.** `pipeline/steps/step06_voice/voice.py` (upload after recording), `pipeline/steps/step07_build/build.py`,
  `pipeline/tools/build_index.py`, new `fetch_assets.py`, `.gitignore`, `pipeline/shared/common.py`.
- **Done when** a fresh clone holds no audio or built pages, its size is a small fraction of today's (target: under a
  few hundred MB, to confirm once measured), and every lesson still plays from the site and, after `fetch_assets.py`,
  offline.

### W5. Voice

- **Problem.** About 90 requests a day, about 25 lessons a day. Voice stopped several times (bottleneck 4). The daily
  counter is a file on one machine (`~/.config/physics-pipeline/tts-count.json`), so parallel workers cannot share it.
  The transcription check has its own daily cap (`STT_CAP`, 60 by default). The voice model is a preview model
  (`gemini-3.1-flash-tts-preview`, [`pipeline/steps/step06_voice/README.md`](../pipeline/steps/step06_voice/README.md)).
- **Change.**
  - A paid tier or higher quota for the present provider. Cost to be confirmed by the owner.
  - A **provider interface** in `voice.py`: today's Gemini code becomes one provider; a second provider is a fallback.
    The per-clip hash stays, and it includes the provider, the voice and the persona prompt, so a switch re-records
    on purpose and never mixes two voices inside one lesson.
  - One shared quota counter for all workers, and a voice queue that serves approved lessons first.
  - A quota stop is a state (`blocked: voice-quota`) with a resume time, not an error. The worker picks the lesson up
    again when the quota resets.
- **Files.** `pipeline/steps/step06_voice/voice.py`, `check_speech.py`, new `pipeline/steps/step06_voice/providers/`.
- **Done when** a chapter's voice finishes on the day it is ready, a quota stop needs no person, and a teacher hears no
  difference between lessons voiced on different days (checked on 3 lessons by the subject teacher).

### W6. Player versioning and the regression suite

- **Problem.** A change to `pipeline/player/` means every lesson is rebuilt and retested (bottleneck 2). Old pages
  change when they are rebuilt, whether or not anyone meant to.
- **Change.**
  - `build.py` already puts the player inside each page, so a built page already carries its own copy. What is missing
    is a **version**: `pipeline/player/VERSION`, written into the page and into `status.json` (`player`).
  - Each lesson **pins** a player version. Rebuilding a lesson keeps its version unless the build is asked to move it.
  - A new player version passes a **regression suite** before it merges: `pipeline/tests/all-asks` and `all-blocks` at
    the three sizes, one real lesson per subject, and every lesson that uses an ask kind or block the change touched.
    Screenshots are compared with the previous version, and differences are shown in the pull request.
  - Moving lessons to a new version is one job (`run.py --bump-player <version>`), run on the workers in parallel.
    A lesson that fails stays on its old version and is listed.
- **Files.** `pipeline/player/VERSION`, `pipeline/steps/step07_build/build.py`, `pipeline/run.py`, new
  `pipeline/tools/screen_diff.js`, CI workflow from W3.
- **Done when** a player pull request shows its regression result and screen differences, and no lesson changes until
  it is bumped on purpose.

### W7. Data completion and one question database

- **Problem.** Half the subjects cannot go through the pipeline yet (bottleneck 8; [`data/DATA-REQUIREMENTS.md`](../data/DATA-REQUIREMENTS.md)).
- **Change, by gap:**

  | Gap | Size (from the bank) | Who | How |
  |---|---|---|---|
  | Maths and Physics model answers | 297 and 1,142 questions, none answered | the subject teachers | Ask first only for the questions picked for lessons (3 a chapter), then widen. The pipeline never writes a model answer itself |
  | Accountancy, Business Studies, Economics wording | 506, 359, 537 questions, summary and paper reference only | a script, then a teacher check | Match the paper code and question number against `data/pyq-bank/out/<subject>.json`; a teacher confirms the wording |
  | Chemistry subscripts | formulas such as ZnSO4, Cu2+ | a script, then a teacher check | A formula normaliser that proposes the written form; future files use real subscripts (`DATA-REQUIREMENTS.md`) |
  | Blank answers | 75 Chemistry, 23 History | the subject teachers | Listed on the dashboard; not picked until answered |
  | Chemistry figures only in the reference PDF | 170 questions | the content lead | Cut from the PDF with `ncert.py pdf`, or skip the question |
  | Parse check | 13 questions marked `"parse": "check"` | the content lead | Compare with the Word file once |

- **One question database.** `pipeline/tools/import_cbq.py` already reads the teachers' files into one JSON file per
  chapter. Add a single table built from them (a SQLite file is enough to start), with one row per question: id,
  subject, chapter, marks, type, wording (`full` or `summary`), model answer (`teacher`, `scheme`, `blank`), figures
  (`in file`, `in PDF`, `none`), pick (lesson id) and lesson state (from `status.json`). It is always rebuilt from the
  source files and the lesson folders, never edited by hand. `pick.py` reads it and only offers questions whose
  state is `ready`.
- **Files.** `pipeline/tools/import_cbq.py`, `pipeline/steps/step01_intake/pick.py`, new `pipeline/tools/questions_db.py`,
  `data/sme-cbq/chapters/INDEX.md` (a "ready" column).
- **Done when** every chapter shows how many questions are ready, and every pick comes from a ready question.

### W8. The review loop and teacher sign-off

- **Problem.** 2 to 3 review rounds and 1 to 2 final re-checks a lesson. The final check catches faults the earlier
  rounds missed (bottleneck 5). Teacher comments arrive in Google Docs, not tied to a version (bottleneck 9).
- **Change.**
  - **Keep the independent final check.** It is the step that found what everything else missed.
  - **Move its catches earlier, into scripts**, so fewer rounds are needed:

    | Fault the final check caught | New check | Where |
    |---|---|---|
    | An ask an outsider could answer from the screen ("divide by 3") | Warn when every number in the right option can be computed from the last board line before the ask (an idea already in `KNOWN-ISSUES.md`) | `validate.py` |
    | The answer on screen before the ask | Search the board, the hook, hints and nudges before each ask for the right option's words and numbers | `validate.py` |
    | Option D cut off at 360x640 | Fail when any option of an open card is outside the view | `test.js` |
    | Model answer too tall at the end | Fail when the end card's model answer is taller than the view at 360x640 | `test.js` |

  - **Writers run the final-check list on themselves** before review ([`pipeline/steps/step04_write/README.md`](../pipeline/steps/step04_write/README.md)).
  - **The teacher review form**, tied to a lesson id and the hash of its `lesson.json`, on the staging site (W9). It
    follows [`docs/teacher-review/review-form.md`](teacher-review/review-form.md). Answers are saved into `review/teacher-<date>.md` by an importer.
  - **Each comment is sorted**: a fix to the lesson, a note for the subject's `guide.md`, or a new check (standing rule 1:
    a fault report becomes a check in the same week). The sorting is proposed by an agent and confirmed by the content
    lead.
  - **Sign-off is a file**: `signoff.json` in the lesson folder (verdict, a reviewer code rather than a name, date, hash of
    `lesson.json`). If `lesson.json` changes afterwards, the sign-off is stale.
- **Files.** `pipeline/steps/step05_validate/validate.py`, `rules2.py`, `pipeline/steps/step08_test/test.js`,
  `pipeline/steps/step04_write/README.md`, new `pipeline/tools/import_review.py`, [`docs/teacher-review/review-form.md`](teacher-review/review-form.md).
- **Done when** the average number of final re-checks per lesson falls (target: most lessons pass the final check the
  first time), and every production lesson has a current `signoff.json`.

### W9. Publishing: a hosted lessons site

- **Problem.** The review page is uploaded by hand as a claude.ai artifact, about 4 files (about 12 MB) at a time
  (bottleneck 6).
- **Change.**
  - A static site on the object storage and CDN of W4, with two channels:
    - **staging**: every lesson whose final check passed; the teacher form lives here;
    - **production**: only lessons with a current sign-off.
  - Each lesson has its own address, by lesson id and version. Pages load their audio as separate files, not inside
    the page.
  - `publish.py --channel staging|production` uploads only what changed (`pipeline/tools/hub_changes.py` already lists
    changed pages). The hub page from `build_hub.py` becomes the site's index.
  - **Access control.** The lessons belong to the company: staging and the teacher form sit behind a login or signed
    links. Whether production is public is the owner's decision.
- **Files.** `pipeline/tools/build_hub.py`, `hub_changes.py`, new `pipeline/tools/publish.py`, [`output/README.md`](../output/README.md).
- **Done when** a teacher opens a lesson from a link without anything being uploaded by hand, and a fixed lesson is on
  staging within minutes of its final check.

### W10. Observability

- **Problem.** State is spread over files; stalls are noticed by a person; costs are not counted.
- **Change.**
  - The status dashboard of section 3 (Phase 0: a static page from `status.py --html`).
  - Run logs per lesson and step, kept in object storage (`runs/<date>/<lesson>/<step>.log`); `ready_runner.py` already
    writes one log per lesson.
  - Costs per lesson and per chapter: voice requests, transcription requests, agent usage, worker minutes.
  - A stall alert: a lesson with no new state for a set time (for example an hour) is flagged on the dashboard.
  - A daily summary: lessons moved, blocked and why, quota left.
- **Files.** `pipeline/tools/status.py`, `pipeline/shared/common.py` (`mark()` gains cost and log fields), the worker.
- **Done when** anyone can see, without a terminal, where every lesson stands and what a chapter cost.

### W11. Agent robustness

- **Problem.** Agents stopped on usage limits and network resets, and work resumed from hand-written handover notes
  (bottleneck 3).
- **Change.**
  - **Every step is idempotent.** It writes its output to a temporary file and renames it when done, and it skips
    itself when its output is newer than its input.
  - **Every step writes its own handover.** On stop or failure, `status.json` gets the state, the reason and the next
    command, not a note written by a person.
  - **Resume from `status.json`.** `run.py --chapter … --resume` and the workflow both start from the first step that
    is not done.
  - **Retries.** Network errors retry with back-off. A usage limit is a wait, then the same step again.
  - **Time limits.** A step that runs too long is stopped and marked, not left hanging.
- **Files.** `pipeline/run.py`, `pipeline/shared/common.py`, `pipeline/tools/workflows/make-lessons.js`, the agent files in
  `.claude/agents/` (each ends by writing its `status.json` entry).
- **Done when** a chapter run, stopped by hand halfway, continues on restart with no note and no step done twice.

### W12. Security and public-repository hygiene

- **Problem.** The repository is public (the owner's decision, 22 December 2026), holds company data, and was built on one
  person's machine.
- **Change.**
  - **The split is decided: everything is public.** Before going public the history was checked: every commit is under the
    account's GitHub no-reply address, and no key, token or personal email is in any commit. If the company later wants
    part of it private again, this is the split to use:

    | Public (if the owner agrees) | Private |
    |---|---|
    | the pipeline code, the player, the rules, the subject folders' code and settings, the test lessons, the docs, a few sample lessons cleared for release | the teachers' question bank (`data/sme-cbq/`), the lessons, the teachers' notes and reviews, the past-year bank's working files |

    The private part becomes a separate private repository or a private bucket that the pipeline reads with a
    read-only credential.
  - If part is ever made private, start the public repository from a clean snapshot, so old history is not shared.
  - **Rotate** the Gemini key and the GitHub token before the repository is shared. Keys stay in
    `~/.config/physics-pipeline/` locally and in the CI and cloud secret stores; never in files.
  - **Secret scan** as a pre-commit hook and in CI (W3). `.gitignore` already blocks `*.key`, `*.token` and `.env`.
  - **No personal data**: no personal names, emails, phone numbers or home paths in files. Check `docs/teacher-review/`
    (the teachers' notes), the reviews in `lessons/*/review/`, and links to private Google Docs (for example in
    [`docs/teacher-review-2026-12.md`](teacher-review-2026-12.md)) before anything is made public. Reviewers are recorded by a code.
  - **Licences.** Add a licence for the code. NCERT pictures keep the "© NCERT" mark and are never redrawn and passed off
    as ours ([`pipeline/rules/figure-guide.md`](../pipeline/rules/figure-guide.md)). Maps use Natural Earth data (public domain) and India's official
    boundary ([`data/maps/`](../data/maps/)). Whether NCERT pictures may be used in a public or paid product is open question 4.
- **Files.** new `.pre-commit-config.yaml`, `LICENSE`, `SECURITY.md`; `.gitignore`; [`README.md`](../README.md) ("Rules for working
  here").
- **Done when** the secret scan passes on the full history of the shared repository, the keys in use are new, and the
  public part holds no company data and no personal data.

### W13. Retire the video gate

- **Problem.** Video recording stopped on 18 December 2026, but `run.py` and `package.py` still require
  `Video verdict: PASS`, so no lesson can reach "packaged" (bottleneck 11).
- **Change.** "Finished" means final check PASS plus a current sign-off. Video and package become optional exports,
  outside the main `ORDER` in `run.py`. Steps 10 and 11 stay in the repository for when a video is wanted.
- **Files.** `pipeline/run.py`, `pipeline/steps/step11_package/package.py`, `CLAUDE.md`, [`README.md`](../README.md).
- **Done when** `run.py --chapter` ends at "checked" or "signed off", and no document says a video is required.

---

## 5. The phases

All durations are **estimates** for one pipeline engineer working with the owner, plus the teachers' own time for W7
and W8. They will move once Phase 0 is done and the first chapter runs on the new set-up.

| Phase | When (estimate) | Delivers | Workstreams |
|---|---|---|---|
| **0. Make it shareable** | this week, about 3 to 5 working days | Keys rotated; the public/private split decided; no home paths; `setup.sh` and `doctor.py`; the video gate retired; `status.json` covers every step and a static status page; `run.py --chapter` with `--resume`; CI v0 (secret scan, validate, and the screen tests of `all-asks` and `all-blocks` on each pull request). Teachers asked for the model answers of the next picks | 1, 3 (part), 7 (start), 10 (dashboard), 11 (start), 12, 13 |
| **1. Off the laptop** | about 2 to 3 weeks after Phase 0 | The container; test workers; the agent runner; audio and pages in object storage and a clean repository; player versioning and the regression suite in CI; the voice provider interface and a higher quota; `/make-chapter`; the staging site | 2, 3, 4, 5, 6, 9 (staging), 11 |
| **2. Teacher loop and scale** | about 2 to 4 weeks after Phase 1 | The question database; the teacher form and `signoff.json`; the production site with access control; costs and stall alerts; the new checks that move final-check catches earlier | 7, 8, 9 (production), 10 |
| **3. All chapters** | ongoing, limited by teachers' time and data | Chapters run through `/make-chapter`, several at once | all, in use |

**What to do first (Phase 0, in order):**

1. Done 22 December 2026: the repository is public by the owner's choice. Keep personal details and keys out (secret scan before every push).
2. Rotate the Gemini key and the GitHub token.
3. Remove absolute home paths; add `setup.sh` and `doctor.py`; time a new person through set-up.
4. Retire the video gate (W13), so the code's "finished" matches reality.
5. Extend `status.json` and add `status.py --html`.
6. Add `run.py --chapter` and `--resume`.
7. Turn on CI v0 and branch protection.
8. Send the teachers the list of picked Maths and Physics questions that need model answers.

**Scale, as rough arithmetic (not a forecast).** At 3 lessons a chapter ([`docs/HOW-TO-MAKE-A-CHAPTER.md`](HOW-TO-MAKE-A-CHAPTER.md)), 129 chapters is
about 387 lessons. At today's voice quota alone (about 25 lessons a day) that is about 16 days of voice, before any
re-recording. At the last run's pace (32 lessons in about 6 days) it is about 70 days. These two numbers are why
workstreams 2, 5, 8 and 11 come before Phase 3.

---

## 6. Roles

| Role | How many (suggestion) | What they do | Touch points |
|---|---|---|---|
| **Content lead** | one per subject, or one per group of subjects | Owns the subject folder (`subjects/<slug>/guide.md`, `checks.py`); approves picks; plays the first lesson of each chapter; sorts teacher comments into fixes, guide notes and new checks; decides when a lesson fails 3 review rounds | Touch 1, Touch 2 |
| **Teacher reviewer** | one per subject | Writes missing model answers; confirms wording taken from papers; reviews lessons on the form and signs off; answers when the analyst flags a model answer | Touch 3 |
| **Pipeline engineer** | one, at first | Owns `pipeline/`, the player and its versions, CI, the container, storage, voice providers, the dashboard; turns each new check into code; keeps `KNOWN-ISSUES.md` short | none in the lesson flow; reviews pull requests to shared code |
| **Operator** | one, can be the content lead at first | Starts `/make-chapter` runs; watches the dashboard; clears blockers (quota, a failed round, a stale sign-off); publishes; reports weekly progress and cost | none in the lesson flow |

The rule that the agent which wrote a lesson never reviews it stays. It applies to people too: the content lead who
approved the picks is not the teacher who signs off.

---

## 7. Risks and open questions

### Risks

| Risk | Why it matters | What reduces it |
|---|---|---|
| Company data in a public repository | The owner made it public on 22 December 2026; the bank and the lessons belong to the company | Keep personal details and keys out; the split of W12 if the company changes its mind |
| Model answers for Maths and Physics do not arrive | 1,439 questions have none, and the pipeline never invents one | Ask only for the picked questions first; the dashboard shows the waiting list |
| A second voice provider sounds different | Teachers will notice a different Sir; the voice is part of the lesson | One provider per lesson; the hash includes the provider; a teacher listens before a switch |
| The voice model is a preview model | It may change or be withdrawn | The provider interface of W5 |
| Fewer people looking, more faults slipping through | The final check found faults three reviewers missed | Keep the independent final check; Touch 2 and Touch 3 stay human |
| A player version breaks old lessons | 21 lessons had to be retested last time | Version pinning and the regression suite (W6) |
| Agent usage and cost at scale are unknown | 387 lessons with 2 to 3 review rounds each is many agent runs | Cost per lesson on the dashboard from the first chapter of Phase 1; fewer rounds through W8 |
| Teachers' time | Every subject needs a first sign-off, and sign-off gates production | One form, short; a lesson at a time; a reviewer per subject named early |
| NCERT pictures in a public or paid product | The owner decided they may be used with the "© NCERT" mark; reuse outside the company may need NCERT's permission | Open question 4 |

### Open questions for the owner

1. **Public or private?** Decided 22 December 2026: public, all of it. Revisit if the company wants the bank private (W12).
2. **Budget.** For a higher voice quota or a second provider, for agent usage, and for cloud workers and storage.
3. **Where to run.** Which cloud account for the containers, the storage and the site? Can the NCERT table's read-only
   access be given to the cloud runner, or should every NCERT figure come from the official chapter PDFs?
4. **NCERT pictures outside the company.** Is the "© NCERT" mark enough for the way the lessons will be shared, or is
   permission needed?
5. **Who are the teacher reviewers** for each subject, and how quickly can they return a form?
6. **How many lessons a chapter?** Three is today's practice. More lessons mean more voice, review and teacher time.
7. **Production audience.** Will students reach the production site directly, or through another product? This decides
   access control and the slow-phone target (check C10).
8. **Video.** Is a video ever needed again (for example for sharing on another platform)? If not, steps 10 and 11 can be
   removed rather than parked.
