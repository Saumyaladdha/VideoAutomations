## Content review: round 3

Reviewer: content-reviewer (fresh agent; did not write this lesson or review rounds 1–2). Date: 2026-12-14.

**Inputs read.**
- Rules: `review-checklist.md`, `lesson-rules.md`.
- Lesson files: `question.json` (official answer R = 2 Ω, I = 3 A; source "Practice"), `lesson.json` (16:59), `script.md` (17:09, matches lesson.json), `validate.json`, `compare.json`, `dur.json`, `voice-meta.json`, `status.json`.
- Earlier reviews: `review.md`, `review/round-1-content.md`, `review/round-2-content.md`, `review/round-2-screen.md`.
- Tests (17:37–17:38, after lesson.json): `test/*/report.json`, and contact sheets 390x844 sheet0–1 and 360x640-wrong sheet2.
- Player code: `runtime.js` `timedRunner` (sorts items by time) and `sentStarts`.
- Absent: `analysis.md`, `plan.md` and `variety.md` (this is a hand-made example lesson).

### Independent solution (Python, `fractions`)
- **Part (a).** 1/R = 1/4 + 1/6 + 1/12 = 3/12 + 2/12 + 1/12 = 6/12 = 1/2, so R = 2 Ω.
- **Part (b).** I = V/R = 6/2 = 3 A. Both match `question.json`.
- **Branch currents.** 1.5 A, 1 A and 0.5 A sum to 3 A. The largest current is in the 4 Ω branch, and R = 2 Ω is less than 4 Ω.
- **Distractors.** Each is a real mistake:
  - 3/22: numerators and denominators added separately;
  - 1/22: the series sum;
  - 12 Ω: the LCM;
  - ½ Ω: the value before the flip;
  - 12 A: V × R;
  - 1/3 A: R / V.
- **Marks split.** ½ + 1 + ½ + 1 = 3.
- **Board lines.** All are ≤ 44 characters. The longest is the s07 check line, at exactly 44.

### Round-2 fixes: did they land and break nothing?
| # | Fix | Landed | Notes |
|---|-----|--------|-------|
| 1 | `words[0][2]` no longer leaks R = 2 Ω | ✓ | It now reads "Here it is the one resistor that could replace all three given resistors together." It gives no value. The other two cards give nothing away for any ask: "full 6 V" is taught in s03 and is not asked, and "reciprocal of 4 is 1/4" is a definition. |
| 2a | s02 `given` = `["4 Ω, 6 Ω, 12 Ω", "parallel,  V = 6 V"]` | ✓ | The box holds only givens, and Asked is "(a) R = ? / (b) I = ?", so no answer shows. It appears at 3.5, on "equivalent resist\|ance", the moment Sir names what is asked. On screen the box is two clean lines (390 `03_1-0-s03.png`). |
| 2b | s02 fig `"size": "s"` | ✓ | — |
| 3a | s07 heading "Check Sir's answer" at 0 | ✓ | The part starts fresh under the figure at 390 and 360 (`17_2-2-s07.png`; 360 `24_after-s07.png`). |
| 3b | Recap "{1/R} = {1/2}" (blue, eq) at 0.2, before "R = {1/2} Ω" at 0.4 | ✓ | See the timing table and the notes below it. |

**s07 timing** (the player's rule: sentence starts in the joined `hi`, then linear by characters; clip 9.7 s):

| at | lands on | item |
|----|----------|------|
| 0 | start, "To answer…" | heading |
| 0.2 | "To answ\|er aa gaya" (0.8 s) | 1/R = 1/2 |
| 0.4 | "To answer aa g\|aya" (1.6 s) | R = ½ Ω (Sir says "R = 1 by 2 ohm" from about 2.1 s, while the line is being written) |

- **The recap matches what Sir says.**
  - It is exactly the result the student has just found in s06 ("1/R = 6/12 = 1/2"), and Sir calls it "answer aa gaya". Nothing new is written that Sir does not voice.
  - It also gives both wrong nudges a visible line to point at: "left side me 1 by R likha hai" and "1 by R = 1 by 2 hai, to R kya hoga". I confirmed this on the wrong-first run (360 `24_after-s07.png`).
- **The s07 praise timings are unchanged and still land on their words:**
  - `ok:1.3` lands on "1 by R nikala| tha";
  - `ok:1.8` lands on "flip kar|o: R = 2 ohm";
  - `ok:3.5` lands on "smallest resistor|, 4 ohm".
- **No answer shows early (390 sheet1, 360 sheet2).**
  - "R = 2 Ω" first appears on the right answer.
  - Before the s07 ask the board holds only 1/R = 1/2 and R = ½ Ω, which is the clue and not the answer.
  - The s08 board shows "V = 6 V, R = 2 Ω" and "I = ?", with no 3 A until the answer.
- **The other timed items still land on their words:**
  - s02: r1/r2/r3 on "4 / 6 / 12 ohm"; "parallel" underlined on "teeno parallel"; "6 V battery" circled on "battery 6"; the two highlights on "equivalent" and "nikalne".
  - s03, s05, s06_ok, s08, s08_ok and s09 rows.
- **Voice is unaffected.** I recomputed `voice.py`'s hash for all 23 clips: each matches `voice-meta.json`, each has its audio, and no metadata is orphaned. The round-2 claim that no spoken text changed holds.

### Blocking: physics
- ✓ The final answer is correct (R = 2 Ω, I = 3 A) and matches the official answer.
- ✓ Every number, unit and sign on the board, in `hi`, `en` and `dev`, and in every option is correct.
- ✓ **Wrong options are real mistakes, and the nudges name them without giving the answer.**
  - s04: 6 Ω is the "middle" guess, and 12 Ω is the "more R, more current" mix-up.
  - s06: 3/22 and 1/22.
  - s07: ½ Ω and 12 Ω.
  - s08: 12 A and 1/3 A.
- ✓ The figure is right: same 6 V on each branch, branch currents 1.5 / 1 / 0.5 A, total 3 A, and the current directions are correct.
- ✓ Both parts are covered: named on the board (Solve (a), Solve (b)) and labelled (a) and (b) on the exam sheet.

### Blocking: the student's experience
- ✓ No ask has its answer visible before it is asked. This covers the board, the figure, the Given box, the hook, the intro and all three word cards (see above).
- ✓ **Sir explains before each ask.**
  - s03 (same V, different currents) comes before the s04 pick.
  - s05 (reciprocals add; values put in) comes before the s06 tiles.
  - s07 is a catch set-up ("To answer aa gaya… Ruko… Kya ye sahi hai?").
  - s08 ("single 2 ohm resistor with the full 6 volts") comes before the Ohm's-law ask.
- ✓ The student does the mark-winning steps: the fraction sum (s06), the flip (s07, the trap) and I = V/R with numbers (s08).
- ✓ No Devanagari on screen. I scripted a check of every non-`dev` string.
- n/a Readability at 390x844 and 360x640 is the screen reviewer's job. The reports show 0 overflow, 0 hidden and 0 size changes.
- n/a "Nothing jumps" is also the screen reviewer's job. The sheets I viewed show the figure state carried across sections and no wiped lines.
- ✓ All three test runs finish with no errors (390x844, 360x640 wrong-first, 1280x720).
- ✓ No invented exam year or source: "Practice question" is used throughout.

### Full read as a Class 10 student
The lesson flows. It sounds like a warm Hinglish teacher, with no translated or robotic lines:
- "jahan resistance kam, wahan current zyada";
- "Bahut bachche yahin ruk jaate hain";
- "main hoon na".

English physics words (equivalent resistance, reciprocal, flip, rearrange, smallest resistor) are used where a Hinglish teacher would use them. I found no textbook Hindi and none of the words in the rules' "Not" list.

Every ask is the last sentence of its scene, and every praise is a word plus the reason. Every nudge ends "phir socho" or "Phir socho".

Each answer is followed by a bridge:
- "Ab part (a)…" (next step);
- "To answer aa gaya…" (the catch);
- "Ab part (b)… single 2 ohm resistor…" (bank the result);
- "To dono parts ho gaye…".

Nothing is wrong.

### Important: quality
- ✓ **The board is written as Sir says it.** There is no long stretch of talk with an empty board, and 32 of the 38 timed items (84%) are mid-sentence.
- ✓ The Hinglish sounds like a teacher.
- ✓ Prompts are one short line, and the options are short.
- ✓ Praise is a word plus the reason, and the nudges end "phir socho".
- ✓ **4 asks: pick, tiles, mcq, mcq.** The correct answer sits in a different place each time: the 4 Ω branch on the figure in s04, then first in s06, middle in s07 and last in s08.
- ✓ Every answer is followed by a bridge.
- ✓ The trap is told once, in context and in red ("we found 1/R, not R: flip it!"), and is followed by the R < 4 Ω check.
- ✓ The exam sheet shows the steps in order, with a ½ / 1 / ½ / 1 split and the "sample" notice. Each row lands on its sentence.
- ✓ **Length fits 3 marks.** About 4.3 min is estimated, and 292 s of clips are recorded.

### Important: variety
- ✓ `compare.py`: PASS, with 0 errors and 0 warnings. It compared with 1 lesson for copied wording; there are no Electricity peers.
- n/a The hook, opening, closing and real-life connection have no chapter peers. Round 2's note for future Electricity lessons still applies.
- ✓ The devices fit this question: a what-if pick for the current split, and "check Sir's answer" for the flip trap.

### Scripts run (this round)
- `python3 pipeline/scripts/validate.py c10-electricity-parallel-01`: **PASS**, 0 errors, 0 warnings. About 4.3 min of speech in 23 clips.
  - The false "No, R = 2 Ω" warning reported in round 2 no longer appears.
- `python3 pipeline/scripts/compare.py c10-electricity-parallel-01`: **PASS**, 0 errors, 0 warnings.

### Optional polish (not fixes; none blocks shipping)
- **s07 heading.** "Check Sir's answer" appears at 0 s, about 3 s before Sir says "Ruko, ek baar check kar lete hain". It hints at the check slightly early.
  - The ask itself asks "Is that right?", so this is not a leak.
  - A neutral "Find R" would keep a little more surprise.
- **Repeated praise word.** "Sahi pakda!" opens both the s04 and the s07 praise. It fits s07, which is a catch, best. Changing s04 would mean re-voicing a clip, which is not worth it.
- **s07 line slightly early.** "R = ½ Ω" at 0.4 starts about 0.5 s before Sir says it. 0.6 would sit exactly on "R = 1 by 2 ohm". This is within a second and is fine as it is.

### Notes for the orchestrator (not fixes for this lesson)
- **`video/` is stale.** `status.json` says video was done at 16:56, which is before the round-2 `lesson.json` (16:59). Re-record it after PASS.

Content verdict: PASS
