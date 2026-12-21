## Content review, round 4

Reviewer: `content-reviewer`, a fresh agent that did not write this lesson.

I read:
- the rules: `review-checklist.md`, `lesson-rules.md`, `schema.md` ("More ask kinds"), `variety.md`, `steps/03-plan.md` (the marks-table rule);
- the player code for the new kinds: `pipeline/player/asks.js` (`BOARDX.prism`, `przCalc`, `ASKX.sort`, `ASKX.aim`, `ASKX.bet`) and the ask dispatch in `runtime.js`;
- this lesson: `question.json`, `lesson.json`, `script.md`, `validate.json`, `compare.json`, `status.json`, `dur.json`, `voice-meta.json`, `review.md` (including "Changes made (signature interactions)") and `review/round-1/2/3-content.md`;
- the test screens of the new asks: `390x844/09_ask-s04`, `11_2-0-s04-ok`, `26_ask-s07`, `27_after-s07`, `sheet0`; `360x640-wrong/18_ask-s05`, `19_after-s05`;
- `c10-electricity-parallel-01/lesson.json` and `lessons/VARIETY.md`.

This is a hand-made example, so there is no `analysis.md` or `plan.md`. I wrote only this file. My scripts ran read-only in the scratchpad.

### What changed since round 3, and did it land?

| Change (review.md, "signature interactions") | Landed |
|---|---|
| Hook = common mistake (45°) | ✓ Hook text and intro 1–2 say most students write 45°. Neither gives 30°. |
| s04 catch → sort (Given / To find) | ✓ 4 cards, nudges on the two cards students misplace, new `ok_say`, `dev` highlighted at ok:1.75 ("an\|gle of deviation"), red line at ok:2.45 ("delta nah\|i"). See fix 3 for the fallback nudge. |
| s05 mcq + bet + `sure_say` | ✓ as data. **But the Sure-and-wrong path loses each option's own nudge: fix 2.** |
| s07 slider → aim on a live prism with a δ–i graph | ✓ as data, and the player's prism is physically right (below). **But the drag cannot show a minimum: fix 1.** |
| s02 loses the Given/Asked block; "In symbols" | ✓ "A = 60° (equilateral)" at "angle A\|", "i = e = ¾ A" at "au\|r dono A ke three-fourth". |
| Word card, end title | ✓ No card says what is to be found or gives a value. End title "You didn't stop at 45°!". |
| Voice | ✓ I recomputed every clip hash the way `voice.py` does: all 23 match the current `dev` text, and no audio is left over. |

Earlier rounds: every round-1 to round-3 fix is still in, with one regression. Round 1 fix 1 asked for both ends of the curve to be shown before the student searches for the minimum ("Still show both ends before the slider"). The new s07 set-up shows only i = 30°. This is part of fix 1.

### Re-solve (Python, my own script)

- A = 60°, so i = e = ¾ × 60° = 45°, and δ = i + e − A = **30°**. This matches `question.json` ✓.
- r₁ = r₂ = A/2 = 30°, so n = sin 45° / sin 30° = √2 = 1.41421. The live prism uses n = 1.4142 ✓.
- **δ(i) for n = √2, A = 60°:**

  | i | e | δ | | i | e | δ |
  |---|---|---|---|---|---|---|
  | 28° | 67.0° | 35.01° | | 46° | 44.0° | 30.01° |
  | 30° | 63.6° | 33.59° | | 50° | 40.3° | 30.28° |
  | 35° | 56.4° | 31.38° | | 55° | 36.1° | 31.07° |
  | 38° | 52.6° | 30.63° | | 60° | 32.4° | 32.36° |
  | 40° | 50.3° | 30.31° | | 65° | 29.1° | 34.15° |
  | 44° | 46.0° | 30.01° | | 70° | 26.5° | 36.45° |
  | **45°** | **45.0°** | **30.00°** | | 75° | 24.3° | 39.30° |

  - A fine scan (0.001° steps, 22°–89°) puts the minimum at i = 45.000°, δ = 30.000°. With n = 1.4142 the readouts are i 45°, e 45.0°, δ 30.0° ✓.
  - δ falls all the way from 28° to 45° and rises all the way from 45° to 75° ✓. The grazing limit is i = 21.5°, so the whole range [28°, 75°] emerges ✓.
- **The player's live prism**, which I re-implemented from `przCalc`: at every i from 28° to 75°, the drawn turn of the ray equals i + e − A. The exit point stays on the right face. At i = 45° the inside ray is horizontal, so parallel to the base ✓.
- **Distractors:** i + e = 90° (forgot A), i + e + A = 150° (added A), (n − 1)A = 24.9° (thin-prism formula). All are real mistakes ✓.
- **Statements in the voice:**
  - r₁ + r₂ = A ✓
  - "dono baar base ki taraf" ✓
  - inside ray ∥ base at i = e ✓
  - the lab measures n at minimum deviation ✓
- **Exam sheet:** ½ + ½ + 1 = 2, and every row's arithmetic is right ✓.

### Nothing shows before its ask

- **Hook and intro:** they give 45° only as the wrong answer and never give 30° ✓.
- **s04 sort:**
  - The cards are neutral, and the s04 question card is a fresh copy without the s01 marks (`09_ask-s04`).
  - The s02 "In symbols" lines are on an earlier board.
  - With two bins, any nudge implies the other bin. That is the nature of a 2-bin sort, and the nudges are questions, not answers ✓.
- **s05 mcq:** the formula is nowhere on the board, the word cards or the figure before the ask ✓.
- **s06 tiles:** only "i = e = 45°, A = 60°" shows; the substitution appears on `ans` ✓.
- **s07 aim:**
  - The prism starts at i = 30° with no angle labels, and the graph is empty.
  - The readouts and the green "min" dot appear only once the ask is open or the goal is reached ✓.
  - The target itself, i = 45° at minimum δ, is already implied by s03 ("i = e ⇒ minimum deviation") and s04/s06 (i = e = 45°). As a "check", that is acceptable, as in rounds 2 and 3. It also means the aim teaches something only if the student sees δ rise again past 45° (fix 1).
- **Word cards:** no values, and none says what is to be found ✓.

### Do the new interactions teach?

- **Sort (s04): yes.**
  - The one card that matters is "each = ¾ of A". A student who stops at 45° treats it as the task, and its nudge ("Isi baat se to humne 45 degree nikala, par kya question ne ise nikalne ko kaha tha?") meets that exact mistake.
  - The praise turns it into the rule: "45 degree to i hai, delta nahi".
  - It is easy: three cards are plainly given. See optional note b.
- **Bet (s05): it fits** (a formula students half-remember).
  - **But on the Sure path it stops teaching.**
  - `ASKX.bet` plays `s05_sure` *instead of* the option's own nudge. A student who is sure of δ = i + e never hears "Isme prism ka angle A aaya hi nahi". The 360×640 wrong-first run shows exactly this (`19_after-s05`).
  - Worse, the sure line's pointer, "Ray ke dono bends yaad karo", sends that student back to the board line "δ = bend at entry + bend at exit", which is what suggested i + e in the first place.
  - A second Sure-and-wrong pick plays the same generic line again.
  - Sir never voices the bet either (optional note a).
- **Aim (s07): as built, it decorates.**
  - `ASKX.aim` finishes the moment i comes within 1.5° of 45° during the drag. The ray starts at 30°, so a student dragging up sees δ only falling (33.6 → 33.0 → … → 30.1), then a snap and "Haan, yahi!".
  - The test and record plans do the same, so **the video will show a falling row of dots, not a dip** (`27_after-s07`).
  - The student already knows the target is 45°, so "sabse kam" is told, not seen. Nobody ever sees δ rise again.
  - The old slider avoided this because Sir showed i = 30° (33.6°) and i = 65° (34.1°) first.

### Blocking: physics

- ✓ **Final answer:** 30°, the same as the official answer.
- ✓ **Every number, unit and sign:** board, voice, live readouts and sheet. Only angles are involved, so no sign convention is needed.
- ✗ **Each wrong option's feedback names its mistake (s05, Sure path):**
  - On "Sure", both wrong options get the same generic `sure_say`, which names neither mistake. For δ = i + e, its pointer leads back towards the mistake. **Fix 2.**
  - Every other path is right:
    - the plain nudges of s05 and s06;
    - the sort's s04_w1 and s04_w3.
- ✓ **Figures:**
  - The s01/s03 SVG is unchanged since round 3.
  - The live prism is exact (above).
- n/a **Multi-part:** the question has one part.

### Blocking: the student's experience

- ✓ **No ask has its answer visible before it is asked** (section above).
- ✓ **Sir explains before each ask, and every ask has a bridge:**
  - s04: he finds i, then shows where students stop.
  - s05: "To ab deviation nikalna hai…", then the two bends.
  - s06: "To formula mil gaya…".
  - s07: "Ab ek baar mila ke dekho…", then what to drag and what to watch.
  - s08: "Ab ise exam ki copy me utaarte hain".
- ✓ **The student does the mark steps (the marks-table rule):**
  - Formula (s05) and substitution with result (s06) are the student's: the 1-mark row, so 1 of 2 marks, including the final calculation.
  - Sir does the two ½-mark rows ("i = e ⇒ minimum deviation" and i = 45°).
  - This is unchanged from round 3, and the sort does not take a mark step away.
- ✓ **No Devanagari on screen:** I scanned every field except `dev`.
- n/a **Readability:** that is the screen review. The screens I opened had nothing cut off.
- ✓ **Nothing jumps (content side):** the live ray moves 1° at a time, and the snap is ≤ 1°.
- ✓ **All three test runs finish:** 0 errors, 0 overflow, 0 size changes. They ran at 13:48, after the build at 13:44.
- ✓ **No invented source:** "Practice question".

### Important: quality

- ✓ **Board on the word:**
  - Every new item lands on its words (mapped above).
  - The longest line is 43 characters.
  - The key points are on the board, including "to find: only δ".
- ✓ **Hinglish:**
  - The new lines sound like a teacher: "Itne sure the, par ye relation yahan fit nahi hota", "Isi baat se to humne 45 degree nikala…", "dots par nazar rakhna".
  - Everyday English is used where a teacher would use it (equal, value, wording, graph, tail), and there is no textbook Hindi.
  - One small wording point is optional note c.
- ✓ **English on screen:** cards, bins, prompts, readouts, board lines and word cards.
- ✓ **Ask shape:**
  - Each ask is the last sentence of its scene.
  - Each prompt is one short line, and there is one bare "δ = ?" only.
- ✗ **Wrong nudges end "phir socho" (s04):**
  - The sort has no idle timer, so `s04_hint` is the nudge for a misplaced "i = e" or "equilateral prism". It ends "…ya nikalne ko kaha hai." **Fix 3.**
  - Every other nudge ends "phir socho".
- ✓ **Ask kinds and positions:**
  - 4 asks: sort → mcq → tiles → aim, with no kind twice in a row.
  - The right answer is in the middle for the mcq and first for the tiles.
- ✓ **Bridges after every answer** (listed above).
- ✓ **Trap:** told once, in red, in context (s04 ok:2.45), and paid off by the hook, the end line and `remember`.
- ✓ **Exam sheet:** in order, with a sample split.
- ✓ **Length:** 4.3 minutes on the right-answer path (`dur.json`), 5.5 minutes with every clip.

### Important: variety

- ✗ **`compare.json` warnings are addressed or justified:**
  - The two warnings are the same opening and skeleton as c10, and the same first and last part titles ("Read" … "Write in exam").
  - I re-ran `variety.check` read-only on the current file and got the same result.
  - There is no `plan.md`, and review.md says only "as specified". The part titles are a screen-only rename. **Fix 4.**
- ✓ **`style` and `device` are honest.**
  - common-mistake, read-and-mark (s01 marks), explain-then-solve, sir-dictates (s08) and real-life-link (the lab line) all describe what the lesson does.
  - The devices given-or-asked, choose-formula (plus the bet), compute and explore-by-moving describe what the student does.
- ✗ **Each signature interaction is there because it teaches:** the aim does not yet (fix 1), and the bet only half does (fix 2).
  - There are three signatures (sort, bet, aim), where schema.md suggests one or two. This is fine once each one teaches.
- ✓ **Hook, opening line, closing and real-life line** differ from c10.
  - My fuzzy scan of every c12 sentence against c10 finds nothing at 0.70 or above, except stock words.
  - The signature sets {sort, bet, aim} and {pick, two, circuit, order} do not overlap.
- ✓ **The explanation device fits the question:** a sort for a "stopped at the wrong quantity" trap, and a live prism for minimum deviation.

### Notes for the orchestrator (not fixes for the writer)

- `script.md` labels s04's hint "Hint (if idle)". The sort has no idle timer, so the clip only plays as the nudge for the two cards without their own line (`export_script.py`).
- `compare.json` (13:07) is older than the last save of `lesson.json` (13:44). My read-only `variety.check` gives the same two warnings and no errors. Re-run `compare.py` with the fixes.
- `video/` is from 11:25, before the signature changes. Re-record after this round, and re-check that the aim's sweep shows up in the video.
- `s05_ok` is still slow (1.6 words/s). See optional note d.

Content verdict: FIX

1. **s07 aim: let the student see δ rise again, so the minimum is found, not told.**
   - Today the ask ends at i ≈ 44° on the way up. The graph shows only falling dots, in the tests and in the video.
   - **Preferred: change the shared player** (`pipeline/player/asks.js`, `ASKX.aim`, for every lesson, plus `tests/all-asks`):
     - Do not finish during the drag. Finish on release (`pointerup`) within `tol` of `goal.i`, and only once the graph has dots on both sides of the goal (one at ≤ goal.i − 3 and one at ≥ goal.i + 3). Snap to goal.i on that release.
     - Make `ASKPLAN` "right" and the idle auto-drive sweep start → goal.i + 12 → goal.i, so the test and the video draw the whole dip.
   - **Then change the lesson** (re-voice `s07`, `s07_ok`, `s07_hint`):
     - **s07 `say[3]`:**
       - hi: "To ray ko dono taraf ghuma ke dekho, aur batao, kis i par deviation sabse kam hota hai?"
       - dev: "तो रे को दोनों तरफ़ घुमा के देखो, और बताओ, किस आई पर डेविएशन सबसे कम होता है?"
       - en: "So turn the ray both ways and tell me: at which i is the deviation the smallest?"
     - **`ok_say[1]`:**
       - hi: "Dekha, dono taraf deviation increase hota hai, aur beech me, jab i aur e dono 45 degree hain, tab sabse kam, 30 degree, yaani hamara answer."
       - dev: "देखा, दोनों तरफ़ डेविएशन इंक्रीज़ होता है, और बीच में, जब आई और ई दोनों फ़ोर्टी फ़ाइव डिग्री हैं, तब सबसे कम, थर्टी डिग्री, यानी हमारा आंसर।"
       - en: "See, the deviation increases on both sides, and in the middle, when i and e are both 45 degrees, it is the smallest, 30 degrees: our answer."
       - Re-time the green "smallest δ = 30° when i = e = 45° ✓" to land on "sabse kam".
     - **`hint`:**
       - hi: "Tail ko dono taraf ghuma ke dekho, aur jahan dot sabse neeche aaye, wahin tail chhod do."
       - dev: "टेल को दोनों तरफ़ घुमा के देखो, और जहाँ डॉट सबसे नीचे आए, वहीं टेल छोड़ दो।"
       - en: "Turn the tail both ways, and let go where the dot comes lowest."
   - **Only if the player cannot change now:** start the live prism at `"i": 65`, and have Sir bracket the minimum before the drag.
     - Insert after `say[0]`:
       - hi: "Pehle dekha tha, i 30 degree par deviation 33.6 degree tha, yaani 30 se zyada."
       - dev: "पहले देखा था, आई थर्टी डिग्री पर, डेविएशन थर्टी थ्री पॉइंट सिक्स डिग्री था, यानी थर्टी से ज़्यादा।"
       - en: "We saw earlier that at i = 30 degrees the deviation was 33.6 degrees, more than 30."
     - Write "i = 30° gave δ = 33.6°" (blue, sm) at 1.6.
     - The card then opens at i = 65°, δ = 34.1°. Both ends sit above 30°, and the drag shows δ falling to 30.0° between them.
2. **s05 bet: on Sure-and-wrong, each wrong option must still get its own nudge** (blocking: the feedback must name the mistake).
   - **Preferred: change the shared player** (`ASKX.bet`): on Sure and wrong, play `<scene>_sure` and *then* the picked option's own clip (`c.wrong[v]`), not one or the other.
   - **Then change the lesson:** cut `sure_say` to its first sentence only, and re-voice `s05_sure`:
     - hi: "Itne sure the, par ye relation yahan fit nahi hota."
     - dev: "इतने श्योर थे, पर ये रिलेशन यहाँ फ़िट नहीं होता।"
     - en: "You were so sure, but this relation doesn't fit here."
     - The option's own line then names the mistake and ends "Phir socho."
     - Delete "Ray ke dono bends yaad karo, phir socho.", which points the δ = i + e student back to his mistake.
   - **If the player is not changed:** remove `"bet"` and `sure_say` from s05.
     - One shared `sure_say` cannot name both mistakes. Any line that names one wrong option's flaw also rules out the other, which leaves δ = i + e − A.
     - The lesson then keeps two signatures, sort and aim.
3. **s04: the sort's fallback nudge must end "phir socho."** `s04_hint` is what a student hears after misplacing "i = e" or "equilateral prism". Re-voice `s04_hint`:
   - hi: "Har card ke liye dekho, question ne ye bataya hai, ya nikalne ko kaha hai, phir socho."
   - dev: "हर कार्ड के लिए देखो, क्वेश्चन ने ये बताया है, या निकालने को कहा है, फिर सोचो।"
   - en: "For each card, check whether the question tells us this or asks us to find it, then think again."
4. **Variety warnings:**
   - Rename section `read` "Read" → "Equilateral prism", and section `exam` "Write in exam" → "Three exam lines" (Sir says "bas teen lines"). This is the board and header only, with no voice.
   - Add one line to `review.md` giving the reason for keeping read-and-mark and explain-then-solve, the same as c10: different chapter, and the s01 marking feeds the sort. There is no `plan.md` to hold it.

Optional (no re-review needed):
- a. Set up the bet in Sir's voice: end s05 `say[2]` with "…relation kya hoga, aur tum kitne sure ho?" (re-voice `s05`).
- b. Make the sort bite harder: add a third bin, "Worked out", and a card "i = 45°", so the student files 45° as a step, not the answer. The screen reviewer must check the 360 px width.
- c. s07 `say[1]`: "Is prism me ray ki tail pakad ke…" → "Yahan ray ki tail pakad ke…" (the tail is outside the prism), if s07 is re-voiced anyway.
- d. `s05_ok` is slow (1.6 words/s). If it is re-taken, open with something other than "Bilkul!", which c10 also uses.
