# Content review · round 1 · c12-chem-solutions-01

Reviewer: content-reviewer (fresh agent, did not write the lesson). Round 1: there is no earlier `review.md` or `review/` file, so there are no earlier fixes to check.

Read: `review-checklist.md`, `lesson-rules.md`, `exam-first.md`, `subjects/chemistry/guide.md` (§1, §7), `question.json`, `analysis.md`, `plan.md`, `lesson.json`, `script.md`, `validate.json` (0 errors, 0 warnings), `compare.json` (0 errors, 0 warnings; peers carbonyl-01, d-block-01), the three `test/*/report.json`, and the 360×640-wrong contact sheets.

## 1. Re-solve (Python, exact fractions)

| Quantity | Mine | On board / in voice | |
|---|---|---|---|
| M(K_2SO_4) = 2·39 + 32 + 4·16 | 174 | 174 | ✓ |
| i (K_2SO_4 → 2K^{+} + SO_4^{2−}) | 3, charge 2(+1) + (−2) = 0 | 3 | ✓ |
| n = 0.0232/174 | 1.3333 × 10^{−4} mol | 1.333 × 10^{−4} mol | ✓ |
| C = n/2 | 6.667 × 10^{−5} mol L^{−1} | 6.67 × 10^{−5} | ✓ |
| π = 3 × C × 0.082 × 298 | 4.8872 × 10^{−3} (bank's rounded C: 4.8896 × 10^{−3}) | 4.89 × 10^{−3} atm | ✓ |
| 0.082 × 298 | 24.436 | "lagbhag 24" | ✓ |
| 3 × 6.67 → 2 × 10^{−4}; × 24 | **4.8 × 10^{−3}** | voice says "**to 4.89**" | ✗ (fix 2) |
| Estimate zone (close 0.5) | 4.39 to 5.39; start 6 is outside it | | ✓ |
| Far guesses: i = 1 / 2 / 7, T = 25, n for C | 1.63 / 3.26 / 11.40 / 0.41 / 9.77 (× 10^{−3}) | all far from the zone | ✓ |
| M_2 = 5.12 × 25.6 × 1000/(0.512 × 1000) | 256 g mol^{−1} | 256 | ✓ |
| x = 256/32; distractor 256/16 | 8; 16 | 8 → S_8; 16 | ✓ |
| Marks 1 + (½ + ½ + 1) + (½ + ½ + 1) | 5 | 5 | ✓ |
| Main path (validator's method, words/2.3) | 809 words ≈ 352 s (target 290–440 s for 5 marks) | | ✓ |

The final answers match the teachers' model answer: (i) dimers through hydrogen bonding, particles nearly half, i ≈ 0.5; (ii) 4.89 × 10^{−3} atm; (iii) S_8. The copy follows the bank line by line. The writer's changes (n and C on two lines, the value of π on an indented line, ∴ line split, part (i) mini-Given, headings without formulas) are reported in `analysis.md`/`plan.md` and change no mark.

## 2. Checklist

### Blocking: correctness (chemistry)

- ✓ Final answer correct and equal to the model answer (all three parts).
- ✗ **Every number and unit in the voice is correct.**
  - s07 `ok_say[1]`, `far_say[1]`: the rounded working (2 × 10^{−4} × 24) gives 4.8, but Sir says "to 4.89" as if it were the product. (Fix 2)
  - s07 `say[2]`, `ok_say[1]`, `ok_say[2]`, `far_say[1]`: the unit atm is spelt **ऐटम** in `dev`, which the voice will read as "atom". This is a lesson where part (iii) is about sulphur *atoms*, so "4.89 into 10 power minus 3 atom" is a wrong unit in the voice. (Fix 1)
  - The board is correct throughout.
- ✗ **Each wrong option is a real mistake, and its feedback names that mistake correctly.**
  - s03 option `solv` ("It H-bonds with benzene"): the nudge argues "Benzene ke paas O–H hi nahi hai". That is the wrong reason. To accept a hydrogen bond from the acid's O–H, benzene would need an O or N with a lone pair, not an O–H of its own. Benzene has neither. s03 `say[1]` sets up the same half-reason. (Fix 3)
  - All other options are real mistakes with correct nudges: ionise → i > 1; molar mass halves → reversed; 1 / 2 / 7 particles; 256/16 atomic number; stopping at 256.
- ✓ The figure is right. `dimer`: each C=O faces the other molecule's O–H, with two dotted O····H–O bonds and the label "2 molecules → 1 particle". It appears only at `ok:` (screens 14 and 15, 360×640).
- ✓ All three parts are covered, each with a heading and its own marks. `parts` is declared.

### Guide §7 (chemistry reviewer's list)

1 ✓ subscripts and charges render (no raw `_ ^ {` on any sheet) · 2 ✓ K_2SO_4 equation balanced in atoms and charge · 3 n/a (no reagents) · 4 ✓ units in index form; 298 K is in the Given before the formula; ∴ lines carry units · 5 ✓ i is counted on the board (ion equation) · 6 n/a · 7 ✓ ends at S_8, not 256 · 8 n/a · 9 ✓ "osmotic pressure", "molecular formula of sulphur" · 10 n/a (dimer is hand-drawn; checked by eye) · 11 ✓ no figure or line before its ask · 12 n/a · 13 n/a · 14 ✓ marks as in the bank · 15 n/a.

### Blocking: the student's experience

- ✓ No ask has its answer on the board before it is asked. The point, ion equation, lines 9–11, 17–18 and figure are all at `ok:`. The word "dimer" appears in no heading, title or word card.
- ✓ Sir explains before every ask, and no two asks are back to back (asks at s03, s05, s07, s10).
- ✓ The student does the deciding steps: the cause, i, the size of π, and the step from 256 to S_8. That is 3½ of 5 marks. Sir writes n, C and 256, which is routine arithmetic, as guide §4 allows.
- ✓ No Devanagari on screen.
- ✓ Readable at 360×640 on the sheets I looked at (screen-reviewer owns the full check).
- ✓ Nothing jumps. The figure shows its parts in order; lines are never wiped.
- ✓ All three test runs finished, with no errors, overflow or size changes.
- ✓ No invented exam year. The source is "Competency-based question · teachers' bank".

### Important: quality

- ✗ **Written as Sir says it.**
  - s04: Sir says "25 plus 273, yaani 298 K" in sentence 2. The heading and the Given (with T = 298 K) appear only at 4.15 and 4.45. For about 30 s, the copy for part (ii) is empty, and only underlines move on the card. Sentence 4 ("Copy me heading likho, phir Given…") only narrates the late write.
  - s08 has the same pattern: heading 4.1, Given 4.3. The plan had them at 0.2 and 2.3–2.4.
  - (Fix 4)
- ✓ Hinglish sounds like a teacher, and English words are used where they should be (half, increase, close, difference, last line). Nit: s09 `say[1]` subtitle "w one gram me hai" reads oddly; "w_1 grams me hai" would be clearer.
- ✓ Each ask is the last sentence of its scene; prompts are one short line; options are short.
- ✓ Praise is a word plus the reason, and every wrong nudge ends "phir socho".
- ✓ Kinds mcq → tiles → estimate → mcq; the right option is 2nd of 4, 3rd of 4 and 1st of 3; 4 asks for 5 marks.
- ✗ **Bridging.**
  - s04 opens "Part (ii) padho…" straight after the s03 answer, with no "Ab…" and no close of part (i). The plan had "Ab part (ii)".
  - s08 opens "Part (iii) me question ka last word…". This is a caution, but "last word" is inaccurate: the question ends with the data, not with the asked phrase.
  - (Fix 4)
- ✗ **Trap told once, in red.**
  - The (iii) trap is said in s08 (red line and `say[4]`), then again in s09 `say[4]` ("Ye half mark ki line hai, answer nahi") just before the s10 ask, then in the end.
  - Said three times before the ask, it turns option C ("∴ Answer : 256 g mol^{−1}") into a dead option.
  - The red line also uses M_2 before the symbol is introduced (s09).
  - (Fix 5)
- ✓ The copy is the exam sheet; marks on 7 lines add to 5.
- ✓ The length is 352 s on the main path.

### Important: variety

- ✓ `compare.json` has no errors or warnings.
- ✓ `style` and devices are honest: `why` (choose the cause), `compute` (count ions), `estimate-first` (guess π before substitution), `next-step`.
- ✓ The one special interaction (estimate) teaches here: each slip in part (ii) lands far from the zone. Part titles are named for this question.
- ✗ **Hook differs from other lessons.**
  - The hook kind (two-students) is new in Chemistry.
  - The same pair "Riya and Aman" already argues in `c12-chem-carbonyl-01` (same subject), as well as in c10-electricity-parallel-01, c12-tir-three-liquids-01 and others.
  - In a subject library of three lessons, the same two names make the lessons feel templated. (Fix 8, low priority)
- ✓ The explanation device is chosen for this question (count the particles, three ways), not copied.

### Accuracy notes (non-blocking)

- s10 `say[1]` "question ek sulphur atom ka mass bhi deta hai" does not match the question. It gives "Atomic mass of sulphur = 32 g mol^{−1}", the mass of one mole of atoms. Sentence 0 says "ek mole molecules ka mass", so the parallel should be the same. (Fix 6)
- s01 `say[1]`–`say[2]` promise "phir formula lagao" and a "therefore wali last line" for every part. Part (i) has no formula, and its copy ends in "Hence…", not a ∴ line. (Fix 7)

### For the orchestrator, not the writer

- **[player]** On the estimate's far path, the feedback card is titled **"Correct!"** while Sir says "Koi baat nahi, guess door chala gaya" (360×640-wrong `31_after-s07.png`, `32_2-3-s07-far.png`).
  - `asks.js` returns the `_far` clip but the bubble uses `TITLE.ok`.
  - This is a shared-player bug: fix it in `pipeline/player/` or add it to `KNOWN-ISSUES.md`. It is not in KNOWN-ISSUES now.
- **[screen]** Marks made on the question card after the board has moved on are off-screen, so the student cannot see them:
  - s05 highlights `diss` at 0.5 while the view shows the Given (`18_2-1-s05.png`);
  - s10 underlines `am` at `ok:0.3` while the view shows the copy (`44_after-s10.png`);
  - the s10 nudge "Question card par ek atom ka mass dhoondo" sends the student to a card that is not on screen.
  - Fix 6 rewords the nudge. The screen-reviewer should judge the two marks.

## 3. Fixes for the writer

Content verdict: FIX

1. **s07: say atm as "ए टी एम", never "ऐटम".** In `dev` of `say[2]`, `ok_say[1]`, `ok_say[2]` and `far_say[1]`, replace every `ऐटम` with `ए टी एम`. Leave `hi` and `en` unchanged.
2. **s07: the rounded product is 4.8, not 4.89.** The board timings stay as they are.
   - `ok_say[1]`, hi: "3 into 6.67 lagbhag 20, yaani 2 into 10 power minus 4; use 24 se multiply karo to lagbhag 4.8, aur calculator se exact 4.89 into 10 power minus 3 atm."
   - `far_say[1]`, hi: "Dekho, 3 into 6.67 lagbhag 20, yaani 2 into 10 power minus 4; 24 se multiply karke lagbhag 4.8, aur calculator se pi 4.89 into 10 power minus 3 atm aata hai."
   - Update `dev` and `en` to match, with "ए टी एम" from fix 1.
3. **s03: give the right reason why benzene cannot hydrogen-bond.**
   - `say[1]`, hi: "Benzene non-polar hai: usme na O–H hai, na koi O jiske lone pair se H-bond ban sake."
   - The board line "Benzene : non-polar, no O–H" may stay.
   - Option `solv` nudge, hi:
     - "H-bond ke liye acid ke H ko kisi O ka lone pair chahiye, aur benzene me O hai hi nahi."
     - "Waise bhi solvent se judne se acid ke molecules aapas me nahi judte, to count waisa hi rehta, phir socho."
   - Update `dev` and `en` to match.
4. **s04 and s08: write the copy as Sir reads, and bridge into each part.**
   - s04:
     - heading `at` 0.1;
     - `given` `at` 2.8, as Sir says "298 K";
     - `say[0]` starts "Ab part (ii) padho: …";
     - delete `say[4]` ("Copy me heading likho, phir Given…") and shift no other timings.
   - s08:
     - heading `at` 0.15;
     - `given` `at` 2.35, after K_f;
     - `say[0]`, hi: "Ab part (iii), aur isme kya poocha hai, wo dhyan se padhna.";
     - `say[4]` shortened to "Yaad rakho, molar mass nahi, formula poocha hai.", with the red line at 4.4.
5. **Say the (iii) trap once before the ask, and do not name M_2 early.**
   - s09 `say[4]`: replace "Ye half mark ki line hai, answer nahi." with "Ye line half mark ki hai." (or drop the sentence).
   - s08 red line: "Asked : formula S_x, not just molar mass" (40 characters).
   - Re-run `validate.py` for the line width.
6. **s10: say atomic mass precisely, and make the nudge point to something visible.**
   - `say[1]`, hi: "Aur question sulphur ka atomic mass bhi deta hai, yaani ek mole sulphur atoms ka mass."
   - Option `z` nudge, hi: "16 sulphur ka atomic number hai, atomic mass nahi." / "Question me atomic mass diya hai, use dekho, phir socho."
   - Update `dev` and `en` to match.
7. **s01: do not promise a formula and a ∴ line for every part.**
   - `say[1]`, hi: "Teeno me ek hi habit marks dilati hai: pehle particles gino."
   - `say[2]`, hi: "Har part ki apni heading hogi, aur dono numericals me apna Given aur therefore wali last line."
   - Keep the board line, retimed if needed.
8. **(Low priority, variety) Rename the two students.**
   - "Riya and Aman" are already the pair in `c12-chem-carbonyl-01` and four other lessons.
   - Use another pair (e.g. "Neha" and "Kabir") in `hook.text`, `intro[0]`, s05 `say[0]`, tile `two` nudge and the `three` praise, in `hi`, `dev` and `en`.

After the fixes, re-run `validate.py`, `compare.py`, `build.py` and the three `test.js` runs.
