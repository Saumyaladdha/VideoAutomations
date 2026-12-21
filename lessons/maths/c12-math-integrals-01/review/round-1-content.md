# Content review · round 1 (re-check after the writer's round-1 changes) · c12-math-integrals-01

Reviewer: content-reviewer (fresh agent; did not write the lesson).

There was already a round-1 content review in this file, and the writer had applied its two fixes (see "Changes made (round 1)" in it). That review is kept unchanged in `review/round-1-content.first-pass.md`. This file reviews the lesson as it is now: lesson.json, script.md and the tests from 17:53–17:55.

Read: review-checklist, lesson-rules, exam-first, `subjects/maths/guide.md` (§1–§7) and `profile.json` (1 mark: 40–110 s, 1–2 asks). Also question.json, analysis.md, plan.md, lesson.json, script.md, validate.json, compare.json, lessons/VARIETY.md, the other two Maths lessons, all three `report.json` files and the 390×844 contact sheets.

## 0. Did the earlier fixes land?

- ✓ **Fix 1 (giveaway ask).**
  - s02 no longer has an ask. Sir does the replacement himself ("x ko 10 minus x banao, 8 minus x nahi"). Block 3 is written at 2.55.
  - The new ask in s04 is on the deciding step: the two fractions add up to 1. The tiles are ½, ✓1 and 2, and `2I = ∫_{2}^{8} 1 dx` is written at `"ans"`.
  - s05 does the limits, then the bet. The device is `compute`.
- ✓ **Fix 2 (wording).**
  - s03 now says "Neeche bracket me likhte hain kyun: wahi property jo Reason me hai."
  - s06 now says "To ab copy poori karte hain".
  - dev and en match.
- ✗ **Partly landed.**
  - Fix 1 asked for the plan's marks table to be updated. Sections 1, 2, 4, 5 and 7 of `plan.md` still describe the old Ask 1 (`x → 10−x` tiles, student) and the old five scenes. Only a note was appended. → Fix 3.
  - Fix 1 also suggested "x ko a plus b minus x, yaani 10 minus x". When the length was cut, a+b was dropped, so the lesson never says that 10 is a+b. → Fix 1 below.

## 1. Re-solve (Python)

- I = ∫_{2}^{8} √(10−x)/(√x+√(10−x)) dx by Simpson (n = 200 000) is **3.000000**. The mirror integral ∫ √x/(√(10−x)+√x) dx is also 3.000000.
- f(x) + f(10−x) = 1 exactly at x = 2, 3, 4.5, 5, 7, 8. So 2I = ∫_{2}^{8} 1 dx = 8 − 2 = 6, and I = 3. The Assertion is true.
- R is the NCERT property P_3, so R is true. A is obtained by using R, so R explains A. **Answer : (A)**, the same as the teachers' model answer.
- The s04 tiles:
  - ½ is (num₁+num₂)/(den+den) = 0.5 at x = 3 and x = 5. This is the real "add the denominators too" slip.
  - 2 assumes each fraction is 1. Each fraction is < 1 on [2, 8] (checked at 601 points), so the nudge "har fraction 1 se small hai" is true.
- The 8−x slip Sir names in s02: with 8−x the integrands no longer add to 1 (1.104 at x = 3), so it is a real mistake.
- Every number on the board, in the voice and in the options is correct: 2+8 = 10, 10−(10−x) = x, 8−2 = 6, 2I = 6, I = 3.
- Main path is 248 words ≈ 108 s at 2.3 words/s, inside the 1-mark limit of 110 s (253 words).

## 2. Checklist

### Blocking: correctness
- ✓ The final answer is correct and matches the model answer (A).
- ✓ Every number and sign on the board and in the voice is correct. There are no units (this is a pure value).
- ✓ Each wrong option is a real mistake, and its nudge names that mistake without giving the answer:
  - s04: ½ (denominators added), 2 (each fraction taken as 1);
  - s05: B ("R is only a formula"), C (f(x) vs the integrals), D (6 is 2I, not I).
- n/a Figures (none).
- ✓ Every line of the teachers' copy is on the board in their order and wording. That is all 13 lines, as 16 blocks, ending "Answer : (A)" [1].

### Blocking: the student's experience
- ✓ **No ask has its answer visible.**
  - s04: the board shows (1), (2) and "Adding (1) and (2)," only. `2I = ∫ 1 dx` comes at `"ans"` (390×844 frames 06–08).
  - s05: the board stops at "= 6". `⇒ I = 3` comes at `"ans"` (frames 11–12).
- ✓ Sir explains before each ask.
  - s04: Sir names the common denominator, then asks.
  - s05: Sir writes the limits line, then asks.
  - Both asks are set up, and they are not back to back (s05 opens with a bridge and two board lines).
- ✓ **The student does the deciding steps.** The student decides that the sum is 1, which is the insight of the working, and gives the final letter, which is the only mark. Sir does the routine lines.
- ✓ No Devanagari on screen. Board, tiles, options and cards are English.
- ✓ The 390×844 contact sheets are readable, with nothing cut off. The tiles are ½ / 1 / 2, and the bet options are short.
- ✓ Nothing jumps or vanishes: `sizeChanges` is [] in all three runs.
- ✓ All three runs (`390x844`, `360x640-wrong`, `1280x720`) finished with no errors, overflow or hidden items.
- ✓ No invented source: "Competency-based question · teachers' bank".

### Important: quality
- ✓ **Written as said.**
  - The `lim` / `val` / `prop` marks land on "2 se 8 tak", "equal to 3" and "a plus b minus x".
  - "Let I…" lands on "I bolo", block 3 on "10 minus x banao", "= 8−2" / "= 6" on "8 minus 2, yaani 6", and "Answer : (A)" on "Answer A".
  - No scene talks over an empty board.
- ✗ **The reason for 10 is not said (guide §1: "kyunki a plus b is 10").**
  - In **s02** sentence 3, Sir jumps from "Limits 2 se 8 hain" to "10 minus x" and never says that 10 = a + b = 2 + 8.
  - In s01 the student hears "a plus b minus x", and in the end and Remember point 1 they hear "a plus b minus x, sirf b minus x nahi". In between, the lesson never links the 10 to a + b.
  - The one step that remember point 1 is about is told without its reason. → Fix 1.
- ✗ **Hinglish sounds like a teacher.** Mostly natural. Two small things are left, the same kind of issue as the earlier Fix 2:
  - **s03 s1:** "Ab simplify karo" is an order to the student, but Sir is the one who simplifies and writes block 4.
  - **s04 hint:** "Dono numerators jodo" uses Hindi "jodo" where Sir says "add" everywhere else in the lesson.
  - → Fix 2.
- ✓ Each ask is the last sentence of its scene. The prompts are one line ("(1) + (2): the two fractions add up to ?", "Which option gets the 1 mark?").
- ✓ Praise is a word plus the reason ("Bilkul! Numerators add karo to wahi denominator…", "Shabaash! 2 I equal to 6…"). Every nudge ends "phir socho". The bet's `sure_say` names no mistake.
- ✓ The two asks are tiles, then mcq + bet. The correct options are in positions 2 and 1. Two asks fits the Maths 1-mark profile (1–2).
- ✓ **Bridging:**
  - s03 opens with "Ab simplify…" (next step);
  - s05 with "To ab limits lagao" (next step);
  - s06 with "To ab copy poori karte hain" (bank).
- ✓ **The trap is told in context, once.**
  - The 8−x trap is said in s02 as x is replaced.
  - The 2I-vs-I trap is tested at the bet (D) and confirmed at ⇒ I = 3 and in the end.
  - There is no red line, because the copy is the teachers' and none of its lines is false. Accepted, as in the first pass.
- ✓ Exam copy: copy-on-board, with the 1 mark on "Answer : (A)" as the guide's AR model requires. The other parts of that model are also there: the `(∵ …)` small line, the Reason `point`, the green verdicts and the option's full sentence.
- ✓ Length: 248 words ≈ 108 s, inside 40–110 s.

### Important: variety
- ✓ `compare.json`: 0 errors, 0 warnings. This is the only Integrals lesson.
- ✓ The style and device labels are accurate:
  - `compute` (tiles) really is a calculation decision;
  - `confidence-bet` is a real bet;
  - hook `examiner` and ending `recap-trap` are what the lesson does.
- ✓ The bet fits this question: one letter scores 1 or 0, and "both true but not the reason" is a half-remembered habit. Bets are 6 of 25 in the library, inside the 1-in-3 budget.
- ✓ The hook, opening, ending and closing differ from the other Maths lessons:
  - determinants: speed / real-life-link, "Ye question long dikhta hai…";
  - vectors: real-life / what-if-challenge, the drone.
- ✓ The other lessons' ask sequences differ: determinants mcq · tiles · pick · mcq, and vectors examine · mcq.

### Maths reviewer's list (guide §7)
- ✓ 1: no `+ C`, because every integral is definite.
- ✓ 2: every ∫ has its `dx`. There is no substitution; the limits stay 2 to 8 under P_3.
- ✓ 12: exact values.
- ✓ 13: Assertion–Reason keeps the teachers' order and ends with the option's full sentence, then "Answer : (A)".
- ✓ 14: one operation per line.
- n/a: items 3–11.

## 3. Fixes

Content verdict: FIX

There are no Blocking failures. The fixes are small and should be made now, before voice is recorded, so that no clip has to be recorded again.

1. **[Important] s02, sentence 3: say where the 10 comes from.**
   - Replace "Limits 2 se 8 hain, to x ko 10 minus x banao, 8 minus x nahi." with **"a plus b, 2 plus 8, 10 hai; to x ko 10 minus x banao, 8 minus x nahi."**
     - dev: "ए प्लस बी, टू प्लस एट, टेन है, तो एक्स को टेन माइनस एक्स बनाओ, एट माइनस एक्स नहीं।"
     - en: "a + b is 2 + 8, which is 10; so turn x into 10−x, not 8−x."
   - Move block 3's `at` from 2.55 to about **2.6** so it still lands on "10 minus x banao".
   - Length: +4 words gives 252, which is still ≤ 253 (110 s). Recheck with validate. If it goes over, drop "Ab" from s04 sentence 3.
2. **[Important] Wording: Sir does the step, and he says "add".**
   - **s03 s1:** "Ab simplify karo:" → **"Ab simplify karte hain:"**. Update dev to "अब सिंप्लिफ़ाई करते हैं" and en to "Now let's simplify". Keep block 4 at 0.5, on "wapas x".
   - **s04 hint:** "Dono numerators jodo, phir denominator se milao." → **"Dono numerators add karo, phir denominator se milao."** Update dev to "ऐड करो".
3. **[Minor, documentation] Update `plan.md` to the lesson as built.** Round-1 Fix 1 asked for this; the writer only appended a note.
   - **§1 marks table:**
     - "x → 10−x" becomes Sir's line, with the reason a+b = 10 spoken.
     - "The two integrands add up to 1" becomes **Student**, Ask 1 (tiles, s04).
     - The rest is unchanged.
   - **§2:** fix the scene and timing column for blocks 3, 7–11 and 12–16 (s02 · 2.6; s04 · `"ans"`; s05 · 0.6 / 0.92 / `"ans"` / `"ok:1.6"`; s06).
   - **§4, §5, §7:** fix the six scenes, Ask 1 in full (½ / ✓1 / 2, praise "Bilkul!", device `compute`) and the word table (248).

After the fixes: rerun validate, compare, build, the three tests and export_script.
