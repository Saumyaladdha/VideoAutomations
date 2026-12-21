## Content review, round 2

Reviewer: `content-reviewer`, a fresh agent that did not write this lesson.

I read:
- the pipeline rules: `review-checklist.md`, `lesson-rules.md`, `schema.md`, `physics-coach-model.md`;
- this lesson's files: `question.json`, `lesson.json`, `script.md`, `validate.json`, `compare.json`, `status.json`, `dur.json`, `voice-meta.json`, `review.md`, `review/round-1-content.md`, `fig_prism.py` and `figcheck/`;
- the 390×844 contact sheets;
- the other lesson in the batch, `c10-electricity-parallel-01` (`lesson.json`, `script.md`, `review.md`).

This is a hand-made example, so it has no `analysis.md` or `plan.md`.

### Did the round-1 fixes land?

| # | Fix | Landed |
|---|---|---|
| 1 | Slider moved after the calculation | ✓ The slider is now in the new "Check" section (s07).<br>• s03 keeps st0 with the status "i = 30°: δ = 33.6°", shows `lbd0` at 2.5, has the new sentence 3 and writes the green "i = e ⇒ minimum deviation" at 3.6.<br>• s07 shows st0 and then swaps to st4. The slider starts on st4 (`start: 4`), so nothing jumps.<br>• Labels show i and e for every state. The goal status, `ok_say` and both green lines are as specified.<br>• The "matches the slider" line is gone. |
| 2 | s06 becomes a tiles ask | ✓ It landed as specified. **But the specified board line causes a new problem: see fix 1 below.** |
| 3 | s05: set-up, a real distractor, safe nudges | ✓ The three set-up sentences, the two board lines and the heading are in. The options are i + e / i + e − A ✓ / (n − 1)A, with the right one in the middle, and each nudge names its mistake without giving the answer. |
| 4 | Figure | ✓ M is on the left face. Each state has its own δ marking. The goal state has normals, i and e arcs, and labels. `lbpar` appears only after the answer. All of this is verified below. |
| 5 | Word cards | ✓ Neither card gives a value away. |
| 6 | s04 catch | ✓ The new `say`, prompt and "3/4" nudge are in, the praise pays off the hook, and the right option is last. The "minimum deviation" line is removed from s04. |
| 7 | Source label | ✓ "Practice question"; `question.json` says "Practice". |
| 8 | Wording | ✓ s01 sentences 0, 2 and 3 and s03 sentences 1 and 2 are as given, and "the ray bends towards the base, twice" is written at 1.6. |
| 9 | Variety | ✓ The intro, hook text, end `say` and lab line are all new. |
| 10 | Checks | ✓ validate: 0 errors, 0 warnings. compare: 0 errors, 0 warnings. All three test runs reach the end with no errors and no overflow.<br>**But** the runs are older than the voice (see the notes for the orchestrator). |

### Re-solve (Python, my own script, independent of `fig_prism.py`)

- A = 60°, so i = e = ¾ × 60° = 45°, and δ = i + e − A = **30°**. This matches the `question.json` answer "30°" ✓.
- i = e gives r₁ = r₂ = 30°, so n = sin 45° / sin 30° = √2 ✓. The glass used for the slider is the right one.
- **Slider states (n = √2):**

  | i | r₁ | e | δ | label / status in the lesson |
  |---|---|---|---|---|
  | 30° | 20.70° | 63.59° | 33.59° | e = 63.6°, δ = 33.6° ✓ |
  | 38° | 25.81° | 52.63° | 30.63° | e = 52.6°, δ = 30.6° ✓ |
  | 45° | 30.00° | 45.00° | 30.00° | e = 45°, smallest δ = 30.0° ✓ |
  | 55° | 35.40° | 36.07° | 31.07° | e = 36.1°, δ = 31.1° ✓ |
  | 65° | 39.86° | 29.15° | 34.15° | e = 29.1°, δ = 34.1° ✓ |

  - A fine scan puts the minimum at i = 45.0°, δ = 30.0° ✓.
  - The grazing limit is i = 21.5°, so every state emerges ✓.
  - The s07 voice values, 33.6° and 34.1°, are right ✓.
- **Distractors:**
  - i + e = 90° (forgot A) ✓
  - i + e + A = 150° (added A) ✓
  - (n − 1)A = 24.9° (the thin-prism formula) ✓
- **End line:** n = sin((A + δm)/2) / sin(A/2) = √2. This is indeed how the lab spectrometer method works ✓.
- **s05 praise:** "Andar ke do angles ka sum hamesha A hota hai" (r₁ + r₂ = A) is true for every ray, so δ = i + e − A is not limited to minimum deviation ✓.
- **Figure, parsed from `figures.prism` in `lesson.json`:**
  - The sides are 216.0, 216.0 and 216.0 ✓.
  - Drawn i / r₁ / r₂ / e / δ for each state:
    - 30.0 / 20.7 / 39.3 / 63.6 / 33.6
    - 38.0 / 25.8 / 34.2 / 52.6 / 30.6
    - 45.0 / 30.0 / 30.0 / 45.0 / 30.0
    - 55.0 / 35.4 / 24.6 / 36.1 / 31.1
    - 65.0 / 39.8 / 20.2 / 29.1 / 34.1

    They match the table ✓.
  - Every bend is within 0.04 px of its face ✓.
  - In every state, the δ vertex X lies on the incident line and on the emergent line traced back (≤ 0.06 px). Both the δ arc and the letter δ sit inside the δ angle ✓.
  - The goal-state normals are 90.0° to their faces ✓. "i = 45°" and "e = 45°" sit between each ray and its normal ✓.
  - The st2 inside ray is horizontal, so it is parallel to the base ✓.
  - "A = 60°" is outside the glass ✓.
- **`fig_prism.py`:** I ran a scratch copy, so no lesson file was touched. All its checks pass, and its SVG is identical to `figures.prism` except for the trailing newline. The writer's "labels clear lines" claim comes from a browser check. `figcheck/all_states.png` agrees by eye.

### Blocking: physics

- ✓ **Final answer:** 30°, the same as the official answer.
- ✓ **Every number, unit and sign:** board, voice, slider labels and statuses, and the exam sheet. Only angles are involved, so no sign convention is needed.
- ✗ **Each wrong option is a real mistake (s06):**
  - "δ = 45° + 45° − 60°" is written at 1.5, before the tiles appear.
  - With the substitution on the board, 90° ("forgot A") and 150° ("added A") are no longer mistakes a student can make. The nudges "A abhi baaki hai" and "A ko add kar diya" describe slips the board has already prevented.
  - See fix 1.
- ✓ **Figures:** physically right, and they agree with the numbers (above).
- n/a **Multi-part:** the question has one part.

### Blocking: the student's experience

- ✗ **No ask has its answer visible before it is asked (s06):**
  - Writing "δ = 45° + 45° − 60°" and then asking "δ = ?" is the case `lesson-rules.md` §2 bans ("Do not write 'sin i_c = 1/1.33' and then ask for sin i_c").
  - The contact sheet (29_ask-s06) shows the line directly above the tiles.
  - The other asks are clean:
    - **s05:** The formula is not on the board. The `remember` list shows only at the end, and the sheet is written in s08 ✓.
    - **s07:** The slider labels and statuses appear only when the slider opens. "our answer ✓" comes after the student has computed 30° ✓.
    - **Word cards:** they hold no values ✓.
    - **s04 catch:** its target, "deviation", is named before the ask: in the s02 Asked block ("deviation δ = ?"), aloud in s02 ("Hume angle of deviation nikalna hai") and in the word card.
  - For a catch, this is unavoidable: the target is always in the question card, and the Given | Asked block is required. So I do not count it as a leak. It does make Sir's own "answer aa gaya, 45 degree!" sound staged, two scenes after he named deviation, defined it and wrote "i = e ⇒ minimum deviation". See fix 2.
- ✓ **Sir explains before each ask:**
  - **s04:** Sir works out i, then presents 45° as the answer.
  - **s05:** the ray bends twice, and the bends add.
  - **s06:** "values rakhni hain".
  - **s07:** both ends are shown, and a goal is given.
- ✗ **The student does the formula and calculation steps (s06):**
  - The student picks the formula (s05), which is good.
  - But Sir writes the substitution, the 1-mark row, and the student is left with 90 − 60. Fix 1 gives the substitution back to the student.
  - Sir working out i = 45° in s04 is acceptable: it is the partial answer the catch needs.
- ✓ **No Devanagari on screen:** checked every field except `dev`.
- n/a **Readability at 390×844 and 360×640:** left to the screen review.
- ✓ **Nothing jumps (content side):** the figure changes only by swap and slider states, and the slider starts on the state already shown.
- ✓ **All three runs finish:** with no errors and no overflow. They ran without audio (see the notes).
- ✓ **No invented source.**

### Important: quality

- ✓ **Board on the word:**
  - 26 of 31 timed items (84%) land mid-sentence.
  - The longest line is 43 characters.
  - Every key point Sir says is written as he says it. Timings checked scene by scene: s01, s03, s04, s05, s07 and s08 all land on the right words.
- ✓ **Hinglish:**
  - It reads like a teacher, with everyday English where a teacher would use it: bend, turn, equal, increase, position, slide, measure, small.
  - Grammar words are Hindi, and there is no textbook Hindi.
  - The subtitles (`hi`) match the voice (`dev`) in every clip I compared.
- ✓ **Asks and prompts:**
  - Each ask is the last sentence of its scene.
  - The prompts are one short line, and the options are short.
- ✓ **Praise and nudges:**
  - Praise is a word plus a reason.
  - Every nudge ends "phir socho" or "phir dekho" and never gives the answer.
- ✓ **Ask count and kinds:** 4 asks: catch → mcq → tiles → slider. The right answer sits in positions 3, 2 and 1.
- ✓ **Bridging:**
  - s05 opens "To ab…" and recalls ("Yaad hai…").
  - s06 opens "To formula mil gaya…" (bank, then next step).
  - s07 opens "Ab ek baar mila ke dekho…" (the independent check).
  - s08 opens "To ab…".
  - Nothing jumps abruptly.
- ✓ **Trap:**
  - It is told once, in context, in red (s04, at ok:1.6).
  - The hook's "one small word" is paid off ("Yahi tha wo ek word: deviation").
- ✓ **Exam sheet:** the rows are in order and the sample split is ½ + ½ + 1.
- ✓ **Length:** 4.1 minutes on the right-answer path (from `dur.json`), and 5.1 minutes with every clip. That fits 2 marks.

### Important: variety (against c10, same batch, different chapter)

- ✓ **`compare.json`:** no errors. There are no Ray Optics peers. The ask patterns differ: c10 is pick → tiles → mcq → mcq, and c12 is catch → mcq → tiles → slider.
- ✓ **Intro, hook text, end `say` and real-life line:** all now differ from c10.
- ✗ **The two lessons share the same signature beat, nearly word for word:**
  - **c12 s04 against c10 s07:**
    - c12: "…to answer aa gaya, 45 degree! / Ruko, ek baar question se mila lo, kya yahi poocha tha?"
    - c10: "To answer aa gaya, R = 1 by 2 ohm. / Ruko, ek baar check kar lete hain. / Kya ye sahi hai?"
    - Then c12's "Bahut bachche yahin ruk jaate hain, aur yahin marks kat-te hain." against c10's "Bahut bachche yahin ruk jaate hain, aur marks kat jaate hain." (0.91 string similarity).
  - **c12 s08 against c10 s09:**
    - c12: "To ab exam me aise likho. / Pehle… / Phir… / Aur last me formula se deviation, degree ke saath."
    - c10: "To dono parts ho gaye, ab exam me aise likho. / Pehle… / Phir… / Aur last me Ohm's law se current, ampere me."
  - **`end.title`:** both lessons use "You solved this yourself!".
  - A student who watches both will hear one template. See fixes 2 and 3.
- ✓ **Explanation device:** a catch for a reading trap, then a slider as the independent check, fits this question. It is not copied from c10.

### Notes for the orchestrator (not fixes for the writer)

- **The page and the tests were made before the voice.**
  - `index.html` was built at 17:01 and the tests ran at 17:03–17:06. The voice clips were recorded at 17:07–17:09.
  - `status.json` notes the build as "0 with audio".
  - After the fixes, `run.py c12-prism-min-deviation-01 --to test` must rebuild with audio, so the screen review sees real clip lengths.
- **`s05_ok` sounds slow.**
  - The voice step flagged it "speed far off": 1.6 words/s, against about 2.3 for the other clips, after 2 takes.
  - Listen to it once and re-record it if it drags.

Content verdict: FIX

1. **s06: the student must do the substitution, not only 90 − 60.** This changes the board only; no clip changes.
   - Replace the item at 1.5 with `{"at": 1.5, "type": "write", "text": "i = e = 45°,  A = 60°", "color": "blue", "eq": true}`. That is what Sir says in sentence 1.
   - Change the `"ans"` item to `{"at": "ans", "type": "write", "text": "δ = 45° + 45° − 60°", "color": "blue", "eq": true}`.
   - Add `{"at": "ok:1.3", "type": "write", "text": "δ = 30°", "color": "green", "eq": true}`, which lands on "…to 30 degree".
   - The student now substitutes into "δ = i + e − A" (written just above at the s05 answer) and computes. The 90° and 150° tiles and their nudges become real mistakes again.
2. **s04: make the slip believable and stop echoing c10 s07.** Re-voice `s04` and `s04_ok`. Sir has just named, defined and written "deviation", so let him show the answer many students write, instead of "forgetting" it himself.
   - `say[2]`:
     - hi: "Exam me kai bachche is line ke baad pen rok dete hain, aur likh dete hain: answer, 45 degree."
     - dev: "एग्ज़ाम में कई बच्चे इस लाइन के बाद पेन रोक देते हैं, और लिख देते हैं, आंसर, फ़ोर्टी फ़ाइव डिग्री।"
     - en: "In the exam, many students stop their pen after this line and write: answer, 45 degrees."
   - Move the `fake` line "Answer: 45°" from 2.6 to 2.8.
   - `say[3]`:
     - hi: "Tum question se mila ke batao, kya yahi poocha tha?"
     - dev: "तुम क्वेश्चन से मिला के बताओ, क्या यही पूछा था?"
     - en: "Check it against the question and tell me: is this what was asked?"
   - Correct option, praise `say[3]`: replace "Bahut bachche yahin ruk jaate hain, aur yahin marks kat-te hain." with:
     - hi: "Jo 45 likh ke ruk gaya, uske yahin marks kat gaye."
     - dev: "जो फ़ोर्टी फ़ाइव लिख के रुक गया, उसके यहीं मार्क्स कट गए।"
     - en: "Whoever wrote 45 and stopped lost marks right here."
   - Keep the prompt, the options, the nudges, the strike and the red line as they are.
3. **s08 and `end.title`: break the shared exam-scene template.** Re-voice `s08`.
   - Keep the sheet at 0 and the `sheetrow` items at 1.4, 2.3 and 3.4. New `say`:
     - **0:**
       - hi: "Ab ise exam ki copy me utaarte hain: bas teen lines."
       - dev: "अब इसे एग्ज़ाम की कॉपी में उतारते हैं, बस तीन लाइन्स।"
       - en: "Now let's put this on the exam paper: just three lines."
     - **1:**
       - hi: "Pehli line: i aur e equal hain, yaani minimum deviation."
       - dev: "पहली लाइन, आई और ई इक्वल हैं, यानी मिनिमम डेविएशन।"
       - en: "First line: i and e are equal, so this is minimum deviation."
     - **2:**
       - hi: "Doosri line: i ki value, 45 degree."
       - dev: "दूसरी लाइन, आई की वैल्यू, फ़ोर्टी फ़ाइव डिग्री।"
       - en: "Second line: the value of i, 45 degrees."
     - **3:**
       - hi: "Teesri line par formula, values, aur answer: 30 degree."
       - dev: "तीसरी लाइन पर फ़ॉर्मूला, वैल्यूज़, और आंसर, थर्टी डिग्री।"
       - en: "On the third line: the formula, the values and the answer, 30 degrees."
   - Change `end.title` from "You solved this yourself!" to "You spotted the one word!". It pays off the hook and no longer matches c10.
   - After fixes 1 to 3, run `validate.py` and `compare.py`, export `script.md`, and run `run.py c12-prism-min-deviation-01 --to test`. That re-voices the three changed clips and rebuilds the page with audio.
