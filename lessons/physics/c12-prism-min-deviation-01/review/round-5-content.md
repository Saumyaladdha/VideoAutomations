## Content review, round 5

Reviewer: `content-reviewer`, a fresh agent that did not write this lesson.

I read:
- the rules: `review-checklist.md`, `lesson-rules.md`, and `schema.md` ("More ask kinds": the `aim` and `mcq + bet` rows);
- the shared player: `pipeline/player/asks.js` (`BOARDX.prism`, `przCalc`, `przScale`, `przGraph`, `ASKX.sort`, `ASKX.aim`, `ASKX.bet`), `player.css` (circuit and prism classes), `engine.js` (card footer `.cf`, subtitles `.ct`, sentence timing) and `runtime.js` (ask dispatch, idle timer);
- this lesson:
  - `question.json`, `lesson.json`, `script.md`;
  - `validate.json`, `compare.json`, `status.json`, `dur.json`, `voice-meta.json`;
  - `review.md` (through "Changes made (round 4)"), `review/round-4-content.md` and `review/round-4-screen.md`;
- the test screens:
  - 390 `26_ask-s07` and `27_after-s07`;
  - 360 `19_after-s05`, `20_2-1-s05-w0` and `37_after-s07`;
  - `report.json` of all three runs;
- `c10-electricity-parallel-01/lesson.json`, for variety.

There is no `analysis.md` or `plan.md`, because this is a hand-made example. I wrote only this file. All my scripts ran in the scratchpad, and I re-exported `script.md` there.

### Did every round-4 fix land?

| Round-4 fix | Where | Landed |
|---|---|---|
| **Aim, part 1: finish on release.** The ask finishes on `pointerup`, within `tol` of the goal, and only after dots at ≤ goal − 3 and ≥ goal + 3. It then snaps to goal.i. | `asks.js` `ASKX.aim` (`up`, `explored`, `finish`) | ✓ A release near 45° before both sides are explored shows a "Both ways" bubble and does not finish. |
| **Aim, part 2: sweep past the goal.** The test, video and idle sweep go start → goal + 12 → goal. | `ASKX.aim` `sweep()`, `ASKPLAN`, idle branch | ✓ The sweep is 30 → 57 → 45. The 390 `27_after-s07` and 360 `37_after-s07` graphs show a U with the green dots at the bottom. |
| **Aim, part 3: fit the axis to the prism.** | `przScale` | ✓ For this prism the scale is δ 28…41 (it was 28…54). The fall from 33.6° to 30.0° is now about 20 of 72 units, roughly twice the height it had in round 4. |
| **Bet: sure line, then the option's own nudge.** On Sure-and-wrong, the sure clip plays and then `c.wrong[v]`. | `ASKX.bet` | ✓ In the 360 run, the sure line plays (`19_after-s05`) and then "Isme prism ka angle A aaya hi nahi…" (`20_2-1-s05-w0`). |
| **Drawing classes renamed.** | `player.css` 1004–1006 and `cirSVG` | ✓ The circuit uses `.cirf` / `.cirw` / `.cirt`, and the prism uses `.prz*`. `.cf` is now only the card footer, and `.ct` is only the subtitle. The lesson's `index.html` (14:08) contains the new code. |
| **s07 `say[3]`, `ok_say[1]` and `hint`** | `lesson.json` | ✓ Word for word as asked in round 4. |
| **s07: green line timed to "sabse kam"** | `ok:1.72` | ✓ It lands on "tab sab\|se kam". |
| **Optional c: "Yahan ray ki tail…"** | s07 `say[1]` | ✓ |
| **s05 `sure_say` cut to one sentence** | `lesson.json` | ✓ It is now only "Itne sure the, par ye relation yahan fit nahi hota." It names no mistake, as `schema.md` requires. |
| **Optional a: Sir asks for the bet** | s05 `say[2]` | ✓ "…relation kya hoga, aur tum kitne sure ho?" |
| **s04 hint ends "phir socho"** | `lesson.json` | ✓ Word for word as asked in round 4. |
| **Parts renamed** | `read` and `exam` sections | ✓ "Equilateral prism" and "Three exam lines". `compare.json` no longer warns about the part titles. |
| **Reason for the remaining variety warning** | `review.md`, "Changes made (round 4)" | ✓ It is written there. |

**Voice.**
- I recomputed every clip hash the way `voice.py` does (model, voice, notes and `dev` text). All 23 clips match the current text.
- s04_hint, s05, s05_sure, s07, s07_ok and s07_hint were recorded at 14:07–14:08. No audio is left over from removed clips.

**Script.** My re-export of `script.md` from the current `lesson.json` is byte-identical to the lesson's `script.md`.

**Build and tests.**
- The order is right: `asks.js` and `player.css` (14:05), then `lesson.json` (14:07), then `index.html` (14:08), then the tests (14:09–14:12).
- All three runs finish, with 0 errors, 0 overflow, 0 hidden lines and 0 size changes.
- The 360 run answered the sort, the mcq + bet and the tiles wrongly first.

**Earlier rounds.** Every round-1 to round-3 fix is still in. The round-4 regression is closed: the student now sees both ends of the curve, because the start at i = 30° gives the left arm and the sweep or drag gives the right arm.

### Re-solve (Python, my own scripts)

- A = 60°, so i = e = ¾ × 60° = 45°, and δ = i + e − A = **30°**. This matches `question.json` ✓.
- r₁ = r₂ = 30°, so n = sin 45° / sin 30° = √2 = 1.41421. The live prism uses n = 1.4142 ✓.
- **δ(i) with the player's n = 1.4142**, using the readouts' rounding:

  | i | 28° | 30° | 35° | 40° | 44° | 45° | 46° | 50° | 57° | 65° | 75° |
  |---|---|---|---|---|---|---|---|---|---|---|---|
  | e | 67.0 | 63.6 | 56.4 | 50.3 | 46.0 | 45.0 | 44.0 | 40.3 | 34.5 | 29.1 | 24.3 |
  | δ | 35.0 | 33.6 | 31.4 | 30.3 | 30.0 | 30.0 | 30.0 | 30.3 | 31.5 | 34.1 | 39.3 |

  - A 0.001° scan gives the minimum at i = 45.0°, δ = 30.0° ✓.
  - The grazing limit is i = 21.5°, so the whole range [28°, 75°] emerges ✓.
- **The player's prism, re-implemented from `przCalc`:** for every integer i from 28° to 75°:
  - the drawn turn of the ray equals i + e − A to within 10⁻⁶;
  - r₁ + r₂ = 60°;
  - the exit point lies on the right face.

  At 45° the inside ray is level, that is, parallel to the base ✓.
- **Graph scale (`przScale`):** lo 28, hi 41. The dots for 30°, 45° and 57° sit at Y 60.5 → 68.9 → 60.5 units, so the dip is plain ✓.
- **Distractors:**
  - i + e = 90°, from forgetting A;
  - i + e + A = 150°, from adding A;
  - (n − 1)A = 24.9° with n = √2, from the thin-prism formula.

  All three are real mistakes ✓.
  - Side note: with n = 1.5, the thin-prism formula also gives 30°, by coincidence. The s05 option is a formula, not a number, and its nudge ("sirf thin prism ke liye… n diya bhi nahi") is right, so nothing needs to change.
- **Exam sheet:** ½ + ½ + 1 = 2, and every row's arithmetic is right ✓.

### Blocking: physics

- ✓ **Final answer:** 30°, the same as the official answer.
- ✓ **Every number, unit and sign:**
  - board, voice, live readouts and exam sheet are right;
  - only angles are used, so no sign convention is needed.
- ✓ **Each wrong option's feedback names its mistake on every path:**
  - Sure-and-wrong now plays the short sure line and then the option's own nudge, which ends "Phir socho" (fix 2 of round 4 has landed);
  - the plain nudges of s05 and s06 are right;
  - the sort's s04_w1 and s04_w3 and the s04_hint fallback are right.
- ✓ **Figures:**
  - the s01/s03 SVG is unchanged;
  - the live prism is exact (above).
- n/a **Multi-part:** the question has one part.

### Blocking: the student's experience

- ✓ **No ask has its answer visible before it is asked:**
  - s04: the cards are neutral, and "angle of deviation" is highlighted only on `ok:1.75`;
  - s05: "δ = i + e − A" is written only on `ans`;
  - s06: only "i = e = 45°, A = 60°" shows before the ask;
  - s07: the prism starts at 30° and the graph is empty. As in rounds 2–4, the 45° target is implied by s03/s04 and accepted for a check. See recommendation R1 on the green during the drag.
- ✓ **Sir explains before each ask, and every ask has a bridge:**
  - s04: "To chalo, pehle i nikalte hain…";
  - s05: "To ab deviation nikalna hai…", then the two bends;
  - s06: "To formula mil gaya…";
  - s07: "Ab ek baar mila ke dekho…", then what to drag, what to watch and the question;
  - s08: "Ab ise exam ki copy me utaarte hain".
- ✓ **The student does the mark steps:**
  - the formula (s05) and the substitution with its result (s06) are the 1-mark row;
  - Sir does the two ½-mark rows.
- ✓ **No Devanagari on screen:** I scanned every field except `dev` and found 0 hits.
  - The aim's "Both ways" bubble is Roman Hinglish with no voice (R2).
- n/a **Readability:** this is the screen review's job. The screens I opened have nothing cut off.
- ✓ **Nothing jumps (content side):**
  - the live ray moves 1° at a time;
  - on release it snaps by at most 1° to 45°.
- ✓ **All three test runs finish** (above).
- ✓ **No invented source:** "Practice question".

### Important: quality

- ✓ **Board on the word:**
  - s07 "check: is δ = 30°…" at "sach me sabse kam", the prism at "Yahan ray", "graph: one dot…" at "deviation ka ek dot", and the green lines at "sabse kam" and "andar wali ray";
  - s05 "δ = bend at entry…" at "ek baar prism me ghuste waqt".
  - The longest line is 43 characters.
- ✓ **Hinglish:** the new lines sound like a teacher.
  - "To ray ko dono taraf ghuma ke dekho, aur batao…"
  - "Dekha, dono taraf deviation increase hota hai, aur beech me…"
  - "…wahin tail chhod do"
  - "…aur tum kitne sure ho?"

  They use everyday English words (increase, tail, sure, relation, fit) and no textbook Hindi.
- ✓ **Ask shape:**
  - each ask is the last sentence of its scene;
  - the prompts are one short line;
  - the options are short.
- ✓ **Praise = a word plus the reason.** Every wrong nudge, including the sort fallback, ends "phir socho".
- ✓ **Ask kinds and positions:**
  - the kinds are sort → mcq (+bet) → tiles → aim, with no kind twice in a row;
  - the correct answer is in the middle for the mcq and first for the tiles.
- ✓ **Bridges after every answer** (listed above).
- ✓ **Trap:** told once, in red, in context (s04 `ok:2.45`), and paid off in the hook, the end line and `remember`.
- ✓ **Exam sheet:** the rows are in order, with a sample split.
- ✓ **Length:**
  - the right-answer path is 4.4 minutes of voice (`dur.json`), and all clips together are 5.6 minutes;
  - s07_ok + s08 + end are about 62 s without an ask, but the board writes the whole time (green lines, three sheet rows, remember points).

### Important: variety

- ✓ **`compare.json`:** 0 errors and 1 warning (the same opening and skeleton as c10). It is justified in `review.md` ("Changes made (round 4)"). The part-title warning is gone.
- ✓ **`style` and `device` are honest:**
  - given-or-asked (sort);
  - choose-formula (mcq + bet);
  - compute (tiles);
  - explore-by-moving (aim). This is now true, because the student must move the ray both ways.
- ✓ **Each signature interaction teaches:**
  - the sort meets the "stopped at 45°" mistake head-on;
  - the bet now keeps each option's own correction;
  - the aim makes the student see δ fall and rise again before it accepts an answer.
- ✓ **Hook, opening line, closing and real-life line differ from c10.**
  - The only fuzzy match at 0.6 or above is the stock words ("Phir socho.", "Bilkul!", "Bahut badhiya!").
  - The nearest real sentence is s03 "Pehle deviation ka matlab samjho." against c10 s03 "Ab parallel ka matlab samjho." (0.68). This is under the 0.70 bar, so it is only a note.
- ✓ **The explanation device fits this question.**

### Recommendations (shared player; not blocking, no lesson change, no content re-review needed)

- **R1. Show the green only after the release.**
  - **What happens now.** In `ASKX.aim`, `draw()` passes `goal` to `przSVG` and `przGraph` during the drag. As soon as the ray passes 44°–46°, the inside ray and those dots turn green.
  - **Why it matters.** The student can let go on the colour instead of on the lowest dot, which is the "found, not told" point of round-4 fix 1. (The round-4 screen review suggested this too.)
  - **Fix.** In `draw()`, pass `reached ? goal : null` to both `przSVG` and `przGraph`. `finish()` sets `reached` before its `draw()`, so the green still appears at the moment of success.
- **R2. Let Sir say the "Both ways" nudge.**
  - **What happens now.** A release near 45° before both sides are explored shows a silent, hard-coded bubble: "Thoda aage bhi le jao: dekho δ us taraf kya karta hai." Every other Sir bubble is voiced.
  - **Fix.** Play `c.hintClip` there instead, when it exists, and keep the bubble only as a fallback. For this lesson that clip is s07_hint ("Tail ko dono taraf ghuma ke dekho, aur jahan dot sabse neeche aaye, wahin tail chhod do."), which says exactly this.
- **R3. A release away from the goal gets no response.**
  - **What happens now.** After both sides are explored, a release away from the goal (e.g. at 42°, δ 30.1°) gets no reply until the 15 s idle hint.
  - **Fix.** On such a release, once both sides are explored, give a soft nudge. The simplest is the same `c.hintClip`, played once.
- **R4. Make the right arm of the U match the left in the video.**
  - **What happens now.** The sweep turns back at goal + 12 = 57° (δ 31.5°), so the right arm rises less than half as much as the left (33.6° at the start).
  - **Fix.** Turn back at goal + 20 = 65° (δ 34.1°), clamped to `range`.

### Notes for the orchestrator

- **Re-record the video.** `video/` dates from 11:25, before the signature-interaction and round-4 changes. Then check in the video that:
  - the sweep draws the U;
  - the bet row and the "Sure" tap show.
- **`script.md` labels the sort's `hint` "Hint (if idle)".** The sort has no idle timer, so this clip is the nudge for the two cards without their own line (`export_script.py`). This is a carry-over note from round 4.
- **`s05_ok` is still slow** (1.6 words/s; `status.json`, "speed far off").
  - If it is ever re-taken, open with something other than "Bilkul!", which c10 also uses.
  - This was optional in round 4 and stays optional.
- **The bubble heading on every wrong answer is "No problem!"** (`engine.js` `TITLE.no`). Above "Itne sure the…" it reads a little oddly. This is player-wide and cosmetic.

Content verdict: PASS

No fixes. Recommendations R1–R4 above are optional player polish.
