# How to make the lessons of a chapter (with Claude Code)

For a person who has this repository and Claude Code, and has not worked on the pipeline before.
You type the prompts below; Claude does the work and tells you what it needs. Nothing here needs you to read code.

## 1. Set up once (about 15 minutes)

1. Install: python3, node, Google Chrome. macOS is assumed.
2. In a terminal, inside the repository:
   ```
   cd pipeline && npm install && cd ..
   python3 -m venv pipeline/.venv && pipeline/.venv/bin/pip install rdkit pymupdf
   ```
3. Voice needs a Gemini API key. Save it in a file **outside** the repository:
   ```
   mkdir -p ~/.config/physics-pipeline && nano ~/.config/physics-pipeline/gemini.key     # paste the key, save
   chmod 600 ~/.config/physics-pipeline/gemini.key
   ```
   Never paste the key into a chat, a file of this repository, or a commit.
4. Open the repository folder in Claude Code. It reads `CLAUDE.md` by itself: the steps, the quality bar and the "never" list.
   The small agents it uses are in `.claude/agents/`, the slash commands in `.claude/commands/`.
5. Check that everything works. Prompt:
   > Run the three screen tests on pipeline/tests/all-asks and pipeline/tests/all-blocks and tell me the result.

## 2. Know what you are making

Read these three, in this order (20 minutes):

| File | Why |
|---|---|
| `docs/teacher-review-2026-12.md` | what the teachers said about the first lessons, why each fault happened, and what changed |
| `pipeline/rules/teacher-review.md` | the rules that came out of it (rules version 2) and the checks that enforce them |
| `subjects/<subject>/guide.md` | how that subject's answers are written, with its teacher's comments at the end |

Then play two finished lessons from the review page (`output/README.md` has the links) and one reference video in `reference-videos/`.

## 3. The questions

The teachers' question bank is in `data/sme-cbq/chapters/<subject>/`, one file per chapter, with every question,
its marks, its type and its model answer. `data/sme-cbq/chapters/INDEX.md` lists every chapter with its counts.
The teachers' model answer is the answer of record. Nobody changes its wording silently.

Prompt, to see a chapter:
> Show me the questions of Accountancy chapter 3 in the teachers' bank as a table: id, marks, type, first line.

## 4. One chapter, start to finish

Make **one** lesson first and get it approved by the subject teacher. Then make the rest. This order is a rule
(`pipeline/rules/teacher-review.md`, standing rule 2): it is what stops thirty lessons being made on a shape nobody tested.

### Step A: pick (5 minutes)
> For Accountancy chapter 3, pick 3 questions from the teachers' bank for lessons: different marks (one 1-mark,
> one 3- or 4-mark, one 6-mark), different types, each with a complete model answer. Show me the picks and why,
> then create the lesson folders.

Claude writes `data/picks/<subject>.json` and creates `lessons/<subject>/<lesson id>/question.json`.

### Step B: the first lesson (about 40 minutes, mostly Claude working)
> Make the lesson for <lesson id> under rules version 2, up to the screen tests. Follow CLAUDE.md "Running a batch":
> analyse, plan, write, validate, review with fresh reviewers, then voice, build and test, then the final check by a
> fresh agent (pipeline/steps/step09_review/final-check.md); on FIX, a writer fixes and a new agent checks again.
> Stop and tell me if the analyst finds the model answer wrong or unclear.

What you get back: a table (marks, asks, voice length against the budget, review rounds, test results) and the page
`lessons/<subject>/<lesson id>/index.html`. Open it in Chrome and play it yourself, on a phone-sized window.

### Step C: your own play-through (10 minutes)
Play it once answering everything right, once answering everything wrong. Use `docs/teacher-review/review-form.md` as your
checklist. Anything you do not like, say it plainly:
> In <lesson id>: the second ask is too easy, the praise after ask 1 is too long, and line 3 of the board is crowded
> on a phone. Fix these, review again with fresh reviewers, and rebuild.

### Step D: the teacher (their time)
> Build the review page for <lesson id> and give me the link to share.

Send the link and `docs/teacher-review/review-form.md` to the subject teacher. When the form comes back:
> Here is the teacher's review of <lesson id>: <paste>. For each comment tell me the cause, fix it, and add a check
> so it cannot happen again. Then update the subject guide with what we learnt.

### Step E: the rest of the chapter
> The teacher approved <lesson id>. Make the other lessons of this chapter the same way, in parallel where the rules
> allow, and give each a different interaction. Report in one table.

## 5. Fifteen chapters

Do it subject by subject, one chapter per prompt, a few chapters a day. What limits you:

| Limit | What it means | What to do |
|---|---|---|
| Voice quota | about 25 lessons of voice a day on one key | write and review more lessons than you voice; voice the approved ones first |
| Reviews | a lesson gets at most 3 review rounds | if it still fails, read `review.md` and decide: simpler lesson, or another question |
| Variety | lessons of one chapter must not repeat the same asks, hook or opening | Claude keeps `lessons/VARIETY.md`; plan same-chapter lessons one after another |
| Teacher time | one approval per subject before a batch | send the first lesson of a subject early |

A prompt for a whole batch:
> Make lessons for Business Studies chapters 4, 5 and 6: three questions a chapter, different marks and types.
> Chapter 4 first, up to the review page, and wait for my go-ahead before voicing chapters 5 and 6.

Status at any time:
> /pipeline-status

## 6. What "good" means (the short list)

A lesson is ready when all of these are true. The checks named are in `pipeline/rules/teacher-review.md`.

- The answer is the teachers' model answer, verified again, and the board ends as the exam copy in points with marks (C7, C8).
- Length and asks follow the marks: 75 s and 1 or 2 asks for 1 mark, 300 s and 4 or 5 asks for 6 marks; first ask within 20 s (C6, C11).
- Every ask is a step that earns a mark; at most one in three is choose-one (C11).
- Wrong answers are never labelled correct; the student always makes the final tap (C1).
- When a part is an MCQ, the card shows the paper's own options and letters (C3).
- Every voice clip says exactly its words: nothing cut, no silence over 1.5 s (C2, C5).
- Tap spots are large and marked; the screen is clean at 360x640, 390x844 and 1280x720 (C4, screen tests).
- Sir speaks Hinglish with everyday English words; everything on screen is English. Class 12 register.
- A reviewer who did not write it passed it, and the subject teacher approved the first lesson of the subject (C12).

## 7. When a check fails

| Message | What it means | Prompt |
|---|---|---|
| `validate`: over the budget / too many asks | the lesson is too long for its marks | "Shorten <id> to the budget: keep the asks that earn marks, cut the rest, shorten the praise." |
| `validate`: option letters | Sir names a letter that is not that option on the card | "In <id>, use the paper's own options on the card and name options by words and letter." |
| `validate`: spoken step not written | Sir calculates aloud | "In <id>, write every calculation Sir speaks as a line on the board." |
| `check_speech`: cut at the wrong place | a sentence is missing or in the next clip | run the command the message prints (`voice.py <id> --only … --force --batch 1`) |
| `check_speech`: silence / pace | a pause inside a line, or too fast | same command |
| `test`: tap spot too small / no marker | a figure's tap area is tiny or invisible | "In <id>, make the tap spots of scene <sNN> larger and visible." |
| `test`: overflow / hidden / figcut | something is cut off on a small screen | "Fix the screen problems the test reports for <id> at 360x640; do not change the shared player." |
| `voice`: quota | today's voice requests are used up | continue other lessons; voice the rest tomorrow |

## 8. Never

- Never put the Gemini key, or any token, in this repository or a chat.
- Never invent an exam year or source; never change a teacher's question or model answer silently.
- Never let the agent that wrote a lesson review it.
- Never edit `pipeline/player/` or `subjects/` to fix one lesson: they are shared by all.
- Never share a lesson whose `review.md` does not end in `Verdict: PASS`.
- No Devanagari on screen. No timers. The player never answers for the student.
