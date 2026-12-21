# Examiner review · round 1 · c12-math-integrals-01

Reviewer: examiner (fresh agent; did not write the lesson). I read question.json (question, model answer, marks), lesson.json, script.md, `subjects/maths/guide.md` §2, §3 and §7, `pipeline/rules/exam-first.md` and `pipeline/rules/formats.md`. I also looked at the 1280×720 frames of the finished board (09_after-s04, 15_2-0-s06, 16_2-0-end).

## 1. The copy as the board shows it at the end

| # | Scene | Block | Text on the board | Mark |
|---|---|---|---|---|
| 1 | s02 | write | Assertion (A) : | |
| 2 | s02 | write | Let I = ∫_{2}^{8} {√{10−x}/√{x}+√{10−x}} dx …(1) | |
| 3 | s02 | write | I = ∫_{2}^{8} {√{10−(10−x)}/√{10−x}+√{10−(10−x)}} dx | |
| 4 | s03 | write > | = ∫_{2}^{8} {√{x}/√{10−x}+√{x}} dx …(2) | |
| 5 | s03 | write (sm) | (∵ ∫_{a}^{b} f(x) dx = ∫_{a}^{b} f(a+b−x) dx) | |
| 6 | s04 | write | Adding (1) and (2), | |
| 7 | s04 | write (at ans) | 2I = ∫_{2}^{8} 1 dx | |
| 8 | s05 | write > | = 8−2 | |
| 9 | s05 | write > | = 6 | |
| 10 | s05 | write (at ans) | ⇒ I = 3 | |
| 11 | s05 | write (green, ok) | Hence, Assertion (A) is true. | |
| 12 | s06 | point | head: Reason (R) · text: ∫_{a}^{b} f(x) dx = ∫_{a}^{b} f(a+b−x) dx is a standard property of definite integrals. | |
| 13 | s06 | write (green) | Hence, Reason (R) is true. | |
| 14 | s06 | write (wrap) | Since Assertion (A) has been obtained by applying this property, Reason (R) is the correct explanation of Assertion (A). | |
| 15 | s06 | write (wrap) | Hence, both (A) and (R) are true and (R) is the correct explanation of (A). | |
| 16 | s06 | write (green) | Answer : (A) | 1 |

Total marks on the copy: 1 = the question's 1 mark.

## 2. Model answer line → on the copy?

| Teachers' model answer line | On the copy? | Note |
|---|---|---|
| Assertion (A) : Let I = ∫_{2}^{8} {√{10−x}/√{x}+√{10−x}} dx …(1) | ✓ blocks 1 + 2 | Split into the label and the "Let" line. The words, the limits, the integrand and the tag …(1) are the same |
| I = ∫_{2}^{8} {√{10−(10−x)}/√{10−x}+√{10−(10−x)}} dx | ✓ block 3 | Same, character for character |
| = ∫_{2}^{8} {√{x}/√{10−x}+√{x}} dx (∵ ∫_{a}^{b} f(x) dx = ∫_{a}^{b} f(a+b−x) dx) …(2) | ✓ blocks 4 + 5 | The reason sits on its own `sm` line under the step and the tag …(2) ends the integral line. This is the layout guide §2 and §3 prescribe ("a reason the bank writes at the end of a line gets its own (sm) line"; "a tag ends its line"). No words changed |
| Adding (1) and (2), | ✓ block 6 | Same |
| 2I = ∫_{2}^{8} 1 dx | ✓ block 7 | Same |
| = 8−2 | ✓ block 8 | Same, indented under "=" |
| = 6 | ✓ block 9 | Same |
| ⇒ I = 3 | ✓ block 10 | Same |
| Hence, Assertion (A) is true. | ✓ block 11 | Same |
| Reason (R) : ∫_{a}^{b} f(x) dx = ∫_{a}^{b} f(a+b−x) dx is a standard property of definite integrals. Hence, Reason (R) is true. | ✓ blocks 12 + 13 | Shown as a `point` with the head "Reason (R)" plus a green verdict line. This is the guide §2 Assertion–Reason model (point, then "Reason (R) is true"). No words changed |
| Since Assertion (A) has been obtained by applying this property, Reason (R) is the correct explanation of Assertion (A). | ✓ block 14 | Same |
| Hence, both (A) and (R) are true and (R) is the correct explanation of (A). | ✓ block 15 | Same. This is the full sentence of option (A), as guide §7 item 13 asks |
| Answer : (A) [1] | ✓ block 16, mark 1 | Same; the mark is on the line where the teachers put it |

- Nothing from the model answer is missing, and every step is on its own line.
- The order is the teachers' order: Check A, verdict; Check R, verdict; the link; the option's sentence; the answer.
- Nothing on the copy goes beyond what the question asks: no second method, no derivation of the property, no + C.

## 3. Format (guide §2, §3, §7)

- ✓ "Assertion (A) :" opens the working of A. The Reason is a `point` with the head "Reason (R)", as in the guide's Chapter 4 model.
- ✓ Every "=" line of the chain has `indent: 1`. The "Hence" sentences use `wrap`. The "(∵ …)" reason is `size: "sm"`.
- ✓ Every fraction is stacked (`{a/b}`); roots are `√{…}`; limits are `∫_{2}^{8}` and `∫_{a}^{b}`. The minus is the real "−".
- ✓ §7.1: no `+ C` anywhere, because every integral is definite. §7.2: every ∫ has its `dx`, and the limits stay 2 to 8 under the property, because there is no substitution. §7.12: exact values only. §7.13: AR order kept, ending with the option's full sentence and then "Answer : (A)". §7.14: one operation per line.
- ✓ The 1 mark is on the "Answer" line, as guide §2 says for Assertion–Reason. "Answer : (A)" is 12 characters, under the 40-character limit for a marked line.
- ✓ Rendered board (1280×720 frames 09, 15, 16): the stacked fractions, tags (1) and (2), the "(∵ …)" line, the Reason point and the green verdicts are readable, and nothing is cut off.
- Accepted, not a fix: the copy has 16 blocks, more than the 3 to 6 lines that exam-first.md gives for 1 mark. Guide §2 says an AR lesson "shows the bank's full check", and dropping a line would remove a step of the teachers' model answer.

## 4. Numbers recomputed (Python)

- I = ∫_{2}^{8} √(10−x)/(√x+√(10−x)) dx by Simpson's rule (n = 20000) = **3.0000**. The mirror integral ∫_{2}^{8} √x/(√(10−x)+√x) dx = **3.0000**.
- The two integrands add up to 1.0 at x = 2, 3.3, 5, 7.1 and 8, so 2I = ∫_{2}^{8} 1 dx.
- a+b = 2+8 = 10, which matches "10−x" in block 3. 8−2 = 6, and 6/2 = 3, which matches blocks 8 to 10 and the Assertion's claim "= 3".
- Ask tile `½`: (num₁+num₂)/(den+den) = 0.5 at x = 3. So "adding the denominators too" really gives ½.
- Every number on the copy, in the voice and in the options is correct. The answer (A) agrees with the teachers' model answer.

## 5. The asks against the copy

**s04 · tiles "(1) + (2): the two fractions add up to ?"**
- ✓ The right answer is `1`. It is not on the board when the ask opens, because block 7 `2I = ∫ 1 dx` is written only at "ans" (frame 07 shows the board stopping at "Adding (1) and (2),").
- ✓ `½` is a real mistake: it adds the denominators as well as the numerators, and it computes to ½.
- ✓ `2` is a real mistake: it takes each fraction as 1. Each fraction lies between 1/3 and 2/3 on [2, 8], so 2 is wrong.
- ✓ The nudges name the mistake without giving the answer.

**s05 · mcq + bet "Which option gets the 1 mark?"**
- ✓ The right answer is A. "⇒ I = 3" and "Hence, Assertion (A) is true." are not on the board when the ask opens: the board stops at "= 6" (frame 12).
- ✓ The trap is real: 6 is the value of 2I, not of I.
- ✓ B is a real mistake: it treats R as a formula only, but the copy uses R as the reason in the "(∵ …)" line.
- ✓ C is a real mistake: it reads R as f(x) = f(a+b−x), confusing the integrands with the integrals.
- ✓ D is a real mistake: it takes I = 6 ≠ 3.
- ✓ Each wrong option is wrong for the reason its nudge gives.
- ✓ The short option labels ("Both true; R explains A") are fine for the ask. The copy itself carries the option's full sentence (block 15).

## 6. Problems

None. No mark-earning line is missing or wrong, the marks add up to 1, and every fact and number checks.

Examiner verdict: PASS

Fixes: none (0).
