# Plan: c12-chem-electrochemistry-01

Teachers' bank `chem-ch02-q016` · CBSE 2024, Set 56/4/1, Q.30 · Electrochemistry · case-based · 4 marks (1 + 1 + 2).
Rules version 2 (`pipeline/rules/teacher-review.md`). Built by `make_lesson.py` (lesson) and `fig_cell.py` (figures).

## The answer of record (teachers' model answer, checked in analysis.md)

| Part | Marks | Teachers' answer | Where the mark sits on the board |
|---|---|---|---|
| (a) | 1 | Allows flow of ions / maintains electrical neutrality. | point (a) ✓1 |
| (b) | 1 | When Eext > Ecell. | point (b) ✓1 |
| (c) | 2 | E°cell = 1.10 V is positive, so the reaction is spontaneous and CuSO4 cannot be stored in a zinc pot. | formula ✓½, substitution ✓½, value ✓½, conclusion ✓½ (teachers' second review, T3) |
| OR (c) | 2 | (i) 5 F (ii) 2 F | part "c2" ("alt": "c"): (i) half-equation ✓½, 5 F ✓½; (ii) half-equation ✓½, 2 F ✓½ |

Checked against NCERT Class 12 Chemistry, Unit 2 (salt bridge, the opposing potential and 1.1 V, Intext Question 2.2 on the zinc pot): no error in the question or the answer. Nothing in their wording is changed; the board only typesets it (subscripts, charges, the real minus sign).

Numbers, all computed in `make_lesson.py`: 0.34 − (−0.76) = +1.10 V. The slips offered as options: 0.34 − 0.76 = −0.42 V (the sign of the zinc value dropped); 0.76 − 0.34 = +0.42 V (signs ignored, smaller from larger).

## The exam copy, block by block

1. (a) The salt bridge allows the **flow of ions** between the two solutions and maintains their **electrical neutrality**. ✓1
2. (b) When the external opposite potential is greater than the cell potential : **Eext > Ecell**. ✓1
3. (c) E°cell = E°cathode − E°anode
   Cathode : Cu · Anode : Zn (oxidised)
   E°cell = 0.34 V − (−0.76 V) = +1.10 V ✓1
   Zn(s) + Cu²⁺(aq) → Zn²⁺(aq) + Cu(s)
   ∴ E°cell is positive, so the reaction is spontaneous and CuSO₄ cannot be stored in a zinc pot. ✓1

The end card (`"end": {"answer": true}`) shows the marked lines under each part, 4 of 4.

## Scenes

| Scene | Part | What happens | Ask |
|---|---|---|---|
| intro | – | "Can copper sulphate solution be kept in a zinc pot?" | – |
| s01 | opening | Sir draws the cell of the passage, piece by piece, underlining each piece in the passage | – |
| s02 | opening | The two E° values of the data appear under their half-cells | 1 · tiles |
| s03 | (a) | The working cell; the bridge holds ions that can move | 2 · pick (tap on the figure) |
| s04 | (a) | Point (a) ✓1; red note "Write ions : electrons stay in the wire" | – |
| s05 | (b) | The voltmeter is replaced by an opposing external source | 3 · cell (tap one box of a grid) |
| s06 | (b) | Point (b) ✓1; red note "Eext = Ecell : the reaction only stops" | – |
| s07 | (c) | One line on the OR ("write only one; here the zinc pot"). The pot: Zn(s) with Cu²⁺(aq). Sir writes the formula only | 4 · mcq |
| s08 | (c) | The reaction, the pot attacked on the figure, the conclusion ✓1 | – |
| end | – | The one trap (cathode minus anode, negative value in a bracket); the what-if with its answer: "ZnSO₄ in a Cu pot : E°cell = −0.76 V − (+0.34 V) = −1.10 V : can be stored" (computed) | – |

## The four asks, and the chapter knowledge each needs (the outsider test, R7)

Nobody who has not studied the chapter can answer any of them from the screen: the rule, the working and the reason are written only after the answer.

1. **s02 · tiles · "Which rod is the anode of this cell, and what is its sign?"** Zn (+) / Cu (−) / **Zn (−)** / Cu (+).
   Needs: the electrode with the lower reduction potential is oxidised, so it is the anode; the anode of a galvanic cell is the negative terminal (in an electrolytic cell it is positive: the usual confusion). On screen before the ask: only the cell and the two E° values of the question. Earns: the first step of part (c) (which value is E°anode), and the ground for (a) and (b).
2. **s03 · pick · "Tap where the anions of the salt bridge go"** (three marked spots on the figure; the card names them: zinc sulphate solution, copper sulphate solution or the salt bridge (they stay in it)).
   Needs: Zn → Zn²⁺ + 2e⁻ at the anode, so the ZnSO₄ solution gathers extra positive charge and anions move into it. The tempting slip: "the anode is (−), so anions keep away". The "+" and "−" marks are not on the figure before the ask; they appear with the answer. Earns: the 1 mark of (a) (ions flow, neutrality).
3. **s05 · cell · "When does the cell run backwards, and which rod then dissolves?"** (small label on the card: "Tap one of the 6 boxes")
   Needs: the reaction reverses only when the opposing potential is greater than the cell's own (at equal potentials no current flows), and reversed means Zn²⁺ is reduced on the zinc rod while the copper rod is oxidised and dissolves (NCERT Fig. 2.2 c). "Greater" alone is common sense once Sir says the source opposes the cell; what reverses is not. Each of the five wrong boxes has its own nudge. Earns: the 1 mark of (b).
   History: draft 1 had a slider (a student could drag until the arrows flipped); draft 2 had tiles "= Ecell / > Ecell / any value" (failed the independent ask review, `review/ask-review-1.md`).
4. **s07 · mcq · "Find E°cell for the pot. Can it store the solution?"** −0.42 V : it can be stored / +1.10 V : it can be stored / **+1.10 V : it cannot be stored** / +0.42 V : it cannot be stored.
   Needs: E°cell = E°cathode − E°anode with copper as the cathode; the zinc value goes in with its minus sign; a positive E°cell means a spontaneous reaction, so the pot is attacked. Sir writes the formula only: the substitution and the result are the student's. Every wrong option is the result of a real mistake, computed. Earns: both marks of (c).

Kinds: tiles, pick, cell, mcq: four different kinds, one choose-one in four. No confidence step (`bet`) and no guessing ask (Chemistry guide, 21 December 2026).
After a right answer: one word and the reason (at most 15 words). After a wrong one: one nudge that points to the data, the figure or the formula and ends "phir socho" (at most 18 words). The player never answers for the student.

## Figures (fig_cell.py, computed SVG)

One drawing of the cell, used for the opening, (a) and (b), and the zinc pot for (c). Colours stay the same throughout: zinc blue, copper orange, electrons crimson, the salt bridge purple, the external source green.

- `cell`: built piece by piece (zn, cu, wire, bridge), then the two E° values; after ask 1: the electron flow, "anode (−)", "cathode (+)".
- `cell_a`: the working cell; three tap spots (the two beakers and the top of the bridge); after ask 2: "+" and "−" marks, "Zn²⁺ builds up", "Cu²⁺ used up", the two ion arrows.
- `cell_b`: the cell with a named source in the wire; after ask 3: electrons from Cu to Zn, "Cu dissolves", "Zn deposits".
- `pot`: the zinc pot with CuSO₄ solution, Zn(s) and Cu²⁺(aq); for the ask the two E° values under the pot (they leave before the next labels come); at the conclusion: the copper layer, Zn²⁺ leaving the walls, "Zn dissolves", "Cu deposits".

Every label has its own free space, also the ones that appear later (a free row above the wire, one caption row under the beakers, the space under the bridge). Nothing covers anything else; no icons, no empty boxes. No figure shows an answer before its ask.

## Variety

hook real-life · opening draw-first · skeleton exam-copy · exam copy-on-board · ending what-if-challenge.
Devices: units-or-sign (ask 1), predict-then-see (ask 2), where-in-grid (ask 3), compute (ask 4). `compare.py`: 0 errors, 0 warnings against the library.

## Length (4 marks: at most 210 s, 3 or 4 asks, first ask within 20 s, no talk over 45 s)

316 words on the main path = 122 s at 2.6 words a second · 4 asks · first ask at 17.7 s · longest talk 37 s · the end 8 s.

## The OR alternative

Part (c) has an OR in the paper: "How much charge in terms of Faraday is required for (i) 1 mol of MnO₄⁻ to Mn²⁺ (ii) 1 mol of H₂O to O₂" (answer: 5 F, 2 F). The question card shows it, word for word, and at s07 Sir says and writes which alternative is answered ("OR in (c) : write only one. Here : zinc pot"). The lesson does not solve the other one: `validate.py` adds the marks of every section, so a second 2-mark alternative makes 6 marks against the question's 4 and fails, although `rules2.py` and the player accept an alternative part (`alt`). `test.js` also plays the main path only. When the validator counts an OR pair once, the alternative can be added as its own section (`"part": "c2"`, `"alt": "c"`).

**22 December 2026 (teachers' second review, T4):** the OR alternative is now taught as its own part, `"part": "c2"`, `"alt": "c"`, section `pc2` (s09 ask, s10 copy). The student picks it under "Or choose only the parts you need"; a full run still plays the zinc pot only, so the budget counts the main run. The paragraph above is kept as the history of why it was left out at first.
