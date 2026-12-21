## Content review, round 3

Reviewer: `content-reviewer`, a fresh agent that did not write this lesson.

I read:
- the rules: `review-checklist.md`, `lesson-rules.md`, and the `at` timing rules in `schema.md`;
- the player's timing code: `engine.js` `sentStarts` (an item's `at` is a character fraction of its sentence) and `runtime.js` (`"ans"` fires only on the right answer);
- this lesson's files: `question.json`, `lesson.json`, `script.md`, `validate.json`, `compare.json`, `status.json`, `dur.json`, `voice-meta.json`, `review.md`, and `review/round-1-content.md` and `round-2-content.md`;
- the test screens: every ask, after-ask, s08 and end screen at 390×844, and the s06 wrong-first screens at 360×640;
- `c10-electricity-parallel-01`: its `script.md` and `lesson.json`.

This is a hand-made example, so it has no `analysis.md` or `plan.md`.

I ran `validate.py` and `compare.py` on a scratch copy of the lesson, so the stored `validate.json`, `compare.json` and `status.json` were not touched. The results are the same as the stored ones.

### Did the round-2 fixes land?

| # | Fix | Landed |
|---|---|---|
| 1 | s06: the student does the substitution | ✓ <br>• At 1.5, "i = e = 45°,  A = 60°" is written on "i aur e dono 45 degr\|ee, aur A 60 degree". <br>• On `ans`, "δ = 45° + 45° − 60°" is written. <br>• At `ok:1.3`, "δ = 30°" is written in green on "…60 gaye, to \|30 degree". <br>• `ans` fires only on the right answer (`runtime.js` l.112). The 360×640 wrong-first run confirms it: after a tap on 90°, the board still ends at "i = e = 45°, A = 60°" (`31_ask-s06`). <br>• At 390×844, `21_ask-s06` shows "δ = i + e − A" and the values, and no substitution. 90° and 150° are real slips again, so their nudges make sense. |
| 2 | s04: "the answer many students write" | ✓ <br>• `say[2]`, `say[3]` and the praise `say[3]` are exactly as specified in `hi`, `dev` and `en`. <br>• The `fake` line at 2.8 lands on "likh dete hain: \|answer, 45 degree". <br>• The prompt, options, nudges, strike and red line are unchanged. The red line at `ok:1.6` lands on "Yahi tha wo ek word\|: deviation". <br>• "Answer: 45°" is in neutral navy, not red, so its colour does not give away that it is wrong. |
| 3 | s08 and `end.title` | ✓ <br>• `say` 0–3 are as specified. <br>• The three rows appear as Sir names each line: row 0 at 1.4 ("i aur e eq\|ual"), row 1 at 2.3 ("Doosri lin\|e: i ki value") and row 2 at 3.4 ("Teesri line par formul\|a"). `30_4-0-s08` shows row 0 being written on "Pehli line: i aur e equal hain". <br>• `end.title` is "You spotted the one word!" (`32_end`). |
| — | Re-voice and rebuild | ✓ <br>• I recomputed every clip's hash the way `voice.py` does. All 21 match the current `dev` text, so no clip is stale. <br>• s04, s04_ok and s08 were recorded at 17:20. <br>• `index.html` was built at 17:38 with "21 with audio", and the tests ran at 17:40–17:43, after that build. |

### Nothing shows before its ask

- **s04 (catch):**
  - The board shows "i = {3/4} × 60° = 45°" and "Answer: 45°".
  - Three things name the target before the ask: the s02 Asked block ("deviation δ = ?"), the word card ("Here we must find how much the ray turns") and s02's voice. This cannot be avoided in a catch, because the Given | Asked block is required.
  - The new framing makes this honest. "Tum question se mila ke batao, kya yahi poocha tha?" turns the ask into the habit the catch is meant to build: check what is asked before writing the answer.
  - In s01, Sir marks three parts of the question but leaves "the angle of deviation" for the student to find. ✓
- **s05 (mcq):** the formula is not visible anywhere.
  - On the board: the heading, "here i = e: minimum deviation case" and "δ = bend at entry + bend at exit" (`16_ask-s05`).
  - The `remember` list shows only at the end.
  - The s08 sheet rows stay hidden until their `sheetrow`. ✓
- **s06 (tiles):** ✓ (see fix 1 above).
- **s07 (slider):**
  - The slider opens on the state already drawn: i = 65°, e = 29.1°, δ = 34.1° (`27_ask-s07`).
  - The goal label and "our answer ✓" appear only when the student reaches the goal state.
  - `nrm`, `lbi`, `lbe` and `lbpar` appear only on `ans`. ✓
- **Figure:** I parsed `figures.prism`. "i = 45°", "e = 45°" and "inside ray ∥ base" are in the hidden parts `lbi`, `lbe` and `lbpar`, and each δ is in its own `lbd0`–`lbd4`. The only label shown early is the given "A = 60°". ✓
- **Word cards:** they hold only the givens (A = 60°, e = i) and no result. ✓

### Re-solve (Python, my own script)

- A = 60°, i = e = ¾ × 60° = 45°, δ = i + e − A = **30°**. This matches `question.json` ✓.
- r₁ = r₂ = A/2 = 30°, so n = sin 45° / sin 30° = √2 = 1.4142 ✓.
- **Slider states (n = √2):**

  | i | e | δ |
  |---|---|---|
  | 30° | 63.59° | 33.59° |
  | 38° | 52.63° | 30.63° |
  | 45° | 45.00° | 30.00° |
  | 55° | 36.07° | 31.07° |
  | 65° | 29.15° | 34.15° |

  - Every label and status matches to 0.1° ✓.
  - A fine scan puts the minimum at i = 45.00°, δ = 30.00° ✓.
  - The ray grazes out below i = 21.5°, so every state emerges ✓.
- **Distractors:** i + e = 90° (forgot A), i + e + A = 150° (added A) and (n − 1)A = 24.9° (the thin-prism formula) are all real mistakes ✓.
- **Statements in the voice:**
  - "Andar ke do angles ka sum hamesha A" (r₁ + r₂ = A) ✓
  - "dono baar base ki taraf" ✓
  - The inside ray is parallel to the base at minimum deviation (the prism is equilateral) ✓
  - The lab finds n at minimum deviation: sin((A + δm)/2) / sin(A/2) = √2 ✓
- **Exam sheet:** ½ + ½ + 1 = 2 marks, and every row's arithmetic is right ✓.

### Blocking: physics

- ✓ **Final answer:** 30°, the same as the official answer.
- ✓ **Every number, unit and sign:** board, voice, slider and sheet. Only angles are involved, so no sign convention is needed.
- ✓ **Each wrong option is a real mistake,** and its nudge names the mistake without giving the answer. The s06 tiles are real again after fix 1.
- ✓ **Figures:** right, and they agree with the numbers. They are unchanged since round 2, which verified them.
- n/a **Multi-part:** the question has one part.

### Blocking: the student's experience

- ✓ **No ask has its answer visible before it is asked** (see above).
- ✓ **Sir explains before each ask:**
  - s04: Sir works out i, then shows the answer many students write.
  - s05: the ray bends twice, and the two bends add.
  - s06: "values rakhni hain", with the values written.
  - s07: both ends are shown, and a goal is given.
  - No ask follows another without a bridge.
- ✓ **The student does the calculation:**
  - The student picks the formula (s05) and now does the substitution and the arithmetic (s06): the 1-mark row.
  - Sir works out i = 45° himself, the ½-mark row. That is acceptable, because it is the partial answer the catch needs (agreed in rounds 1 and 2).
- ✓ **No Devanagari on screen:** I scanned every field except `dev`.
- n/a **Readability at 390×844 and 360×640:** that is the screen review. The screens I opened had nothing cut off.
- ✓ **Nothing jumps (content side):** figure changes are swaps and slider states only.
- ✓ **All three runs finish:** 1280×720, 390×844 and 360×640 wrong-first all finish with no errors, no overflow and no size changes.
- ✓ **No invented source:** "Practice question".

### Important: quality

- ✓ **Board on the word:**
  - Every timed item lands on or just before the word it writes (mapping above, and full table checked).
  - The longest line is 43 characters.
  - Sir's key points are all on the board.
- ✓ **Hinglish reads like a teacher:**
  - The new s04 lines ("Exam me kai bachche is line ke baad pen rok dete hain…") and s08 lines ("exam ki copy me utaarte hain: bas teen lines") sound natural.
  - Everyday English words are used where a teacher would use them.
  - There is no textbook Hindi, and nothing on the `validate.py` swap list.
  - `hi` matches `dev` in all three new clips.
- ✓ **Asks and prompts:**
  - Each ask is the last sentence of its scene.
  - The prompts are one short line, and the options are short.
- ✓ **Praise and nudges:**
  - Praise is a word plus a reason: Sahi pakda / Bilkul / Bahut badhiya / Haan, yahi.
  - Every nudge ends "phir socho" or "phir dekho".
- ✓ **Ask count and kinds:**
  - 4 asks: catch → mcq → tiles → slider.
  - The right answer sits in positions 3, 2, 1, and the slider goal is the middle state.
- ✓ **Bridging:**
  - s05 "To ab deviation nikalna hai…" (next step)
  - s06 "To formula mil gaya…" (bank, then next step)
  - s07 "Ab ek baar mila ke dekho…" (check)
  - s08 "Ab ise exam ki copy me utaarte hain…" (next step)
- ✓ **Trap:**
  - It is told once, in red, in context: "asked: the deviation δ, not i!".
  - The hook, the s04 praise and the end title pay it off.
- ✓ **Exam sheet:** the rows are in order, and the marks split is labelled as a sample.
- ✓ **Length:** 4.3 minutes on the right-answer path, and 5.2 minutes with every clip (from `dur.json`). That fits 2 marks.

### Important: variety (against c10-electricity-parallel-01)

- ✓ **`compare.json`:** `compare.py` and `compare.py --all` find 0 errors and 0 warnings.
- ✓ **No shared template.**
  - The round-2 echoes are gone:
    - s04 no longer mirrors c10 s07.
    - s08 ("Pehli line… Doosri line… Teesri line…") no longer mirrors c10 s09 ("Pehle… Phir… Aur last me…").
    - The end titles differ.
  - My own fuzzy scan of every c12 sentence against every c10 sentence finds nothing at 0.70 or above.
  - The ask kinds and their order differ:
    - c12: catch → mcq → tiles → slider
    - c10: pick → tiles → mcq → mcq
  - So do the devices:
    - c12 uses a question-text catch and a slider check.
    - c10 uses a pick on the circuit, "check Sir's answer", and an arithmetic check.
  - The intro, hook text, opening, closing and real-life line all differ.
- What the two lessons still share is either the lesson shape the rules require, or a common teacher phrase too short to count as a template:
  - the "Read · What's given … Write in exam" labels (`lesson-rules` §5);
  - s03 opens "Pehle deviation ka matlab samjho" here and "Ab parallel ka matlab samjho" in c10;
  - s06 is a tiles ask ending "…kitna aayega?" here and "…kitna aaya?" in c10;
  - the hooks have the same shape, "One small word…" here and "One forgotten step…" in c10.
- None of these is a reason to re-voice. See the note below for future lessons.

### validate.py and compare.py (run this round)

- `validate.py`: PASS, 0 errors, 0 warnings. The pattern is `T T T A:catch A:mcq A:tiles A:slider T`, with about 4.6 minutes of speech in 21 clips.
- `compare.py`: PASS, 0 errors, 0 warnings. `compare.py --all`: PASS, 0 errors, 0 warnings.

### Notes for the orchestrator (not fixes for the writer)

- **`script.md` is out of date on lengths.**
  - It was exported at 17:20:05, before the re-voice at 17:20:37–48, so its clip lengths are old.
  - s04 is shown as 19 s and is 21 s. s08 is shown as 16 s and is 20 s. The total is shown as 5.1 minutes and is 5.2 minutes.
  - Re-run `export_script.py c12-prism-min-deviation-01`. The text is already current.
- **`s05_ok` is still flagged "speed far off".**
  - It runs at 1.6 words/s, against a median of 2.24.
  - Its pauses are short (at most 0.65 s), so it is slow delivery, not dead air.
  - Listen to it once before recording the video.
- **The end card says "You solved this yourself."** That is the shared player's text (`app.js`), not lesson data. It sits fine under the new board title.
- **For future lessons:** this lesson and c10 are the exemplars writers copy. Both hooks use the "One <small thing> … costs / decides …" shape. Tell writers that this is one hook among many, not the house style.

Content verdict: PASS
