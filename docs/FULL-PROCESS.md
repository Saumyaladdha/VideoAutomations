# The full process: from a teachers' question to a finished lesson

**Start here** if this repository was shared with you. This file explains the whole process in one place: what we have made
so far, where the data is, every step in detail with the exact commands and prompts, how quality is checked, and how to make
the lessons of a new chapter (worked example: **Chemistry chapter 1, Solutions**). It links to the detailed files; it does
not repeat them.

| If you want… | Read |
|---|---|
| what is special to each subject, what its teachers said and which lessons to copy | [`docs/SUBJECTS.md`](SUBJECTS.md) |
| every lesson made so far, with its asks, length and verdict | [`lessons/CATALOGUE.md`](../lessons/CATALOGUE.md) |
| how to make this production-grade and faster | [`docs/PRODUCTION-PLAN.md`](PRODUCTION-PLAN.md) |
| the teachers' review in full: what they said, why, what changed | [`docs/teacher-review-2026-12.md`](teacher-review-2026-12.md) |
| the rules every lesson must meet | [`pipeline/rules/teacher-review.md`](../pipeline/rules/teacher-review.md) (rules version 2), [`pipeline/rules/lesson-rules.md`](../pipeline/rules/lesson-rules.md) |
| the code, file by file | [`docs/CODE-STRUCTURE.md`](CODE-STRUCTURE.md) |
| the prompts to type, short version | [`docs/HOW-TO-MAKE-A-CHAPTER.md`](HOW-TO-MAKE-A-CHAPTER.md) |

---

## 1. What a lesson is

One board question becomes one **guided lesson**, about 1 to 5 minutes long depending on the marks:

- **Sir** speaks in Hinglish (Hindi sentences with everyday English words: "small", "double", "equal").
- A **white board** fills in, in English, with exactly what the student should write in the exam: Given / To find for a
  numerical, headed points for theory, the journal format in Accountancy, sub-parts for a case. Everything Sir works out is
  written. Nothing vanishes; the board grows downward and the figure stays pinned on top.
- The student answers **a few asks** on the way (1 or 2 for a 1-mark question, up to 5 for an 8-mark one). Each ask is the
  step that earns a mark or the trap of the question. Real-mistake options, one short nudge after a wrong answer ("…phir
  socho"), one short line of praise after a right one. No timers, and the player never answers for the student.
- It ends with the **model answer** as the exam expects it, with the marks beside each line.

A lesson is data, `lessons/<subject>/<id>/lesson.json`, played by one shared player (`pipeline/player/`). The build step
turns it into a page, `index.html`, with the voice clips beside it in `audio/`.

## 2. What we have made so far (the references)

| What | Where | Notes |
|---|---|---|
| **32 lessons** under rules version 2: 3 for each of the 10 subjects from the teachers' earlier bank, plus 2 model lessons from the chapter-wise bank (`c12-bio-biotech-principles-01`, `c12-chem-electrochemistry-01`) | `lessons/<subject>/<id>/`, listed in [`lessons/CATALOGUE.md`](../lessons/CATALOGUE.md) | every one analysed, planned, written, reviewed, voiced, built and screen-tested at three sizes; the catalogue shows each one's independent final-check verdict |
| **Play them** | open [`PLAY.html`](../PLAY.html) in Chrome (it opens every built lesson; a ✓ marks the lessons that passed the final check) | works offline from a clone: the pages and audio are in the repository |
| **The review page** (the lessons that passed, online, one page) | https://claude.ai/artifact/D73wX3Fuh7Wv67VZX9kQjt | made by `pipeline/tools/build_hub.py --finished` |
| The first Physics lessons, before the multi-subject pipeline | `lessons/physics/c12-tir-bulb-tank-01`, `c12-prism-min-deviation-01`, `c10-electricity-parallel-01`, … | the exam-first numerical style every subject copies |
| Recorded videos from before the teachers' review | `reference-videos/before-teacher-review/` | show the old, longer style: compare them with the new lessons to see what changed. Video recording stopped on 18 December 2026; lessons are now played as pages |
| The teachers' comments on those lessons, and every change made because of them | `docs/teacher-review-2026-12.md`, `docs/teacher-review/`, `docs/SUBJECTS.md` | |
| Every review of every lesson | `lessons/<subject>/<id>/review/` | `round-N-*.md` (the review rounds), `final-check.md` (the independent final check), `writer-notes.md` (what the writer changed) |
| Lessons to copy, one per kind | see the "Lessons to copy" table of each subject in `docs/SUBJECTS.md` | e.g. `c12-chem-electrochemistry-01` (a 4-mark passage case from the new bank), `c12-hist-kinship-caste-class-01` (an 8-mark long answer), `c12-geo-world-population-01` (a map) |

## 3. Where the data is (all of it is in this repository)

Everything a lesson is made from is local, inside `data/`. Nothing is fetched from the company's systems to make a lesson
(the only exception is the optional NCERT figure table, section 7).

```
data/
  sme-cbq/chapters/        THE QUESTION BANK to make lessons from: the subject teachers' CBQs, received 21 Dec 2026
    README.md              read this first: what each subject's data holds and what it lacks
    INDEX.md, index.json   every subject and chapter with its counts (by marks, by type, with answers, with pictures)
    <subject>/source/      the teachers' own Word and PDF files, untouched: the truth when anything looks odd
    <subject>/chNN-*.md    a chapter to READ: every question, its options, its answer, its marks
    <subject>/chNN-*.json  the same as data: id, chapter, type, marks, text, options, parts, answer, pictures
    <subject>/images/      the pictures taken out of the Word files
  sme-cbq/raw, pages/      the earlier, smaller bank the first 30 lessons were made from (kept: those lessons point to it)
  pyq-bank/                19,468 past-year board questions, parsed and marked by pattern (to see what the exam asks)
  picks/                   the questions chosen for lessons, copied word for word from the bank (one file per subject)
  maps/                    country outlines and rivers for map.py (India's official boundary)
  input/                   pasted question batches, if a question comes from outside the bank
  DATA-REQUIREMENTS.md     what a question must carry before it can become a lesson
```

**8,273 questions · 129 chapters · 10 subjects.** A question's id says where it lives: `chem-ch01-q002` is Chemistry,
chapter 1, question 2. What each subject's data lacks today (from `data/sme-cbq/chapters/README.md`):

| Subject | Ready to use | Missing |
|---|---|---|
| Biology, Political Science, Geography | yes, all answered | — |
| History | 738 of 761 answered | 23 answers blank |
| Chemistry | 1,333 of 1,408 answered | 75 answers blank; formulas typed without subscripts (write them properly on screen) |
| Accountancy, Business Studies, Economics | answered (the marking scheme) | the question is a **summary** with the paper reference: take the full wording from that paper first |
| Maths, Physics | questions only | **no model answers**: a teacher must write and check one before a lesson is made |

The teachers' model answer is **the answer of record**. Nobody changes a question or a model answer silently: an error is
reported with the correction.

## 4. Set up once (about 15 minutes)

1. Install python3, node and Google Chrome (macOS assumed; Linux works for everything except `afconvert`, where the bundled ffmpeg is used).
2. In the repository: `cd pipeline && npm install && cd ..` and
   `python3 -m venv pipeline/.venv && pipeline/.venv/bin/pip install rdkit pymupdf`.
3. Voice needs a Gemini API key, kept **outside** the repository: `~/.config/physics-pipeline/gemini.key` (`chmod 600`), or the
   environment variable `GEMINI_API_KEY`. Never paste a key into a chat, a file of the repository or a commit.
4. Open the folder in Claude Code. It reads `CLAUDE.md` by itself (the steps, the quality bar, the "never" list); the small
   agents are in `.claude/agents/`, the slash commands in `.claude/commands/`.
5. Check: *"Run the three screen tests on pipeline/tests/all-asks and pipeline/tests/all-blocks and tell me the result."*
6. While tests or voice run, keep the computer **plugged in, awake and with the lid open**. A sleeping laptop stalls the
   screen tests ("did not reach the end").

## 5. The process, step by step

Eleven steps; each has a folder `pipeline/steps/stepNN_name/` with its guide (`README.md`) and its script. Claude (with
its agents) does the thinking steps, scripts do the mechanical ones, and `status.json` in each lesson folder records where
the lesson is. `python3 pipeline/run.py <ids…> --from <step> --to <step>` runs the code steps in order.

| # | Step | Who | What comes out (in `lessons/<subject>/<id>/`) | Time per lesson (this run) |
|---|---|---|---|---|
| 1 | Pick and intake | you approve, `pick.py` copies | `question.json` | minutes |
| 2 | Analyse | agent `pyq-analyst` | `analysis.md` | 5–10 min |
| 3 | Plan | agent `lesson-planner` (+ `variety-checker`) | `plan.md` | 5–10 min |
| 4 | Write | agent `lesson-writer` (+ `figure-artist`) | `lesson.json`, figure scripts | 20–40 min |
| 5 | Validate and compare | `validate.py`, `compare.py` | `validate.json`, `compare.json` | seconds |
| 5b | Review, before voice | agents `examiner`, `content-reviewer`, `screen-reviewer` | `review/round-N-*.md`, `review.md` | 10–15 min a round, up to 3 rounds |
| 6 | Voice | `voice.py` (Gemini TTS) | `audio/*.mp4`, `dur.json` | a few minutes; limited by the daily quota |
| 7 | Build | `build.py` | `index.html` | seconds |
| 8 | Test | `test.js` at 390×844, 360×640 (answering wrong first), 1280×720 | `test/<size>/report.json` and screenshots | 1–3 min a size |
| 9 | Final check | a fresh agent that neither wrote nor reviewed the lesson | `review/final-check.md` ending `Verdict: PASS` or `FIX` | 5–15 min |
| 10–11 | Video and package | `record.js`, `package.py` | — | **not used now** (recording stopped 18 Dec 2026) |

### Worked example: make Chemistry chapter 1 (Solutions)

**Prompt to start** (Claude Code, in the repository):
> Read docs/FULL-PROCESS.md and make the lessons for Chemistry chapter 1 from the teachers' bank, under rules version 2.
> Pick 3 questions of different marks and types, each with a complete model answer, show me the picks and why, and wait
> for my OK. Then make the first lesson only, up to the final check, and stop.

What happens, step by step:

**Step 1 — Pick (you approve).** Claude looks at the chapter:
```
python3 pipeline/steps/step01_intake/pick.py --bank chemistry --chapter 1 --answered      # the chapter's answered questions, one line each
python3 pipeline/steps/step01_intake/pick.py --show chem-ch01-q002                       # one question in full, with the teachers' answer and pictures
```
It proposes three: different marks (say a 1-mark Assertion–Reason, a 3-mark numerical, a 5-mark case), different
patterns, a chapter part not yet covered (`lessons/VARIETY.md`, `lessons/CATALOGUE.md`). You say yes or swap one. Then:
```
python3 pipeline/steps/step01_intake/pick.py --draft chem-ch01-q002 --lesson-id c12-chem-solutions-02
python3 pipeline/steps/step01_intake/pick.py --make data/picks/chapters/chemistry.json
```
`--draft` copies the question **word for word** into the picks file; the analyst fills in what it lists under `todo`
(pattern, answer format, marks per line). `--make` creates `lessons/chemistry/c12-chem-solutions-02/question.json`.

**Step 2 — Analyse** (`pyq-analyst`, guide `pipeline/steps/step02_analyse/README.md`). It solves the question again
independently, recomputes every number in Python, checks every fact against NCERT, names the trap, and writes the exam
answer line by line with the marks. If the teachers' answer looks wrong or ambiguous, **it stops and tells you**.

**Step 3 — Plan** (`lesson-planner`). First `python3 pipeline/steps/step03_plan/variety.py` refreshes
`lessons/VARIETY.md`, the ledger of what every lesson already uses. The plan fixes the length budget for the marks
(rules v2, R6: 1 mark 75 s and 1–2 asks … 5 marks 240 s and 4 asks), where each ask goes and which mark it earns, the
hook, the opening and the figure, all different from recent lessons (no prop or interaction repeated lesson to lesson).
Lessons of the same chapter are planned one after another, so each planner sees the others.

**Step 4 — Write** (`lesson-writer`, `figure-artist` for a hard figure). It writes `lesson.json`: sections, scenes, Sir's
sentences (`hi` Hinglish to speak, `en` English for the subtitles), the board items with their times, the asks with
real-mistake options, nudges and praise. It follows `subjects/chemistry/guide.md` (the subject's nuances; see
`docs/SUBJECTS.md`) and `pipeline/rules/figure-guide.md` for figures (section 7 below). It must finish with validate,
compare, build and the three tests passing.

**Step 5 — Validate and compare** (`validate.py`, `compare.py`). Automatic checks: the length budget, the first ask
within 20 s, Sir never talking more than 45 s at a stretch, praise at most 15 words, a nudge at most 18 words ending
"phir socho", sentences at most 16 words, at most one ask in three choose-one, every number Sir says written on the board,
every part ending with its exam answer, the paper's own option letters, no Devanagari on screen, plus the subject's own
checks (`subjects/<subject>/checks.py`). `compare.py` checks the lesson differs from the rest of the library.

**Step 5b — Review, before voice** (so no voice is spent on words that will change). `export_script.py <id>` writes
`script.md`; three fresh agents read it: the `examiner` (would this copy get full marks?), the `content-reviewer`
(correct, NCERT words, Class 12 tone, the outsider test) and the `screen-reviewer` (the test screenshots). On FIX the
writer fixes and new reviewers look again; at most 3 rounds, then the remaining issues go to you.

**Step 6 — Voice.** `python3 pipeline/run.py c12-chem-solutions-02 --from voice --to test` records Sir's clips with
Gemini TTS in the subject's teacher voice, up to 5 clips a request, checks each clip says its exact words (a speech
check), and caches each clip by a hash of its words: changing one sentence records one clip again. The free quota is about
90 requests a day (about 25 lessons); when it runs out, voice continues the next day.

**Step 7 — Build.** `build.py` makes `index.html` from `lesson.json`, the player and the subject's board blocks.

**Step 8 — Test.** `test.js` plays the whole lesson in Chrome at three sizes: a phone answering right (390×844), a small
phone answering **wrong first** (360×640: every nudge, every second try), and a laptop (1280×720). It fails the lesson for
anything cut off, overlapping, hidden or jumping in size, a figure label under another part, a tap spot too small, a
console error, or a lesson that does not reach the end. It saves a screenshot at every step, the end card, and the model
answer after Sir's last word.

**Step 9 — The final check.** A **fresh** agent that neither wrote nor reviewed the lesson follows
`pipeline/steps/step09_review/final-check.md`: it plays every ask as a student and as an outsider, recomputes every
number, looks at every screenshot, and writes `review/final-check.md` ending with one line, `Verdict: PASS` or
`Verdict: FIX` with the fixes written out. On FIX a writer fixes (never writing a verdict) and another fresh agent checks
again. **Only a PASS lesson goes to a teacher or the review page.** In this run, this check caught what the earlier
rounds missed: asks an outsider could answer ("divide by 3"), an answer on the screen before its ask, an option cut off on
a small phone, a model answer too tall for the end.

**Then — you play it, and the teacher.** Open `lessons/chemistry/c12-chem-solutions-02/index.html` in Chrome on a
phone-sized window; play it once all right and once all wrong, with `docs/teacher-review/review-form.md` as the checklist.
Send it with the form to the Chemistry teacher **before** making the rest of the chapter (standing rule: one lesson per
subject is approved first). Each fault a teacher reports becomes a rule and an automatic check the same week.

**Then the rest of the chapter**, in parallel (different questions), with the same steps.

**Publish for review.**
```
python3 pipeline/tools/build_hub.py --finished --embed --no-videos --out output/lessons-rules2   # one-file pages of every PASS lesson
python3 pipeline/tools/build_index.py                                                           # PLAY.html
python3 pipeline/tools/build_catalogue.py                                                       # lessons/CATALOGUE.md
```
`--finished` takes only lessons that are validated, voiced, built, tested clean at all three sizes after the last build,
and passed the final check after the last change.

## 6. The quality bar, and why (the teachers' review in one table)

The subject teachers reviewed the first lessons (21 December 2026). Their verdict: the answers were correct, but the
lessons were too long for the marks, had too many questions in between, a flat tone, and some faults. Every point became
a rule and a check (`pipeline/rules/teacher-review.md`):

| What teachers saw | Why it happened | What we changed |
|---|---|---|
| "Lengthy", "too many questions in between" | a lesson's length followed the topic, not the marks | a voice and ask budget by marks (R6), checked by `validate.py` |
| "Boring", "tone not engaging", "lack of student engagement" | long talk before the first ask; warm-up asks; long praise | first ask within 20 s, talk at most 45 s, every ask earns a mark, short praise and nudge (R7, R8) |
| "Write every step", "point-wise format" (Maths and others) | Sir said steps the board never showed | every number Sir says is written; every part ends with its exam answer in points (R9, R10) |
| "Wrong answer but shows correct" (Biology, Chemistry) | a far guess was labelled "Correct!" | feedback says what happened (R1); the wrong-answer test catches it |
| "Teacher said C, the correct one is A" (Physics) | Sir named a letter that was not that option | the paper's own options and letters (R3), checked |
| "Tap not working", "dashboard not working" (Political Science) | small, unmarked tap spots | tap spots at least 48 px with a marker, the count of choices on the card (R4) |
| "Over-simplifying caused confusion" (Accountancy) | everyday words instead of the book's term | the book's term first, in the book's words (R11) |

After that review the owner added: **the outsider test** (no ask that someone who never studied the chapter could answer
from the screen or common sense), **no "Sure / Think so / Guessing" step in Chemistry**, **figures that never look odd**
(nothing drawn over a label), **always obvious what to tap**, **a clean screen for a 17-year-old**, and **English on screen,
Hinglish in the voice**. Subject by subject: `docs/SUBJECTS.md`.

## 7. Figures and NCERT pictures (all subjects)

Full rules: `pipeline/rules/figure-guide.md`. In short:

- **Geometry, graphs, circuits, ray diagrams, Punnett squares, timelines:** a Python script in the lesson folder computes
  every coordinate and prints the SVG, so the numbers on the figure equal the lesson's. Draw it **the way NCERT draws it**
  (same symbols, arrows, labels, orientation); keep the NCERT figure open beside yours.
- **Chemistry structures:** `subjects/chemistry/tools/smiles.py` (RDKit) from SMILES.
- **Maps (History, Geography, Political Science):** always `pipeline/tools/map.py`, accurate and with India's official
  boundary; never traced. The NCERT map of the chapter is the reference for which places and names to show.
- **NCERT's own pictures may be used in every subject** (owner's decision, 22 December 2026): a complex diagram the student
  must recognise (Physics: the galvanometer, the cyclotron, the AC generator; Biology: the heart, the nephron; Chemistry:
  the Daniell cell), a source in History. Take it from NCERT's files and **keep the "© NCERT" mark**:
  - Class 12 Physics, Chemistry, Biology with company AWS read access: `python3 pipeline/tools/ncert.py figures PHY12L 4`,
    then `… svg PHY12L 4 <fig no> > fig.svg`.
  - Anyone, any class or subject: download the chapter PDF from https://ncert.nic.in/textbook.php, then
    `pipeline/.venv/bin/python pipeline/tools/ncert.py pdf <chapter.pdf> <page> "x0,y0,x1,y1" --label "Figure …" > fig.svg`.
- **The question's own picture:** `pipeline/tools/qimage.py`, as printed.
- Look at every figure as a PNG before use (`node pipeline/tools/render_svg.js fig.svg fig.png`). Nothing sits on a
  label; nothing childish; every shape carries information from the question.

## 8. The screen: what the student sees

- **Fonts** (from Google Fonts, open licence; loaded by the page, with system fallbacks offline): **Outfit** for the
  player (cards, buttons, subtitles), **Caveat Brush** for Sir's handwriting on the board, **Source Serif 4** for printed
  text such as the question card.
- Sizes tested: 360×640, 390×844, 1280×720. The figure stays pinned at the top, one card at a time, and the question stays
  one tap away when an ask is open.
- Subtitles in English by default; the student can switch them to Sir's own Hinglish words. No Devanagari on screen, ever.
- Never a "draft" or "being fixed" tag on a page someone will see.

## 9. Rules that are never broken

From `CLAUDE.md` ("Never"): never put a key or token in the repository; never invent an exam year or source; never make a
lesson from a question nobody gave you; never let the writer review its own lesson; never pass a lesson on your own
check (only an independent reviewer's verdict counts); never edit the shared player or a subject folder for one lesson;
never change a teachers' question or answer silently; AWS and S3 access is read-only; no personal details anywhere.

## 10. What is not finished

- Open player issues, each with the lesson where it was seen: [`pipeline/KNOWN-ISSUES.md`](../pipeline/KNOWN-ISSUES.md).
- Questions for the teachers and the plan after their review: the end of `docs/teacher-review-2026-12.md`.
- Data gaps (model answers for Maths and Physics, full wording for Accountancy, Business Studies and Economics): section 3.
- Making this faster and not dependent on one laptop: [`docs/PRODUCTION-PLAN.md`](PRODUCTION-PLAN.md).
