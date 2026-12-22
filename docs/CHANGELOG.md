# Change log

What changed in this repository, newest first. Each entry says what changed, why, and where to look. Add an entry at the top when you change the pipeline (not for each new lesson).

## 22 December 2026: the teachers' second review, the copy check marks like an examiner (R13)

**Why.** The teachers used "I solved it → Check your copy" in the reworked lessons. Biology, Chemistry, Physics and Maths found the same fault: a 1-mark MCQ or assertion–reason answer could get ½ ("Half / wrong"), and writing only the letter felt like half. Maths also found: a formula written halfway got ½; marks sat on the first and last line only; an OR part could not be chosen or checked; one sub-part was shown as the whole question. Their words: `docs/teacher-review/teachers-notes-2026-12-22.txt`; the analysis, note by note: `docs/teacher-review-2026-12.md`, "Second review".

| Change | Where |
|---|---|
| Rule R13 (T1 to T5) and checks C14, C15 | `pipeline/rules/teacher-review.md` |
| Copy check: an MCQ answer offers only "Yes, I chose (X)" / "No, or left blank" with "The letter alone gets the full mark"; no "Half / wrong" anywhere; a half only where the line names it ("Heading only" for a headed point, or `"half"`); a question with an OR first asks which alternative was written; labels show the line's own maths; long lines scroll so the choices stay in sight | `pipeline/player/app.js`, `runtime.js`, `player.css` |
| A part run of an OR alternative no longer shows its partner's answer check first | `pipeline/player/app.js` (runQ) |
| Two lines every lesson shares: `mm_mcq` ("the letter alone earns the full mark"), `mm_or` ("which one did you solve?") | `pipeline/voice-common/` |
| `validate.py` C14: an MCQ answer worth anything but 1, "half" on an MCQ or a formula, a written line over 1 mark, three unmarked working lines before a marked answer (Maths, Physics, Chemistry; a warning elsewhere), part marks that do not add up, an OR with no `"alt"` part, a question starting at a later part. OR alternatives are left out of the main path's marks and length | `pipeline/steps/step05_validate/validate.py` |
| `copycheck.js` C15: plays the copy check (every line yes, none, half; each OR choice) and fails on any marking fault or a hidden choice. Part of `run.py`'s test step; the review page needs it clean | `pipeline/steps/step08_test/copycheck.js`, `run.py`, `pipeline/tools/build_hub.py` |
| C16: the test step also plays each OR alternative's run at 360×640 (wrong answers first) and 1280×720, into `test/<size>-or-<key>/`; the review page needs them clean. Before this, an OR part's asks, figures and end were never seen on a screen | `pipeline/run.py`, `pipeline/shared/common.py` (`or_runs`), `pipeline/tools/build_hub.py`, `step08_test/README.md` |
| Data: `"half"`, `"check": "mcq" | "line"`, parts with `"alt"` | `pipeline/rules/schema.md` |
| Lessons: Maths vectors is the whole 4-mark case with (iii)(a) OR (iii)(b); Maths determinants teaches (iii)(b); Chemistry electrochemistry teaches the OR (c); marks spread in Maths determinants, Physics moving charges and Chemistry solutions | `lessons/` |

## 21 December 2026: the teachers' review, rules version 2

**Why.** Teachers of eight subjects reviewed 24 of the first 30 lessons. Their words are in `docs/teacher-review/teachers-notes-2026-12-21.txt`; the causes and fixes are in `docs/teacher-review-2026-12.md`. In short: lessons were too long for their marks, the student waited too long before doing anything, feedback after every answer was a speech, and there were faults (a wrong guess shown as "Correct!", an option letter that did not match the paper, voice clips cut at the wrong sentence, tap spots that could not be found, steps spoken but not written).

### Rules

| Change | Where |
|---|---|
| Rules version 2 (R1 to R12): length and number of asks follow the marks, first ask within 20 s, no talk over 45 s, short feedback, every spoken step written, exam answer in points for each part, the paper's own option letters, the book's terms, Class 12 register | `pipeline/rules/teacher-review.md` |
| The old "3 to 7 asks in every lesson" rule is gone | `pipeline/rules/lesson-rules.md` |
| Each subject's guide ends with what its own teacher said | `subjects/<slug>/guide.md` |
| Every agent that writes or reviews a lesson reads rules version 2 | `.claude/agents/*.md`, `.claude/commands/make-lessons.md` |
| A lesson declares `"rules": 2`; new fields `"paper": true` on an MCQ card that is the paper's own, and `"end": {"answer": true}` | `pipeline/rules/schema.md` |

### Checks (so the same fault cannot come back)

| Check | What it stops | Where |
|---|---|---|
| C1 wrong-answer label | a wrong or far-off answer shown as "Correct!" | `pipeline/steps/step08_test/test.js` (the `--wrong` run) |
| C2 clip boundary | a voice clip that starts or ends with another clip's words | `pipeline/steps/step06_voice/clipcheck.py`, `check_speech.py` |
| C3 option letters | Sir says "option C" and the card shows something else | `pipeline/steps/step05_validate/rules2.py` |
| C4 tap spots | a tap spot smaller than 48 px or with no marker | `test.js` |
| C5 silence and pace | a silence of 1.5 s or more inside a clip; speech outside 1.8 to 3.6 words a second | `clipcheck.py` |
| C6 length budget | voice and asks over the limit for the marks; first ask later than 20 s | `rules2.py` |
| C7 spoken steps | a number Sir calculates aloud that is not written on the board | `rules2.py` |
| C8 exam answer | a part that does not end with marked answer lines adding up to its marks | `rules2.py` |
| C9 controls | previous step, hear again or part jump missing or broken | `test.js` on `pipeline/tests/all-asks` |
| C10 slow phone | page weight; a delay before each line on a slow connection | `test.js --slow` |
| C11 engagement | talk over 45 s, praise over 15 words, a nudge over 18 words, sentences over 16 words, more than one ask in three choose-one | `rules2.py` |
| C12 teacher sign-off | wrong terms, confusing explanations: one teacher of the subject reviews one lesson before the rest are made | `docs/teacher-review/review-form.md` (a person, not a script) |
| C13 figure | a label covered by another part of its figure (a stamp over numbers), two labels on top of each other, a label outside its figure | `test.js` (`figure=N` in the result line, `rep.figure`); rules in `pipeline/rules/figure-guide.md`, "Nothing covers anything" |
| Outsider arithmetic | an ask that only finishes arithmetic Sir has set up ("Divide by 3. What is…") | `rules2.py` (reported under C11) |

Third round, same day, after the user opened the first reshaped lessons ("little dumb for class 12th student", "looks weird on screens"):

| Change | Where |
|---|---|
| The outsider test: a person who never studied the chapter must not be able to answer an ask from the screen | `pipeline/rules/teacher-review.md` (R7), `CLAUDE.md`, the writer, planner, examiner and content-reviewer agents |
| Ask before the answer is on the screen: no ask after Sir has written the set-up or the rule; the hook, intro and prompt must not name the answer; wrong options are not words read off the board | `pipeline/rules/teacher-review.md` (R7) |
| An independent final check before a lesson is shown to anyone: a reviewer who did not write the lesson checks every ask and looks at every screen at 360x640 and 1280x720, and writes `review/final-check.md` ending `Verdict: PASS` or `Verdict: FIX` | `pipeline/tools/build_hub.py` (`finished`) |
| The review page refuses a lesson page that would play any clip without sound | `pipeline/tools/build_hub.py` (`silent`) |
| Chemistry: no confidence step ("Sure / Think so / Guessing") and no guessing asks | `subjects/chemistry/guide.md` |

What the first independent review of all 32 lessons found is kept beside each lesson: `lessons/<subject>/<id>/review/ask-review-1.md`. The most common fault: Sir put the answer on the board, or in his own question, just before asking.

`validate.py` reports these as errors for a lesson with `"rules": 2` and as warnings starting `rules 2:` for an older lesson. `lessons/RULES2-GAPS.md` lists, lesson by lesson, what the first lessons were over by.

### Voice

| Change | Where |
|---|---|
| A direction for each kind of line (hook, teaching, question, praise, nudge, hint, exam tip); the teacher persona is a Class 12 teacher, no longer "talking to a younger sibling" | `pipeline/steps/step06_voice/voice.py` |
| `voice.py --verify`: each new clip is checked against its words and re-recorded alone when it fails (at most 2 more tries) | same |
| `voice.py --new-voice`: move an older lesson to the new voice | same |
| `check_speech.py` fails (exit 1) on a wrong cut, a silence or a wrong pace, and prints the command that fixes it | `pipeline/steps/step06_voice/check_speech.py` |

### Player

All in `pipeline/player/`; tested on `pipeline/tests/all-asks` and `all-blocks` at the three sizes.

| Change | Where |
|---|---|
| A far-off estimate is no longer headed "Correct!": the card shows "Your guess … · Answer …" | `asks.js` (`ASKX.estimate`) |
| The player never makes the last tap for the student: the last option left glows and waits | `engine.js` (`mcq`), `asks.js` (`bet`) |
| A tap while Sir is speaking fades his voice out over 0.2 s (no hard cut) | `engine.js` (`fadeOut`, `stopLine`) |
| Marking a copy (examine ask): a tick and a cross button on every line, 48 px, no hidden second tap | `asks.js` (`ASKX.examine`), `player.css` |
| Tap spots on a figure: a pulsing ring and dot on each spot, hit areas of 48 px, and the card names the choices | `runtime.js`, `blocks.css` |
| A previous-step button beside pause and on the answer card; tapping the title opens "Steps so far" | `app.js` (`prevStep`, `openSteps`) |
| The end board shows the model answer: every marked line by part with its marks and a total (`"end": {"answer": true}`) | `runtime.js` (`answerHTML`) |
| The screen test measures tap sizes (C4), checks the label after a wrong answer (C1) and presses every control (C9) | `pipeline/steps/step08_test/test.js` |

Second round, same day, after the user opened the first reshaped lessons ("its confusing i dont what to click and what not to"):

| Change | Where |
|---|---|
| Tap-the-words ask (catch): each phrase is a filled button, the rest of the text dims, the card says "Tap one of the N highlighted phrases" and repeats the phrases as buttons when they are crowded or off screen; nothing stays tappable after the ask | `runtime.js`, `asks.js`, `blocks.css` |
| Clearer instructions for pick ("Tap one of the N marked spots"), aim and cell asks | `asks.js`, `app.js` |
| The screen test checks that every tappable phrase or spot is in view, uncovered and large enough | `pipeline/steps/step08_test/test.js` |

Third round, same evening, from the independent final checks of each lesson (a lesson goes on the review page only after a reviewer who did not write it passes it):

| Change | Where |
|---|---|
| End lines and the end card's tip wrap instead of being cut off at the right edge; the screen test measures them too | `runtime.js` (`endHTML`), `step08_test/test.js` |
| A board line with `"answer": true` and no mark (a verdict, an opening or closing sentence) is part of the model answer | `runtime.js` (`answerHTML`), `rules/schema.md` |
| When the last remember point is written, the board glides back so the model answer starts at the top of the view | `runtime.js` (`ansTop`) |
| A grid (cell) ask shows its own `label` | `asks.js`, `rules/schema.md` |
| Long paper options (A)-(D) and four-option cards fit at 360x640 and 1280x720 | `player.css` |
| The true/false round's reactions are English on screen ("Right!", "Not quite.") | `asks.js` |
| The screen test fails a board row whose text is cut off | `step08_test/test.js` |
| Fewer asks than the marks table is a warning, not an error, when a further ask would fail the outsider test (R7) | `step05_validate/rules2.py` (C6) |

Open points are in `pipeline/KNOWN-ISSUES.md` (previous goes back by step, not by line; the fade has not yet been listened to on a phone; the items "Found in the final checks").

### Data

| Change | Where |
|---|---|
| The chapter-wise question bank from the teachers: 8,273 questions, 129 chapters, 10 subjects, one folder per subject | `data/sme-cbq/chapters/` (start at its `README.md` and `INDEX.md`) |
| The script that imports a subject's files into that layout | `pipeline/tools/import_cbq.py` |
| Picking a question from the bank and turning it into a lesson folder | `pipeline/steps/step01_intake/pick.py --bank / --show / --draft / --make` |
| What a question must carry before it can become a lesson, and how ready each subject's data is | `data/DATA-REQUIREMENTS.md` |
| The review page and the voice list also read lessons picked from the chapter-wise bank | `pipeline/shared/common.py` (`picks`), `pipeline/tools/build_hub.py`, `voice_ready.py` |
| `build_hub.py --finished`: the review page offers only lessons that are validated, voiced for their present words and tested clean | `pipeline/tools/build_hub.py` |

### Lessons

- The first 30 lessons (3 for each of 10 subjects) reshaped to rules version 2. The brief used: `docs/teacher-review/REWRITE-BRIEF.md`.
- Two model lessons made from the chapter-wise bank: `lessons/biology/c12-bio-biotech-principles-01` (bank id `bio-ch09-q019`, 2 marks) and `lessons/chemistry/c12-chem-electrochemistry-01` (`chem-ch02-q016`, 4 marks).

### For a person opening the repository

| Change | Where |
|---|---|
| One page that plays every lesson; built lesson pages are now kept in the repository | `PLAY.html`, `pipeline/tools/build_index.py` |
| Reference videos, with sound | `reference-videos/` |
| How to make the lessons of a chapter, with the prompts to type | `docs/HOW-TO-MAKE-A-CHAPTER.md` |
| How the code is organised | `docs/CODE-STRUCTURE.md` |

## 16 to 18 December 2026: all subjects

- One shared core (`pipeline/`) and one folder per subject (`subjects/<slug>/`: profile, guide, playbook, checks, blocks).
- Steps renamed to `pipeline/steps/stepNN_name/`; data moved under `data/`.
- 30 lessons from the teachers' earlier competency-based bank (`data/sme-cbq/raw`), three for each subject, of different chapters and marks.
- New board blocks (points, tables, journal, map, molecule), accurate maps (`pipeline/tools/map.py`), NCERT text and figures (`pipeline/tools/ncert.py`, read-only).
- Voice recorded five clips to a request to fit the daily quota. This is what later caused clips cut at the wrong sentence; see the entry above.
- Decision of 18 December: lessons are delivered as playable pages; a video recording is optional.

## Before 16 December 2026: Physics only

- The first lessons (Class 10 Electricity, Class 12 Ray Optics), the continuous board, the player, and the first two finished videos in `output/`.
