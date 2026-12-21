## Content review

Reviewer: `content-reviewer`, a fresh agent that did not write this lesson. I read `lesson.json`, `script.md`, `validate.json`, `compare.json`, the first-draft generator `pipeline/scripts/_make_example_c12.py` (read only; never re-run), the player's slider, catch and word-card code, and the other lesson in the batch (`c10-electricity-parallel-01`).

The example was made by hand, so it has **no `question.json`, `analysis.md` or `plan.md`**. That means I could not check an official answer, the marks (2) or the source, and there is no plan to hold the lesson to. I judged it against `pipeline/rules/` alone.

### Re-solve (Python)

- A = 60°, and i = e = ¾ × 60° = 45°. So δ = i + e − A = 45 + 45 − 60 = **30°** ✓.
- **Consistency:** i = e means r₁ = r₂ = A/2 = 30°, so n = sin 45° / sin 30° = √2. The question implies n but does not give it, and δ does not need it. The slider's n = √2 is the right glass.
- **Slider (n = √2):**

  | i | r₁ | e | δ (computed) | lesson |
  |---|---|---|---|---|
  | 30° | 20.70° | 63.59° | 33.59° | 33.6 ✓ |
  | 38° | 25.81° | 52.63° | 30.63° | 30.6 ✓ |
  | 45° | 30.00° | 45.00° | 30.00° | 30.0 ✓ |
  | 55° | 35.40° | 36.07° | 31.07° | 31.1 ✓ |
  | 65° | 39.86° | 29.15° | 34.15° | 34.1 ✓ |

  - A fine scan puts the true minimum at i = 45.0°, δ = 30.0° ✓.
  - Every state emerges: the grazing limit is i = 21.5°, and r₂ stays under the critical angle of 45° ✓.
- **Figure, measured from the SVG paths:**
  - The triangle is equilateral (sides 216.0, 216.0, 216.0) ✓.
  - The drawn i, e and δ per state are 30.1/63.5/33.6, 38.0/52.6/30.6, 45.0/45.0/30.0, 55.0/36.0/31.1 and 65.0/29.2/34.2. They agree with the labels ✓.
  - In st2 the inside ray is horizontal, so parallel to the base ✓.
  - **But** the entry bend point M = (152.0, 125.5) is **10.2 px inside the glass**, not on the left face. The incident ray runs straight 11.8 px (st0) to 24.1 px (st4) into the glass before it bends. The cause is the `+ 6, + 10` offset on `M` in the first-draft generator. The bend is visible in `test/390x844-wrong/12_after-s04.png`.
- **Distractors:**
  - i + e = 90° is a real mistake (forgetting A).
  - A − (i + e) = −30° is not a mistake students make.
  - The real Class 12 confusion is the thin-prism formula δ = (n − 1)A, which would give 24.9° with n = √2.

### Blocking: physics

- ✓ **The final answer, 30°, is correct.** There is no official answer to compare it with (no `question.json`).
- ✓ **Every number on the board, in the voice and on the slider is right.** All of them were recomputed above. Only angles are involved, so no sign convention is needed.
- ✗ **Wrong options and their feedback:**
  - **s06:** "δ = A − (i + e)" is not a real student mistake.
  - **s06:** Together, the nudges "i plus e me se kuch minus hota hai" and "i plus e bada hota hai" give away "i + e − A", the only option left.
  - **s05:** The nudge on "3/4 of the angle" says "Question ke last me kya poocha hai". That points at exactly where the answer sits.
- ✗ **Figures physically right:**
  - (a) The ray refracts 10 px inside the glass, not at the left face (see the re-solve).
  - (b) No normals are drawn, yet "i = 45°" and "e = 45°" are labelled. The labels sit at the ray tails, not on an angle measured from a normal. A Class 12 student must see i and e measured from the normal.
  - (c) The δ label `lbd` is never shown. Sir defines deviation in s03 and nothing on the figure points at it.
- n/a **Multi-part coverage:** the question has one part.

### Blocking: the student's experience

- ✗ **The answer is visible before it is worked out:**
  - (a) **s04:** The goal state's status line reads "smallest deviation: δ = 30.0°" at "i = 45°". That is the final answer, shown three scenes before the student "finds" it, and s07 says so: "slider par sabse kam deviation 30 degree hi tha".
  - It also gives the s05 catch away. The student has just seen δ = 30° at i = 45°, so Sir's "Answer: 45°" is plainly wrong before he asks.
  - (b) **Word card "angle of deviation":** its example reads "Here the ray turns by 30°." The Aa button opens it from the first screen (`app.js` `openWords`).
  - (c) **s05:** Sir writes "i = e ⇒ minimum deviation" and says "minimum deviation" one sentence before he declares 45° the answer. His slip does not sound real.
- ✗ **Sir explains before each ask:** In s06, the formula ask follows a single line ("To ab deviation nikalte hain."). There is no set-up: nothing says the ray bends twice and the deviation is the sum of the two bends.
- ✗ **The student does the calculation:**
  - **s05:** Sir works out i = 45°. That is acceptable, because it is the catch's partial answer.
  - **s07:** Sir also works out **δ = 45° + 45° − 60° = 30°**, the 1-mark row of the exam sheet.
  - The student's asks are a slider (concept), a catch (reading) and an mcq (recalling the formula). The student never computes anything.
  - So the end line "Ye question tumne khud solve kiya" is not true.
- ✓ **No Devanagari on screen.** I checked every field except `dev`.
- n/a **Readability at 390×844 and 360×640:** left to the screen review. Note that `test/` holds only `390x844-wrong`. It ran at 16:22–16:23, before the current `lesson.json` and `index.html` (16:24), and its subtitles still say "barabar". All three sizes must be run again.
- n/a **Nothing jumps:** left to the screen review. On the content side, the slider changes the figure by states ✓.
- n/a **All three test runs reach the end:** left to the screen review. Only 1 of the 3 runs exists.
- ✗ **No invented source:** `source.label` is "Sample · CBSE Class 12 pattern", but no input names a source. `schema.md` and `CLAUDE.md` say "Practice question", and "Sample" reads as "CBSE Sample Paper". The c10 lesson has the same problem.

### Important: quality

- ✓ **Board on the word, mostly:**
  - 18 of 22 timed items (82%) land mid-sentence, and the longest board line is 43 characters.
  - Two gaps:
    - **s03:** Sir says the ray bends towards the base, but nothing is written.
    - **s03:** δ is defined, but it is not marked on the figure.
- ✗ **Hinglish:**
  - **s01:** The subtitle (`hi`) says "teen-chauthai", but the voice (`dev`) says "थ्री फ़ोर्थ". The subtitle does not match the voice, and "teen-chauthai" is textbook Hindi.
  - **s01:** "guzarti hai" should be "pass hoti hai".
  - **s03:** "mud jaati hai" and "mudi" should use "bend" / "turn".
  - **s03:** The subtitle says "apne original direction", but the voice says "अपनी".
  - **s04:** "Neeche slider se i ko increase karo" is a command. Sir asks; he does not give orders (rule §1).
  - **s01:** The opening does not reassure the student (rule §1).
- ✗ **Asks and prompts:**
  - Each ask is the last sentence of its scene ✓.
  - **s05:** The catch prompt "Is 45° what the question asked?" is a yes/no question for an ask where the student taps words.
- ✓ **Praise and nudges:** praise is a word plus a reason; nudges end "phir socho" / "phir dekho". The nudges' content is covered above.
- ✓ **Ask kinds and count:** 3 asks of 3 kinds.
- ✗ **Bridging:**
  - **s05** opens with "Question me bhi…" right after the slider answer, with no "Ab" or "To".
  - **s07** opens "Values rakho" right after the s06 answer, with no bridge.
- ✗ **Slider design (s04):**
  - e is never shown while the student slides. Yet the praise says "Jab i aur e equal hote hain…", so i = e is told, not found.
  - The player ends the ask the moment the goal state is reached (`runtime.js`, `SLIDE`). A student dragging from i = 30° sees only 33.6 → 30.6 → 30.0, then "smallest" appears. They never see δ rise again.
  - With n = √2 kept quiet, the slider also suggests that minimum deviation is always at 45°.
- ✓ **Trap:** told in context, once, in red (s05, "asked: the deviation δ, not i!").
  - **Hook:** The promise "One small word … decides the answer" is never paid off. The lesson never says which word.
- ✓ **Exam sheet:** the marking steps are in order, the split is ½ + ½ + 1 = 2, and the player labels it as a sample.
- ✓ **Length:** 3.2 min of speech, right for 2 marks.

### Important: variety

- ✓ **`compare.json`:** no errors and no warnings. Ask patterns differ: c10 is pick → tiles → mcq → mcq; c12 is slider → catch → mcq.
- ✗ **Hook, opening and closing:** The two lessons are in different chapters, so `compare.py` does not block this. Still, across the batch the two lessons read as one template:
  - Intro line 1 is the same frame: "Ye Class N <chapter> ka question hai, <marks> marks ka."
  - Both hooks end "Try it yourself first!".
  - The end lines 1–2 are identical: "Dekha? / Ye question tumne khud solve kiya."
  - Both lessons' end line 3 starts "Bas yaad rakhna: …".
  - Both use the same source label.
  - Neither has a real-life connection.
- ✓ **Explanation device:** a slider for a δ-versus-i curve and a catch for a reading trap both fit this question.

Content verdict: FIX

1. **The slider gives away the final answer (current s03, s04, s07).** Move the slider after the calculation, as the "ek baar mila ke dekho" independent check, and keep n = √2 and the five states.
   - **"See it" (s03):** Keep the deviation explanation with st0 and the 33.6° status, and show `lbd`.
     - Replace sentence 3 with:
       - hi: "Aur ek special case yaad rakho: jab i aur e equal hon, to deviation sabse kam hota hai, ise minimum deviation kehte hain."
       - en: "And remember one special case: when i and e are equal the deviation is the smallest; this is called minimum deviation."
     - At 3.6, write "i = e ⇒ minimum deviation" (green, sm).
   - **Solve:** s05 catch (fix 6), then s06 mcq (fix 3), then s07 tiles (fix 2).
   - **New section "Check",** placed before "Write in exam", with `{"type":"fig","fig":"prism"}`. Sir says:
     - "Ab ek baar mila ke dekho, kya 30 degree sach me sabse kam deviation hai?"
     - "Jab i 30 degree hai, to deviation 33.6 degree hai." Show st0 with the status "i = 30°: δ = 33.6°" at 1.5.
     - "Aur i ko 65 degree tak increase karo, to bhi deviation 34.1 degree, yaani phir zyada." Swap st0 for st4 with the status "i = 65°: δ = 34.1°" at 2.6.
     - "To beech me kahin sabse kam hoga; slider se dhoondo, kab?"
   - **The slider:**
     - Prompt: "Move i. Where is δ smallest?"
     - State labels, so i = e can be *seen*: "i = 30° · e = 63.6°", "i = 38° · e = 52.6°", "i = 45° · e = 45°", "i = 55° · e = 36.1°", "i = 65° · e = 29.1°".
     - Goal status: "smallest δ = 30.0°: our answer ✓".
     - `ok_say`:
       - "Haan, yahi! Yahan i aur e dono 45 degree hain, aur deviation sabse kam, 30 degree, bilkul hamara answer."
       - "Aur tab andar wali ray base ke parallel chalti hai."
     - Keep the two green lines, but write the first as "smallest δ when i = e: our 30° ✓". Delete s07's "matches the slider" sentence and its line.
   - **Alternative, if the slider must stay first:** use a demo glass with n = sin 50° / sin 30° ≈ 1.532 and say it is a different glass.
     - States: i = 35/42/50/60/70 → e = 70.7/59.2/50.0/41.4/35.3, δ = 45.7/41.2/40.0/41.4/45.3.
     - Relabel `lbi`/`lbe` to 50°.
     - Still show both ends before the slider.
2. **s07: the student works out δ.** Make s07 a **tiles** ask.
   - Say:
     - "To formula mil gaya, ab bas values rakhni hain."
     - "i aur e dono 45 degree, aur A 60 degree."
     - "To deviation kitna aayega?"
   - Board: at 1.5, write "δ = 45° + 45° − 60°"; on `ans`, write "δ = 30°" (green).
   - Prompt: "δ = ?". Tiles: "90°", "30°" ✓, "150°".
     - 90°: "Ye sirf 45 plus 45 hai, A abhi baaki hai. Phir socho."
     - 150°: "Tumne A ko jod diya, par formula me A minus hota hai. Phir socho."
     - ✓ 30°: "Bahut badhiya! 90 me se 60 gaye, to 30 degree, aur unit degree likhna mat bhoolna."
3. **s06: set-up, a real distractor and nudges that do not give the answer.**
   - Say:
     - "To ab deviation nikalna hai, aur question me i aur e equal hain, yaani ye minimum deviation ka case hai."
     - "Ray do baar bend hoti hai: ek baar prism me ghuste waqt, ek baar bahar nikalte waqt."
     - "Dono bends jodo to total deviation milta hai; to i, e aur A se deviation ka relation kya hoga?"
   - Board: at 1.5, write "δ = bend at entry + bend at exit" (blue, sm).
   - Options, with the right one in the middle:
     - "δ = i + e": "Isme prism ka angle A aaya hi nahi. Kya prism ka angle deviation par asar nahi daalega? Phir socho."
     - "δ = i + e − A" ✓: keep the praise.
     - "δ = (n − 1)A", replacing "δ = A − (i + e)": "Ye formula sirf thin prism ke liye hai, jab A bahut chhota ho. Yahan A 60 degree hai, aur n diya bhi nahi. Phir socho."
4. **Figure: edit `figures.prism` in `lesson.json` directly.** Per `CLAUDE.md`, `lesson.json` is the source of truth and `_make_example_c12.py` must never be re-run. Recompute the coordinates with a scratch script, reusing the generator's `refract`/`hit` maths.
   - (a) Put M on the left face, at its midpoint (146.0, 115.55), instead of the generator's offset point (152.0, 125.5). Then recompute every st0–st4 path and the label positions.
   - (b) Add dashed normals (`ln dash thin`) at the entry and exit points of the goal state. Move `lbi`/`lbe` to sit between each ray and its normal.
   - (c) Draw a δ arc where the dashed incident extension meets the backward extension of the emergent ray. With M fixed, this is on x = 200 in st2. Show it as `lbd` in s03 at 2.5 ("wahi angle of deviation hai").
   - (d) Do not re-run the generator for any other fix either: it would overwrite `lesson.json`.
5. **Word cards:**
   - "angle of deviation": change the example to "Here we must find how much the ray turns."
   - "emergence": change "Here e = 45°." to "Here e is equal to i."
6. **s05 catch: make Sir's slip natural and stop pointing at the answer.**
   - Remove the s05 line "i = e ⇒ minimum deviation" and sentence 0. Sentence 0 moves to s06, as in fix 3.
   - New say:
     - "To chalo, pehle i nikalte hain."
     - "i, A ka three-fourth hai, yaani 60 ka three-fourth, 45 degree."
     - "Aur e bhi 45, to answer aa gaya, 45 degree!"
     - "Ruko, ek baar question se mila lo, kya yahi poocha tha?"
   - Prompt: "What does the question ask for?"
   - "3/4 of the angle" nudge: "Isi se to humne 45 degree nikala; ye given hai, poocha nahi. Phir dekho."
   - Praise sentence 2: "Yahi tha wo ek word: deviation. 45 degree to angle of incidence hai, deviation abhi nikalna hai." This pays off the hook.
7. **`source.label`:** change "Sample · CBSE Class 12 pattern" to "Practice question". Do the same in c10.
8. **Wording fixes.** Write `dev` to match each one.
   - **s01 sentence 0:** "Chalo, ise saath me padhte hain; do marks ka hai, aaram se ho jaayega."
   - **s01 sentence 2:** "Ek ray isme se aise pass hoti hai ki angle of incidence aur angle of emergence equal hain."
   - **s01 sentence 3:** "Aur dono, prism ke angle ke three-fourth hain."
   - **s03 sentence 1:** "Ray prism me ghuste waqt bhi bend hoti hai, aur bahar nikalte waqt bhi, aur dono baar base ki taraf." At 1.6, write "the ray bends towards the base, twice" (blue, sm).
   - **s03 sentence 2:** "Apni original direction se ray jitna turn hui, wahi angle of deviation hai."
   - **If any slider set-up keeps "increase karo":** "Chalo, slider se i ko dheere-dheere increase karke dekhte hain."
9. **Variety across the batch:**
   - **Intro sentence 0:** "Do marks ka ye prism question ek line ka lagta hai."
   - **Intro sentence 2:** "Apna answer socho, phir saath me check karte hain."
   - **Hook text:** "One small word in this question decides the answer. Can you spot it?"
   - **End `say`:**
     - "To bas itna tha."
     - "45 degree par mat rukna, question ne deviation poocha tha."
     - "Aur yaad rakhna: i aur e equal hon to minimum deviation, aur δ = i + e − A."
   - **Optional real-life line:** "Lab me prism ka refractive index isi minimum deviation position par naapte hain."
10. **After the fixes:** run `validate.py` and `compare.py`, then run the tests at all three sizes. The current screenshots are older than the current `lesson.json`.
