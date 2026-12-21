## Content review

Reviewer: content-reviewer (fresh agent, did not write this lesson). Date: 2026-12-14.

**Inputs.** `lesson.json`, `script.md`, `validate.json`, `compare.json`, the rules in `pipeline/rules/`, and the question in `input/example-batch.md` (official answer: R = 2 Ω, I = 3 A; source: **Practice**). Missing: `question.json`, `analysis.md` and `plan.md`. This example was hand-made, so the lesson was judged without the analyst's trap list or the planner's reasons for each ask. `variety.md` is absent, and `compare.json` has no peers, because this is the only Electricity lesson.

**Independent solution (Python, `fractions`).**
- 1/R = 1/4 + 1/6 + 1/12 = 3/12 + 2/12 + 1/12 = 6/12 = 1/2, so R = 2 Ω. I = V/R = 6/2 = 3 A.
- Branch currents: 6/4 = 1.5 A, 6/6 = 1 A, 6/12 = 0.5 A. Sum = 3 A ✓. R = 2 Ω < 4 Ω (the smallest resistor) ✓. Sheet marks ½ + 1 + ½ + 1 = 3 ✓.
- Distractor values: 6/36 = (3+2+1)/(12+12+12) ✓. 1/22 = 1/(4+6+12) ✓. 12 A = V×R, and it is also V ÷ (unflipped ½ Ω) ✓. 1/3 A = R/V ✓. 12 Ω = the LCM ✓.
- Every number in `hi`, `dev` (spelled numbers) and `en` matches the board. The figure labels (6 V; 4, 6, 12 Ω; 1.5, 1, 0.5 A; I = 3 A) agree with these values.
- The battery's long plate (+) is on top, current leaves it to the right, and the branch arrows point down: the current direction is correct.
- No Devanagari in any on-screen field (checked every non-`dev` string). All board lines are ≤ 44 characters. 83% of timed items land mid-sentence.

### Blocking: physics
- ✓ The final answer is correct (R = 2 Ω, I = 3 A) and matches the official answer.
- ✓ Every number, unit and sign on the board and in the voice is correct.
- ✗ **Wrong options and their feedback.**
  - **s04**, option 6 Ω: the nudge "Sabse kam resistance wali branch dhoondo" tells the student the rule that gives the answer, and "6 ohm beech wala hai" names no mistake. (Fix 3.)
  - **s06**, tile 1/22: not a real mistake at this point. The board already shows "= 3/12 + 2/12 + 1/12", and nobody gets 1/22 from that line. (Fix 4.)
  - **s07**, right option "No, flip it: R = 2 Ω": the reason is built into the option, so it gives itself away (lesson-rules §3: "No option may give itself away by its wording"). (Fix 2.)
  - **s08**, options 12 A and 1/3 A: with "I = {V/R}" and "V = 6 V, R = 2 Ω" written just above, these are not mistakes a student would make. The ask is reduced to 6 ÷ 2. (Fix 5.)
- ✓ The figure is physically right and agrees with the numbers.
- ✓ Both parts are covered and both appear in the exam sheet. Minor: the sheet rows are not labelled (a) and (b). (Fix 10.)

### Blocking: the student's experience
- ✓ No ask has its answer on the board or figure before it is asked. Equal current arrows before s04, and no R = 2 Ω before s07.
- ✓ Sir sets up each ask, and s07 and s08 open with a bridge. The s07 "check Sir's answer" device fits the flip trap.
- ✗ **The student does the formula and calculation steps** (lesson-rules §3: "When a formula or calculation appears, give the student that step").
  - **s05**: Sir states the parallel formula, substitutes, *and* does the LCM conversion. The s06 tile is then only 3 + 2 + 1.
  - **s08**: Sir says and writes I = V/R and reads out V and R, so the s08 ask is only 6/2.
  - Of the four exam-sheet rows, only the flip (row 2) is really the student's work. (Fixes 4 and 5.)
- ✓ Nothing on screen is in Devanagari.
- n/a Readability at 390×844 and 360×640: screen reviewer. Note: `test/` holds only `390x844` and `390x844-wrong`, with no 360×640 or 1280×720 run.
- n/a Nothing jumps or vanishes: screen reviewer. The figure state carries across sections (FIGSTATE), so the resistors stay visible for the s04 pick.
- n/a All three test runs finish: screen reviewer. The two runs present both finished with no errors.
- ✗ **No invented exam year or source.**
  - The input says `source: Practice`, but the lesson's `source.label` is "Sample · CBSE Class 10 pattern". It shows as the chip on the question card.
  - This adds a board that the input never gave. lesson-rules §1 says "Never invent an exam year, board or paper. If the source is unknown, the lesson is 'Practice question'."
  - The hook title also lacks "Practice" (§5.1). (Fix 1.)

### Important: quality
- ✗ **Board written as Sir says it.** The praise timings in s07 and s08 are one sentence early. `lesson.json` split "Sahi pakda! Hamne…" and "Bahut badhiya! 6 by 2…" into separate sentences (as the schema requires), but the `ok:` offsets were not moved. `_make_example_c10.py` still has the old combined sentences and timings.
  - **s07**: the red line "we found 1/R, not R: flip it!" appears during "Sahi pakda!", and "R = 2 Ω" appears during "Hamne 1 by R nikala tha". The line "check: 2 Ω is less than the smallest (4 Ω) ✓" is **never said** by Sir. (Fix 6.)
  - **s08**: i2 and i3 and the line "check: 1.5 + 1 + 0.5 = 3 A ✓" appear during "6 by 2, yaani 3 ampere", before Sir starts the check. (Fix 7.)
  - **s03**: the board says "the current splits between the branches", but Sir says the current is *different* in each branch. (Fix 11.)
- ✓ Sir's Hinglish sounds like a teacher overall. Minor: "parallel me jude hain" (s02, s03), where a Hinglish physics teacher says "connected hain", and s02 sentence 1 repeats what s03 then teaches. (Fix 13.)
- ✓ Each ask is the last sentence of a short scene, prompts are one line, and options are short. "No, flip it: R = 2 Ω" is 20 characters; Fix 2 shortens it.
- ✓ Praise is a word plus the reason, and every wrong nudge ends "phir socho".
- ✓ Ask kinds vary (pick, tiles, mcq, mcq; mcq twice in a row is allowed), and there are 4 asks. Correct positions are middle, middle, last. Fix 4 makes the tiles answer first.
- ✗ **Bridging.** s09 opens "Exam me aise likho." with no "To… / Ab…" and no link to the finished part (b). (Fix 9.)
- ✓ The trap is told in context, in red, once (s07). Minor accuracy issue: the hook and intro say marks are lost "at the very last step". The flip is the last step of part (a), not of the question, which ends with I. (Fix 8.)
- ✓ The exam sheet shows the marking steps in order. The player adds the sample-split notice automatically.
- ✓ Length: 272 s of voice (4.5 min) for 3 marks.

### Important: variety (same chapter)
- ✓ `compare.json` has no errors or warnings. There are no Electricity peers yet.
- n/a The hook, opening, closing and real-life connection cannot be compared with chapter peers, because there are none. Note for future Electricity lessons, since this is the reference example writers copy:
  - The opening is the exact example sentence from lesson-rules §1.
  - The close "Dekha? Ye question tumne khud solve kiya." is identical to the c12 example and the coach template.
  - There is no real-life connection (optional). House wiring in parallel (each appliance gets the full 220 V) is the natural one here.
- ✓ The explanation device fits this question: "check Sir's answer" for the flip trap, plus a what-if pick for the current split.

Content verdict: FIX

1. **Source (Blocking): top level.**
   - Set `"source": {"label": "Practice question"}`.
   - Set `"hook": {"title": "Practice · Class 10 · Electricity · 3 marks", …}`.
   - Make the same change in `pipeline/scripts/_make_example_c10.py` line 22, so a re-run does not bring the label back.
2. **s07, option `flip` (Blocking).** Change `"t": "No, flip it: R = 2 Ω"` to `"t": "No, R = 2 Ω"`.
3. **s04, option `b2` (6 Ω) feedback (Blocking).** Replace both sentences with:
   - hi "6 ohm na sabse kam hai, na sabse zyada." / dev "सिक्स ओम ना सबसे कम है, ना सबसे ज़्यादा।" / en "6 ohm is neither the least nor the most."
   - hi "Voltage teeno par same hai, to current sirf resistance se decide hoga, phir socho." / dev "वोल्टेज तीनों पर सेम है, तो करंट सिर्फ़ रेज़िस्टेंस से डिसाइड होगा, फिर सोचो।" / en "The voltage is the same on all three, so only the resistance decides the current; think again."
4. **s05 and s06: the student does the fraction addition (Blocking).**
   - **s05**:
     - Replace sentence 3 with hi "Ab bas in teeno fractions ko add karna hai." / dev "अब बस इन तीनों फ़्रैक्शन्स को ऐड करना है।" / en "Now we just have to add these three fractions."
     - Delete the board item `{"at": 3.4, "write": "= {3/12} + {2/12} + {1/12}"}`.
   - **s06 options**, in this order (correct first, for position variety):
     - **`half`** "1/2" (ok), praise:
       - hi "Bilkul!" (keep as is)
       - hi "LCM 12 lo, to 3 by 12, plus 2 by 12, plus 1 by 12, yaani 6 by 12, jo 1 by 2 hai." / dev "एल सी एम ट्वेल्व लो, तो थ्री बाय ट्वेल्व, प्लस टू बाय ट्वेल्व, प्लस वन बाय ट्वेल्व, यानी सिक्स बाय ट्वेल्व, जो वन बाय टू है।" / en "With LCM 12: 3/12 plus 2/12 plus 1/12 is 6/12, which is 1/2."
     - **`num`** "3/22":
       - hi "Ye to numerators aur denominators alag-alag add kar diye." / dev "ये तो न्यूमरेटर्स और डिनॉमिनेटर्स अलग-अलग ऐड कर दिए।" / en "That adds the numerators and the denominators separately."
       - hi "Fractions add karne se pehle denominator same karna padta hai, phir socho." / dev "फ़्रैक्शन्स ऐड करने से पहले, डिनॉमिनेटर सेम करना पड़ता है, फिर सोचो।" / en "Before adding fractions, the denominators must be made the same; think again."
     - **`direct`** "1/22": keep its feedback (adding 4 + 6 + 12 is now a real mistake at this step).
     - Delete option `sum` "6/36".
   - **s06 board**: replace the `ans` item with two items:
     - `{"at": "ok:1.3", "type": "write", "text": "= {3/12} + {2/12} + {1/12}", "color": "blue", "eq": true}`
     - `{"at": "ok:1.85", "type": "write", "id": "half", "text": "{1/R} = {6/12} = {1/2}", "color": "blue", "eq": true}`
5. **s08: the student recalls Ohm's law (Blocking).**
   - Replace the say list with:
     - (0) keep "Ab part (b), total current."
     - (1) hi "Battery ke liye teeno resistors milkar ek single 2 ohm resistor jaise hain, jis par poore 6 volt hain." / dev "बैटरी के लिए, तीनों रेज़िस्टर्स मिलकर, एक सिंगल टू ओम रेज़िस्टर जैसे हैं, जिस पर पूरे सिक्स वोल्ट हैं।" / en "For the battery, the three resistors together act like a single 2 ohm resistor with the full 6 volts across it."
     - (2) hi "Is par Ohm's law lagao, to total current kitna aayega?" / dev "इस पर ओम्स लॉ लगाओ, तो टोटल करंट कितना आएगा?" / en "Apply Ohm's law to it: what will the total current be?"
   - Board:
     - Delete the `"I = {V/R}"` item.
     - Move `"V = 6 V,  R = 2 Ω"` to `"at": 1.8`.
     - Change the `ans` write to `"I = {V/R} = {6/2} = 3 A"`.
   - Option `mul` (12 A): replace its second sentence with hi "Ohm's law V = I R hai; ise I ke liye rearrange karo, phir socho." / dev "ओम्स लॉ वी बराबर आई आर है, इसे आई के लिए रीअरेंज करो, फिर सोचो।" / en "Ohm's law is V = IR; rearrange it for I, then think again."
   - Option `inv` (1/3 A): replace its second sentence with hi "V = I R ko I ke liye dhyan se rearrange karo, phir socho." / dev "वी बराबर आई आर को, आई के लिए ध्यान से रीअरेंज करो, फिर सोचो।" / en "Rearrange V = IR for I carefully, then think again."
6. **s07 praise: timing, and say the check.**
   - Replace the praise with 4 sentences:
     - (0) "Sahi pakda!"
     - (1) hi "Hamne 1 by R nikala tha, R nahi, isliye ise flip karo: R = 2 ohm." / dev "हमने वन बाय आर निकाला था, आर नहीं, इसलिए इसे फ़्लिप करो, आर बराबर टू ओम।" / en "We found 1/R, not R, so flip it: R = 2 ohm."
     - (2) keep "Bahut bachche yahin ruk jaate hain, aur marks kat jaate hain."
     - (3) hi "Check bhi ho gaya: parallel me R smallest resistor, 4 ohm, se bhi kam hona chahiye, aur 2 ohm kam hai." / dev "चेक भी हो गया, पैरेलल में आर, स्मॉलेस्ट रेज़िस्टर, फ़ोर ओम, से भी कम होना चाहिए, और टू ओम कम है।" / en "And it checks out: in parallel R must be less than the smallest resistor, 4 ohm, and 2 ohm is."
   - Retime the board: red line `ok:1.3`, "R = 2 Ω" `ok:1.8`, check line `ok:3.5`.
   - Also change the colour of `"R = {1/2} Ω"` (id `wrong`) from navy to **blue**. Navy is for the question and figure only (lesson-rules §2).
7. **s08 praise timing.** Show `["i2","i3"]` at `ok:2.3` and the line "check: 1.5 + 1 + 0.5 = 3 A ✓" at `ok:2.6`.
8. **Hook and intro accuracy.**
   - `hook.text` becomes "One forgotten step in part (a) can cost marks in both parts. Try it yourself first!"
   - Intro sentence 1 becomes hi "Dekhne me easy lagta hai, par part (a) ke last step par bahut bachchon ke marks kat jaate hain." / dev "देखने में ईज़ी लगता है, पर पार्ट ए के लास्ट स्टेप पर, बहुत बच्चों के मार्क्स कट जाते हैं।" / en "It looks easy, but many students lose marks at the last step of part (a)."
9. **s09 bridge.** Sentence 0 becomes hi "To dono parts ho gaye, ab exam me aise likho." / dev "तो दोनों पार्ट्स हो गए, अब एग्ज़ाम में ऐसे लिखो।" / en "So both parts are done; now write it like this in the exam."
10. **s09 exam sheet: label the parts.**
    - Row 2 becomes `"(a) R = 2 Ω"`.
    - Row 3 becomes `"(b) I = {V/R} = {6/2} = 3 A"`.
11. **s03 board line.** At 2.6, write `"but the current is different in each branch"` (43 characters) in place of "the current splits between the branches".
12. **Keep the generator in step.** `_make_example_c10.py` still has the combined praise sentences and the old timings. Apply fixes 1–11 there as well, or stop treating it as the source, so a re-run does not overwrite the fixed `lesson.json`.
13. **Language polish (low priority).**
    - s02 sentence 1 becomes hi "Ye teeno parallel me connected hain." / dev "ये तीनों पैरेलल में कनेक्टेड हैं।" / en "All three are connected in parallel." (Keep the underline at 1.2.)
    - s03 sentence 1: change "jude hain" to "connected hain" (dev "जुड़े हैं" becomes "कनेक्टेड हैं").
