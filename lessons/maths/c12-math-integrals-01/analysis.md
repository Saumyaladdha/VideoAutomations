# Analysis · c12-math-integrals-01

Mathematics, Class 12 · Chapter 7 Integrals · 1 mark · Assertion–Reason (teachers' bank, Chapter 7 · Assertion–Reason Q1)

**Verdict on the teachers' answer: correct. No error found.** Every line was recomputed (section 9) and the property was read in NCERT. The answer of record stays as it is: **Answer : (A)**.

Three notes for the planner and the writer. None of them changes a word of the teachers' answer:

1. **Teachers' line 3 does not fit one board line.** With its reason and its tag it is 59 characters; a board line holds 44. It is laid out as the guide says (section 3): the "=" line ends with its tag `…(2)`, and the reason `(∵ …)` sits under it as a small line.
2. **Teachers' line 1 is at the limit.** "Assertion (A) : Let I = … …(1)" is 44 characters as shown and 50 by the validator's count (it warns above 44). The label "Assertion (A) :" therefore takes its own line and "Let I = … …(1)" the next.
3. **The copy is longer than a 1-mark copy usually is.** `exam-first.md` expects 3 to 6 lines for 1 mark; this check needs 16 blocks. The guide allows it ("the lesson shows the bank's full check"). The speech must still fit 40 to 110 s with 1 or 2 asks (`profile.json`), so Sir writes the routine lines quickly and stops only at the two decisions in section 7.

## 1. Pattern and format

- **Pattern:** `misconception-check`. It is an assertion and a reason, each to be judged true or false, and then the link between them.
- **Format:** `assertion-reason`: check A, check R, the link, then the answer with the option's full text. The 1 mark sits on the "Answer" line.
- **Why it is competency-based:** the Reason is a memorised property, but the Assertion cannot be judged by memory. The integrand has no simple antiderivative at this level. The student must **use** the property ∫_{a}^{b} f(x) dx = ∫_{a}^{b} f(a+b−x) dx on an integral whose limits are 2 and 8, not the familiar 0 and a. The student must see that a+b = 10 is the same 10 that sits inside the root, so that the integral and its mirror image add up to ∫ 1 dx.
- **Unfamiliar part:** limits that do not start at 0, and a verdict on a stated value (3) in place of "evaluate".

## 2. Answer

**Answer : (A)** Both (A) and (R) are true and (R) is the correct explanation of (A).

The value behind it: I = ∫_{2}^{8} {√{10−x}/√{x}+√{10−x}} dx = 3 (exact).

## 3. The copy, line by line

The teachers' model answer, in their order and their words. Marks: 1, on the last line.

| # | Block | Text on the board | Mark |
|---|---|---|---|
| 1 | `write` | `Assertion (A) :` | |
| 2 | `write` | `Let I = ∫_{2}^{8} {√{10−x}/√{x}+√{10−x}} dx …(1)` | |
| 3 | `write` | `I = ∫_{2}^{8} {√{10−(10−x)}/√{10−x}+√{10−(10−x)}} dx` | |
| 4 | `write` + `indent` | `= ∫_{2}^{8} {√{x}/√{10−x}+√{x}} dx …(2)` | |
| 5 | `write` + `size: "sm"` | `(∵ ∫_{a}^{b} f(x) dx = ∫_{a}^{b} f(a+b−x) dx)` | |
| 6 | `write` | `Adding (1) and (2),` | |
| 7 | `write` | `2I = ∫_{2}^{8} 1 dx` | |
| 8 | `write` + `indent` | `= 8−2` | |
| 9 | `write` + `indent` | `= 6` | |
| 10 | `write` | `⇒ I = 3` | |
| 11 | `write` (green) | `Hence, Assertion (A) is true.` | |
| 12 | `point` | head: `Reason (R)` · text: `∫_{a}^{b} f(x) dx = ∫_{a}^{b} f(a+b−x) dx is a standard property of definite integrals.` | |
| 13 | `write` (green) | `Hence, Reason (R) is true.` | |
| 14 | `write` + `wrap` | `Since Assertion (A) has been obtained by applying this property, Reason (R) is the correct explanation of Assertion (A).` | |
| 15 | `write` + `wrap` | `Hence, both (A) and (R) are true and (R) is the correct explanation of (A).` | |
| 16 | `write` | `Answer : (A)` | **1** |

Total: 1 mark.

How this maps to the teachers' 13 lines:
- Their line 1 is blocks 1 and 2 (note 2 above). Their line 3 is blocks 4 and 5 (note 1 above). Their "Reason (R)" line holds two sentences; they are blocks 12 and 13, as in the guide's assertion–reason model (a `point`, then the verdict line).
- All other lines are one block each, unchanged.

Things the writer must keep:
- **The tags are seen being added.** `…(1)` is written with block 2 and `…(2)` with block 4. When Sir says "Adding (1) and (2)", both tagged lines are marked, so the student sees which two lines are added.
- **Why the sum is 1.** The teachers go from "Adding (1) and (2)," straight to 2I = ∫_{2}^{8} 1 dx. Sir says the reason aloud while he writes block 7: the two fractions have the same denominator, √{x}+√{10−x}, and the numerators add up to that same denominator. No extra line is added to the copy.
- **Block 14 is 120 characters.** It is over the 110 the schema suggests for a wrapped line but under the validator's limit of 130. Keep the teachers' wording.
- No `+ C` anywhere: every integral here is definite. Every ∫ has its `dx`.

## 4. Concepts

1. **Property P_3 of definite integrals:** ∫_{a}^{b} f(x) dx = ∫_{a}^{b} f(a+b−x) dx. Every x in the integrand is replaced by a+b−x; the limits and the value stay the same. Here a+b = 2+8 = 10.
2. **Add the integral to its mirror image:** when f(x) + f(a+b−x) = 1, then 2I = ∫_{a}^{b} 1 dx = b−a, so I = {b−a/2}. Here I = {6/2} = 3.

The student must already know: what the lower and upper limits are; that ∫_{a}^{b} 1 dx = b−a; how to add two fractions with the same denominator; what "R is the correct explanation of A" means in an assertion–reason question.

## 5. The trap

Two places, both in the question's own words.

- **"∫_{2}^{8}" next to "f(a+b−x)".** Most practice sums run from 0 to a, where x is replaced by a−x. Here the lower limit is 2, so the replacement is a+b−x = 10−x, not 8−x. The "√{10−x}" printed in the Assertion is the clue: its 10 is 2+8.
- **"= 3".** Adding the two integrals gives 2I = 6. The Assertion states I, so the value to compare with is 3, not 6. A student who stops at 6 marks the Assertion false.

A third, smaller one sits in the options: **"(R) is the correct explanation of (A)"**. Here R is the very step that produces A (block 5 quotes it as the reason), so the link holds. Students who have learnt "both true, but not the reason" as the usual twist pick (B).

## 6. Real mistakes

| # | What the student does | Wrong result | Option it leads to |
|---|---|---|---|
| 1 | Adds (1) and (2), gets 6, and forgets that the left side is 2I | I = 6, "A is false" | (D) |
| 2 | Replaces x by b−x = 8−x (the 0-to-a habit) | Integrand {√{2+x}/√{8−x}+√{2+x}}; the two do not add up to 1 (the sum is 1.1044 at x = 3), so the sum is stuck. The student guesses "A is false" | (D) |
| 3 | Evaluates ∫_{2}^{8} 1 dx with the upper limit only, or adds the limits | 2I = 8, I = 4; or 2I = 10, I = 5; "A is false" | (D) |
| 4 | Applies the property and also turns the limits round (8 to 2) with no minus sign | I = −I, so I = 0; "A is false" | (D) |
| 5 | Reads R as "f(x) = f(a+b−x)" and tests it with a value: f(2) = {2/3} but f(8) = {1/3} | "R is false" (the property is about the integrals, not the integrands) | (C) |
| 6 | Finds both true, but calls R "only a formula", not a reason | Both true, R not the explanation | (B) |

Wrong choices for "x is replaced by …": 8−x (b−x), 6−x (b−a), −x. The right one is 10−x.

## 7. Where marks are won or lost

The whole mark rides on one letter, so the asks sit on the two decisions behind that letter. The profile allows 1 or 2 asks for 1 mark.

- **Ask 1, on block 3: "x is replaced by what?"** This is the decision of the sum. Right: 10−x, because a+b = 2+8. Wrong options: 8−x (mistake 2), 6−x, −x. `tiles` or `mcq` fits. Block 3 must not be on the board before this ask.
- **Ask 2, the final answer (block 16): which option?** It comes after block 10 (⇒ I = 3) and the property line of block 12. Each wrong option is a real mistake: (D) from I = 6 (mistake 1), (C) from reading R as f(x) = f(a+b−x) (mistake 5), (B) from "R is only a formula" (mistake 6). The verdict lines 11, 13, 14 and 15 are written after the student answers.

If only one ask fits the time, keep Ask 2; the final answer is always the student's.

Not asked: 8−2 = 6 and 6 ÷ 2 = 3 (routine); "is A true?" straight after ⇒ I = 3 (obvious from the line above); reading the four options aloud (they are the same in every assertion–reason question).

The trap is named early, when Sir reads the question: "limits 2 se 8 hain, zero se nahi" and "Assertion I ki value bol raha hai". It is confirmed at block 10. Sir never announces 6 as the answer.

A hook that fits (guide, section 5): "Ugly integral. Add it to its mirror image and it becomes ∫ 1 dx."

## 8. Figures and tables

- **No figure and no table.** `figure_needs` is empty, the teachers' answer has none, and a 1-mark lesson has no time for one. A graph of the two integrands as mirror images about x = 5 would be a side topic; leave it out.
- **The question card** shows the Assertion, the Reason and the four options as printed. Mark with `underline`: the limits "2" and "8", and "10−x". Mark with `highlight`: "= 3" and "f(a+b−x)".
- **Typing:** integrals as `∫_{2}^{8} … dx`; each fraction stacked, `{√{10−x}/√{x}+√{10−x}}`; roots with a bar, `√{10−x}`; the real minus "−". Block 3 is the tallest and widest line (27 characters as shown, 38 by the validator's count), so it fits.
- **Hidden until asked:** block 3 until Ask 1; blocks 11 and 13 to 16 (the verdicts and the answer) until Ask 2. The value 3 on the question card is the claim under test; Sir does not call it the answer before block 10.

## 9. Checks

**Facts checked against NCERT.** Mathematics Part II, Class 12, Chapter 7 Integrals (official PDF `lemh201.pdf` from ncert.nic.in, Reprint 2026-27; the look-up tool `ncert.py` does not hold Mathematics):
- Section 7.10 "Some Properties of Definite Integrals", page 274: "P_3 : ∫_a^b f(x) dx = ∫_a^b f(a+b−x) dx", with the note "P_4 is a particular case of P_3". So the Reason is true exactly as printed in the question.
- Proof of P_3, pages 274 to 275: "Let t = a + b – x. Then dt = – dx. When x = a, t = b and when x = b, t = a." The minus sign of dt and the swapped limits cancel; this is why mistake 4 is wrong.
- Example 33, page 278, is solved the same way as the teachers' answer: "Then, by P_3 I = … (2). Adding (1) and (2), we get 2I = …".
- The integrand is continuous on [2, 8] (x > 0 and 10−x > 0 there), so the property applies.

**Numbers recomputed in Python** (standard library only; Simpson's rule with 200000 strips).

```python
import math
from fractions import Fraction as F

a, b = 2, 8
f = lambda x: math.sqrt(10 - x) / (math.sqrt(x) + math.sqrt(10 - x))       # the integrand of (1)
g = lambda x: math.sqrt(x) / (math.sqrt(10 - x) + math.sqrt(x))             # the integrand of (2) = f(a+b-x)

def simpson(h, lo, hi, n=200000):
    w = (hi - lo) / n
    s = h(lo) + h(hi) + sum((4 if i % 2 else 2) * h(lo + i * w) for i in range(1, n))
    return s * w / 3

print('1. a + b =', a + b, '-> x is replaced by', a + b, '- x; the 10 inside the root is a + b:', a + b == 10)
print('2. integrand is defined on [2, 8]: x > 0 and 10 - x > 0 at both ends:', a > 0 and 10 - b > 0)
I1 = simpson(f, a, b); I2 = simpson(g, a, b)
print('3. (1) I by Simpson, 200000 strips      =', round(I1, 12))
print('   (2) integral of f(10 - x), 2 to 8    =', round(I2, 12), '-> (1) = (2):', abs(I1 - I2) < 1e-9)
print('4. f(x) + f(10 - x) at x = 2, 2.5, ..., 8:', sorted({round(f(a + k * 0.5) + g(a + k * 0.5), 12) for k in range(13)}))
print('   g(x) is f(10 - x) at the same points:', all(abs(g(x) - f(10 - x)) < 1e-12 for x in [2, 3.3, 5, 6.1, 8]))
print('5. 2I = integral of 1 dx, 2 to 8 = 8 - 2 =', b - a, '-> I =', F(b - a, 2))
print('   Assertion says I = 3:', abs(I1 - 3) < 1e-9 and F(b - a, 2) == 3)

print('Reason (R): the property, tested on other functions and limits (Simpson):')
for name, h, lo, hi in [('x^2, 1 to 4', lambda x: x * x, 1, 4), ('e^x, -1 to 2', math.exp, -1, 2), ('sin x, 0.5 to 3', math.sin, 0.5, 3), ('1/x, 2 to 8', lambda x: 1 / x, 2, 8)]:
    L = simpson(h, lo, hi, 20000); R = simpson(lambda x: h(lo + hi - x), lo, hi, 20000)
    print(f'   {name:16s} LHS = {L:.10f}  RHS = {R:.10f}  equal: {abs(L - R) < 1e-9}')

print('The wrong answers (for the options):')
print('   M1 stops at 2I = 6 and writes I =', b - a, '(not 3) -> "A is false" -> (D)')
h8 = lambda x: f(8 - x)                                                          # x replaced by b - x
print('   M2 replaces x by b - x = 8 - x: integrand becomes sqrt(2+x)/(sqrt(8-x)+sqrt(2+x));')
print('      its integral 2 to 8 =', round(simpson(h8, a, b - 1e-12, 20000), 6), '(not I = 3), and f(x) + f(8 - x) at x = 3, 5, 7 =', [round(f(x) + h8(x), 4) for x in (3, 5, 7)], '(not 1)')
print('   M3 integral of 1 dx, 2 to 8, taken as 8 (upper limit only): I =', F(8, 2), '; as 8 + 2: I =', F(8 + 2, 2), '-> (D)')
print('   M4 turns the limits round as well (8 to 2) with no minus sign: I = -I -> I = 0 -> (D)')
print('   M5 reads R as f(x) = f(a+b-x): f(2) =', round(f(2), 12), '= 2/3 ?', abs(f(2) - 2 / 3) < 1e-12, '; f(8) =', round(f(8), 12), '= 1/3 ?', abs(f(8) - 1 / 3) < 1e-12, '-> "R is false" -> (C)')
print('   M6 both true, but "R is only a formula" -> (B)')
```

Output:

```
1. a + b = 10 -> x is replaced by 10 - x; the 10 inside the root is a + b: True
2. integrand is defined on [2, 8]: x > 0 and 10 - x > 0 at both ends: True
3. (1) I by Simpson, 200000 strips      = 3.0
   (2) integral of f(10 - x), 2 to 8    = 3.0 -> (1) = (2): True
4. f(x) + f(10 - x) at x = 2, 2.5, ..., 8: [1.0]
   g(x) is f(10 - x) at the same points: True
5. 2I = integral of 1 dx, 2 to 8 = 8 - 2 = 6 -> I = 3
   Assertion says I = 3: True
Reason (R): the property, tested on other functions and limits (Simpson):
   x^2, 1 to 4      LHS = 21.0000000000  RHS = 21.0000000000  equal: True
   e^x, -1 to 2     LHS = 7.0211766578  RHS = 7.0211766578  equal: True
   sin x, 0.5 to 3  LHS = 1.8675750585  RHS = 1.8675750585  equal: True
   1/x, 2 to 8      LHS = 1.3862943611  RHS = 1.3862943611  equal: True
The wrong answers (for the options):
   M1 stops at 2I = 6 and writes I = 6 (not 3) -> "A is false" -> (D)
   M2 replaces x by b - x = 8 - x: integrand becomes sqrt(2+x)/(sqrt(8-x)+sqrt(2+x));
      its integral 2 to 8 = 3.742005 (not I = 3), and f(x) + f(8 - x) at x = 3, 5, 7 = [1.1044, 1.1044, 1.1456] (not 1)
   M3 integral of 1 dx, 2 to 8, taken as 8 (upper limit only): I = 4 ; as 8 + 2: I = 5 -> (D)
   M4 turns the limits round as well (8 to 2) with no minus sign: I = -I -> I = 0 -> (D)
   M5 reads R as f(x) = f(a+b-x): f(2) = 0.666666666667 = 2/3 ? True ; f(8) = 0.333333333333 = 1/3 ? True -> "R is false" -> (C)
   M6 both true, but "R is only a formula" -> (B)
```

The algebra behind check 4, by hand: {√{10−x}/√{x}+√{10−x}} + {√{x}/√{10−x}+√{x}} = {√{10−x}+√{x}/√{x}+√{10−x}} = 1.

**The model answer against the bank.** `question.json` → `model_answer` was compared line by line with the bank's text (`data/sme-cbq/raw/maths.recovered.txt`, lines 974 to 993): the same 13 lines, the same options, the same answer (A).

**Board widths.** Counted with `plain()` copied from `pipeline/steps/step05_validate/validate.py` (first number) and with stacked fractions taken as their longer half (second number). A board line holds 44.

```
 15 /  15  write       Assertion (A) :
 34 /  28  write       Let I = ∫_{2}^{8} {√{10−x}/√{x}+√{10−x}} dx …(1)
 50 /  44  (not used)  Assertion (A) : Let I = ∫_{2}^{8} {√{10−x}/√{x}+√{10−x}} dx …(1)
 38 /  27  write       I = ∫_{2}^{8} {√{10−(10−x)}/√{10−x}+√{10−(10−x)}} dx
 25 /  22  write >     = ∫_{2}^{8} {√{x}/√{10−x}+√{x}} dx …(2)
 33 /  33  write sm    (∵ ∫_{a}^{b} f(x) dx = ∫_{a}^{b} f(a+b−x) dx)
 59 /  56  (not used)  teachers' line 3 as one line, with its reason and tag
 19 /  19  write       Adding (1) and (2),
 13 /  13  write       2I = ∫_{2}^{8} 1 dx
  5 /   5  write >     = 8−2
  3 /   3  write >     = 6
  7 /   7  write       ⇒ I = 3
 29 /  29  write       Hence, Assertion (A) is true.
 10 /  10  point head  Reason (R)
 75 /  75  point text  ∫_{a}^{b} f(x) dx = ∫_{a}^{b} f(a+b−x) dx is a standard property of definite integrals.
 26 /  26  write       Hence, Reason (R) is true.
120 / 120  write wrap  Since Assertion (A) has been obtained by applying this property, …
 75 /  75  write wrap  Hence, both (A) and (R) are true and (R) is the correct explanation of (A).
 12 /  12  write [1]   Answer : (A)
```

The same script ran every copy line through the `never_on_screen` rules of `subjects/maths/profile.json`: no hits.

## 10. Words a student may not know

| Word | Meaning for the word card |
|---|---|
| Definite integral | An integral with a lower and an upper limit. Its value is a number, so it has no + C |
| Limits of integration | The two numbers on the integral sign: here 2 (lower) and 8 (upper) |
| Integrand | The function written between ∫ and dx |
| Property of definite integrals | A rule that changes the look of a definite integral but not its value |
| f(a+b−x) | The same function with every x replaced by a+b−x; here, by 10−x |
| Correct explanation | R is the correct explanation of A when A is obtained by using R |
