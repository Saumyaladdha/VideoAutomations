# Plan · c12-phy-moving-charges-01

Physics · Class 12 · Chapter 4 Moving Charges and Magnetism · 5 marks · Long answer (derivation 3 + numerical 2) · teachers' bank Q6.
Pattern `standard-derivation-or-proof` · format `derivation` · topic "Magnetic field on the axis of a circular loop".
Lesson title (header, 27 characters): **Field on the axis of a loop**. Source label: as `question.json` gives it ("Competency-based question · teachers' bank"); no year.

Built from `analysis.md` (the copy, the trap, the mistakes, the figure, all numbers checked there). The teachers' model answer is the answer of record. The four small corrections the analyst reported (unit on `1.732 × 10 cm`, `≈` on B_0, a word for N, the figure's current sense and second element) are used as the analysis gives them; nothing else in the bank's wording is changed.

## 1. Marks table

Six lines carry marks. Five of them hold a decision the student makes; the last answer is the student's.

| # | Mark step (line of the copy) | Marks | Who | How |
|---|---|---|---|---|
| 1 | `dB = {μ_{0}/4π} · {I dl/x^2 + R^2}` | ½ | **student** | Ask 1 (tiles): which distance the law needs, r^2 in terms of x and R. Sir then writes the line |
| 2 | Point "Resolve dB": perpendicular components are equal and opposite, so they cancel | 1 | **student** | Ask 2 (pick, the special one): taps on the figure the component that cancels, before the second element's dB is drawn |
| 3 | `B = {μ_{0}IR/4π(x^2 + R^2)^{3/2}} × 2πR` | 1 | **student** decides cos θ; Sir integrates | Ask 3 (mcq): cos θ from the figure. Sir writes ∮, takes the constants out, uses ∮dl = 2πR |
| 4 | `B = {μ_{0}IR^2/2(x^2 + R^2)^{3/2}}` | ½ | Sir | routine simplifying (2π/4π, R × R); told, with the direction sentence |
| 5 | `B_0 ≈ 1.26 × 10^{−3} T` | 1 | **student** picks the line for the centre; Sir does the arithmetic | Ask 4 (mcq): x = 0 and N turns in the result of (a) |
| 6 | `x ≈ 17.3 cm` | 1 | **student** | Ask 5 (tiles): the final value, from `(x^2 + R^2)^{1/2} = 2R` |

Total ½ + 1 + 1 + ½ + 1 + 1 = 5. Student: 5 of 6 mark steps (4½ of 5 marks), including the final calculation.

## 2. The copy on the board (the exam answer, in the teachers' order)

Blocks and wording are those of `analysis.md` section 3. Two steps the bank skips are added (marked "added"); both are on the analyst's list of skipped steps. Colours: blue working, green results, red only for the one trap line.

**(a) 3 marks**

| # | Block | Text | Mark | Scene | Written when |
|---|---|---|---|---|---|
| 1 | section title | (a) Field on the axis of a loop | | s02 | section opens |
| 2 | `fig` | `loop-axis`, part by part | | s02 to s07 | as Sir names each part |
| 3 | `point` | head "Field of one element" · text "By the Biot–Savart law, the element dl at the top of the loop gives at P" | | s03 | mid-sentence 0 |
| 4 | `write eq` | `dB = {μ_{0}/4π} · {I dl sin 90°/r^2}` | | s03 | mid-sentence 1 |
| 5 | `write eq` | `r^2 = x^2 + R^2` | | s03 | `ans` (Ask 1) |
| 6 | `write eq` | `dB = {μ_{0}/4π} · {I dl/x^2 + R^2}` | ½ | s03 | `ok:` |
| 7 | `write wrap`, sm | (dl is perpendicular to r for every element of the loop.) | | s03 | `ok:` |
| 8 | `point` | head "Resolve dB" · text "dB has a component dB_x = dB cos θ along the axis and dB_{⊥} = dB sin θ perpendicular to it. For diametrically opposite elements the perpendicular components are **equal and opposite**, so they **cancel**." | 1 | s04 | `ok:` (Ask 2) |
| 9 | `write sm` | Add the axial components: from the figure, | | s05 | mid-sentence 0 |
| 10 | `write eq` | `cos θ = {R/r} = {R/(x^2 + R^2)^{1/2}}` | | s05 | `ok:` (Ask 3) |
| 11 | `write eq` | `B = ∮dB cos θ` | | s06 | mid-sentence 0 |
| 12 | `write eq`, indent 1 | `= {μ_{0}I/4π(x^2 + R^2)} · {R/(x^2 + R^2)^{1/2}} ∮dl` | | s06 | mid-sentence 1 |
| 13 | `write sm` | Use ∮dl = 2πR: | | s06 | mid-sentence 3 |
| 14 | `write eq` | `B = {μ_{0}IR/4π(x^2 + R^2)^{3/2}} × 2πR` | 1 | s06 | mid-sentence 4 |
| 15 | `write eq`, green | `B = {μ_{0}IR^2/2(x^2 + R^2)^{3/2}}` | ½ | s07 | mid-sentence 0 |
| 16 | `write wrap`, green | The field is along the axis, in the direction given by the right-hand thumb rule. | | s07 | mid-sentence 2 |

**(b) 2 marks**

| # | Block | Text | Mark | Scene | Written when |
|---|---|---|---|---|---|
| 17 | section title | (b) Coil of 100 turns | | s08 | section opens |
| 18 | `given` | given: `N = 100` · `R = 10 cm = 0.1 m` · `I = 2 A`; asked: `field at the centre, B_0` · `x on the axis where B = {B_0/8}` | | s08 | mid-sentence 0 |
| 19 | `write sm` | Field at the centre (x = 0): | | s08 | mid-sentence 1 |
| 20 | `write eq` | `B_0 = {μ_{0}NI/2R}` | | s08 | `ans` (Ask 4) |
| 20a | `write sm` | N turns: N × the field of one loop | | s08 | `ok:` · the analyst's finding 3: the bank brings N in without a word |
| 21 | `write eq`, indent 1 | `= {4π × 10^{−7} × 100 × 2/2 × 0.1}` | | s09 | mid-sentence 0 |
| 21a | `write eq`, indent 1 | `= 4π × 10^{−4} T` | | s09 | mid-sentence 1 · **added**: the exact value, so 4 × 3.14 = 12.56 can be done by hand |
| 22 | `write eq`, green | `B_0 ≈ 1.26 × 10^{−3} T` | 1 | s09 | mid-sentence 2 |
| 23 | `write sm` | Point where B = {B_0/8}: | | s10 | mid-sentence 0 |
| 24 | `write eq` | `{B/B_0} = {R^3/(x^2 + R^2)^{3/2}} = {1/8}` | | s10 | mid-sentence 2 |
| 25 | `write eq` | `(x^2 + R^2)^{1/2} = 2R` | | s10 | mid-sentence 4 |
| T | `write sm`, **red** | 2R is r (wire to P), not x | | s11 | `ans` (Ask 5) · the trap line, not a copy line |
| 25a | `write eq` | `x^2 + R^2 = 4R^2` | | s11 | `ok:` · **added**: the squaring step, where the wrong "20 cm" is born |
| 26 | `write eq` | `x^2 = 3R^2 ⇒ x = √{3} R` | | s11 | `ok:` |
| 27 | `write eq`, indent 1 | `= 1.732 × 10 cm` | | s11 | `ok:` |
| 28 | `write eq`, green | `x ≈ 17.3 cm` | 1 | s11 | `ok:` |

Count: 22 working lines and sentences (the analysis's 20 plus 21a and 25a), 5 step labels, 1 figure. This is two above the "15 to 20" of a 5-mark copy; both extra lines are steps the guide forbids skipping ("never skips a step", "no calculator"). If the screen reviewer finds part (b) long, 21a goes first (Sir still says it); 25a stays.

All lines were measured with `plain()` of `validate.py`: the longest is line 9 (42); every marked line is under 40. The stacked 3/2 and 1/2 on lines 10, 12, 14, 15, 24, 25 are the smallest things on the board: the writer checks them on the 360 × 640 sheet.

Symbols: θ is only the angle between dB and the axis. The general law is never written with sin θ: the board writes `sin 90°` at once, as the bank does. I is current only. × is the multiplication sign; x is the distance.

## 3. Question card

`question.text` is the bank's text, unchanged, with these pieces:

```
(a) Using the [[bs|Biot–Savart law]], [[derive|derive the magnetic field]] at a point [[axis|on the axis]] of a circular loop of radius R carrying current I, [[x|at a distance x from its centre]]. (3)
(b) A coil of [[n|100 turns]] and [[rad|radius 10 cm]] carries [[cur|2 A]]. Find the [[b0|field at its centre]], and [[dist|the distance along the axis]] at which the field falls to [[eighth|one-eighth of this value]]. (2)
```

Sir underlines the givens (`bs`, `axis`, `x`, `n`, `rad`, `cur`) and highlights what is asked (`derive`, `b0`, `dist`, `eighth`). No circles. No figure on the card (the bank's question has none).

## 4. Sections and scenes

Six sections, eleven scenes, five asks. Pattern: T T A A A T T A T T A.

| Section | Scene | Tell / ask | What Sir explains or demonstrates | Written on the board | Ask kind + prompt | Options (✓ / the mistake each catches) | Why this ask, here |
|---|---|---|---|---|---|---|---|
| 1 · The question | s01 Read the question | tell (about 45 words) | Reads (a), then (b). Names the two parts: a derivation for 3, a numerical for 2. Says once, in context, that x is measured from the centre O | `question` at 0; `mark` underline `bs`, `axis`, `x`; highlight `derive`; underline `n`, `rad`, `cur`; highlight `b0`, `dist`, `eighth`, each on its word | | | |
| 2 · (a) Field on the axis of a loop | s02 Draw the figure | tell (about 50 words) | Draws first, as the guide says. The loop seen at an angle: near half solid, far half dashed. Centre O, radius R, current I. The axis through O, the point P on it, x from O to P. One small element dl at the top (current coming out of the page: ⊙), and r from dl to P | `fig` loop-axis at 0; `show` in this order: `loop`, `O` + `R`, `I`, `axis`, `P` + `xdim`, `dl`, `r`. `status` (blue): "x: from the centre O · r: from the element dl" | | | |
| | s03 Field of one element | **ask 1** (set-up about 50 words) | Names the law: Biot–Savart gives the field of one small element. Writes it with sin 90° and says why 90°: dl comes out of the page, r lies in the page (`status`: "dl ⊥ r, so sin 90° = 1"). Says the law needs r, the distance from the element to P, and the question gave only x and R | line 3 (point) at 0.4; line 4 at 1.3; `pulse` `dl`, `r` at 2.4. On `ans`: `show` `ra_O`, `tri`; line 5. `ok:`: line 6 [½]; line 7 | `tiles` · device `choose-formula` · "The law needs r. In x and R, r^2 is…" | `x^2`: took x, the distance from the centre, as the distance in the law (mistake 3; it makes dB infinite at the centre) · `(x + R)^2`: added the two lengths instead of using the right angle at O · `x^2 + R^2` ✓ | The ½ mark of line 6 hangs on this distance, and "at a distance x from its centre" is the trap phrase of part (a). It also plants r ≠ x, which decides the last mark of (b) |
| 3 · (a) Which part of dB survives? | s04 Resolve dB | **ask 2, the special one** (set-up about 55 words) | Bridge (caution): dB is not along the axis. Draws dB at P, perpendicular to r, tilted. Splits it into dB_x along the axis and dB_{⊥} perpendicular to it, with θ between dB and the axis. Then takes the element exactly opposite, at the bottom (⊗): same distance r, so the same size of dB, and its dB′ is perpendicular to its own r′. Asks before dB′ is drawn | `fig` loop-axis at 0 (carried, parts kept); `show` `dB` + `ra_P` at 0.5; `show` `dBx`, `dBp`, `proj`, `th` at 1.3 to 1.7; `show` `dl2`, `r2` at 2.3. On `ans`: `show` `dB2`, `dB2p`. `ok:`: `swap` hide `dBp`, `dB2p` → show `cancel`; `show` `sum`; `status` (green): "⊥ parts cancel in pairs · axial parts add"; line 8 (point) [1] | `pick` · device `predict-then-see` · "Tap the part of dB that cancels" | `dbx` "the part along the axis": the two axial parts point the same way, they add · `db` "the whole dB": then B would be zero on the axis; dB and dB′ are not opposite · `dbp` "the part ⊥ to the axis" ✓ | The largest mark of part (a), and the sentence students leave out (the hook). The answer is a place on the figure, so it is a pick; the student predicts, then sees dB′ drawn and the two perpendicular parts cancel |
| 4 · (a) Add round the loop | s05 cos θ from the figure | **ask 3** (set-up about 45 words) | Bridge (next step): only dB cos θ is left to add, so cos θ is needed in x and R. Points at two right angles already on the figure: dB is perpendicular to r, and the axis is perpendicular to R. Does not say where θ sits in the triangle | `fig` loop-axis at 0 (carried); line 9 at 0.5; `pulse` `ra_P`, `ra_O` at 2.3 and 2.7. On `ans`: `show` `th2` (θ at the top element, between R and r), `pulse` `tri`. `ok:`: line 10 | `mcq` · device `next-step` · "From the figure, cos θ is…" | `{R/r}` ✓ · `{x/r}`: took θ as the angle between r and the axis at P (mistake 1; it gives zero field at the centre) · `{R/x}`: that is a tan; a cos has the hypotenuse r below | Feeds the 1 mark of line 14. A real choice between R/r and x/r, and the bank only says "from the figure" |
| | s06 Add the axial parts | tell (about 65 words) | ∮ means: add over the whole loop, once round. Puts in dB and cos θ. μ_{0}, I, x and R are the same for every element, so they come out; only ∮dl stays inside. ∮dl is the full length of the loop, 2πR. The two powers, 1 and ½, make 3/2 | line 11 at 0.5; line 12 at 1.4; `pulse` `loop` at 3.2; line 13 at 3.4; line 14 [1] at 4.4 | | | |
| | s07 The result and its direction | tell (about 40 words) | 2π over 4π leaves 2 below; R × R is R^2: the result. Then the direction, which every field answer needs: curl the right hand's fingers along the current, the thumb gives B, along the axis. Banks part (a): 3 marks | line 15 [½] green at 0.6; `swap` hide `dB`, `dBx`, `dB2`, `cancel`, `sum`, `proj`, `th`, `ra_P` → show `Bax` at 2.2; line 16 at 2.4 | | | |
| 5 · (b) Coil of 100 turns | s08 Given, and the field at the centre | **ask 4** (set-up about 50 words) | Given and To find first; R is changed to metres here, once. Names the trap at To find: the second answer is a distance **along the axis**. First job: the centre. Two facts, stated without working them out: the result of (a) is for one loop, at any x; the coil has 100 turns and the point is the centre | `given` at 0.4; line 19 at 1.5. On `ans`: line 20. `ok:`: line 20a | `mcq` · device `choose-formula` · "Which line gives B_0 at the centre of the coil?" | `{μ_{0}I/2R}`: N left out (mistake 4: 1.26 × 10^{−5} T) · `{μ_{0}NI/2πR}`: the straight-wire form (mistake 5: 4 × 10^{−4} T) · `{μ_{0}NI/2R}` ✓ | 1 mark. The student must put x = 0 in their own result and decide what N turns do; the bank does both silently. The arithmetic is Sir's (the guide cuts arithmetic asks) |
| | s09 B_0 | tell (about 50 words) | Puts in the values. 100 × 2 = 200 over 0.2 is 1000, so 4π × 10^{−4} T. 4 × 3.14 = 12.56: about 1.26 × 10^{−3} T; "≈" because it is rounded; the unit is tesla | line 21 at 0.4; line 21a at 1.6; line 22 [1] green at 2.5 | | | |
| 6 · (b) Where B is one-eighth | s10 The ratio | tell (about 65 words) | Bridge (bank and point ahead): B_0 is banked; now the point where B = B_0/8. One-eighth is a ratio, so no number goes in yet. B of the coil at x, divided by B_0: μ_{0}, N, I and the 2 cancel, and R^2 × R is R^3. Then the step students skip: the cube root of both sides. 8 is 2^3, so 1/8 becomes 1/2, and the power 3/2 becomes 1/2 | `fig` loop-axis at 0 (carried) with `hide` `Bax`, `th2`, `dl2`, `r2` (a clean figure: loop, O, R, axis, P, x, dl, r, triangle); line 23 at 0.5; line 24 at 2.5; line 25 at 4.5 | | | |
| | s11 From 2R to x | **ask 5** (set-up about 30 words) | Bridge (caution, without the number): the left side is not x alone, and the question asked x, along the axis. R is 10 cm | `pulse` `xdim` at 1.4. On `ans`: line T (red), `show` `lab_r`, `pulse` `r`. `ok:`: lines 25a, 26, 27, 28 [1]; `show` `lab_x`; `status` (green): "r = 2R = 20 cm · x = √3 R ≈ 17.3 cm" | `tiles` · device `compute` · "The distance along the axis, x, comes to…" | `20 cm`: stopped at 2R, which is r, from the wire to P (mistake 6) · `17.3 cm` ✓ · `10 cm`: did not square the 2, or read the left side as x + R (mistake 7) · `30 cm`: reached x^2 = 3R^2 and wrote x = 3R, the root forgotten | The final answer, always the student's. Three of the four tiles are where real copies stop |

**End** (about 50 words). `end.title`: "Loop axis: x = √{3} R ≈ 17.3 cm". Sir says the three points in the order of `remember`, then the real-life link as his last sentence.

`remember` (each written as he says it, `end.remember_at`):
1. `Write it: ⊥ components cancel in pairs`
2. `Law uses r: r^2 = x^2 + R^2, cos θ = {R/r}`
3. `B = {B_0/8} at x = √{3} R, not at 2R`

`end.card` (with `end.card_at` on the last sentence): "Wireless charger: the field falls fast". Sir's line: the pad of a wireless charger has a flat coil like this one; its field is strongest at the centre and falls quickly along the axis, down to one-eighth at only 1.7 times the radius, which is why a phone lifted a little off the pad stops charging. One sentence, or two short ones; no more (the guide: no side story).

**Intro** (two sentences, about 30 words): everybody remembers the formula of this derivation, yet most copies lose a full mark because one sentence is missing; let us write it together and find that sentence. Hook card title: "Class 12 · Moving Charges and Magnetism · 5 marks"; text: "Most students get this formula right and still lose a full mark. One sentence is missing from their copy."
The hook must not say which sentence: it is the answer of Ask 2.

### Bridges (one sentence each, at the start of the next scene)

| After | Bridge | Move |
|---|---|---|
| s01 | "Derivation me sabse pehle figure." | next step |
| s02 | "Ab is ek element ka field likhte hain." | next step |
| Ask 1 (s03) | "Size mil gaya; ab dhyan do, dB axis ke along nahi hai." | caution |
| Ask 2 (s04) | "To ab sirf axial parts jodne hain, yaani har element ka dB cos theta." | next step |
| Ask 3 (s05) | "Ek element ho gaya; ab poore loop par add karte hain." | next step |
| s06 | "Bas ise simplify karna hai." | next step |
| s07 | "Part (a) ke teen marks ho gaye; ab isi result ko part (b) me use karna hai." | bank and point ahead |
| Ask 4 (s08) | "Formula sahi hai, ab values rakhte hain." | next step |
| s09 | "B naught mil gaya, ise yaad rakho; ab wo point jahan field iska one-eighth hai." | bank and point ahead |
| s10 | "Ruko, answer abhi nahi aaya." | caution |

Praise openers: five different ones, one per ask (the ledger shows "Bilkul!", "Bahut badhiya!" and "Ekdum sahi!" as the most used; prefer others, for example "Sahi socha!", "Wah!", "Yahi to!", "Shabaash!", "Perfect!"). Each wrong option has its own nudge that names the mistake in the options column and ends "phir socho." without giving the answer.

Right-answer lines (the reason Sir gives, two or three sentences each):
- Ask 1: the axis is perpendicular to the plane of the loop, so the angle at O is a right angle: r^2 = x^2 + R^2. Put it in the law: this line is ½ mark. It holds for every element, because every dl is perpendicular to its own r.
- Ask 2: dB′ of the bottom element has its perpendicular part pointing down: equal and opposite. Every element has a partner across the loop, so all perpendicular parts cancel and only the axial parts add. This is the sentence most copies miss, and it carries 1 mark.
- Ask 3: the angle between two lines equals the angle between their perpendiculars, so θ also sits at the element, between R and r. cos θ is R over r.
- Ask 4: x = 0 turns R^2 over R^3 into 1 over R; N turns in the same place give N times the field of one loop.
- Ask 5 (in this order, because the red line is written first, with the answer): the 2R is r, from the wire to P, not x. So square both sides: x^2 + R^2 = 4R^2, x^2 = 3R^2. x = √3 R = 1.732 × 10 cm ≈ 17.3 cm.

## 5. The figure

One figure, `loop-axis`, a computed SVG (Python script in the lesson folder, model `lessons/physics/c12-prism-min-deviation-01/fig_prism.py`), used in sections 2, 3, 4 and 6. The player keeps a figure's shown parts from section to section, so it is never redrawn. Geometry, the sense of the current and the checks are in `analysis.md` section 8; drawn at x = √3 R, so r = 2R and θ = 60°, and the same P serves part (b).

Parts (`data-p`), in the order they appear:

| Part | What | First shown |
|---|---|---|
| `loop` | the ellipse: near (left) half solid, far (right) half dashed | s02 |
| `O`, `R` | centre dot and label; radius from O up to the element, label R | s02 |
| `I` | current arrowhead pointing down on the near half, label I | s02 |
| `axis` | dashed axis through O, running past P | s02 |
| `P`, `xdim` | the point P; the dimension line O to P under the axis, label x | s02 |
| `dl` | the element at the top with ⊙, label dl | s02 |
| `r` | line from dl to P, label r | s02 |
| `ra_O`, `tri` | right-angle mark at O (between R and the axis); a pale highlight of the triangle O, dl, P | s03, on the answer |
| `dB`, `ra_P` | dB at P, exactly perpendicular to r, label dB (tap target `db`); right-angle mark at P between r and dB | s04 |
| `dBx`, `dBp`, `proj`, `th` | dB_x along the axis, label under the axis (tap target `dbx`); dB_{⊥} dashed, upward (tap target `dbp`); the two thin projection lines; the arc θ between dB and the axis | s04 |
| `dl2`, `r2` | the bottom element with ⊗, label dl′; thin line from it to P | s04, before the ask |
| `dB2`, `dB2p` | dB′ at P (mirror image of dB in the axis) and its dashed perpendicular part, downward | s04, on the answer |
| `cancel` | the two perpendicular parts in red, crossed out | s04, praise |
| `sum` | green arrow along the axis, 2 dB_x long | s04, praise |
| `th2` | the second θ, at the top element between R and r | s05, on the answer |
| `Bax` | green arrow B along the axis at P, pointing away from the loop | s07 |
| `lab_r` | label "r = 2R" beside r | s11, on the answer |
| `lab_x` | label "x = √3 R ≈ 17.3 cm" under the x dimension line | s11, praise |

Hidden until asked (the "never show the answer first" rule):
- `ra_O`, `tri` and any Pythagoras hint: until Ask 1 is answered.
- `dB2`, `dB2p`, `cancel`, `sum`: until Ask 2 is answered. The bottom element and its r′ are shown before, so the student has something to reason from.
- `th2`: until Ask 3 is answered.
- `lab_r`, `lab_x` and every number (60°, 30°, 2R, 17.3): until Ask 5 is answered. No angle is written as a number anywhere in part (a).
- The result of (a) is nowhere on the figure.

No right-angle mark is drawn at the element between dl and r: dl comes out of the page, so on screen that angle is not 90° and a mark would look false. The ⊙ and the status line "dl ⊥ r" carry it.

## 6. Explain-before-ask

- **Ask 1 (r^2):** Sir has drawn the whole set-up, written the law with r in it, said why the angle is 90°, and said that r runs from the element to P while the question gives x from the centre. He does not show the right angle at O or the triangle; they appear with the answer.
- **Ask 2 (which part cancels):** Sir draws dB perpendicular to r, splits it into its two components on the figure, then draws the opposite element and its r′ and says its dB′ has the same size and is perpendicular to r′. dB′ itself is drawn only after the tap.
- **Ask 3 (cos θ):** Sir says what is needed and why (only dB cos θ survives), and makes the two right angles pulse: dB ⊥ r and axis ⊥ R. The transfer of θ to the triangle is the student's; θ at the element is drawn with the answer.
- **Ask 4 (B_0):** the Given block is on the board, the label "Field at the centre (x = 0):" is written, and Sir states the two facts (the result is for one loop at any x; here 100 turns, at the centre). He does not substitute x = 0 or mention multiplying.
- **Ask 5 (x):** Sir has written the ratio, taken the cube root in words (8 = 2^3) and written `(x^2 + R^2)^{1/2} = 2R`. He reminds what was asked (x, along the axis) and that R is 10 cm. The squaring is the student's.

Nothing asked is already visible: checked against the board lines above, the figure's hidden parts and the word cards (below).

## 7. Variety

| Choice | Value | Reason |
|---|---|---|
| hook | `common-mistake` | as assigned. It fits: the 1-mark reasoning sentence is the one students omit (analysis, section 5). Ledger: 1 of 5 lessons, in another chapter |
| opening | `given-first` | fixed for exam-first lessons |
| skeleton | `exam-copy` | fixed |
| exam | `copy-on-board` | fixed |
| ending | `real-life-link` | as assigned: a wireless charger's flat coil, and how fast its field falls along the axis. Ledger: 1 of 5, in another chapter, with a different link |

| Ask | Scene | Kind | Device | Right option's position |
|---|---|---|---|---|
| 1 | s03 | tiles | choose-formula (staple) | 3 of 3 |
| 2 | s04 | **pick** | predict-then-see (0 of 5 in the ledger) | (tap on the figure) |
| 3 | s05 | mcq | next-step (staple) | 1 of 3 |
| 4 | s08 | mcq | choose-formula (staple) | 3 of 3 |
| 5 | s11 | tiles | compute (staple) | 2 of 4 |

**The special interaction is `pick`, not `sort`.** `sort` was the first preference, and it does not fit this question: the only things to group are the two components of dB, and `variety.md` says not to use a sort when there is only one thing to sort. A sort is also already in 2 of 5 Physics lessons (budget 1 in 3), one of them the last lesson made. A `pick` is what this derivation needs: the mark-carrying decision is a place on the figure (which component cancels), which is the guide's own suggestion for this pattern. `pick` is in 2 of 5 lessons (budget 1 in 2), neither in this chapter. None of catch, lightning, order or bet (given to the other two lessons) is used, and there is no slider.

No kind comes twice in a row except mcq; five asks, three kinds. One special interaction, the rest plain tiles and mcq, as `exam-first.md` asks. Prompts say what is being decided; none is a bare "X = ?".

**Against the chapter:** this is the first lesson of Chapter 4, so no chapter rule bites. **Against the other Physics lessons:** no other lesson has the pattern T T A A A T T A T T A or a derivation; `c12-prism-min-deviation-01` shares the hook and the ending ids but is a 2-mark numerical with sort and aim, a different real-life link and no sentence in common; `c12-tir-bulb-tank-01` has a pick with the device where-on-figure (a side of a triangle), here it is predict-then-see. The two lessons planned at the same moment (`c12-phy-dual-nature-01`, `c12-phy-electric-charges-01`) were given other hooks, endings and interactions. `compare.py` after the first draft is the check; a warning for "pick over budget" is not expected (3 of 8).

## 8. Length

| Part | Words (hi) |
|---|---|
| intro | 30 |
| s01, s02 | 45 + 50 |
| s03 + praise | 50 + 35 |
| s04 + praise | 55 + 40 |
| s05 + praise | 45 + 30 |
| s06, s07 | 65 + 40 |
| s08 + praise | 50 + 30 |
| s09, s10 | 50 + 65 |
| s11 + praise | 30 + 45 |
| end | 50 |
| **main path** | **about 805 words ≈ 350 s (5.8 min)** |

The range for 5 marks is 290 to 440 s (667 to 1,012 words); `validate.py` fails above 493 s. The writer has about 100 words of slack for the script as spoken and keeps the main path under 950 words (413 s). No scene is over 85 words; every ask scene has at most four sentences, the last one the question. If it runs long, cut words in s06 and s10 first, never a line of the copy. The first ask comes at about 75 s; the longest stretch without an ask (s06 to s08) is about 65 s, with seven lines and a figure change written in it.

## 9. Notes for the writer

- **Word cards** (`words`, from the analysis, section 10): current element, axis of the loop, component (to resolve), diametrically opposite, ∮, μ_{0}, right-hand thumb rule, turns, tesla. They can be opened early, so none may hold an answer: the "Turns (N)" card says only "how many times the wire goes round" (not "N times the field"); no card contains `x^2 + R^2`, `R/r`, "cancel", a formula for the centre, or 17.3.
- The `pick` option texts are words ("the part along the axis", "the part ⊥ to the axis", "the whole dB"), so the validator does not match them against board lines.
- Sir says every symbol by name: "mu naught", "dB perpendicular", "theta", "closed integral of dl", "ten to the power minus seven", "tesla". He says "x" for the distance and "into" for ×.
- Line 8 is one `point` with `"mark": "1"`; in Physics a point may carry the mark of a derivation (`profile.json`). Line 7 and line 16 are `write` with `"wrap": true`.
- The red line T is the only red on the board. No wrong final answer is ever written.
- At least 40% of the timed items land mid-sentence; the `at` values in the tables are a guide, to be set on the word Sir says.
- `"format": "derivation"`, `"pattern": "standard-derivation-or-proof"`, `"topic": "Magnetic field on the axis of a circular loop"`, `"style": {"hook": "common-mistake", "opening": "given-first", "skeleton": "exam-copy", "exam": "copy-on-board", "ending": "real-life-link"}`.

## Writer notes (step 4)

- **Validator warning kept, justified:** s09 line `= {4π × 10^{−7} × 100 × 2/2 × 0.1}` is flagged "write a fraction as {a/b}". It is already one stacked fraction (numerator 4π × 10^{−7} × 100 × 2, denominator 2 × 0.1, the bank's own line); the check only strips the innermost braces, so it sees the "2/2" left behind by the nested `10^{−7}`. The test sheets show it stacked. (Line 15 was written `R^{2}` in the numerator for the same reason; it renders the same.)
- **Departures from the plan, from the test sheets:** no `pulse` on long or large parts (`r`, `tri`, `loop`, `xdim`): the player scales a pulsed part to 1.45 around its centre, which made r overshoot P and the loop balloon. s03 pulses `dl` only, s11 pulses `lab_r`; nothing else changed. Ask 5 has three tiles (20 cm, 17.3 cm, 10 cm): four tiles wrapped "17.3 cm" onto two lines and cut the card off at 390 px; "30 cm" (root forgotten) was the dropped one, the two wrong tiles kept are mistakes 6 and 7 of the analysis. The final green status line of s11 was dropped (it repeated `lab_x` and covered a line under the pinned figure).
- Main path 968 words (about 421 s, 7.0 min), inside the 5-mark range (290 to 440 s); 18 words over the plan's soft 950.

## Writer notes (round 1 fixes)

- The s08 note "N turns: N × the field of one loop" is now written on the copy **above** `B_0 = {μ_{0}NI/2R}` (both at the right answer), so the s09 "=" lines follow B_0 directly. A `status` line was tried first, as the examiner suggested, but section 5 has no figure and the status line did not show at all.
- s03 status "dl ⊥ r, so sin 90° = 1" now appears with the answer, not at sentence 1: at 360x640 it pushed the Biot–Savart line under the ask card. s03 has no step title, so its part heading stays on one line.
- The "Resolve dB" point (1 mark) moved from the s04 praise to s05 sentence 0, under the figure, so it is seen on phones. s04 keeps the green status line.
- s10 writes the cube-root step `{R/(x^2 + R^2)^{1/2}} = {1/2}` before `(x^2 + R^2)^{1/2} = 2R`. The cross-multiply is its own sentence.
- New scene s12 (one sentence, no ask) writes the final mark line `x ≈ 17.3 cm` with no card open, before the end card. In s11, the closing lines are written earlier (ok:1.5, 1.85, 2.4). The bank line "x^2 = 3R^2 ⇒ x = √3 R = 1.732 × 10" stays split in two rows, because one row trips validate.py's one-operation-per-line check (three "=").
- Main path 992 words, about 431 s. The s09 validator warning is still a false positive (see above).

## Needs (player, not this lesson)

- **End card scroll-back:** when the end card opens at 390x844 and 1280x720, the board scrolls back up and the last lines of the copy go under the card. The board should glide so that the last written line sits above the card. s12 now gives the final line card-free time, but the player should be fixed too.
- **A figure `show` after a board write scrolls the board back up** (screen review, round 1 after the colour pass). `figOp("show")` calls `ensure()` on the figure (runtime.js line 71); with `blk === fig`, `edgeSnap()` runs with no figure cover, takes the last line (hidden behind the pinned figure) as cut at the top edge, and scrolls up. Possible fixes: skip `edgeSnap` for an element inside the pinned figure, or pass `cover = fig.offsetHeight` when the figure is pinned. This lesson works round it by showing `lab_r` (s11) and `lab_x` (s12) before the writes at the same moment. After that change the s11 scroll-back is gone at 360, but the end-card scroll-back above is still there at 360 and 390 (the board goes up to "2R is r…" / "x^2 + R^2 = 4R^2"), so the end card has a cause of its own.
- **Half-hidden line stubs under the pinned figure** (360x640): the bottoms of lines that have scrolled away show between the figure and the next line. The top edge of the board should mask, or fade, the whole row.
- **Status line in a section without a figure** is not shown (found in s08 this round).
- **Section bars are uppercase,** so "(a)" shows as "(A)" and "dB" would show as "DB". This lesson's section 3 is now "(a) Which part survives?" to avoid "DB".
