# Final review · round 2 · c12-math-integrals-01

Reviewer: final reviewer (fresh agent; did not write or fix this lesson).

Read:
- `pipeline/steps/step09_review/README.md`; the agent briefs `examiner`, `content-reviewer` and `screen-reviewer`;
- `subjects/maths/guide.md` §2, §3 and §7;
- `question.json`, `lesson.json`, `script.md`, `plan.md` (§8 notes);
- `review/round-1-examiner.md`, `round-1-content.md` (and its first pass), `round-1-screen.md`;
- `review.md`.

## 1. Did every round-1 fix land?

| Round-1 fix | In lesson.json / files now | Landed? |
|---|---|---|
| Content 1: s02 sentence 3 says where the 10 comes from | "a plus b, 2 plus 8, 10 hai; to x ko 10 minus x banao, 8 minus x nahi." The dev and en lines match. Block 3 `at` is 2.6 | ✓ |
| Content 2a: s03 s1 "Ab simplify karo" → "Ab simplify karte hain" | Done. The dev line is "अब सिंप्लिफ़ाई करते हैं" and the en line is "Now let's simplify". Block 4 stays at 0.5 | ✓ |
| Content 2b: s04 hint "jodo" → "add karo" | "Dono numerators add karo, phir denominator se milao." The dev line is "ऐड करो" | ✓ |
| Content 3: plan.md shows the lesson as built | Header, §7 (252 words) and §8 notes 1, 6 and the closing note describe six scenes, tiles ½/1/2 in s04 and the bet in s05 | ✓ |
| Screen 1: s05 `= 8−2` 0.6 → 0.3, `= 6` 0.92 → 0.65 | Done | ✓ (see §2) |
| Screen 2: s06 "Hence, both…" 2.2 → 2.0; `Answer : (A)` lands on "Answer A"; last sentence split | Done: the split is "Dono true, aur R explain karta hai." / "Answer A, poora 1 mark.", and `Answer : (A)` is at 3.0 (start of its own sentence) | ✓ (see §2) |
| Examiner | PASS, no fixes. The copy is unchanged | ✓ |

Main path is 252 words (limit 253). `script.md` (18:14) was exported after the last change to `lesson.json` (18:06).

## 2. Checks run by me

- `validate.py`: **PASS**. 0 errors, 0 warnings, pattern T T T A:tiles A:mcq T, 18 voice clips.
- `compare.py`: **PASS**. Compared with 2 lessons (0 in Integrals). 0 errors, 0 warnings.
- **Freshness.** `index.html` was built at 18:06:08. The sheets and reports are from 18:11 to 18:13 (390x844, 360x640-wrong, 1280x720), so they are newer and no rebuild was needed.
- **report.json, all three runs:** each run finished, with no errors, overflow, hidden items or size changes, and every ask was found. The 360 wrong run tapped ½, then 1, then the wrong plan, then the right plan.
- **Every sheet opened:**
  - 390x844: sheet0 and sheet1;
  - 360x640-wrong: sheet0 and sheet1;
  - 1280x720: sheet0 and sheet1, plus the single screens 08_1-3-ask and 11_2-0-s06;
  - the 1x frames in `test/realspeed-1x/` (360x640 s05-before-ask, 360x640 s06-answer-line).

What the screens show:
- **Long integral lines fit at 360 px.** The stacked root fractions, the limits, the tags (1) and (2) and the small "(∵ …)" line are clean, with no line collisions.
- **No answer before its ask:**
  - s04: the board stops at "Adding (1) and (2)," while the tiles are open; `2I = ∫ 1 dx` appears only after "1" is tapped.
  - s05: `⇒ I = 3` and "Hence, Assertion (A) is true." appear only after A is chosen.
- **Wrong path at 360:** the ½ nudge, the B nudge and the sure-but-wrong line all fit their bubbles. The answer card never covers the line being asked about.
- **No Devanagari on screen.** The options are short and none wraps.
- **Screen fix 1 (s05).**
  - 390x844: `= 8−2` and `= 6` are on the board above the card by the ask screen (10_ask-s05).
  - 360x640 and 1280x720: at 3x the card opens while `= 8−2` is still being drawn.
  - At 1x (`realspeed-1x/360x640_s05-before-ask.png`), `= 8−2` and `= 6` are both on the board during "Ab A aur R judge karo…", before the card. The video plays at 1x, so the fix holds.
- **Screen fix 2 (s06).**
  - 390x844 at 3x: frame 13 shows "Hence, both (A) and (R)…" and `Answer : (A) ✓1` fully visible before the end card.
  - 360x640 and 1280x720 at 3x: the board stops at "Since Assertion (A)…", and the next frame is the end board.
  - At 1x (`realspeed-1x/360x640_s06-answer-line.png`), `Answer : (A) ✓1` and the line above it are fully on the board while the caption reads "Answer A, poora 1 mark.". The fix holds at real speed.
- **Why the 3x runs miss these lines:** the pen animation does not speed up with the test `RATE` (plan.md §8 note 6). This is a test-harness limit, not a lesson fault.

## 3. The copy against the teachers' model answer (re-marked)

| Model answer line | On the board (scene, block) | Match |
|---|---|---|
| Assertion (A) : Let I = ∫_{2}^{8} {√{10−x}/√{x}+√{10−x}} dx …(1) | s02: "Assertion (A) :" + "Let I = … dx …(1)" | ✓ (label on its own line; words identical) |
| I = ∫_{2}^{8} {√{10−(10−x)}/√{10−x}+√{10−(10−x)}} dx | s02 block 3 | ✓ identical |
| = ∫_{2}^{8} {√{x}/√{10−x}+√{x}} dx (∵ …) …(2) | s03: "= … dx …(2)" (indent) + "(∵ ∫_{a}^{b} f(x) dx = ∫_{a}^{b} f(a+b−x) dx)" (sm) | ✓ guide §2/§3 layout |
| Adding (1) and (2), | s04 | ✓ |
| 2I = ∫_{2}^{8} 1 dx | s04 at "ans" | ✓ |
| = 8−2 | s05 (indent) | ✓ |
| = 6 | s05 (indent) | ✓ |
| ⇒ I = 3 | s05 at "ans" | ✓ |
| Hence, Assertion (A) is true. | s05 green | ✓ |
| Reason (R) : … is a standard property of definite integrals. Hence, Reason (R) is true. | s06 point "Reason (R)" + green "Hence, Reason (R) is true." | ✓ guide §2 AR model |
| Since Assertion (A) has been obtained by applying this property, Reason (R) is the correct explanation of Assertion (A). | s06 (wrap) | ✓ identical |
| Hence, both (A) and (R) are true and (R) is the correct explanation of (A). | s06 (wrap) | ✓ identical; option (A)'s full sentence (§7.13) |
| Answer : (A) [1] | s06 green, mark "1" | ✓ the mark sits where the teachers put it |

- Every line is on the board, in the teachers' order and words, and the marks total 1.
- Format (§7): no + C on a definite integral, every ∫ has its dx, the limits stay 2 to 8, values are exact, one operation per line, and the AR order ends with the option's sentence and then "Answer : (A)".

## 4. Every number recomputed (Python)

- a+b = 2+8 = **10**. 10−(10−x) = x, so f(10−x) equals the integrand of (2) (largest difference 5.6e−17 over 1001 points in [2, 8]).
- (1) + (2): the integrands add to **1** (largest deviation 2.2e−16), so 2I = ∫_{2}^{8} 1 dx.
- 8−2 = **6**, and I = 6/2 = **3**. By Simpson's rule (n = 200000), I = 3.0000000 and the mirror integral = 3.0000000. The Assertion is true and the answer is **(A)**, as in the model answer.
- Tile ½: adding the numerators and the denominators gives 0.5 at x = 3, a real slip. Tile 2: each fraction lies between 1/3 and 2/3 on [2, 8], so "har fraction 1 se small hai" is true.
- Sir's "8 minus x nahi": f(x) + f(8−x) = 1.104 at x = 3, so it really is wrong.
- MCQ: B, C and D are each wrong for the reason their nudge gives. No nudge gives the answer away.
- Every numeric `at` is inside its scene's sentences, and `ok:1.6` is inside the two-line praise.

## 5. Remaining problems

**Blocking: none.** No fact or number is wrong, no mark-earning line is missing, no screen is broken or cut off at real speed, and no answer is shown before its ask.

Not blocking (for the orchestrator, not the writer; the writer must not edit shared files):
- Add to `pipeline/KNOWN-ISSUES.md`:
  - (a) The pen animation in `test.js` does not follow `--rate`. At 3x, late lines in short scenes are missing from the sheets: s05 `= 6` and s06 `Answer : (A)` at 360x640 and 1280x720.
  - (b) The "Earlier boards" pill covers the first line during a glide.
  - (c) The question-card integral limits are small (about 7 px at 360), and the `lim` highlight does not cover them.

  None of these is in KNOWN-ISSUES yet.
- **Step 10 must check the answer line at 1280.** `Answer : (A)` must be visible on the board with "Answer A, poora 1 mark." before the end card. 1x evidence exists only for 360x640.
- `test/realspeed-1x/` is a fourth folder in `test/`. It has no report.json and its files do not match `NN_*.png`, so `package.py` ignores it. It can stay as evidence.

Final verdict: PASS (0 fixes)
