# Content review · round 1 · c12-chem-carbonyl-01

Reviewer: content-reviewer (not the writer). Read: review-checklist, lesson-rules, exam-first, chemistry guide (sections 1 and 7), question.json, lesson.json, script.md, analysis.md, plan.md, validate.json, compare.json, test/*/report.json, contact sheets at 360×640. No earlier rounds (no `review.md`; `review/` holds only this round's examiner and screen files).

## 1. Re-solved and checked in Python (RDKit + atom counts)

| Check | Result |
|---|---|
| A = acetophenone `CC(=O)c1ccccc1` | C8H8O ✓ (matches question) |
| Aman's A, phenylacetaldehyde `O=CCc1ccccc1` | C8H8O ✓ (a real same-formula candidate; gives Tollens', no CH_3CO–) |
| 2,4-DNP reagent / hydrazone | C6H6N4O4 / C14H12N4O4 ✓; C8H8O + C6H6N4O4 → C14H12N4O4 + H2O balanced ✓ |
| Iodoform line: C8H8O + 3I2 + 4NaOH → C7H5O2Na + CHI3 + 3NaI + 3H2O | balanced (C 8, H 12, O 5, Na 4, I 6) ✓ |
| Tiles: Na on the right = 1 + 3 = 4 | ✓; "3" leaves the equation unbalanced ✓ (real slip); "1" unbalanced ✓ |
| I count: 3 in CHI_3 + 3 in NaI = 6 → 3I_2 | ✓ (voice s06 sentence 1) |
| C = benzoic acid `OC(=O)c1ccccc1` | C7H6O2 ✓; 8 → 7 carbon count in intro, hook and s04 ✓ |
| Oxidation line | skeleton, as the bank and NCERT write it (plan carry-over 2) ✓, not a balance error |
| Marks | 6 × ½ = 3, on the bank's six lines, in the bank's order ✓ |

The final answer (A acetophenone, B iodoform, C benzoic acid, three reactions) matches the teachers' model answer.

## 2. Checklist

### Blocking: correctness (chemistry in place of physics)

- ✓ Final answer correct and equal to the model answer.
- ✗ **Every statement in the voice is correct.** s03: the CHI_3 praise and the CH_3I nudge misstate the atom count (Fix 1).
- ✗ **Each wrong option is a real mistake and its feedback names it correctly.** s03 option `CH_3I`: the nudge says "yahan sirf ek [hydrogen] ko iodine ne replace kiya", but CH_3I still has all three hydrogen atoms on that carbon; no hydrogen was replaced. The mistake is named wrongly (Fix 1). All other options (Aman, Both, C_6H_5COONa, 3, 1) are real mistakes, named correctly, and none gives the answer.
- ✓ Figures agree with the copy (r1 hydrazone at 2,4-; r2 no coefficients on the arrow; r3 no by-products). SMILES pass `--check`.
- ✓ Every part (A, B, C, three reactions) is on the copy with its ½.

### Blocking: the student's experience

- ✓ No ask has its answer visible: s02 (note asks questions only; neither card is labelled aldehyde/ketone), s03 (no "iodoform"/"CHI_3" anywhere before the praise, word cards clean), s06 (status shows only the right side; 4 is never written before the answer; r2 arrow is "NaOH + I_2" with no coefficients).
- ✗ **Sir explains before each ask.** s03: the set-up says the CH_3CO– group splits in two and where each carbon goes, but never what iodine does to the CH_3 carbon. The only thing that separates CH_3I from CHI_3 is not taught before the ask, so the choice between them is recall, and the praise then supplies a wrong reason (Fix 1).
- ✓ The student does the deciding steps: A (s02), B (s03), the NaOH count (s06): 3 of 6 mark lines.
- ✓ No Devanagari on screen (validate: 0 errors).
- ✓ Readable at 390×844 and 360×640 per reports (no overflow, hidden or size changes); detailed screen check is the screen reviewer's.
- ✓ Nothing vanishes; figure parts revealed by `show`; board only grows.
- ✓ All three test runs finished, 0 errors.
- ✓ No invented year: "Competency-based question · teachers' bank".

### Important: quality

- ✗ What Sir says is written as he says it: s06 sentence 1 ends "isliye 3I_2 chahiye", but 3I_2 is not on the board until the praise (Fix 2). s03's two set-up sentences have only a highlight (covered by Fix 1's status line).
- ✗ Hinglish like a teacher: s01 "Question padho:" while Sir himself reads it, and "A, B, C pehchaano" (a Hinglish teacher says "identify karo") (Fix 4).
- ✓ Each ask is the last sentence of a short scene; prompts are one short line; options short.
- ✓ Praise = word + reason ("Kya baat hai!", "Ye hui na baat!", "Shabaash!"); every nudge ends "phir socho".
- ✓ Kinds vary (two, mcq, tiles; none twice in a row); correct positions 1st, 3rd, 2nd; 3 asks (exam-first: 2 to 3 for 3 marks).
- ✗ Bridging: every post-answer scene starts "Ab…/To…" except s07 ("Last reaction: …") (Fix 3).
- ✓ Trap in context, red, once: "C_8H_8O fits an aldehyde too: Tollens' decides" in s02's praise; second trap (salt vs CHI_3) is s03's wrong option and a remember point.
- ✓ Copy on the board with marks beside each line, in the bank's order.
- ✓ Length: main path 484 words ≈ 210 s (3-mark band 165 to 255 s).
- ✗ (minor accuracy) Word card "2,4-DNP test … with a compound that has a C=O group": acids and esters have C=O and do not give it (Fix 5).

### Important: variety

- ✓ `compare.json`: 0 errors, 0 warnings (peer: c12-chem-d-block-01).
- ✓ `style` and devices honest: two/compare-answers really compares two students' A's; mcq/next-step; tiles/compute is a count.
- ✓ The special interaction (`two`) teaches: two real C8H8O compounds that pass the first two clues. No slider.
- ✓ Hook (surprise), opening sentence, ending (next-topic-link) and the end card differ from the chapter's and subject's other lessons (d-block: predict hook, what-if-challenge ending, bet/mcq).
- ✓ Explanation device chosen for this question (clue-by-clue elimination, atom counting).
- Note (no fix): the validator warning on s05 board[4] ("(NO_2)_2" read as number + unit) is the false alarm the chemistry guide records.

## 3. Fixes

**Content verdict: FIX**

1. **[Blocking] s03 · CHI_3 atom count and the CH_3I nudge.** Replacing all three H of CH_3 gives CI_3, not CHI_3; and CH_3I keeps all three H. Teach the replacement in the set-up, and make the praise and nudge count correctly:
   - s03 say[1] → `hi`: "CH_3 ke teeno hydrogen atoms pehle iodine se replace hote hain, phir wo carbon ring wale part se alag ho jaata hai." (`en`: "First all three hydrogen atoms of the CH_3 are replaced by iodine, then that carbon separates from the ring part.") Update `dev` to match.
   - s03 board: add `{"at": 1.45, "type": "status", "text": "CH_3 : all 3 H → I, then it leaves the ring", "tone": "blue"}` (42 characters by `plain()`), so the set-up is written as he says it.
   - Praise say[1] → "Teen iodine atoms wala wo carbon ring se alag hote hi ek hydrogen le leta hai: CHI_3, yaani iodoform, aur yahi yellow precipitate B hai." (`en`: "That carbon with three iodine atoms picks up one hydrogen as it leaves the ring: CHI_3, that is iodoform, and this is the yellow precipitate B.") Keep line 2 (`B = CHI_3 (Iodoform)`) at about `ok:1.85`.
   - `CH_3I` nudge → say[0] "CH_3I me us carbon par sirf ek iodine atom hai, aur teeno hydrogen atoms waise hi bache hain." say[1] "Sir ne bataya tha, teeno hydrogen atoms ka kya hota hai, iodine atoms dobara gino, phir socho." (Names the real mistake; does not name CHI_3.)
2. **[Important] s06 · 3I_2 said but not written.** Change the status at 1.55 to `"3I_2 + ?NaOH → C_6H_5COONa + CHI_3 + 3NaI"` (37 characters). It writes 3I_2 as Sir says it, frames the ask as the blank in the equation, and still does not show 4. Keep the green "Na : 1 + 3 = 4, so 4NaOH" in the praise.
3. **[Important] s07 · bridge.** Start the scene "Ab last reaction: ketone easily oxidise nahi hota, isliye question me drastic oxidation likha hai." (`dev` to match; shift `at` values only if the sentence timing moves).
4. **[Important] s01 · teacher's Hinglish.** say[0] "Question padho: A ka formula…" → "Pehle question dekhte hain: A ka formula C_8H_8O hai, aur A 2,4-DNP test deta hai."; say[2] "…A, B, C pehchaano aur reactions likho." → "…A, B, C identify karo aur reactions likho." Re-check the mark `at` values (0.42, 0.8) after the change.
5. **[Minor] Word card "2,4-DNP test".** Change the meaning to "2,4-Dinitrophenylhydrazine gives a precipitate with an aldehyde or a ketone (their C=O group)." Leave the s02 note line as it is.

Content verdict: FIX
