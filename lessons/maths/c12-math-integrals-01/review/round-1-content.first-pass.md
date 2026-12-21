# Content review · round 1 · c12-math-integrals-01

Reviewer: content-reviewer (fresh agent; did not write the lesson). Round 1, so there are no earlier fixes to check.
Read: review-checklist, lesson-rules, exam-first, formats, variety, `subjects/maths/guide.md` (§1, §2, §3, §7), question.json, analysis.md, plan.md (with its "Needs" section), lesson.json, script.md, validate.json, compare.json, lessons/VARIETY.md, all three test reports and every contact sheet.

## 1. Re-solve (Python)

- I = ∫_{2}^{8} √(10−x)/(√x+√(10−x)) dx by Simpson's rule = **3.0**. The mirror integral ∫ f(10−x) dx = 3.0.
- f(x) + f(10−x) = 1.0 at x = 2, 2.7, 4, 5, 6.3, 8, so 2I = ∫_{2}^{8} 1 dx = 6 and I = 3. The Assertion is true.
- R is NCERT P_3, so it is true. A is obtained by using R, so R explains A. **Answer : (A)**, which matches the teachers' model answer.
- Distractors: replacing x by 8−x gives 3.742 and the two integrands no longer add to 1 (1.104 at x = 3), a real mistake. With 6−x the root is undefined for x > 6; this is still a real "b−a" slip. f(2) = 2/3 and f(8) = 1/3, which is mistake 5, the one the option (C) nudge names.
- Every number on the board, in the voice and in the options is correct: 2+8 = 10, 8−2 = 6, 2I = 6, I = 3.

## 2. Checklist

### Blocking: correctness
- ✓ The final answer is correct and matches the model answer (A).
- ✓ Every number and sign on the board and in the voice is correct. There are no units (this is a pure value).
- ✓ Each wrong option is a real mistake, and each nudge names it without giving the letter: D for 6 vs 2I, C for integrals vs integrands, B for "only a formula".
- n/a Figures (none).
- ✓ A, R, the link and the answer are all on the copy, in the teachers' order and wording (blocks 1–16 = the bank's 13 lines).

### Blocking: the student's experience
- ✗ **No ask has its answer visible.** In **s02, Ask 1** the prompt "Limits 2 and 8: x is replaced by ? − x" sits directly under `Let I = ∫ … √{10−x} …` on the board, and the same `10−x` is on the question card. A student matches "? − x" to the "10−x" printed above and taps 10 without ever forming a+b. That makes it a reading check, not a decision.
  - The plan's "Needs" note shows the writer saw this: `validate.py` refused the tile `10−x` as "already on the board", and the tile was cut to a bare `10` to get past the check. The giveaway is still there.
  - → Fix 1.
- ✓ Sir explains before each ask: the method is named, then eq. (1) (s02); the property is the reason, the lines are added, then 6 (s04).
- ✗ **The student does the deciding steps.** The one real insight of the working is that the two fractions add up to 1, because the numerators add to the common denominator. Sir says it himself in **s04** sentence 2, and the board goes straight to 2I = ∫ 1 dx. Once Ask 1 is a giveaway, the only real decision the student makes is the final letter. → Fix 1, which moves the ask onto this step.
- ✓ No Devanagari on screen.
- ✓ Readable at 390×844 and 360×640, with nothing cut off for content. One note for the screen-reviewer: the "Earlier boards · 2" pill sits over "Adding (1) and (2)," in 360×640 frame 21 and over the clipped top line in 390×844 frame 14. This is a player glide frame, not content.
- ✓ Nothing jumps or vanishes, and sizes are stable (sizeChanges: [] in all runs).
- ✓ All three test runs finished with no errors, overflow or hidden items.
- ✓ No invented source: "Competency-based question · teachers' bank".

### Important: quality
- ✓ What Sir says is written as he says it. All 16 blocks land on the word: for example "Let I…" on "Is integral ko I bolo", "= 6" on "yaani 6", "Answer : (A)" on "Answer A". The board is never empty for long.
  - Exception: s04's spoken reason (the numerators add to the denominator) is not on the copy. That is acceptable because the teachers' copy has no such line, and Fix 1 makes it the student's ask instead.
- ✗ **Hinglish sounds like a teacher.** Mostly natural, but three places need work:
  - **s03 s2:** "Bracket me reason likho: Reason wali property." "reason / Reason" twice sounds circular when heard. "likho" tells the student to write while Sir is writing.
  - **s04 s2:** "numerators add hokar wahi denominator, to 2 I equal to…" has no verb and sounds clipped. Fix 1 replaces this sentence.
  - **s05 s1:** "To ab copy poori karo" is an order to the student while Sir writes.
  - → Fix 2.
- ✓ Each ask is the last sentence of its scene; prompts and options are short.
- ✓ Praise is a word plus the reason ("Sahi pakda!", "Shabaash!"), and every wrong nudge ends "phir socho". The bet's `sure_say` names no mistake.
- ✓ Asks vary (tiles, then mcq + bet), with the correct option in positions 2 and 1. 2 asks is right for 1 mark (profile: 1–2).
- ✓ Bridging: s03 "Ab simplify karo" (next step); s05 "To ab copy poori…" (next step / bank).
- ✓ The trap is told in context, once:
  - In s01, "limits 2 se 8 hain, zero se nahi", with the limits highlighted.
  - The 2I-vs-I trap is left unsaid at the ask and confirmed at ⇒ I = 3 and in the end card.
  - There is no red line, because the copy is the teachers' and none of its lines is false. Accepted.
- ✓ Exam copy: copy-on-board, with the 1 mark on "Answer : (A)" as the guide's AR model requires. The other parts of the guide's AR model are also there: the "(∵ …)" small line, the Reason `point`, the green verdicts and the option's full sentence.
- ✓ Length: main path 250 words ≈ 108.7 s, inside the 40–110 s limit for 1 mark. **Fix 1 must keep the main path ≤ 253 words.**

### Important: variety
- ✓ compare.json has 0 errors and 0 warnings. This is the only Integrals lesson.
- ✓ The style and device labels are accurate: examiner / recap-trap, and confidence-bet is a real bet.
  - After Fix 1, the new ask's device becomes `compute`, a staple.
  - The bet stays the signature. The library has 4 bets in 14 lessons, within the 1-in-3 budget.
- ✓ The hook (examiner: "one letter"), the closing (recap of a+b and halving 2I) and the opening differ from the other Maths lessons (determinants: speed / real-life-link; vectors: real-life / what-if-challenge).
- ✓ The bet is chosen for this question: one letter, 1 or 0, and half-remembered "both true but not the reason" habits.

### Maths reviewer's list (guide §7)
- ✓ 1: no `+ C`, because every integral is definite.
- ✓ 2: every ∫ has its dx, and the limits stay 2 to 8 under P_3 (no substitution).
- ✓ 12: exact values.
- ✓ 13: AR keeps the teachers' order and ends with the full sentence, then "Answer : (A)".
- ✓ 14: one operation per line.
- n/a: 3–11.

## 3. Fixes

Content verdict: FIX

1. **[Blocking] s02 / s04: replace the give-away Ask 1 with an ask on the step that decides the working.**
   - **s02:** remove the ask. Sir makes the replacement himself and names the 8−x trap. Make the third sentence: "Limits 2 se 8 hain, to x ko a plus b minus x, yaani 10 minus x banao; 8 minus x nahi." Write block 3 (`I = ∫_{2}^{8} {√{10−(10−x)}/…} dx`) at about 2.6, on "10 minus x banao". Drop the old tile options, hint and praise.
   - **s04:** split the scene in two.
     - **s04 (ask):** "To ab equation 1 aur 2 add karo." Block 6 is written at 0.3. Next: "Dono fractions ka denominator same hai, √x plus √(10−x)." The last sentence is the ask: "Ab batao, dono fractions add karke kya bante hain?"
     - **Ask:** tiles if validate accepts the bare tile `1`, otherwise mcq. Device `compute`. Prompt: "(1) + (2): the two fractions add up to ?"
     - **Options, with ✓ not first:**
       - `{1/2}`: denominators added too. Nudge: "Denominator same ho to sirf numerators add hote hain, phir socho."
       - **✓ `1`**. Praise: "Bilkul! Numerators add karo to wahi denominator ban jaata hai, isliye 1." Avoid "Sahi pakda!" and "Shabaash!" (both already at ×4 in the library, and "Shabaash!" is used in this lesson's Ask 2).
       - `2`: each fraction taken as 1. Nudge: "Har fraction 1 se chhota hai, phir socho."
     - Block 7, `2I = ∫_{2}^{8} 1 dx`, is written at `"ans"`.
     - Numbers checked: f + g = 1 and (num)/(2·den) = 1/2 at six points.
     - **s04b (new scene, bridge "next step"):** "To ab limits lagao: 8 minus 2, yaani 6." Then blocks 8 and 9 at the words. Then the current last sentence and the bet mcq, unchanged.
   - **Word budget:**
     - Removed: s02 ask sentence (6), Ask-1 praise (17), the old s04 s2 (21).
     - Added: about 18 + 10 + 11 + 7.
     - Keep the main path ≤ 253 words. Trim s01 s3 if needed: "Dhyan do, limits 2 se 8 hain" is enough once s02 names 8−x.
   - **After the fix:**
     - Remember point 1 stays true.
     - Update `ask.device`, the plan's marks table (the student now does the sum-to-1 decision and the letter; Sir does a+b, with the reason spoken) and `remember_at` if the end changes.
     - Rerun validate, compare, build and the three tests.
2. **[Important] Wording: Sir writes, he does not order the student to write.**
   - s03 s2: replace "Bracket me reason likho: Reason wali property." with "Neeche bracket me likhte hain kyun: wahi property jo Reason me hai." Keep block 5 on "kyun" (about 1.45).
   - s05 s1: replace "To ab copy poori karo:" with "To ab copy poori karte hain:", and shift block 12's `at` so it still lands on "Reason ek standard property".
   - Update `dev` and `en` to match.

## Changes made (round 1)

1. Fix 1: s02 has no ask; Sir makes the replacement himself ("Limits 2 se 8 hain, to x ko 10 minus x banao, 8 minus x nahi.") and block 3 is written at 2.55. The old s04 is split: s04 adds (1) and (2), names the common denominator and asks "(1) + (2): the two fractions add up to ?" as tiles `½`, ✓`1`, `2` (device `compute`, praise "Bilkul! …", nudges for adding denominators and for "each fraction is 1"); `2I = ∫ 1 dx` is written at "ans". New s05 "Put in the limits" ("To ab limits lagao: 8 minus 2, yaani 6.") then the bet, unchanged; the old s05 is now s06.
2. Fix 2: s03 s2 is "Neeche bracket me likhte hain kyun: wahi property jo Reason me hai." (block 5 at 1.4); s06 s1 is "To ab copy poori karte hain: …". dev and en updated.
3. Length: main path cut to 248 words (s01 sentence 3 dropped, the `lim` mark moved to s01 · 0.5; end sentence 1 shortened to "Yaad rakho: a plus b minus x, sirf b minus x nahi."). validate: 0 errors, 0 warnings.
4. Word fixes from validate: "chhota" → "small" (dev स्मॉल); "x ki jagah" → "x ko … banao".
5. The ½ tile is the single character `½`: `{1/2}` showed its braces on the tile (plan.md, Needs 1).

Reran: validate PASS (0/0, 18 clips), compare PASS, build, test 390x844 / 360x640 --wrong / 1280x720 all PASS, export_script.
