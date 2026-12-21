# Content review, round 1: c12-bst-nature-of-mgmt-03

Business Studies, Class 12, Chapter 1. Teachers' bank Q6, 6 marks: "Explain the following characteristics of management" ((i) goal-oriented process, (ii) continuous process, (iii) all pervasive). Pattern `definition-or-statement`, format `points`.

Read: `pipeline/rules/review-checklist.md`, `lesson-rules.md`, `exam-first.md`, `subjects/business-studies/guide.md` (sections 1, 2, 3, 7), `question.json`, `lesson.json`, `script.md`, `plan.md` (sections 4 to 7), `validate.json`, `compare.json`, the three `test/*/report.json`, sheet 3 at 390×844, and the two chapter peers (`-01`, `-02`).

Earlier rounds: this folder already held a round-1 content review, round-1 examiner and screen reviews and a round-2 final review (`review.md`: Verdict PASS). I checked that all 12 of their fixes are still in `lesson.json` (the s09 nudge, the "baar baar" meaning of continuous in s02 and the end, the s08 quoted line and prompt, the end opener, s10, the red struck slip, `__simultaneously__`, the one-line options). All are there. The earlier content review was replaced by this file; a copy of it is at `/private/tmp/claude-501/s/360924955875/scratchpad/round-1-content.previous.md`.

## What I checked myself (Python)

- **The copy against the bank.** I rebuilt each point from the board (the `point`, then the blue `write` lines up to the next point, without the red slip). For (i), (ii) and (iii) the heading and the joined text equal the model answer's `head` and `text + then` exactly (3 of 3). The only change is the underline in `__simultaneously__`, which is formatting.
- **Marks.** One `"mark": "2"` on the last line of each point (s04, s07, s10): 2 + 2 + 2 = 6 = `marks`. The red slip line has no mark.
- **Limits.** Point texts 160, 175 and 130 characters (limit 200). Headings 37, 34 and 27 (limit 48). Options 28 to 33. Prompts 48 to 64.
- **Numbers.** "5,000 heaters" on the board, "paanch hazaar" in the voice and `dev`. Five functions named in the bank's order. "Teeno" in s07 is right: planning, staffing and controlling.
- **Script.** 86 `hi` lines, each with `dev` and `en`. No Devanagari outside `dev`, no digit or Latin letter in `dev`. Every wrong nudge ends "phir socho."
- **Length.** Main path 831 words, about 361 s at 2.3 words a second (6 marks: 330 to 500 s). 5 asks.
- **Tests.** 390×844 PASS (19:18). 360×640 `--wrong` PASS: it was being rerun while I reviewed (20:44 to 20:48), finished, 0 errors, 10 taps found. 1280×720: the report on disk (20:14) said "did not reach the end (stuck at guided:0:0:s01:)" after 1012 s, with the same `index.html` that had passed 390×844. Several other lessons were being tested on this machine at the same time. I ran it again: PASS, finished, 5 asks, 0 errors, 0 overflow, 0 size changes. It was not a fault in the lesson.

## Blocking: correctness

| Item | | Note |
|---|---|---|
| Final answer correct and matches `question.json` | ✓ | The copy is the teachers' model answer, word for word |
| Every fact on the board and in the voice is correct | ✗ | **s01, sentence 3:** "Headings to already print hain, isliye marks unke neeche ki explanation ke hain." In CBSE marking a heading earns ½ (guide section 2: "heading ½ + explanation ½"). "No heading" is also a trap the guide names for this pattern. Sir is telling students that the printed headings earn nothing, so a student can leave them out and still believe the answer is complete. Fix 1. **s08, nudge of "No slip":** "Line NCERT ki hi hai" is not accurate. NCERT's sentence is "Management is a multi-dimensional activity… management of work, management of people, management of operations". The red line is a student's paraphrase of it. Fix 2. Everything else is correct: dynamic function, social objectives as objectives of management, the three dimensions, India and Japan (NCERT's own illustration) |
| Each wrong option is a real mistake; feedback does not give the answer | ✓ | s03 (personal goals; social objectives), s06 (the book's order; dynamic), s08 (group activity; "no slip"), s09 (the reverse; "nothing differs"). No nudge names the right option |
| Figures right | n/a | No figure, rightly (guide section 6) |
| Every part covered, in order, with labels and marks | ✓ | (i), (ii), (iii): one section each, `parts` with 2 marks each |

## Blocking: the student's experience

| Item | | Note |
|---|---|---|
| No ask has its answer visible before it is asked | ✓ | Points (i) and (iii), the "simultaneously" line and "The basic functions are the same everywhere;" are written only at `"ans"`. The s09 heading "India and Japan" is neutral |
| Sir explains before each ask; a bridge between asks | ✓ | s02 gives the three meanings first. s03 has two set-up sentences. s06 follows s05. s08 gives the meaning of "pervasive" and reads the line. s09 dictates the examples, then sets up India and Japan. s03 and s09 come straight after an answer, but each opens with a bridge ("To pehchaan ho gayi…", "To meaning likh diya…") |
| The student does the mark-winning steps | ✓ | One decision in each point: (i) the scoring line, (ii) "simultaneously", (iii) the meaning (through the slip) and the last line. Sir dictates only routine lines (success judged, the examples) |
| Nothing on screen in Devanagari | ✓ | Checked in Python |
| Readable at 390×844 and 360×640 | ✓ | Reports: 0 overflow, 0 hidden. Sheet 3 at 390×844 is clean. The screen reviewer checks all sheets |
| Nothing jumps or vanishes | ✓ | 0 size changes in all three runs. The slip is struck, not wiped |
| Reaches the end in all three runs | ✓ | After the 1280×720 rerun (see above) |
| No invented year or source | ✓ | "Competency-based question · teachers' bank" |

## Important: quality

| Item | | Note |
|---|---|---|
| What Sir says is on the board as he says it | ✓ | Every dictated copy line is timed mid-sentence (1.35, 2.3, 3.25, 1.3, 2.3, 2.45, 0.4, 0.35). s02 has no board line, correctly: the three plain meanings are not lines of the copy (exam-first wins) |
| Hinglish sounds like a teacher | ✓ | Natural throughout: "Bachche continuous ko everyday meaning me le lete hain", "Kya Japan ka manager planning ya controlling chhod deta hai". Small: the end, sentence 3, "aur management, jabki wo business nahi hai" is a little stiff. Optional, not numbered |
| Each ask is the last sentence; short prompt; short options | ✓ | |
| Praise is a word plus the reason; nudges end "phir socho" | ✓ | Wah, Bilkul, Ekdum sahi, Bahut badhiya, Shabaash: none repeats here or in `-01` / `-02` |
| Ask kinds vary; right position varies; 3 to 7 asks | ✓ | sort, then four mcq (allowed). Right option 2nd, 3rd, 1st, 2nd. 5 asks |
| Wording of options | ✗ (nit) | **s03, option `own`:** "To give each member his own goal" assumes every member is a man. Fix 3 |
| Bridging after answers | ✓ | next step (s03, s06, s09), bank (s04 "Explanation bhi hai aur example bhi…", s07), caution (s05, s08) |
| The trap is told in context, in red, once | ✓ | The multi-dimensional slip is written once in red in s08 and struck on the answer. The "explain, not state" trap is said in s01, and the everyday sense of "continuous" is named in s05 |
| Marking steps in order with the marks split | ✓ | The copy is the board, with ✓ 2 beside each point |
| Length fits the marks | ✓ | About 6 minutes |

## Subject guide, section 7

| # | | Note |
|---|---|---|
| 1 Headings are NCERT's terms | ✓ | The question's own words |
| 4 Neighbour concept | ✓ | Multi-dimensional appears only as another student's struck slip |
| 5 Number of points, right list | ✓ | Three; s01 says "na introduction, na chautha point" |
| 6 "Explain" answered with explanation | ✓ on the board | See fix 1 for what Sir says about headings |
| 10 Nothing changed or added | ✓ | |
| 11 Sub-parts in order, with labels | ✓ | |
| 14 No "etc.", word limit, not the whole chapter | ✓ | 185 words on the copy (about 200 for 6 marks) |
| 15 No ask on a story detail | ✓ | |
| 2, 3, 7, 8, 9, 12, 13 | n/a | No case, no answer letter, no ₹, no comparison, no Chapter 9 factor |

## Important: variety

| Item | | Note |
|---|---|---|
| `compare.json` clean; warnings justified | ✓ | 0 errors. 1 warning (`predict-then-see` on a sort), answered in `plan.md`, section 6 |
| `style` and `device` honest | ✓ (note) | `predict-then-see` is loose: Sir gives the meanings before the sort, so the student applies them rather than predicts. But the points are written only after the sort, which is the sense `plan.md` gives. Accepted |
| Signature ask teaches | ✓ | The sort of scenes is the guide's own ask for this pattern, and it targets the continuous / all pervasive mix-up |
| Hook, opening, closing, real-life link differ from the chapter | ✓ | Hook: trap (`-01` speed, `-02` real-life). Ending: real-life link (`-01` exam tip, `-02` recap trap). Openers and closers share no sentence. Ask patterns differ |
| Explanation device chosen for this question | ✓ | |

## Fixes for the writer

Give each changed line its `dev` and `en`, then run validate, compare, build and the three tests again, and export `script.md`.

**1. s01, sentence 3: Sir says the printed headings carry no marks. (Blocking)**
- hi: "Headings print hain, phir bhi copy par har heading likhni hai, par zyada marks uske neeche ki explanation ke hain."
- en: "The headings are printed, yet you must write each heading on the copy; but most of the marks are for the explanation under it."
- The board timing does not change: the underlines are at 2.45 and 5.12, so sentence 3 has no item.

**2. s08, option `no` ("No slip: it is NCERT's own line"), nudge sentence 0: the line is not NCERT's own sentence.**
- hi: "Baat NCERT ki hi hai, par sahi baat galat heading ke neeche zero deti hai."
- en: "The idea is indeed NCERT's, but a right idea under the wrong heading earns zero."
- Sentence 1 stays as it is.

**3. s03, option `own`: the option text assumes every member is a man.**
- "To give each member his own goal" → "To set a goal for each member" (29 characters, one line at 360×640). Its nudge ("Har member ka apna goal…") still fits.

Content verdict: FIX

1. s01 sentence 3: say that each heading must be written, with most of the marks in the explanation (now Sir says the printed headings earn nothing).
2. s08 nudge of "No slip": "Line NCERT ki hi hai" → "Baat NCERT ki hi hai…" (the red line is a paraphrase).
3. s03 option `own`: "To set a goal for each member" in place of "…his own goal".
