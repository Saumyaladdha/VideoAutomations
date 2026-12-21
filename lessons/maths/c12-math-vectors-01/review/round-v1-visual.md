# Visual-first review, round v1: c12-math-vectors-01

Reviewer: fresh (did not write the lesson). Rule: `pipeline/rules/visual-first.md`.

## What I checked

- Read: visual-first.md, figure-guide.md, schema.md (ask kinds), subjects/maths/guide.md, question.json, lesson.json, plan.md, review.md, script.md, make_lesson.py, fig_route.py.
- `validate.py`: PASS, 0 errors, 0 warnings, 3.7 min of speech (all clips), 26 clips. Pattern `T A:pick T A:examine T A:cell A:mcq T`.
- `compare.json`: 0 errors, 4 variety warnings: pick in 3 of 3 Mathematics lessons, cell in 2 of 3, device where-on-figure in 2 of 3, where-in-grid in 2 of 3.
- Test sheets: 390x844 (18:26), 360x640-wrong (18:25), 1280x720 (18:27 to 18:28) are all newer than index.html (18:24). All three reports: 0 errors, overflow, hidden or size changes. I looked at every frame of both phone sheets and the 1280 end frame.

### Opening (visual-first sections 1 and 0)
- Good: within the first sentence of s01 the colour picture `route` builds part by part (drone, P, route, Q, station O, flags A and B) while Sir tells the story in two sentences. The question card stays for reading. The two vectors are underlined, the ask is highlighted and 2:1 is circled. Sir does **not** read the question aloud. The first tap comes about 16 s after the intro.
- Problem: the opening game is the same as its subject's other two lessons. All three Mathematics lessons open with a `pick` in s02, and determinants-01 uses the same device (`where-on-figure`, tap a part of the figure). The rule says each lesson of a subject opens with a different kind of game. compare.py also flags pick in 3 of 3 (budget 1 in 2). The tap also has no "surprise" (section 0 step 3). The common wrong guess ("2 comes first, so R is nearer P") is never stated, so the student has nothing to be surprised by.

### Something to see for every idea (section 2)
- Good: the position vectors are blue and orange arrows from the station (s03). The 2 and 1· tags sit on q and p after the examine ask. The formula line makes them glow. The column sums are a grid in the cell ask. The dashed O → R arrow and 3î + 3k̂ appear on the Hence line. The status line "R is nearer Q: Q's vector takes the 2" stays pinned. P/Q colours follow the colour pass, and the brackets are teal, so nothing hints at the examine answer.
- No answer is given away before its ask. Both flags are the same gold. The brackets and R appear only after the pick. w2 and w1 appear only in the examine praise. "9î+0ĵ+9k̂ / 3" is written only after the cell ask, and "3î+3k̂" only after the mcq.

### Hands busy (section 3)
Estimated main-path seconds (366 words over 159 s, about 2.3 words/s), with the gap from each ask to the next:
- intro + s01 + s02 prompt → pick: about 16 s after the intro. OK.
- pick praise 8 s + s03 10 s + s04 7 s → examine: about 26 s. OK.
- **examine praise 13 s + s05 26 s + s06 11 s → cell: about 50 s.** Too long. s05 is 26 s of Sir dictating copy lines (60 words), the only change on the board being the line itself and one glow.
- cell praise 7 s + s07 5 s → mcq: about 13 s. The asks bunch here.
- mcq praise 9 s + s08 13 s + end 23 s.
- 4 asks for 2 marks is the maximum (2 to 4), so the fix is to cut talk, not to add an ask.

### Correctness
- The copy matches question.json `model_answer` word for word in the same order: the Let line, the "(iii) (a)" heading, "Position vector of R, dividing PQ internally in the ratio 2:1,", and the four "=" lines ending "= 3î+3k̂".
- There is one added line, "Hence, R's position vector is 3î+3k̂." The model puts its 2 marks on the last line. The lesson puts 1 on the formula line and 1 on the Hence line. This is the split `subjects/maths/guide.md` §2 prescribes (set-up line and Hence line carry the marks), and rounds 1 and 2 accepted it. The total is still 2. No change.
- Maths re-checked: R = (2q + p)/3 = (9, 0, 9)/3 = (3, 0, 3). fig_route.py asserts it, and it asserts that flag A is the 1:2 point (2, 1, 1). The examine lines are right: line 1 ✓ (r = (mq + np)/(m+n) for R on PQ with PR:RQ = m:n), line 2 ✓, line 3 ✗. The mcq distractors are real slips. The figure is flat and schematic, and only the 2:1 along PQ is to scale, which is true.

### Screens
- 390x844 and 360x640: nothing is cut off or overlapping. The figure is readable: labels at 19 px, vector arrows and caps whole. The cell grid fits once its card opens (360 frame 18 is mid-slide, and frame 19 is whole). The Hence line is visible at 1280. At the phone sizes it sits under the end card in the standard runs, but round 2 confirmed it is seen at rest in s08 in a slow-rate run.
- Tight but not overlapping: on the end screens the figure's answer label "3î + 3k̂" (y = 40) sits about 10 px under the shared "Earlier boards · 2" pill. Not a fix.

### Length, voice, variety
- The main path of about 159 s is within 80 to 165 s for 2 marks. No prop repeats in a row (pick, examine, cell, mcq).
- The Hinglish is natural apart from one sentence (fix 3).
- There is no daily-life analogy (0b). With the time limits I do not ask for one.

## Fixes

1. **s01/s02 (and `hook.text`, `intro[0]`): change the opening game from `pick` to `two`, so it is not the same tap-on-figure opening as determinants-01 and the student meets the common wrong guess.**
   - Keep the figure, its part-by-part build and both gold flags (non-tappable is fine). Place a `students` board item in s02 at about sentence 0.3:
     - Riya: "2:1 — the 2 comes first" / "So R is nearer P: flag A".
     - Kabir: "PR = 2 parts, RQ = 1 part" / "So R is nearer Q: flag B".
   - Ask `{"kind": "two", "device": "who-is-right", "prompt": "Who is right, Riya or Kabir?"}` with options:
     - Riya: nudge "Flag A par PR aur RQ gino: kaunsa part bada hai? Phir socho."
     - Kabir (ok): keep the current praise, "Sahi! B par PR 2 parts hai aur RQ 1 part, isliye R, Q ke zyada paas hai."
     - Optional third option "Both": nudge "Dono ek saath sahi nahi ho sakte, R ek hi point hai, phir socho."
   - Add one surprise line to the praise: "Zyaadatar log Riya jaisa sochte hain: 2 pehle aaya to R P ke paas. Ulta hai!"
   - Keep the swap flagA/flagB → cuts, R and the brackets in the praise.
   - New hook text: "Riya says flag A, Kabir says flag B. Who found checkpoint R?". Change intro[0] to match ("Drone ke route par checkpoint R kahan hai? Riya aur Kabir me jhagda ho gaya hai.").
   - The end clue "flag A yaad karo" still works.
   - This also clears compare.py's "pick in 3 of 3" warning.
2. **s04 praise, s05, s06: cut the 50 s from the examine ask to the cell ask to about 30 s.** No new ask: 4 is already the cap.
   - (a) s04 `ok_say`: drop sentence 2 ("Aman ne 2 ko vector p ke saath laga diya."). The w2/w1 tags and the status line show it. Keep "Wah, sharp examiner!" and "R, Q ke paas hai, isliye 2 vector q ko milta hai, aur 1 vector p ko.", and move the w2/w1 and status-line timings to fit two sentences.
   - (b) s05 sentence 1: "To copy me sahi line likho." The line itself is written at 0.45, so Sir does not read it out.
   - (c) s05 sentence 3: "Ab values rakho, aur neeche 3." The substitution line is still written at that sentence. The 8, −2, 10 values are shown again in the cell grid's 2q⃗ row, so Sir need not dictate them.
   - (d) s06 sentence 1: "Column by column jodo." Keep sentence 2, the question.
   - Re-run validate (check that no scene now has a >10 s still board) and the three test.js runs.
3. **s01 sentence 2 (hi/dev/en): fix the double "ko".**
   - Hinglish: "Checkpoint R ko PQ ko internally 2:1 me baantna hai." becomes "Checkpoint R, PQ ko internally 2:1 me baantega."
   - dev: "चेकपॉइंट आर, पी क्यू को इंटर्नली टू इज़ टू वन में बाँटेगा।"
   - en: "Checkpoint R will divide PQ internally in 2:1."
   - Keep the cue times.

Optional (not needed for PASS): compare.py still warns "cell in 2 of 3 / where-in-grid 2 of 3" (determinants-01 also uses a cell). If the writer can turn the column-sum ask into a different kind without lengthening it, do so. Otherwise leave it.

Visual verdict: FIX
