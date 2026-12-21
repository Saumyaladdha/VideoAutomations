# Content review · round 1 · c12-math-determinants-01

Reviewer: content-reviewer (did not write the lesson). This is the first round; there is no `review.md` and no earlier round to check.

Read: `pipeline/rules/review-checklist.md`, `lesson-rules.md`, `exam-first.md`, `subjects/maths/guide.md` (§1, §2, §7), `question.json`, `lesson.json`, `script.md`, `analysis.md`, `plan.md`, `validate.json`, `compare.json`, `test/*/report.json`, and the contact sheets at 360×640 (sheets 1 to 3). Peers: `c12-math-integrals-01` and `c12-math-vectors-01`.

## 1. Re-solve (Python, exact integers and fractions)

A = [[5,3,1],[2,1,3],[1,2,4]], B = [160,190,250].

| Item | Mine | Lesson (board, voice, options) | Agrees |
|---|---|---|---|
| \|A\| along row 1 | 5(4−6) − 3(8−3) + 1(4−1) = −10 − 15 + 3 = −22 | the same, s05 | ✓ |
| Cofactors | [[−2,−5,3],[−10,19,−7],[8,−13,−1]] | s06/s07 board and speech (12−2, 20−1, 10−3, 9−1, 15−2, 5−6) | ✓ |
| A_{21} working | minor of rows 1,3 and columns 2,3 = \|3 1; 2 4\| = 10 → −10 | the `sm` line, s07 | ✓ |
| adj A | [[−2,−10,8],[−5,19,−13],[3,−7,−1]]; −5 (A_{12}) goes to (2,1); diagonal −2, 19, −1; corners 8 at (1,3), 3 at (3,1); the rest −10, −13, −7 | s08 figure, praise and board line | ✓ |
| A^{−1} | {1/22}[[2,10,−8],[5,−19,13],[−3,7,1]]; A·A^{−1} = I | s09 | ✓ |
| Teachers' model answer | the same values for (i), (ii), (iii)(a) | | ✓ |
| Distractors | middle term +: 8; last 3 subtracted: −28; sign lost: 22; row 1 with the minus dropped: −2, −10, 8; only negatives flipped: 2, 10, 8; buyers down a column: 5, 2, 1 (the transpose, still det −22) | the options of s03, s05, s09 | ✓ each is a real mistake |
| Story | x, y, z = 10, 20, 50 reproduce the three bills; not written on the copy (no part asks) | | ✓ |

Main path (validator's formula): 723 words ≈ 314 s, inside 200–320 s for 4 marks. Marks on the copy: ½ + ½ + ½ + ½ + 1 + ½ + ½ = 4; part totals 1 + 1 + 2 as the bank.

## 2. Checklist

### Blocking: correctness
- ✓ Final answer correct and equal to the teachers' model answer.
- ✓ Every number and sign on the board and in the voice (checked above, including every spoken minor).
- ✓ Each wrong option is a real mistake and its nudge names it without giving the answer (s03, s05, s08, s09: all checked).
- ✓ Figure "adj" is right: cofactor grid in place, adj A filled by the transpose, only three empty cells dashed for the pick, no answer cell filled before the ask (sheets 2–3, screens 33–35).
- ✓ Every part covered: (i), (ii), (iii)(a); the OR (iii)(b) is named in s01 as not taken (guide: one OR path).

### Blocking: the student's experience
- ✓ No ask has its answer visible: s03 asked before any equation is written; s05 hides "= −10−15+3" until the answer; s08 cells empty; s09 asks for row 1 after the minus goes inside, which is not on the board.
- ✓ Sir explains before each ask (A as the grid of coefficients; signs +, −, + and each bracket; the rows-to-columns rule demonstrated on five cells; the substituted formula). Bridges after every answer: "To har bill ek row" (next step), "To determinant A zero nahi hai" (bank), "To adjoint A ready hai" (next step).
- ✓ The student does 4 of the 7 mark lines (the matrix row, −22, adj A, the final answer), and always the final answer.
- ✓ No Devanagari on screen (all `dev` fields only; checked by script).
- ✓ Readable at 390×844 and 360×640 on the sheets I checked: the A, X, B line and the three-cofactor lines fit at 360 px; the pick card shows its three options. (Full screen pass is the screen-reviewer's.)
- ✓ Nothing jumps or vanishes: the adj grid fills by `show`/`swap`; nothing wiped.
- ✓ All three test runs finished with no errors, overflow, hidden items or size changes.
- ✓ No invented exam year: source "Competency-based question · teachers' bank".

### Important: quality
- ✓ What Sir says is written as he says it: each cofactor line lands on the sentence that says its values; s05's expansion line starts at 1.62 and is still being handwritten while sentence 2 reads the other two terms (acceptable).
- ✗ **Hinglish, one translated phrase.** End, sentence 4: "kisi bhi shop ke bills aise hi khulte hain" is a word-for-word "the bills open up"; no teacher says that. Fix 2. Everything else reads like a teacher ("Sahi row pakdi!", "yahin par marks kat-te hain", "position", "exchange"); the cofactor recital in s07 is terse by design (every working said, none skipped), which the guide asks for.
- ✓ Each ask is the last sentence of its scene; prompts are one short line; options short.
- ✓ Praise is a word plus the reason; every wrong nudge ends "phir socho".
- ✓ Kinds mcq, tiles, pick, mcq; right positions 2, 3, 3, 1; 4 asks, the top of 3–4 for 4 marks.
- ✓ Bridging after every answer (above). Note, not a fix: s05 → s08 is about 100 s of Sir with no ask (nine cofactors). The board fills all the way, the guide wants every working said, and a fifth ask would exceed 4 for 4 marks, so this is accepted.
- ✗ **The trap is never shown in red.** The lesson's trap (cofactors written without the transpose) is said once, in context, in the s08 praise ("Cofactors ko bina move kiye likha, to yahin par marks kat-te hain"), but nothing red appears on screen anywhere in the lesson; the only status is green. Fix 1.
- ✓ The copy is the board, in the teachers' order and words, with the marks beside the lines. No "Hence, …" line: the teachers' model answer for this question has none, and the task says the model answer governs; guide item 14 is read with that (analysis note 3).
- ✓ Length: 314 s main path.

### Important: variety
- ✓ `compare.json`: 0 errors, 0 warnings against the two other Mathematics lessons. `validate.json`: 0 errors; its four "three '=' on one line" warnings are the A, X, B line and the cofactors three to a row, the bank's own grouping of values, not chains of operations (justified in `plan.md`).
- ✓ `style` and devices are honest: the speed hook is kept twice (A read off the bills; row 1 of the cofactors comes free from part (ii)); `pick`/`where-on-figure` really is a decision of place; `units-or-sign` really is the sign of \|A\|.
- ✓ The pick teaches: the mistake on the adj A line is a mistake of position. Part titles are named for this question.
- ✓ Hook (speed), ending (real-life-link), opening and closing lines differ from integrals (examiner / recap-trap) and vectors (real-life / what-if-challenge).
- ✓ The device is chosen for this question, not copied.

### Subject guide, reviewer's list (§7)
- ✓ 5: `\mat` and `\det` never mixed; AX = B is a form, not a computed product.
- ✓ 6: adj A is the transpose of the cofactor matrix; cofactor signs right; A^{−1} = {1/|A|} adj A keeps the sign of |A|.
- ✓ 12: exact values throughout.
- ✓ 14: one value per line or the bank's grouping; part marks 1 + 1 + 2; one OR path. "Hence" per the teachers' answer (above).
- n/a: 1–4, 7–11, 13.

## 3. Fixes (none blocking)

1. **s08, show the trap once in red.** After the praise sentence "Cofactors ko bina move kiye likha, to yahin par marks kat-te hain" (ok_say index 3), add a red stamp on the figure: `{"at": "ok:3.3", "type": "stamp", "text": "Not moved = not adj A", "tone": "red"}`. Keep the green status "Rows of cofactors → columns of adj A" as it is. Nothing is added to the copy.
2. **End, sentence 4: replace the translated phrase.** `hi`: "Yahi A inverse, B se multiply hokar, teeno prices ek saath deta hai: kisi bhi shop ke bills ke prices aise hi nikalte hain." `dev`: "यही ए इनवर्स, बी से मल्टिप्लाई होकर, तीनों प्राइसेज़ एक साथ देता है, किसी भी शॉप के बिल्स के प्राइसेज़ ऐसे ही निकलते हैं।" `en`: "This same A inverse, multiplied by B, gives all three prices at once: that is how the prices on any shop's bills are found." Keep `card_at` on this sentence. (+2 words; the main path stays inside 320 s.)
3. **Voice spelling, `parts[2].say` (the carry line of (iii)(a)).** "डिटरमिनेंट" → "डिटर्मिनेंट", as in the other nine places, so the word is said the same way every time.

Content verdict: PASS
