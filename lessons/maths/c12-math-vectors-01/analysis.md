# Analysis · c12-math-vectors-01

Mathematics, Class 12 · Chapter 10 Vector Algebra · teachers' bank, Chapter 10, Case Based Q3, part (iii) (a) · 2 marks

**Status: the question is clear, inside the syllabus, and the teachers' answer is correct.** Every line of the model answer was recomputed (see Checks); nothing in it is changed.

Three things the next steps must know:

1. **No error in the teachers' answer.** `3\hat{i}+3\hat{k}` is right, and each of the four "=" lines is right.
2. **One line is added, and it is said here, not done silently.** The bank's answer stops at `= 3\hat{i}+3\hat{k}`. The maths guide (section 2, and reviewer's list item 16) ends every part with a "Hence, …" sentence in the story's words, so the copy below adds one. It carries no new maths.
3. **The marks are split by the pipeline, not by the bank.** The bank prints "2" on the last line only. Following the guide's own 2-mark model (set-up line 1, "Hence" line 1), the copy puts 1 on the formula line and 1 on the "Hence" line.

## 1. Pattern and format

- **Pattern: `formula-numerical`.** One formula (the section formula for internal division), one substitution, one exact answer. There is no chain of linked decisions, so it is not `multi-step-numerical`.
- **Format: `numerical`.** The copy is: a "Let" line, the part label, the formula with its values, one operation per line, the answer and a "Hence" sentence. In Mathematics the `given` block is optional (`profile.json`); the teachers open with a "Let …" line, so the copy does the same and has no `given` block.
- **Length for 2 marks:** main path 80 to 165 s, 6 to 8 lines on the copy, 1 to 2 asks. The copy below has 7 lines and a heading.
- **What is competency-based here, said plainly.** The concept is the section formula. The unfamiliar situation is a drone's straight path from P to Q, with a checkpoint R to be placed on it, and positions measured from a control station (the origin). The student has to read "divides PQ internally in the ratio 2:1" as PR : RQ = 2 : 1 and turn it into weights on two position vectors. Taken alone, this part is routine working: the story even names the formula ("using the section formula"). So the formula is not the decision. The decision is **which vector takes the 2**, and that the sign is "+" because the division is internal.

## 2. Answer

Position vector of R = `3\hat{i}+3\hat{k}`.

Conclusion sentence: "Hence, the position vector of the checkpoint R is `3\hat{i}+3\hat{k}`."

No unit: the question gives none, and a position vector is not a distance. R is the point (3, 0, 3); it lies on PQ, twice as far from P as from Q.

## 3. The copy, line by line

The teachers' order and wording, re-verified. `write >` is a `write` with `"indent": 1`; `(wrap)` is `"wrap": true`; `[1]` is the mark on that block.

```
write (wrap)  Let \vec{p} = \hat{i}+2\hat{j}−\hat{k} and \vec{q} = 4\hat{i}−\hat{j}+5\hat{k}.
heading       (iii) (a)
write (wrap)  Position vector of R, dividing PQ internally in the ratio 2:1,
write >       = {2\vec{q}+1⋅\vec{p}/2+1}                                              [1]
write >       = {(8\hat{i}−2\hat{j}+10\hat{k})+(\hat{i}+2\hat{j}−\hat{k})/3}
write >       = {9\hat{i}+0\hat{j}+9\hat{k}/3}
write >       = 3\hat{i}+3\hat{k}
write (wrap)  Hence, the position vector of the checkpoint R is 3\hat{i}+3\hat{k}.    [1]
```

Marks: 1 + 1 = 2.

Notes on the lines:

- **Line 1** is the teachers' line as it stands. `\vec{p}` and `\vec{q}` are the position vectors of P and Q; Sir says so as he writes it.
- **The formula line** is the formula already holding its values: 2 on `\vec{q}`, 1 on `\vec{p}`, 2+1 below. `1⋅\vec{p}` is the teachers' way of showing the "1" of 2:1. The "⋅" here is plain multiplication by the number 1, not a dot product; Sir reads it "one into p".
- **The general formula is not on the teachers' copy.** If the planner wants it on the board, it goes under the formula line as one small reason line, and it is an addition: `(∵ \vec{r} = {m\vec{q}+n\vec{p}/m+n}, here m:n = 2:1)` with `"size": "sm"`. Default: leave it out and let Sir say it; the copy then stays at 7 lines.
- **The line `= {9\hat{i}+0\hat{j}+9\hat{k}/3}` keeps `0\hat{j}`**, as the teachers write it: −2 + 2 = 0 is shown, then it drops out of the answer. Do not skip this line.
- **The "Hence" line** is the added line (see the top). It is a wrapped, marked line of 56 characters; the guide's models mark wrapped "Hence" lines of this length. If the validator objects, the short form is `Hence, position vector of R is 3\hat{i}+3\hat{k}.` (37 characters).
- **Width.** By the validator's count every line fits: the widest unwrapped line, the long fraction, counts 22 of 44 characters (a stacked fraction counts as its longer row). `question.json` expects this line to be too wide; the count says it is not. The caps and the stacking still make it the tallest and widest line of the copy, so the build test should look at it on a small phone. If it overflows there, use `"size": "sm"`; do not break the numerator over two lines.
- **Markup.** The board's parser handles a `\hat{…}` inside a `{…/…}` fraction (it works from the innermost braces outward), so these lines can be typed exactly as above.

## 4. Concepts

- **Section formula, internal division** (NCERT Class 12, Chapter 10, section 10.5.3, Case I): if R divides PQ internally in the ratio m : n, that is PR : RQ = m : n, then the position vector of R is `{m\vec{q}+n\vec{p}/m+n}`, where `\vec{p}` and `\vec{q}` are the position vectors of P and Q. Each end's vector is multiplied by the part that lies next to the *other* end.
- **Position vector:** the vector from the origin (here the control station) to the point. The answer is a position vector, not the vector `\vec{PR}`.

The student must already know: how to multiply a vector by a number and add two vectors component by component; that a ratio 2:1 on PQ is read from P, so PR is the 2 and RQ is the 1.

## 5. The trap

The words: **"divides PQ internally in the ratio 2:1"**.

- "2:1" on "PQ" means PR : RQ = 2 : 1. The 2 belongs to the part next to P, yet in the formula the 2 multiplies `\vec{q}`, the far end. Students put the 2 on `\vec{p}` because P and 2 both come first. A quick sense check catches it: PR is the longer part, so R is nearer Q, so `\vec{q}` must have the bigger weight.
- "internally" fixes the "+" signs, above and below. The same story has an OR part with "externally", where both become "−".
- "position vector of the point R": the answer is measured from the origin, not from P.

## 6. Real mistakes

Each wrong result was computed (see Checks).

| # | What the student does | Wrong line | Wrong answer |
|---|---|---|---|
| M1 | Puts the 2 on `\vec{p}` (the weights swapped) | `{2\vec{p}+1⋅\vec{q}/2+1}` | `2\hat{i}+\hat{j}+\hat{k}`: this is the point that divides PQ in 1:2, nearer P |
| M2 | Uses the external-division formula | `{2\vec{q}−1⋅\vec{p}/2−1}` | `7\hat{i}−4\hat{j}+11\hat{k}`: a point outside PQ (the S of the OR part) |
| M3 | Takes "divides PQ" as the mid-point | `{\vec{p}+\vec{q}/2}` | `{5/2}\hat{i}+{1/2}\hat{j}+2\hat{k}` |
| M4 | Right numerator, wrong denominator: forgets to divide by 2+1, or divides by 2 | `2\vec{q}+\vec{p}` or `{2\vec{q}+\vec{p}/2}` | `9\hat{i}+9\hat{k}` or `{9/2}\hat{i}+{9/2}\hat{k}` |
| M5 | Finds the vector `\vec{PR}` = `{2/3}\vec{PQ}` and stops, without adding `\vec{p}` | `{2/3}(3\hat{i}−3\hat{j}+6\hat{k})` | `2\hat{i}−2\hat{j}+4\hat{k}` |
| M6 | A sign slip while adding: −2`\hat{j}`+2`\hat{j}` taken as −4`\hat{j}` | `{9\hat{i}−4\hat{j}+9\hat{k}/3}` | `3\hat{i}−{4/3}\hat{j}+3\hat{k}` |

Slips that cost presentation, not the value: caps left off (`3i+3k`); the answer written as a point "R = (3, 0, 3)" when a position vector is asked. Leaving the answer as `3\hat{i}+0\hat{j}+3\hat{k}` is not wrong; the teachers drop the zero term.

## 7. Where marks are won or lost

Two marked lines, and both need a decision, so both are the student's. Two asks, the most a 2-mark lesson takes.

1. **The formula line `= {2\vec{q}+1⋅\vec{p}/2+1}` [1]: which vector takes the 2.** This is the one real decision of the question and where most marks are lost. Wrong options are the exact mistakes: M1 (weights swapped), M2 (external formula), M3 (mid-point). The figure of PQ with R nearer Q is the hint, so the student can find the answer instead of being told.
2. **The final value [1].** The student gives `3\hat{i}+3\hat{k}` after Sir has written the two working lines in full. Tiles fit (the guide's choice for a final value), or options built from M4 (`9\hat{i}+9\hat{k}`, the division by 3 forgotten) and M6 (`3\hat{i}−{4/3}\hat{j}+3\hat{k}`), with M5 (`2\hat{i}−2\hat{j}+4\hat{k}`) as a third.

Sir writes, in full and without an ask: the "Let" line, the sentence "Position vector of R, …", the substitution line and the line with `0\hat{j}`. They are routine once the formula is chosen. Do not ask anything about parts (i), (ii) or the OR part (iii) (b): they are not in this lesson.

On the question card: underline the two position vectors, "internally" and "2:1" (the data); highlight "position vector of the point R" (what is asked).

## 8. Figures and tables

**Tables:** none.

**Figure: one, optional, small.** The bank prints no figure and the copy earns no mark for one, so it is a teaching picture above the copy, not a line of the copy. It is worth having because it makes the trap visible: R sits nearer Q.

- **What it shows:** the segment PQ as a flat line, cut into three equal parts, with R at the second cut from P. Labels: P with `\vec{p}`, Q with `\vec{q}`, R; "2 parts" under PR and "1 part" under RQ.
- **Exact values** (computed in Checks), viewBox `0 0 400 150`: P at x = 40, the first cut at x = 146.67, R at x = 253.33, Q at x = 360, all on y = 84. PR : RQ = 213.33 : 106.67 = 2 : 1, exactly as in space (|PR| = 2√6, |RQ| = √6, |PQ| = 3√6; these lengths are not asked and are not written on the figure).
- **Where it comes from:** a computed SVG, written by a Python script kept in the lesson folder (`fig_pq.py`, as `figure-guide.md` asks). The script asserts R = (3, 0, 3) and (x_R − x_P) = 2(x_Q − x_R) before it writes the figure.
- **Parts (`data-p`), in the order Sir names them:** `seg` (the line PQ), `P`, `Q`, `cuts` (the two marks that make three equal parts), `R`, `two` ("2 parts"), `one` ("1 part"), `ans` (the label `3\hat{i}+3\hat{k}` at R).
- **What must stay hidden:** `ans` until the final-value ask is over. Any tag that shows a weight on a vector ("×2" at Q, "×1" at P), if one is drawn, until the formula ask is over. `R`, `two` and `one` may be shown before the formula ask: they only restate the question's "2:1", and seeing R nearer Q is the hint the student should work from.
- **Limits:** the real PQ is a line in space; the picture is flat, so no coordinates are read off it. A true 3-D drawing is not possible on this board and is not needed.

## 9. Checks

**Numbers.** Every line of the teachers' answer, the claim that R is the 2:1 point (tested without the formula: `\vec{PR}` = 2`\vec{RQ}`), the formula itself for several ratios, every wrong answer of section 6, the figure's positions and the width of every board line were computed with exact fractions. All asserts pass.

**Facts, against NCERT.** Mathematics Part II, Class 12, Chapter 10 "Vector Algebra", section 10.5.3 "Section formula", pages 352 to 353 (the official PDF `lemh204.pdf` from ncert.nic.in, Reprint 2026-27; the NCERT look-up tool does not hold Mathematics).

- Case I reads: "the position vector of the point R which divides P and Q internally in the ratio of m : n is given by …". The wording and the letters P, Q, R, m : n match the bank.
- Example 11 of the same section is this very task: "Find the position vector of a point R which divides the line joining P and Q in the ratio 2:1, (i) internally, and (ii) externally."
- One limit, said plainly: NCERT prints the formula as an equation image, and the text taken from the PDF does not include it. So the formula `{m\vec{q}+n\vec{p}/m+n}` was not read off the page; it was proved in the code below (it gives n·`\vec{PR}` = m·`\vec{RQ}` for every ratio tried).
- The section is in the current reprint, so the topic is inside the syllabus.

**Markup.** `pipeline/player/kit.js` (function `MX`) turns `\vec{…}` and `\hat{…}` into tokens before it stacks a `{…/…}` fraction, so a vector inside a numerator is drawn correctly. No rule of `never_on_screen` in `subjects/maths/profile.json` fires on any line of the copy.

Code:

```python
from fractions import Fraction as F
import json, re, math

p = (1, 2, -1)          # position vector of P
q = (4, -1, 5)          # position vector of Q
add = lambda a, b: tuple(x + y for x, y in zip(a, b))
sub = lambda a, b: tuple(x - y for x, y in zip(a, b))
mul = lambda k, a: tuple(F(k) * x for x in a)
def show(v):
    out = ''
    for c, u in zip(v, 'ijk'):
        if c == 0: continue
        c = F(c); s = '−' if c < 0 else ('+' if out else ''); a = abs(c)
        out += s + ('' if a == 1 else str(a)) + u
    return out or '0'

print('--- the teachers\' lines ---')
two_q = mul(2, q); one_p = mul(1, p)
print('2q            =', two_q, ' (bank: 8i−2j+10k)');   assert two_q == (8, -2, 10)
num = add(two_q, one_p)
print('2q + 1.p      =', num, ' (bank: 9i+0j+9k)');      assert num == (9, 0, 9)
r = mul(F(1, 3), num)
print('R = (2q+p)/3  =', r, '->', show(r), ' (bank: 3i+3k)'); assert r == (3, 0, 3)

print('--- is R really the 2:1 point? (independent of the formula) ---')
PQ, PR, RQ = sub(q, p), sub(r, p), sub(q, r)
print('PQ =', PQ, ' PR =', PR, ' RQ =', RQ)
assert PR == mul(2, RQ)                      # PR = 2 RQ as vectors: same direction, so R is between P and Q
assert PR == mul(F(2, 3), PQ)                # R is two-thirds of the way from P
L = lambda v: sum(x * x for x in v)
print('|PQ|^2 =', L(PQ), ' |PR|^2 =', L(PR), ' |RQ|^2 =', L(RQ), ' -> |PR|:|RQ| =', math.sqrt(L(PR) / L(RQ)), ': 1')
assert L(PQ) == 54 and L(PR) == 24 and L(RQ) == 6
print('R is nearer Q:', L(RQ) < L(PR))

print('--- the formula in general: r = (m q + n p)/(m+n) gives n.PR = m.RQ ---')
for m, n in [(2, 1), (1, 2), (3, 5), (7, 4)]:
    rr = mul(F(1, m + n), add(mul(m, q), mul(n, p)))
    assert mul(n, sub(rr, p)) == mul(m, sub(q, rr))
print('true for m:n = 2:1, 1:2, 3:5, 7:4')

print('--- wrong answers (the mistakes) ---')
w = {
 'M1 weights swapped (2p+q)/3':            mul(F(1, 3), add(mul(2, p), q)),
 'M2 external formula (2q−p)/(2−1)':       sub(mul(2, q), p),
 'M3 mid-point (p+q)/2':                   mul(F(1, 2), add(p, q)),
 'M4 not divided by 3: 2q+p':              add(mul(2, q), p),
 'M4b divided by 2: (2q+p)/2':             mul(F(1, 2), add(mul(2, q), p)),
 'M5 vector PR = (2/3)PQ, p not added':    mul(F(2, 3), sub(q, p)),
 'M6 j slip: −2j+2j taken as −4j':         mul(F(1, 3), (9, -4, 9)),
 'M6b k slip: 10k−k taken as 11k':         mul(F(1, 3), (9, 0, 11)),
}
for k, v in w.items():
    print(f'{k:42s} = {tuple(str(x) for x in v)} -> {show(v)}')
    assert v != r
assert w['M1 weights swapped (2p+q)/3'] == (2, 1, 1)
assert w['M2 external formula (2q−p)/(2−1)'] == (7, -4, 11)
assert w['M3 mid-point (p+q)/2'] == (F(5, 2), F(1, 2), 2)
assert w['M5 vector PR = (2/3)PQ, p not added'] == (2, -2, 4)
m1 = w['M1 weights swapped (2p+q)/3']
assert sub(q, m1) == mul(2, sub(m1, p))      # M1 is the 1:2 point (nearer P)
print('M1 is the point that divides PQ in 1:2; all wrong answers differ from 3i+3k')

print('--- the figure (flat picture of PQ), viewBox 0 0 400 150 ---')
xP, xQ, y = 40, 360, 84
xR = xP + F(2, 3) * (xQ - xP); xT = xP + F(1, 3) * (xQ - xP)
print('P x =', xP, ' third-mark x =', round(float(xT), 2), ' R x =', round(float(xR), 2), ' Q x =', xQ, ' y =', y)
assert (xR - xP) == 2 * (xQ - xR)

print('--- width of every board line (validate.py plain(); a line holds 44, a marked line 40, wrap 130) ---')
def plain(t):
    t = str(t)
    t = re.sub(r'\\(?:mat|det)\{([^{};]*)[^{}]*\}', lambda m: '[' + m.group(1).replace(',', ' ') + ']', t)
    t = re.sub(r'\\(?:to|eq)\{([^{}]*)\}(?:\{[^{}]*\})?', lambda m: ' →' + m.group(1)[:8] + ' ', t)
    t = re.sub(r'\\(?:vec|hat|bar|lim)\{([^{}]*)\}', r'\1', t)
    for _ in range(3): t = re.sub(r'\{([^{}/]+)/([^{}]+)\}', lambda m: max(m.group(1), m.group(2), key=len), t)
    t = re.sub(r'\*\*|__', '', t)
    return re.sub(r'[_^{}]', '', t)
lines = [
 ('wrap', r'Let \vec{p} = \hat{i}+2\hat{j}−\hat{k} and \vec{q} = 4\hat{i}−\hat{j}+5\hat{k}.'),
 ('wrap', r'Position vector of R, dividing PQ internally in the ratio 2:1,'),
 ('mark', r'= {2\vec{q}+1⋅\vec{p}/2+1}'),
 ('sm',   r'(∵ \vec{r} = {m\vec{q}+n\vec{p}/m+n}, here m:n = 2:1)'),
 ('line', r'= {(8\hat{i}−2\hat{j}+10\hat{k})+(\hat{i}+2\hat{j}−\hat{k})/3}'),
 ('line', r'= {9\hat{i}+0\hat{j}+9\hat{k}/3}'),
 ('line', r'= 3\hat{i}+3\hat{k}'),
 ('wrap+mark', r'Hence, the position vector of the checkpoint R is 3\hat{i}+3\hat{k}.'),
]
prof = json.load(open('/Users/saumyaladdha/newFlow/physics/subjects/maths/profile.json'))
for kind, t in lines:
    n = len(plain(t)); lim = 130 if 'wrap' in kind else (40 if kind == 'mark' else 44)
    bad = [msg for rx, msg in prof['never_on_screen'] if re.search(rx, t)]
    print(f'{n:3d}/{lim:<3d} {kind:9s} {t}', ('  !! ' + '; '.join(bad)) if bad else '')
    assert n <= lim and not bad and t.count('{') == t.count('}')
print('all lines fit; no never_on_screen rule fires; braces balance')
```

Output:

```
--- the teachers' lines ---
2q            = (Fraction(8, 1), Fraction(-2, 1), Fraction(10, 1))  (bank: 8i−2j+10k)
2q + 1.p      = (Fraction(9, 1), Fraction(0, 1), Fraction(9, 1))  (bank: 9i+0j+9k)
R = (2q+p)/3  = (Fraction(3, 1), Fraction(0, 1), Fraction(3, 1)) -> 3i+3k  (bank: 3i+3k)
--- is R really the 2:1 point? (independent of the formula) ---
PQ = (3, -3, 6)  PR = (Fraction(2, 1), Fraction(-2, 1), Fraction(4, 1))  RQ = (Fraction(1, 1), Fraction(-1, 1), Fraction(2, 1))
|PQ|^2 = 54  |PR|^2 = 24  |RQ|^2 = 6  -> |PR|:|RQ| = 2.0 : 1
R is nearer Q: True
--- the formula in general: r = (m q + n p)/(m+n) gives n.PR = m.RQ ---
true for m:n = 2:1, 1:2, 3:5, 7:4
--- wrong answers (the mistakes) ---
M1 weights swapped (2p+q)/3                = ('2', '1', '1') -> 2i+j+k
M2 external formula (2q−p)/(2−1)           = ('7', '-4', '11') -> 7i−4j+11k
M3 mid-point (p+q)/2                       = ('5/2', '1/2', '2') -> 5/2i+1/2j+2k
M4 not divided by 3: 2q+p                  = ('9', '0', '9') -> 9i+9k
M4b divided by 2: (2q+p)/2                 = ('9/2', '0', '9/2') -> 9/2i+9/2k
M5 vector PR = (2/3)PQ, p not added        = ('2', '-2', '4') -> 2i−2j+4k
M6 j slip: −2j+2j taken as −4j             = ('3', '-4/3', '3') -> 3i−4/3j+3k
M6b k slip: 10k−k taken as 11k             = ('3', '0', '11/3') -> 3i+11/3k
M1 is the point that divides PQ in 1:2; all wrong answers differ from 3i+3k
--- the figure (flat picture of PQ), viewBox 0 0 400 150 ---
P x = 40  third-mark x = 146.67  R x = 253.33  Q x = 360  y = 84
--- width of every board line (validate.py plain(); a line holds 44, a marked line 40, wrap 130) ---
 31/130 wrap      Let \vec{p} = \hat{i}+2\hat{j}−\hat{k} and \vec{q} = 4\hat{i}−\hat{j}+5\hat{k}. 
 62/130 wrap      Position vector of R, dividing PQ internally in the ratio 2:1, 
  8/40  mark      = {2\vec{q}+1⋅\vec{p}/2+1} 
 29/44  sm        (∵ \vec{r} = {m\vec{q}+n\vec{p}/m+n}, here m:n = 2:1) 
 22/44  line      = {(8\hat{i}−2\hat{j}+10\hat{k})+(\hat{i}+2\hat{j}−\hat{k})/3} 
 10/44  line      = {9\hat{i}+0\hat{j}+9\hat{k}/3} 
  7/44  line      = 3\hat{i}+3\hat{k} 
 56/130 wrap+mark Hence, the position vector of the checkpoint R is 3\hat{i}+3\hat{k}. 
all lines fit; no never_on_screen rule fires; braces balance
```

## 10. Words a student may not know

- **position vector**: the vector from the origin to a point; here, from the control station to the drone's point.
- **with respect to (the origin)**: measured from that point.
- **divides internally**: the point lies on the segment, between P and Q.
- **divides externally**: the point lies on the line but outside the segment (the OR part, not taught here).
- **ratio 2:1**: PR is 2 parts when RQ is 1 part; PQ is 3 parts in all.
- **section formula**: the formula for the position vector of a point that divides a segment in a given ratio.
- **checkpoint**: a marked point on a route.
- **control station**: the place the drone is flown from; in this story it is the origin.
- **respectively**: in the same order (the first vector is for P, the second for Q).
