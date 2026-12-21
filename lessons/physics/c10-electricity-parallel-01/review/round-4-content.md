## Content review: round 4

Reviewer: content-reviewer (fresh agent; did not write this lesson or review rounds 1–3). Date: 2026-12-15.

**What I read.**
- Rules: `review-checklist.md`, `lesson-rules.md`, `schema.md` ("More ask kinds"), `variety.md`.
- Lesson files:
  - `question.json`: the official answer is R = 2 Ω, I = 3 A, and the source is "Practice".
  - `lesson.json` (13:07), `script.md` (13:48, matches lesson.json), `validate.json`, `compare.json`, `dur.json`, `voice-meta.json`, `status.json`.
- Reviews: `review.md` (including "Changes made (signature interactions)") and `review/round-1/2/3-content.md`.
- Tests (13:40–13:44, after lesson.json): `test/*/report.json`, plus the screens for s07, s09, s10 and the end at 390x844, 360x640-wrong and 1280x720.
- Player code for the new kinds: `pipeline/player/asks.js` (`students`, `circuit`/`cirSVG`, `slots`/`order`) and `runtime.js`/`app.js` (end card).
- Not present: `analysis.md`, `plan.md` and `variety.md`. This is a hand-made example lesson.

### Independent solution (Python, `fractions`)
- **Part (a).** 1/R = 1/4 + 1/6 + 1/12 = 3/12 + 2/12 + 1/12 = 6/12 = 1/2, so **R = 2 Ω**.
- **Part (b).** I = 6/2 = **3 A**. Both match `question.json`.
- **Branches.** 1.5 + 1 + 0.5 = 3 A ✓, and R = 2 Ω is less than the smallest resistor (4 Ω) ✓.
- **s07 (new).**
  - Riya: 4 + 6 + 12 = 22 Ω is the series sum, a real mistake.
  - Aman: ½ Ω is 1/R left unflipped, a real mistake. His value would also give 6 ÷ ½ = 12 A, which is the s08 distractor.
  - "Neither" is right.
- **s09 (new).**
  - In a line: 22 Ω and 6/22 = 0.2727 A, which the player shows as "I = 0.27 A". Sir says "0.27 ke aas-paas" and the board says "≈ 0.27 A" ✓.
  - Side by side: 2 Ω and 3 A ✓.
  - I enumerated all 27 states of the player's `cirCalc`. **Only "all three side by side" gives 3 A**, so the goal is unique.
  - The student's path is 0.27 → 0.27 → 0.417 → 3 A. The first tap changes nothing, because one resistor "side by side" alone is still in a line.
- **s10 (new).** Lines 1–4 are formula, values = 1/2, R = 2 Ω, I = V/R = 6/2 = 3 A. The marks ½ + 1 + ½ + 1 = 3 ✓ match `ok_say` and the "sample split" line.
- **End challenge.** Removing the 12 Ω gives 1/R = 1/4 + 1/6 = 5/12, so R = 2.4 Ω and I = **2.5 A**. That is less than 3 A, which is what "zyada ya kam?" is testing. The answer is not given, which is right for a challenge.
- **The rest.**
  - Every number in `hi`, `dev` and `en` matches.
  - No on-screen field contains Devanagari (checked by script).
  - All board lines are ≤ 44 characters. The longest is the s07 check line, at exactly 44.
  - 36 of 41 timed items (88%) are mid-sentence.
- **Voice.** I recomputed `voice.py`'s hash for all 30 clips. Each matches `voice-meta.json` and has its audio, so the voice says the current script.

### The new and changed scenes: does each teach?
- **s07 `two` (Riya 22 Ω vs Aman ½ Ω → Neither): teaches; the strongest change.** It puts the question's two classic errors side by side: the series rule and the missing flip. variety.md says this is when `two` fits best (answer "neither").
  - **Set-up.** It banks "1/R = 1/2" (bridge), then names both students and their answers. The rule Riya breaks was taught in s05. The flip is left for the student to discover, as in rounds 1–3.
  - **Nudges.** The Riya and Aman nudges name the exact mistake, end "phir socho", and give neither "Neither" nor 2 Ω.
  - **Praise.** "Shabaash…" gives both reasons, then flips and checks. The red trap line "Riya: series rule · Aman: stopped at 1/R" appears once, on the words.
- **s09 `circuit` (make the ammeter read 3 A): teaches, but modestly, and its figure is wrong.**
  - **What it teaches.** It makes Riya's series sum physical: the same resistors give 22 Ω and 0.27 A in a line, and 2 Ω and 3 A side by side. The student watches the current rise as paths are added.
  - **Its limits.** The arrangement is the one the question gives, so it is a confirmation rather than a discovery. It is acceptable.
  - **The physics fault (Blocking, fix 1).** `cirSVG` always draws the ammeter at x = 170 on the bottom wire.
    - In the goal state (rungs at x = 120 and 172), the **6 Ω branch comes down into the ammeter**. That ammeter is not in the main line and could never read the total 3 A that its label shows (screen 390x844 `36_4-0-s09-ok.png`).
    - On the student's path, state "pps" puts it between the 4 Ω and 6 Ω branches.
    - In 9 other states (for example "poo", "spo") the loop ends at x = 120 or 144 and the ammeter floats off the circuit.
    - In all, 16 of the 26 closed states are wrong.
    - A task whose whole point is "make the ammeter read 3 A" must have the ammeter in series with the battery.
- **s10 `order` over `slots`: teaches exam presentation, but the card gives the order away (Blocking, fix 2).**
  - **Strengths.** The set-up explains why order and units matter. Each wrong-tap nudge (lines 2–4) names what is missing ("formula abhi copy me aaya hi nahi", "bina working ke…", "R abhi tak likha hi nahi"), still fits whatever was tapped before, and ends "phir socho".
  - **The give-away.** No `shuffle` is set, and the player's default `((x·7+3) mod n)` gives **exactly the reverse order for n = 4**. The card lists "I = 3 A, R = 2 Ω, values, formula", so the right next line is always the bottom one (390x844 `40_ask-s10.png`, 360x640 `54_5-0-ask.png`). A student can score full marks by tapping the bottom button four times.
  - **Regressed part labels (fix 4).** The exam lines lost the (a)/(b) labels that round-1 fix 10 added to the sheet.
- **Ending, what-if challenge: teaches.** "Remove the 12 Ω: more or less than 3 A?" aims at the misconception "fewer resistors, less resistance". It is said after the three remember points, which are written on their words (4.9 s, 9.0 s, 12.6 s). Minor: the board then stays still for about 16 s while Sir gives the challenge, and the challenge card line only replaces his words after he finishes (optional note c).

### Earlier fixes still in place
- These hold:
  - round 1: 1 (source), 3, 4 (student adds the fractions), 5 (student does Ohm's law), 7, 8, 9 (the bridge is now s10 sentence 0), 11 and 13;
  - round 2: the word card, the Given box, and a fresh s07 part ("Riya vs Aman" plus the recap line);
  - round 3: the optional note about a repeated "Sahi pakda!" is resolved. The praise openers are now Sahi pakda / Bilkul / Shabaash / Bahut badhiya / Wah / Perfect.
- Round-1 fixes 2 and 6 (the old s07) are replaced by the new `two` ask, which is clean.
- ✗ **Round-1 fix 10 (label (a) and (b) in the exam sheet) has regressed.** The new order lines are "R = 2 Ω" and "I = …" with no labels (fix 4).

### Blocking: physics
- ✓ The final answer is correct (R = 2 Ω, I = 3 A) and matches the official answer.
- ✓ Every number, unit and sign on the board, in the voice and in the options is correct, including s09's 22 Ω and 0.27 A and the challenge's 2.5 A.
- ✓ **Each wrong option is a real mistake, and its nudge names it without giving the answer.**
  - s04: the middle value, and "more R, more current".
  - s06: 3/22 and 1/22.
  - s07: the series rule, and the missing flip.
  - s08: V×R, and R/V.
  - s10: formula missing, working missing, R missing.
- ✗ **Figures are physically right.** The **s09 live circuit** puts the ammeter in a branch, or off the wire, in every parallel state, including the goal state (fix 1). The static `circuit` figure in s02–s08 is still correct.
- ✓ Both parts are covered and both appear in the exam write-up. The labels are covered by fix 4.

### Blocking: the student's experience
- ✗ **No ask has its answer visible before it is asked.**
  - Clean:
    - the s07 `students` item shows only 22 Ω and ½ Ω, never 2 Ω;
    - the s09 start state is "in a line" at 0.27 A, not 3 A;
    - the s09 board line "the arrangement decides I" does not say which arrangement;
    - the word cards give no answer;
    - the end gives no answer to the challenge.
  - **The s10 order card lists the lines in reverse order (fix 2).**
- ✓ **Sir explains before each ask, and every answer is followed by a bridge.**
  - s06 → s07: "To 1 by R = 1 by 2 mil gaya", then Riya and Aman.
  - s07 → s08: "Ab part (b)…single 2 ohm resistor".
  - s08 → s09: "Ab wahi teen resistors…", then the in-a-line state and "arrangement decides R and I".
  - s09 → s10: "To dono parts ho gaye…", then why the examiner wants order and units.
  - s10 → end: "Dekha?…".
  - Each set-up is 15–27 s.
- ✓ **The student does the mark-winning steps (the marks-table rule holds).**
  - 1/R = 1/2 (1 mark): the s06 tiles.
  - Catching the missing flip (the ½-mark trap): s07. To answer, the student must reject Aman's ½ Ω.
  - I = 3 A (1 mark): s08.
  - Ordering the copy: s10.
  - Sir states the parallel formula as the concept, as accepted in rounds 1–3. The student enforces it in s07 (Riya) and s10 (formula first).
  - Weak point: after "Neither", R = 2 Ω is said by Sir and is never chosen by the student (optional note a).
- ✓ Nothing on screen is in Devanagari. The board, options, circuit labels ("in a line / side by side / not used"), slots and end card are all English.
- n/a Readability at 390×844 and 360×640 is the screen reviewer's job. All three reports show 0 overflow, 0 hidden and 0 size changes.
- n/a "Nothing jumps" is also the screen reviewer's job.
- ✓ All three test runs finish with 0 errors: 390x844 (6 asks), 360x640 wrong-first (11 answers) and 1280x720.
- ✓ No invented source: "Practice question" throughout.

### Important: quality
- ✓ **The board is written as Sir says it.**
  - s07: the recap at "1 by R", the students at "Riya aur Aman", "R = 2 Ω" at "flip karo, R = 2 ohm", and the check at "4 ohm, se bhi kam".
  - s09: the circuit at "battery lekar", the line at "kaise lagaoge", then "side by side…" and "in a line…" on their words.
  - s10: the two lines at "har step" and "steps usi order", and the slots at "Ye rahi chaar lines".
  - The end points land on their words. The end has a 16 s still board (note c).
- ✓ **Sir's Hinglish sounds like a teacher.** For example "Shabaash, dono ki galti pakad li!", "Aman wahin ruk gaya", "Bina working ke sirf answer par examiner poore marks nahi deta", "Agar 12 ohm wala resistor hata dein…". English words are used where a Hinglish teacher would (series rule, flip, side by side, path, increase, examiner, order, unit). Only one optional polish: s09 "guzarna padta hai" (note b).
- ✓ Each ask ends its scene, and the prompts are short ("Whose R is right?", "Make the ammeter read 3 A", "Write the answer in exam order").
- ✓ Praise is a word plus the reason, with no repeated opener. Every nudge ends "phir socho". s09 has a hint instead of nudges, as the schema specifies.
- ✓ **6 asks: pick, tiles, two, mcq, circuit, order.** No kind repeats in a row. The correct position is first, last and last in s06, s07 and s08 (minor; note d).
- ✓ Every answer is followed by a bridge (listed above).
- ✓ The trap is told once, in red and in context, in the s07 praise.
- ✓ The exam write-up shows the marking steps in order, with a labelled "sample split: ½ + 1 + ½ + 1 = 3 marks". The (a)/(b) labels are covered by fix 4.
- ✓ **Length fits 3 marks.** The right path is 328 s (5.5 min). All clips together are 459 s.

### Important: variety
- ✗ `compare.json` has 0 errors and 1 warning: two bare "X = ?" prompts (s06 "{1/R} = ?", s08 "I = ?"). It is not justified anywhere, and there is no `plan.md` (fix 3).
- ✓ `style` (trap · read-and-mark · explain-then-solve · student-orders · what-if-challenge) and every `device` describe what the lesson really does.
  - s07 compare-answers, s09 build-it and s10 order-the-copy are honest.
  - The new exam form and ending (student-orders, what-if-challenge) differ from c12's (sir-dictates, real-life-link). The opening and skeleton are the same as c12's, but the two lessons are in different chapters.
- ✓ Each signature kind is there because it teaches (see above).
  - The lesson now has four signature kinds: pick, two, circuit and order. schema.md says "one or two".
  - Each is justified here. Because c10 is the reference example, see the note for the orchestrator.
- n/a There are no other Electricity lessons to compare the hook, opening, closing or real-life link with.

Content verdict: FIX

1. **s09 live circuit: put the ammeter in the main line [player · Blocking: physics].**
   - `pipeline/player/asks.js` `cirSVG` draws the ammeter at a fixed `cx=170` on the bottom wire. In the goal state (all three side by side) the 6 Ω branch drops into it, and in 9 other states it floats off the loop.
   - Draw the ammeter in series with the battery in every state: on the bottom wire between the battery and the first junction, e.g. `cx ≈ 78`, which is left of the first possible rung at x = 120. Put the "I = … A" text beside it.
   - Check all 26 closed states: the ammeter must lie between x = 36 and the first rung.
   - No `lesson.json` or voice change is needed. Then re-run `pipeline/tests/all-asks/` and this lesson's three tests.
2. **s10 order card shows the lines in reverse order [lesson · Blocking].**
   - In the s10 `ask`, add `"shuffle": [2, 0, 3, 1]`. The card then shows "R = 2 Ω / formula / I = 3 A / values", and the right next line moves: 2nd, then last, then first.
   - Prompts and line texts are not voiced, so no clip changes.
   - Also for `/audit-pipeline` (player): with no `shuffle`, the default in `asks.js` gives the **identity for n = 3** (the answer shown in order) and the **reverse for n = 4**. Fix the default, or make `validate.py` require `shuffle` on order asks.
3. **s08 prompt [lesson · Important].** Change `"I = ?"` to `"So the total current is…"`. This clears the `compare.json` warning (2 bare "X = ?" prompts). It is not voiced.
4. **s10 order lines: restore the part labels [lesson · Important; round-1 fix 10 regressed].**
   - Line 3 `"t"` becomes `"(a) R = 2 Ω"`.
   - Line 4 `"t"` becomes `"(b) I = {V/R} = {6/2} = 3 A"`.
   - The s10_w2/s10_w3 nudges still fit. It is not voiced.

**Optional (not required for PASS)**
- a. **s07.** To make the student commit to the flipped value, the right option's text could be `"Neither: R = 2 Ω"` (16 characters). No voice change.
- b. **s09 sentence 1.** "ek ke baad ek guzarna padta hai" could become "ek ke baad ek jaana padta hai" (dev "जाना पड़ता है"). This needs s09 recorded again.
- c. **End [player].** The board stands still for about 16 s (14.8–30.7 s) while Sir gives the challenge. An `end.card_at` (or a fourth timed line) would write "Try it: remove the 12 Ω…" as he says it.
- d. **s08.** The right option is last, as in s07. Moving "3 A" to the middle would mean recording one clip again (s08_w1 becomes s08_w2).

**Notes for the orchestrator (not fixes for the writer)**
- `video/` (11:19), `review` (14 Dec) and the packaged `output/Video 01 - …` (11:31) all predate this `lesson.json` (13:07). After PASS, re-record, re-run `videocheck`, run a fresh video review and re-package.
- Fix 1 changes the shared player. c12 has no circuit, but re-run its tests as well. Add the default-shuffle issue (fix 2) to `pipeline/KNOWN-ISSUES.md` if it is not fixed now.
- c10 is the example writers are told to copy, and it now uses four signature kinds where schema.md says "one or two". Say in the example's description that this many is the exception, not the template.
