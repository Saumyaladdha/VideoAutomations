## Content review: round 5

Reviewer: content-reviewer (fresh agent; did not write this lesson or any earlier review). Date: 2026-12-15.

**What I read.**
- Rules: `review-checklist.md`, `lesson-rules.md`, `schema.md` ("More ask kinds").
- Lesson files:
  - `question.json`: the official answer is R = 2 Ω, I = 3 A, and the source is "Practice".
  - `lesson.json` (14:07), `script.md` (15:34, regenerated and matching lesson.json), `validate.json`, `compare.json`, `dur.json`, `voice-meta.json` and `status.json`.
- Reviews: `review/round-4-content.md`, `review/round-4-screen.md`, and the "Round 4" and "Changes made (round 4)" sections of `review.md`.
- Player: `pipeline/player/asks.js` (`cirSVG`, `cirCalc`, `ASKX.order`, `ASKX.circuit`) and `engine.js` (`ensure`, `edgeSnap`).
- Tests: `index.html` (14:12) is newer than lesson.json and every player file. All three `test/*/report.json` were run after it. I looked at the s07, s09 and s10 screens at 390x844 and 360x640-wrong.
- Not present: `analysis.md`, `plan.md` and `variety.md`. This is the hand-made example lesson.

### Independent solution (Python, `fractions`; scratch script, not in the lesson folder)
- **Part (a).** 1/R = 1/4 + 1/6 + 1/12 = 3/12 + 2/12 + 1/12 = 6/12 = 1/2, so **R = 2 Ω**.
- **Part (b).** I = 6/2 = **3 A**. Both match `question.json`.
- **Branches.** 1.5 + 1 + 0.5 = 3 A ✓. R = 2 Ω is less than the smallest resistor (4 Ω) ✓.
- **Distractors, all re-computed.**
  - s04: 6 Ω and 12 Ω carry 1 A and 0.5 A.
  - s06: 3/22 adds the numerators and the denominators; 1/22 adds the resistances.
  - s07: Riya's series sum is 22 Ω; Aman's unflipped value is ½ Ω.
  - s08: V×R = 12 A; R/V = 1/3 A.
  - Each is a real mistake.
- **s09 circuit.** I enumerated all 27 states of `cirCalc`.
  - Only "all three side by side" gives 3 A, so the goal is unique.
  - In a line: 22 Ω, 0.2727 A, which the player shows as "0.27 A"; Sir says "0.27 ke aas-paas" and the board says "≈ 0.27 A" ✓.
- **s10.** The marks ½ + 1 + ½ + 1 = 3 match `ok_say` and the "sample split" line.
- **End challenge.** Removing the 12 Ω gives 1/R = 5/12, so R = 2.4 Ω and I = 2.5 A, which is less than 3 A. The answer is not shown anywhere.
- **Voice.** I recomputed `voice.py`'s hash for all 30 clips. Every one matches `voice-meta.json` and has its `audio/*.mp4`. As the round-4 changes claim, no spoken word changed.
- **Text checks (script).**
  - No on-screen field contains Devanagari.
  - Every board line, slots title and order line is ≤ 44 characters. The slots title is 42.
  - 33 of 38 timed items (87%) are mid-sentence.

### Round-4 fixes: did each land?

**Content review, round 4**
1. ✓ **s09 ammeter in the main line [player].**
   - `cirSVG` now draws the ammeter at cx = 64 (circle 48–80) on the bottom wire, next to the battery (x = 36).
   - The first junction is never left of x = 120: p0 = 120 with no series resistor, and ≥ 144 with one.
   - I checked all 26 closed states in Python. In every one, the ammeter lies between the battery and the first junction, so it reads the total current.
   - The goal screen (390x844 `35_4-0-s09-ok.png`) shows it in the main line, reading "I = 3 A".
2. ✓ **s10 order card no longer reversed.**
   - This was fixed in the player rather than the lesson. `ASKX.order` now has a default `SHUF = {3:[2,0,1], 4:[2,0,3,1], 5:[3,0,4,1,2]}`: no line is in its own place, and none is the identity or the reverse. That is exactly the order I asked for.
   - The card reads "(a) R = 2 Ω / formula / (b) I = … / values" (390 `40_ask-s10.png`). The right line is 2nd, then last, then first.
   - `validate.py` keeps an explicit `shuffle` from being in order or reversed, and it holds order asks to 3–5 lines, so the default always applies.
3. ✓ **s08 prompt** is "So the total current is…". `compare.json`: 0 errors, 0 warnings.
4. ✓ **s10 part labels restored** (round-1 fix 10 holds again).
   - The lines are "(a) R = 2 Ω" and "(b) I = {V/R} = {6/2} = 3 A", and they appear in the filled sheet (360 `56_after-s10.png`).
   - The s10_w2 and s10_w3 nudges still fit whatever was tapped before.

**Screen review, round 4 (content side only; layout is the screen reviewer's)**
- ✓ 1(a) The ammeter is fixed (above).
- ✓ 1(b) The rungs are now 60 apart, and the labels sit clear of the boxes in 390 `35`.
- ✓ 1(c) With every resistor "not used", the top wire is drawn broken (a gap from x = 150 to 176, with two terminals) and labelled "open circuit". The picture now matches the physics.
- n/a 1(d) The circuit still has no wrong plan (`ASKPLAN('wrong')` returns `[]`). It was optional.
- ✓ 2. Shuffle: as content fix 2 above.
- ✓ 3. `edgeSnap()` is in `engine.js`, and `ensure()` calls it.
  - At 360, the s10 set-up line is now hidden whole rather than cut (`56_after-s10.png`).
  - The visual check of every size is the screen reviewer's job.
- ✓ / not applied 4. **s07.**
  - (b) is applied: the check is folded into "R = 2 Ω  (< 4 Ω ✓)".
  - (a), deleting the recap "{1/R} = {1/2}", was **not** applied.
  - At 360 (`32_2-2-s07-ok.png`), the recap, both student boxes and the answer line are all whole above the card. It no longer looks needed; the screen reviewer should confirm at 1280.
  - Content-wise the recap is a fair bank line, written on "1 by R = 1 by 2 mil gaya".
- ✓ 5. After the last line, the order card says "Done · ✓ All 4 lines are in the copy" (360 `56`).
- ✓ The s10 set-up line is now the slots title, "Same order as we solved · units on answers". It is not an answer give-away.
  - Timing note: it is written at 3.12 (≈16.8 s), about one sentence after Sir says "usi order me… har answer ke saath uski unit" (9.6–16.2 s). See optional a.

### Earlier rounds: still holding
- Round 1: the source, the s04 nudge, the student adding the fractions (s06) and doing Ohm's law (s08), the hook, the bridges and the part labels.
- Round 2: the word card gives no value, the Given box is short, and s07 starts a fresh part.
- Round 3: the praise openers vary (Sahi pakda / Bilkul / Shabaash / Bahut badhiya / Wah / Perfect).

### Blocking: physics
- ✓ The final answer is correct (R = 2 Ω, I = 3 A) and matches the official answer.
- ✓ Every number, unit and sign in the board, voice, options, live circuit and challenge is correct (Python above).
- ✓ **Each wrong option is a real mistake, and its nudge names it without giving the answer.**
  - s04: the middle value, and "more R, more current".
  - s06: 3/22 and 1/22.
  - s07: the series rule, and the missing flip.
  - s08: V×R and R/V.
  - s10: formula missing, working missing, R missing.
- ✓ **Figures are physically right.**
  - The static `circuit` (s02–s08) is unchanged and correct.
  - The live circuit has the ammeter in the main line in every state, and the open circuit is now open.
- ✓ Both parts are covered, and both appear in the exam write-up, labelled (a) and (b).

### Blocking: the student's experience
- ✓ **No ask has its answer visible before it is asked.**
  - The order card is shuffled.
  - s07 shows only 22 Ω and ½ Ω.
  - s09 starts "in a line" at 0.27 A.
  - s05 stops at "1/4 + 1/6 + 1/12".
  - The figure's arrows are equal, and only "I = ?" is shown before s08.
- ✓ **Sir explains before each ask, and every answer is followed by a bridge.**
  - s06 → s07: "To 1 by R = 1 by 2 mil gaya".
  - s07 → s08: "Ab part (b)…".
  - s08 → s09: "Ab wahi teen resistors…".
  - s09 → s10: "To dono parts ho gaye…".
  - s10 → end: "Dekha?".
- ✓ **The student does the mark-winning steps.** The student does 1/R = 1/2 (s06), catches the missing flip (s07), I = 3 A (s08) and the order of the copy (s10).
- ✓ Nothing on screen is in Devanagari.
- n/a Readability at 390×844 and 360×640 is the screen reviewer's job. All three reports show 0 overflow, 0 hidden and 0 size changes.
- n/a "Nothing jumps" is also the screen reviewer's job.
- ✓ All three test runs finish with 0 errors: 390x844 (6 asks), 360x640 wrong-first (11 answers) and 1280x720 (re-run at 15:34).
- ✓ No invented source: "Practice question".

### Important: quality
- ✓ **The board is written as Sir says it.**
  - In s07_ok, the line "R = 2 Ω (< 4 Ω ✓)" starts on "R = 2 ohm" (16.0 s), and its handwriting reaches the ✓ about when Sir says "Check bhi ho gaya" (17.1 s). That is fine.
  - s10's title comes one sentence late (optional a).
  - The end card carries the challenge while the board is still (round-4 note c, unchanged).
- ✓ **Sir's Hinglish sounds like a teacher.**
  - The only leftover is the optional "guzarna padta hai" in s09 (optional b).
  - The voice reads "=" as "barabar" (बराबर) in 10 clips. Rule §1's "barabar → equal" is about the adjective ("dono equal hain"); reading an equation as "R barabar 2 ohm" is normal teacher speech, and the video's speech check already passed it. This is not a fix.
- ✓ Each ask ends its scene; the prompts are short and the options are short.
- ✓ Praise is a word plus the reason. Every nudge, the s10 line nudges included, ends "phir socho".
- ✓ **6 asks: pick, tiles, two, mcq, circuit, order.** No kind repeats in a row. The correct position varies (first, first, last, last, n/a, n/a; minor, as in round 4).
- ✓ Every answer is followed by a bridge (above).
- ✓ The trap (the missing flip) is told in context: "Aman wahin ruk gaya", plus the s07 praise and the red line from earlier rounds.
- ✓ The exam write-up shows the marking steps in order, with a labelled sample split.
- ✓ **Length fits 3 marks.** The right path is 328 s (5.5 min); all 30 clips together are 459 s.
- ✓ **"You solved this yourself!" after wrong answers (the screen reviewer's question to content).** It is fair. No nudge gives the answer, so a student who needed nudges still made every step. The one exception is a student who idles twice in s09, where Sir finishes the circuit (XP halved). That does not make the title untrue for the lesson as a whole.

### Important: variety
- ✓ `compare.json`: 0 errors, 0 warnings. `validate.json`: 0 errors, 0 warnings.
- ✓ `style` and every `device` (where-on-figure, compute, compare-answers, build-it, order-the-copy) describe what the lesson really does.
- ✓ Each signature kind is there because it teaches.
  - There are three signature kinds: two, circuit and order (pick is a basic kind, so round 4's count of four was one too many).
  - schema.md says "one or two". This is carried as a note for the orchestrator, as in round 4.
- n/a There are no other Electricity lessons to compare the hook, opening, closing or real-life link with.

### Something new, not a fix
- In s09, the state "4 Ω and 6 Ω side by side, 12 Ω not used" shows I = 2.5 A. That is the answer to the end challenge.
  - A student only sees it by exploring; the planned path is 0.27 → 0.27 → 0.42 → 3 A.
  - The challenge is not scored, and this works as a callback ("you may have seen it in the circuit"). No change is needed.

Content verdict: PASS

No fixes are required. Every round-4 content fix has landed, and the physics is re-verified.

**Optional (not required for PASS)**
- a. **s10 board.** Change the `slots` item's `"at"` from 3.12 to 2.15. The title "Same order as we solved · units on answers" is then written on "usi order me chahiye" (≈10.6 s), not after the sentence. No voice change.
- b. **s09 sentence 1 (carried from round 4).** "ek ke baad ek guzarna padta hai" could become "ek ke baad ek jaana padta hai" (dev "जाना पड़ता है"). This needs s09 recorded again.
- c. **s07 (carried).** The right option's text could be "Neither: R = 2 Ω", so the student commits to the flipped value. No voice change.

**Notes for the orchestrator (not fixes for the writer)**
- `status.json` still says `test: failed` (14:17, `--size 1280x720`), but `test/1280x720/report.json` (15:34) finished with 0 errors. Update the step state, for example by re-running `run.py c10-electricity-parallel-01 --from test --to test`.
- `pipeline/tests/all-asks/index.html` (14:04:16) was built before the last `asks.js` (14:05:46) and `engine.js` (14:06:37) edits. Rebuild it and re-test. c12 was rebuilt and tested after the edits (14:08–14:12).
- `video/`, `videocheck`, the video review and the packaged `output/Video 01 - …` all predate this `lesson.json` and the player changes. After the screen review passes, record again, run `videocheck` and a fresh video review, and package again.
- The lesson uses three signature kinds where schema.md says "one or two". c10 is the example writers copy, so its description should say this is the exception.
