# Analysis · c12-chem-carbonyl-01

Chemistry, Class 12 · Chapter 8, Aldehydes, Ketones and Carboxylic Acids · Identify A, B, C and write the reactions, 3 marks (6 × ½) · teachers' bank Q4, pages 41 and 42 · source line for the lesson: "Competency-based question · teachers' bank" (no exam year).

**Verdict on the teachers' answer: no error.** A = acetophenone, B = iodoform, C = benzoic acid; the three formulas, the three drawn reactions, the coefficients 3I_2 and 4NaOH, and the 2,4- positions of the two –NO_2 groups in both drawings are right (counted in Python, drawings read on the page image, facts checked against NCERT; see "Checks"). The question is clear, has one answer inside the syllabus and is in the syllabus. `question.json` matches pages 41 and 42 word for word.

Five things to carry forward. None is an error in the bank.

1. **The three drawn reactions become typed lines; "Reactions :" stays.** The bank gives ½ to each drawn reaction, and a figure cannot carry a mark, so each reaction is typed under its drawing, exactly as the guide's sample copy for this very question types it (section 2, "Identify, with drawn reactions"). The typed 2,4-DNP line is not the bank's own text: it is the guide's typing of the bank's drawing, and it agrees with NCERT's line in Example 8.4. The guide's sample leaves out the bank's label "Reactions :"; the bank prints it (page 42), so the copy keeps it. The guide was being edited while this analysis was written; the copy below follows its text as it stood at the end.
2. **The oxidation line is a skeleton equation, as the bank draws it.** "Acetophenone → benzoic acid" with KMnO_4 above the arrow and "drastic oxidation" below it, no by-products: 8 carbon atoms on the left, 7 on the right. NCERT writes its oxidations the same way. Keep it; do not add CO_2 and H_2O, and do not let the reviewer's rule "every equation is balanced" be applied to it. (In full it is C_6H_5COCH_3 + 4[O] → C_6H_5COOH + CO_2 + H_2O, which balances; this is for Sir's sentence on where the eighth carbon goes, not for the board.)
3. **KMnO_4 against chromic acid.** NCERT's Example 8.4, which is almost this question, says "drastic oxidation with chromic acid". The bank writes KMnO_4. Both are right: NCERT names "chromic acid or acidic or alkaline potassium permanganate" for the vigorous oxidation of a side chain on a benzene ring, and says ketones are oxidised by "strong oxidising agents and at elevated temperatures". Keep the bank's KMnO_4.
4. **The arrow label of the SMILES tool.** A label with a subscript in the middle ("3I2 + 4NaOH", "I2, NaOH") is drawn 3 units low after the subscript and touches the arrow. A label whose subscript comes last is drawn right: use `--over "NaOH + I2"` (the question's own order, 9 characters). The tool is shared and was not edited (section 8).
5. **Two ways of typing A.** The identity line is the bank's "C_6H_5–CO–CH_3". The equation lines follow the guide's sample and write "C_6H_5COCH_3". Both are the bank's own forms (page 41 types the iodoform equation with the dashes). Use the guide's form in the equations: the lines are shorter.

## 1. Pattern and format

- **Pattern: `identify-from-case`** (as in `question.json`). Four observations on an unknown compound: a formula, two tests it gives, one test it does not give, and the formula of its oxidation product. The student names three compounds from them.
- **Format: `reaction`** (guide section 4: identify-from-case takes the reaction format; section 2, row "Identify A, B, C": one `write` per compound, then one equation per line; ½ per compound, ½ per equation).
- **Why it is competency-based.** The concept to be used is that each test answers one yes-or-no question about the structure: 2,4-DNP asks "is there a C=O group?", Tollens' asks "is it an aldehyde?", NaOH and I_2 ask "is there a CH_3CO– group?". The situation is an unlabelled compound known only by C_8H_8O: the student has to treat the results as evidence, reject the compounds that fit the formula but fail a test, and use the formula arithmetic (C_8 becomes C_7) to see which carbon is lost.
- **A plain warning for the planner.** This is NCERT's Example 8.4 with fewer clues (the bromine water and Baeyer's reagent clue is dropped, the precipitate is given a letter, chromic acid becomes KMnO_4). Many students know the answer "acetophenone" by heart. So the lesson earns its place in the reasoning and in the three equations, where the marks are actually lost, and not in the name of A.

## 2. Answer

- **A = C_6H_5–CO–CH_3 (Acetophenone)**
- **B = CHI_3 (Iodoform)**
- **C = C_6H_5–COOH (Benzoic acid)**
- Reactions: (1) acetophenone + 2,4-dinitrophenylhydrazine, H^{+} on the arrow, gives acetophenone 2,4-dinitrophenylhydrazone + H_2O; (2) C_6H_5COCH_3 + 3I_2 + 4NaOH → C_6H_5COONa + CHI_3 + 3NaI + 3H_2O; (3) acetophenone, KMnO_4 and drastic oxidation, gives benzoic acid.

## 3. The copy, line by line

The teachers' lines, in their order, with their marks. Nothing is reordered. The only additions are layout: each drawn reaction is a figure with its typed equation under it, and a long equation is broken after the arrow (guide section 3, "Long equation").

| # | Block | Text | Mark |
|---|---|---|---|
| 1 | `write` | `A = C_6H_5–CO–CH_3 (Acetophenone)` | ½ |
| 2 | `write` | `B = CHI_3 (Iodoform)` | ½ |
| 3 | `write` | `C = C_6H_5–COOH (Benzoic acid)` | ½ |
| 4 | `write` | `Reactions :` | |
| – | `fig` | `fig_r1`: acetophenone → acetophenone 2,4-dinitrophenylhydrazone (section 8) | |
| 5 | `write` | `C_6H_5COCH_3 + H_2N–NH–C_6H_3(NO_2)_2 \to{H^{+}}{}` | |
| 6 | `write`, indent 1 | `C_6H_5C(CH_3)=N–NH–C_6H_3(NO_2)_2 + H_2O` | ½ |
| – | `fig` | `fig_r2`: acetophenone → sodium benzoate (section 8) | |
| 7 | `write` | `C_6H_5COCH_3 + 3I_2 + 4NaOH →` | |
| 8 | `write`, indent 1 | `C_6H_5COONa + CHI_3 + 3NaI + 3H_2O` | ½ |
| – | `fig` | `fig_r3`: acetophenone → benzoic acid (section 8) | |
| 9 | `write` | `C_6H_5COCH_3 \to{KMnO_4}{drastic oxidation} C_6H_5COOH` | ½ |

Marks: ½ + ½ + ½ + ½ + ½ + ½ = **3**.

Notes for the planner and the writer:
- **Compound labels.** The bank writes "A = …" with no brackets, because the question writes ‘A’, ‘B’, ‘C’. Keep it; do not change it to "(A) = …".
- **Lines 5 and 6 are the guide's typing of the bank's first drawing**, not the bank's own text (carry-forward 1). They agree with NCERT's line in Example 8.4, "C6H5–C(=O)–CH3 + H2NHN–C6H3(NO2)2 → C6H5(H3C)C=N–NH–C6H3(NO2)2", with the bank's "H^{+}" on the arrow and the bank's "+ H_2O" after the product. Both count to the right molecular formulas (C_6H_6N_4O_4 and C_14H_12N_4O_4) and the equation balances. The typed form does not show the 2,4- positions; the figure does. The word equation of `question.json` cannot be the marked line: its second half, "Acetophenone 2,4-dinitrophenylhydrazone + H_2O", is 45 characters, over the 40 that fit beside a mark. The teachers' three names go under the structures, as on the page.
- **Widths** (validator's count; limit 44, or 40 beside a mark): lines 1 to 9 are 30, 19, 28, 11, 35, 32, 25, 30 and 27 characters. Line 9 is counted with its top label only; "drastic oxidation" under the arrow makes the arrow about 17 characters wide on screen, so the screen reviewer should look at this line at 360 × 640.
- **Length.** 9 written lines and up to 3 figures for 3 marks (165 to 255 s, 2 to 3 asks). The copy cannot be shortened: every line except "Reactions :" and the two first halves is a marked line of the bank.
- **One figure per section.** Each figure is the pinned figure of its own section, so the three reactions need three sections after the one that reads the question and writes lines 1 to 3. If the planner needs fewer sections, the typed lines stay (they carry the marks) and a figure is dropped, never the other way round. The guide's sample keeps one figure, acetophenone → sodium benzoate.
- **No table and no reasoning sentences on the copy.** The bank's answer has none, and nothing is added from outside it (`exam-first.md`, "What is cut"; guide section 4 cuts "equations not asked for"). The reasoning from the clues is said by Sir, marked on the question card and done by the student in an ask (section 7).
- **`checks.py` passes these nine lines** with no error and no warning (run in "Checks").

## 4. Concepts

1. **A test is a yes-or-no question about one group.**
   - 2,4-DNP test given: the compound has a C=O group, so it is an aldehyde or a ketone.
   - Tollens' test not given: it is not an aldehyde, so it is a ketone.
   - Yellow precipitate with NaOH and I_2 (iodoform test): it has a CH_3CO– group, so it is a methyl ketone.
2. **Count the carbon atoms.** A has 8 carbon atoms and C has 7. A methyl ketone loses its CH_3 carbon as CHI_3 in the iodoform reaction, and the rest becomes the salt of an acid with one carbon less. C_7H_6O_2 is C_6H_5–COOH, so the group joined to CH_3CO– is C_6H_5–. Hence A is C_6H_5–CO–CH_3.

What the student must already know: the formula of benzoic acid; that a hydrazone has a C=N–NH– link formed with loss of H_2O; that the iodoform reaction is done in NaOH, so the acid appears as its sodium salt; that ketones are oxidised only under drastic conditions, with a C–C bond broken.

## 5. The trap

**"It does not give Tollens' test"**, read together with **"molecular formula C_8H_8O"**. Three familiar compounds have the formula C_8H_8O and a C=O group, and all three give the 2,4-DNP test: C_6H_5–CO–CH_3, C_6H_5–CH_2–CHO and CH_3–C_6H_4–CHO. Two of them are aldehydes. The formula and the 2,4-DNP test alone do not decide; the Tollens' clue removes the two aldehydes, and the iodoform clue confirms the CH_3CO– group. This is the chapter's trap in the guide: a compound that fits the formula but fails one test.

One red line for the board or for Sir: "C_8H_8O fits an aldehyde too: Tollens' test decides."

A second place where a mark goes, in the question's words: **"gives a yellow precipitate ‘B’"**. B is the precipitate, CHI_3. The organic product that keeps the ring, C_6H_5COONa, stays dissolved; it is not B.

## 6. Real mistakes

Each is a wrong answer students actually write. Formulas were counted in Python (section 9).

| # | The mistake | The wrong answer it produces | Why it is wrong |
|---|---|---|---|
| 1 | Stops at "formula fits and 2,4-DNP is positive", sees that C is benzoic acid and takes the side chain as –CH_2–CHO | A = C_6H_5–CH_2–CHO (Phenylethanal), C_8H_8O | An aldehyde: it gives Tollens' test, and it has no CH_3CO– group, so no yellow precipitate. It also gives benzoic acid on drastic oxidation, which is why it tempts |
| 2 | Looks for "a CH_3 and a C=O" anywhere in the molecule | A = CH_3–C_6H_4–CHO (4-Methylbenzaldehyde), C_8H_8O | The CH_3 is on the ring, not on the C=O: no iodoform. It gives Tollens' test. Its drastic oxidation gives C_6H_4(COOH)_2, C_8H_6O_4, not C_7H_6O_2 |
| 3 | Works backwards from C only: "benzoic acid comes from benzaldehyde" | A = C_6H_5–CHO (Benzaldehyde) | Its formula is C_7H_6O, not C_8H_8O, and it gives Tollens' test |
| 4 | Names the other product of the iodoform reaction as the precipitate | B = C_6H_5COONa (Sodium benzoate) | Sodium benzoate stays in solution. The yellow solid is CHI_3 |
| 5 | Writes iodoform with the wrong formula | B = CH_3I (or CHCl_3) | Iodoform is CHI_3: one carbon, one hydrogen, three iodine atoms |
| 6 | Oxidises only the CH_3 and keeps all eight carbon atoms | C = C_6H_5–CH_2–COOH (C_8H_8O_2) | The question gives C_7H_6O_2: one carbon is lost |
| 7 | Writes the iodoform equation without balancing it, or with the free acid | C_6H_5COCH_3 + I_2 + NaOH → C_6H_5COOH + CHI_3 | Not balanced (2 I on the left, 3 on the right), and in NaOH the acid is present as C_6H_5COONa. The bank's line needs 3I_2, 4NaOH, 3NaI and 3H_2O. Common slip inside it: 3NaOH for 4NaOH |

For an ask on A, mistakes 1 and 2 are the options to use: both have the right formula, so the student must use the tests, not the count. Mistake 3 is weaker (the formula on the card rules it out at a glance). For an ask on B, mistakes 4 and 5. For an `examine` of a wrong copy, mistakes 4 and 7 together.

## 7. Where marks are won or lost

Six lines carry ½ each. A 3-mark lesson has 2 to 3 asks, and at least half the marked lines are the student's.

| Line | Ask it? | Why |
|---|---|---|
| 1 · A | **Yes: the main ask.** | The decision of the question. Three compounds fit C_8H_8O; the tests choose. Options: acetophenone, phenylethanal, 4-methylbenzaldehyde, as formulas or as small structures |
| 2 · B | **Yes.** | Students name the wrong product (mistake 4). "Which product is the yellow precipitate?" before the iodoform equation is on the board |
| 3 · C | Possible, short. | A count: 8 carbons become 7; which acid is C_7H_6O_2. It is the last of A, B, C, so it closes the identification. It can also be folded into the ask on A, since C is a clue for A |
| 6 · 2,4-DNP reaction | No. | Sir draws and writes it. The structure of the hydrazone is not a decision a student can make in one tap. He points at the C=N–NH link and at "+ H_2O" |
| 8 · iodoform equation | **Yes, if there is room for a third ask.** | The bank's coefficients are where the ½ is lost (mistake 7): the number before NaOH (`tiles`: 3, 4, 1), or an `examine` of an unbalanced copy |
| 9 · oxidation | No, or one short tap. | The reagent and the words on the arrow are given by the question ("drastic oxidation") and the product is line 3 |

Before the first ask, Sir reads the question and marks the four clues on the question card. The guide's moves for this pattern fit here: a `catch` of the clue words on the question card (the phrase that rejects the aldehydes is "does not give Tollens' test"), or a `sort` of the clue cards into what each proves. Suggested keys for the card: `[[formula|C_8H_8O]]`, `[[dnp|gives the 2,4-DNP test]]`, `[[tollens|does not give Tollens' test]]`, `[[iodo|yellow precipitate ‘B’ with NaOH and I_2]]`, `[[acid|carboxylic acid ‘C’ with formula C_7H_6O_2]]`.

Never asked: anything printed on the card (the formulas C_8H_8O and C_7H_6O_2, the words "drastic oxidation"), and anything already written on the board.

## 8. Figures and tables

No table is on the copy. Three reaction rows are drawn, each from SMILES with the chemistry tool, each the pinned figure of its own section. All five SMILES of `question.json` pass `--check` against the formulas given there (section 9). The three rows were drawn and rendered at phone width as a trial, in the scratchpad only; the figure-artist or writer makes the real ones in the lesson folder.

```
PY=pipeline/.venv/bin/python ; T=subjects/chemistry/tools/smiles.py ; D=lessons/chemistry/c12-chem-carbonyl-01
$PY $T "CC(=O)c1ccccc1" "CC(=NNc1ccc(cc1[N+](=O)[O-])[N+](=O)[O-])c1ccccc1" --over "2,4-DNP" --under "H+" --label Acetophenone --label "Acetophenone 2,4-dinitrophenylhydrazone" --out $D/fig_r1.svg
$PY $T "CC(=O)c1ccccc1" "O=C(O[Na])c1ccccc1" --over "NaOH + I2" --label Acetophenone --label "Sodium benzoate" --out $D/fig_r2.svg
$PY $T "CC(=O)c1ccccc1" "OC(=O)c1ccccc1" --over "KMnO4" --under "drastic oxidation" --label Acetophenone --label "Benzoic acid" --out $D/fig_r3.svg
```

| Figure | Size, parts | What the trial showed |
|---|---|---|
| `fig_r1` | 529 × 250 · m1, n1, a1, m2, n2 | Reads well. The hydrazone has the C=N–NH link, the –NO_2 groups at 2 and 4, and is the smallest drawing of the three (22 atoms in the same box). "H+" under the arrow is flat: the tool does not raise charges. Either raise the + by hand in the SVG or leave only "2,4-DNP" on the arrow; the typed line 5 shows H^{+} properly. The product's name is 39 characters and reaches the right edge: check it at 360 wide. The tool draws the dinitrophenyl ring on the left of the product, mirrored against the bank's drawing; the structure is the same |
| `fig_r2` | 529 × 250 · m1, n1, a1, m2, n2 | With "NaOH + I2" the label sits clear of the arrow. With "3I2 + 4NaOH" or "I2, NaOH" it touches the arrow (carry-forward 4): after a subscript the tool writes an empty `<tspan dy="-3">`, which does not lift the rest of the label back. The coefficients, CHI_3, 3NaI and 3H_2O are on typed lines 7 and 8. The salt is drawn as –C(=O)–O–Na, the bank's "ONa" |
| `fig_r3` | 512 × 233 · m1, n1, a1, m2, n2 | Reads well as the tool makes it: KMnO_4 above, "drastic oxidation" below, as on the page |

What a row cannot show, and where it goes instead: there is no "+" between drawn reactants, so 2,4-dinitrophenylhydrazine is on the arrow as "2,4-DNP" and in full in typed line 5; there are no by-products, so "+ H_2O" is on line 6 and "CHI_3 + 3NaI + 3H_2O" on line 8. Three structures in one row were tried: 833 wide, unreadable on a phone, and an arrow is drawn between acetophenone and the reagent as if one became the other. Do not use it. –NO_2 is drawn with its charges (N^{+}, O^{−}), not as the teachers' "NO_2"; that is a known limit of the tool.

**What must stay hidden:**
- Before the ask on A: no structure and no name of acetophenone anywhere. Every figure starts with acetophenone, so no reaction figure may come before line 1. The question card shows only C_8H_8O and C_7H_6O_2.
- Before the ask on B: no "CHI_3", no "Iodoform", and no `fig_r2` product or name (`m2`, `n2`), because "Sodium benzoate" on the figure tells the student which product is not the precipitate.
- Before the ask on C (if there is one): no "C_6H_5–COOH", no "Benzoic acid", no `fig_r3`.
- In each figure, show `m1` and `n1` first, then `a1`, then `m2` and `n2` as Sir reaches the product.
- If an ask sits on line 8, lines 7 and 8 are not on the board before it.

**The test grid of the chapter row** ("a yes/no grid names the compound") is not part of the teachers' answer, so it is not a copy block here. If the planner wants it, it belongs inside an ask (cards to sort) or in Sir's marking of the question card. Its values, checked:

| C_8H_8O | 2,4-DNP test | Tollens' test | NaOH and I_2 | Drastic oxidation gives |
|---|---|---|---|---|
| C_6H_5–CO–CH_3 | yes | no | yes, CHI_3 | C_6H_5–COOH (C_7H_6O_2) |
| C_6H_5–CH_2–CHO | yes | yes | no | C_6H_5–COOH (C_7H_6O_2) |
| CH_3–C_6H_4–CHO | yes | yes | no | C_6H_4(COOH)_2 (C_8H_6O_4) |

Colours, if Sir names them: the 2,4-DNP derivative is an orange-red precipitate (NCERT, Example 8.4); iodoform is the yellow precipitate; Tollens' test, when given, shows a silver mirror. The question does not give the colour of the 2,4-DNP precipitate, and the copy does not write it. Do not call it yellow in this lesson: "yellow" is B.

## 9. Checks

**The bank's pages.** `data/sme-cbq/pages/chemistry/p041.png` (question, lines A, B, C with [½] each) and `p042.png` ("Reactions :" and three drawn reactions with [½] each) were read, and the drawings enlarged three times. Reaction 1: acetophenone + 2,4-dinitrophenylhydrazine (H_2N–HN– on the ring, –NO_2 on the next carbon and on the opposite carbon), H^{+} above the arrow, product with C=N–NH–, –NO_2 at 2 and 4, then "+ H_2O". Reaction 2: acetophenone + 3I_2 + 4NaOH → ring–C(=O)–ONa + CHI_3 + 3NaI + 3H_2O, nothing on the arrow, names Acetophenone, Sodium benzoate, Iodoform. Reaction 3: acetophenone, KMnO_4 above and "drastic oxidation" below the arrow, benzoic acid (–C(=O)–OH). All agree with `question.json`.

**Formulas, balance, widths, marks** (`python3`, standard library; the width counter is `plain()` of `pipeline/steps/step05_validate/validate.py`):

```python
import re, sys, importlib.util
from collections import Counter
from fractions import Fraction as F

def atoms(f):
    """Count atoms in a condensed formula such as C6H5C(CH3)=N-NH-C6H3(NO2)2 (bond signs are ignored)."""
    f = re.sub(r'[–=≡\-\s]', '', f)
    def parse(s, i=0):
        c = Counter()
        while i < len(s):
            ch = s[i]
            if ch == '(':
                inner, i = parse(s, i + 1)
                m = re.match(r'\d+', s[i:]); n = int(m.group()) if m else 1; i += len(m.group()) if m else 0
                for k, v in inner.items(): c[k] += v * n
            elif ch == ')': return c, i + 1
            else:
                m = re.match(r'([A-Z][a-z]?)(\d*)', s[i:]); c[m.group(1)] += int(m.group(2) or 1); i += len(m.group())
        return c, i
    return parse(f)[0]

def side(terms):
    t = Counter()
    for n, f in terms:
        for k, v in atoms(f).items(): t[k] += n * v
    return dict(sorted(t.items()))

def hill(f):
    a = atoms(f); out = ''
    for k in ['C', 'H'] + sorted(x for x in a if x not in 'CH'):
        if a.get(k): out += k + (str(a[k]) if a[k] > 1 else '')
    return out

print('1. Molecular formulas of the lines as typed')
for name, f, want in [('A  C6H5–CO–CH3', 'C6H5COCH3', 'C8H8O'), ('B  CHI3', 'CHI3', 'CHI3'), ('C  C6H5–COOH', 'C6H5COOH', 'C7H6O2'),
                      ('2,4-DNP  H2N–NH–C6H3(NO2)2', 'H2NNHC6H3(NO2)2', 'C6H6N4O4'),
                      ('hydrazone  C6H5C(CH3)=N–NH–C6H3(NO2)2', 'C6H5C(CH3)=N-NH-C6H3(NO2)2', 'C14H12N4O4'),
                      ('sodium benzoate  C6H5COONa', 'C6H5COONa', 'C7H5NaO2')]:
    got = hill(f); print(f'   {name:44s} {got:12s} expected {want:11s}', 'OK' if got == want else 'WRONG')

print('2. Degree of unsaturation of A, C8H8O = (2C + 2 − H)/2 =', (2 * 8 + 2 - 8) // 2, '(benzene ring 4 + C=O 1)')
print('   of C, C7H6O2 =', (2 * 7 + 2 - 6) // 2, '(benzene ring 4 + C=O of –COOH 1)')

print('3. Balance of each equation (atoms on the left, atoms on the right)')
A = 'C6H5COCH3'
eqs = {
 'R1  2,4-DNP : A + H2N–NH–C6H3(NO2)2 → hydrazone + H2O': ([(1, A), (1, 'H2NNHC6H3(NO2)2')], [(1, 'C6H5C(CH3)NNHC6H3(NO2)2'), (1, 'H2O')]),
 'R2  iodoform : A + 3I2 + 4NaOH → C6H5COONa + CHI3 + 3NaI + 3H2O': ([(1, A), (3, 'I2'), (4, 'NaOH')], [(1, 'C6H5COONa'), (1, 'CHI3'), (3, 'NaI'), (3, 'H2O')]),
 'R3  as the bank draws it : A → C6H5COOH (no by-products)': ([(1, A)], [(1, 'C6H5COOH')]),
 'R3  in full : A + 4[O] → C6H5COOH + CO2 + H2O': ([(1, A), (4, 'O')], [(1, 'C6H5COOH'), (1, 'CO2'), (1, 'H2O')]),
 'wrong: A + I2 + NaOH → C6H5COONa + CHI3': ([(1, A), (1, 'I2'), (1, 'NaOH')], [(1, 'C6H5COONa'), (1, 'CHI3')]),
 'wrong: A + 3I2 + 3NaOH → C6H5COONa + CHI3 + 3NaI + 3H2O': ([(1, A), (3, 'I2'), (3, 'NaOH')], [(1, 'C6H5COONa'), (1, 'CHI3'), (3, 'NaI'), (3, 'H2O')]),
 'wrong: A + 3I2 + 4NaOH → C6H5COONa + CHI3 + 3NaI + 2H2O': ([(1, A), (3, 'I2'), (4, 'NaOH')], [(1, 'C6H5COONa'), (1, 'CHI3'), (3, 'NaI'), (2, 'H2O')]),
}
for k, (l, r) in eqs.items():
    L, R = side(l), side(r); print(f'   {k}\n      left {L}\n      right {R}   ', 'BALANCED' if L == R else 'not balanced')

print('4. The carbon that is lost: A has', atoms(A)['C'], 'C, C has', atoms('C6H5COOH')['C'], 'C; in R2, CHI3 carries', atoms('CHI3')['C'], 'C and the salt', atoms('C6H5COONa')['C'])

print('5. Candidates and wrong answers: formula against the question')
for name, f in [('Acetophenone C6H5COCH3', A), ('Phenylethanal C6H5CH2CHO', 'C6H5CH2CHO'), ('4-Methylbenzaldehyde CH3C6H4CHO', 'CH3C6H4CHO'),
                ('Benzaldehyde C6H5CHO', 'C6H5CHO'), ('Propiophenone C6H5COCH2CH3', 'C6H5COCH2CH3'), ('Phenylethanoic acid C6H5CH2COOH', 'C6H5CH2COOH'),
                ('4-Methylbenzoic acid CH3C6H4COOH', 'CH3C6H4COOH'), ('Benzene-1,4-dicarboxylic acid C6H4(COOH)2', 'C6H4(COOH)2'), ('Iodomethane CH3I', 'CH3I'), ('Chloroform CHCl3', 'CHCl3')]:
    print(f'   {name:44s} {hill(f)}')

print('6. Widths the way validate.py counts them (limit 44; 40 beside a mark)')
spec = importlib.util.spec_from_file_location('v', 'pipeline/steps/step05_validate/validate.py'); v = importlib.util.module_from_spec(spec); spec.loader.exec_module(v)
for t in ['A = C_6H_5–CO–CH_3 (Acetophenone)', 'B = CHI_3 (Iodoform)', 'C = C_6H_5–COOH (Benzoic acid)', 'Reactions :',
          'C_6H_5COCH_3 + H_2N–NH–C_6H_3(NO_2)_2 \\to{H^{+}}{}', 'C_6H_5C(CH_3)=N–NH–C_6H_3(NO_2)_2 + H_2O',
          'C_6H_5COCH_3 + 3I_2 + 4NaOH →', 'C_6H_5COONa + CHI_3 + 3NaI + 3H_2O', 'C_6H_5COCH_3 \\to{KMnO_4}{drastic oxidation} C_6H_5COOH',
          'C_6H_5COCH_3 + 3I_2 + 4NaOH → C_6H_5COONa + CHI_3 + 3NaI + 3H_2O',
          'C_6H_5COCH_3 + H_2N–NH–C_6H_3(NO_2)_2 \\to{H^{+}}{} C_6H_5C(CH_3)=N–NH–C_6H_3(NO_2)_2 + H_2O',
          'Acetophenone + 2,4-Dinitrophenylhydrazine \\to{H^{+}}{}', 'Acetophenone 2,4-dinitrophenylhydrazone + H_2O']:
    print(f'   {len(v.plain(t)):3d}  {t}')

print('7. Marks: 6 lines × ½ =', sum([F(1, 2)] * 6), '(question: 3)')
```

Output:

```
1. Molecular formulas of the lines as typed
   A  C6H5–CO–CH3                               C8H8O        expected C8H8O       OK
   B  CHI3                                      CHI3         expected CHI3        OK
   C  C6H5–COOH                                 C7H6O2       expected C7H6O2      OK
   2,4-DNP  H2N–NH–C6H3(NO2)2                   C6H6N4O4     expected C6H6N4O4    OK
   hydrazone  C6H5C(CH3)=N–NH–C6H3(NO2)2        C14H12N4O4   expected C14H12N4O4  OK
   sodium benzoate  C6H5COONa                   C7H5NaO2     expected C7H5NaO2    OK
2. Degree of unsaturation of A, C8H8O = (2C + 2 − H)/2 = 5 (benzene ring 4 + C=O 1)
   of C, C7H6O2 = 5 (benzene ring 4 + C=O of –COOH 1)
3. Balance of each equation (atoms on the left, atoms on the right)
   R1  2,4-DNP : A + H2N–NH–C6H3(NO2)2 → hydrazone + H2O
      left {'C': 14, 'H': 14, 'N': 4, 'O': 5}
      right {'C': 14, 'H': 14, 'N': 4, 'O': 5}    BALANCED
   R2  iodoform : A + 3I2 + 4NaOH → C6H5COONa + CHI3 + 3NaI + 3H2O
      left {'C': 8, 'H': 12, 'I': 6, 'Na': 4, 'O': 5}
      right {'C': 8, 'H': 12, 'I': 6, 'Na': 4, 'O': 5}    BALANCED
   R3  as the bank draws it : A → C6H5COOH (no by-products)
      left {'C': 8, 'H': 8, 'O': 1}
      right {'C': 7, 'H': 6, 'O': 2}    not balanced
   R3  in full : A + 4[O] → C6H5COOH + CO2 + H2O
      left {'C': 8, 'H': 8, 'O': 5}
      right {'C': 8, 'H': 8, 'O': 5}    BALANCED
   wrong: A + I2 + NaOH → C6H5COONa + CHI3
      left {'C': 8, 'H': 9, 'I': 2, 'Na': 1, 'O': 2}
      right {'C': 8, 'H': 6, 'I': 3, 'Na': 1, 'O': 2}    not balanced
   wrong: A + 3I2 + 3NaOH → C6H5COONa + CHI3 + 3NaI + 3H2O
      left {'C': 8, 'H': 11, 'I': 6, 'Na': 3, 'O': 4}
      right {'C': 8, 'H': 12, 'I': 6, 'Na': 4, 'O': 5}    not balanced
   wrong: A + 3I2 + 4NaOH → C6H5COONa + CHI3 + 3NaI + 2H2O
      left {'C': 8, 'H': 12, 'I': 6, 'Na': 4, 'O': 5}
      right {'C': 8, 'H': 10, 'I': 6, 'Na': 4, 'O': 4}    not balanced
4. The carbon that is lost: A has 8 C, C has 7 C; in R2, CHI3 carries 1 C and the salt 7
5. Candidates and wrong answers: formula against the question
   Acetophenone C6H5COCH3                       C8H8O
   Phenylethanal C6H5CH2CHO                     C8H8O
   4-Methylbenzaldehyde CH3C6H4CHO              C8H8O
   Benzaldehyde C6H5CHO                         C7H6O
   Propiophenone C6H5COCH2CH3                   C9H10O
   Phenylethanoic acid C6H5CH2COOH              C8H8O2
   4-Methylbenzoic acid CH3C6H4COOH             C8H8O2
   Benzene-1,4-dicarboxylic acid C6H4(COOH)2    C8H6O4
   Iodomethane CH3I                             CH3I
   Chloroform CHCl3                             CHCl3
6. Widths the way validate.py counts them (limit 44; 40 beside a mark)
    30  A = C_6H_5–CO–CH_3 (Acetophenone)
    19  B = CHI_3 (Iodoform)
    28  C = C_6H_5–COOH (Benzoic acid)
    11  Reactions :
    35  C_6H_5COCH_3 + H_2N–NH–C_6H_3(NO_2)_2 \to{H^{+}}{}
    32  C_6H_5C(CH_3)=N–NH–C_6H_3(NO_2)_2 + H_2O
    25  C_6H_5COCH_3 + 3I_2 + 4NaOH →
    30  C_6H_5COONa + CHI_3 + 3NaI + 3H_2O
    27  C_6H_5COCH_3 \to{KMnO_4}{drastic oxidation} C_6H_5COOH
    56  C_6H_5COCH_3 + 3I_2 + 4NaOH → C_6H_5COONa + CHI_3 + 3NaI + 3H_2O
    68  C_6H_5COCH_3 + H_2N–NH–C_6H_3(NO_2)_2 \to{H^{+}}{} C_6H_5C(CH_3)=N–NH–C_6H_3(NO_2)_2 + H_2O
    47  Acetophenone + 2,4-Dinitrophenylhydrazine \to{H^{+}}{}
    45  Acetophenone 2,4-dinitrophenylhydrazone + H_2O
7. Marks: 6 lines × ½ = 3 (question: 3)
```

**Structures** (`pipeline/.venv/bin/python subjects/chemistry/tools/smiles.py --check …`, RDKit): the five SMILES of `question.json`, iodoform, and the three compounds of the grid.

```
CC(=O)c1ccccc1 → C8H8O · M = 120.15 g/mol                                             acetophenone (question: C_8H_8O)
NNc1ccc(cc1[N+](=O)[O-])[N+](=O)[O-] → C6H6N4O4 · M = 198.14 g/mol                    2,4-dinitrophenylhydrazine
CC(=NNc1ccc(cc1[N+](=O)[O-])[N+](=O)[O-])c1ccccc1 → C14H12N4O4 · M = 300.27 g/mol     the hydrazone
O=C(O[Na])c1ccccc1 → C7H5NaO2 · M = 144.10 g/mol                                      sodium benzoate
OC(=O)c1ccccc1 → C7H6O2 · M = 122.12 g/mol                                            benzoic acid (question: C_7H_6O_2)
IC(I)I → CHI3 · M = 393.73 g/mol                                                      iodoform
O=CCc1ccccc1 → C8H8O · M = 120.15 g/mol                                               phenylethanal
Cc1ccc(C=O)cc1 → C8H8O · M = 120.15 g/mol                                             4-methylbenzaldehyde
```

**The subject's checks.** `subjects/chemistry/checks.py` was run on a trial lesson holding the nine copy lines and the question text: `errors: []`, `warnings: []`.

**Facts against NCERT** (`python3 pipeline/tools/ncert.py text CHE12L 8 --grep <word>`, the latest Class 12 Chemistry book, chapter 8):

| Fact used | NCERT's words |
|---|---|
| The whole identification | Example 8.4: "(A) forms 2,4-DNP derivative. Therefore, it is an aldehyde or a ketone. Since it does not reduce Tollens' or Fehling reagent, (A) must be a ketone. (A) responds to iodoform test. Therefore, it should be a methyl ketone … The molecular formula of (B) indicates that it should be benzoic acid … (A) … should be phenyl methyl ketone (acetophenone)." |
| The 2,4-DNP reaction and its typed form | Example 8.4: "C6H5–C(=O)–CH3 + H2NHN–C6H3(NO2)2 (2, 4–Dinitrophenylhydrazine) → (–H2O) C6H5(H3C)C=N–NH–C6H3(NO2)2 (2, 4–DNP derivative)" |
| H^{+} on the arrow | "ammonia and its derivatives H₂N-Z add to the carbonyl group of aldehydes and ketones. The reaction is reversible and catalysed by acid." |
| Colour of the 2,4-DNP derivative | Example 8.4: "forms an orange-red precipitate with 2,4-DNP reagent"; and "2,4-DNP-derivatives are yellow, orange or red solids" |
| Tollens' test is for aldehydes | "On warming an aldehyde with freshly prepared ammoniacal silver nitrate solution (Tollens' reagent), a bright silver mirror is produced" |
| Iodoform test and the CH_3CO– group | "Iodoform reaction with sodium hypoiodite is also used for detection of CH₃CO group or CH₃CH(OH) group" |
| Sodium salt with one carbon less, CH_3 becomes haloform | "methyl ketones are oxidised by sodium hypohalite to sodium salts of corresponding carboxylic acids having one carbon atom less than that of carbonyl compound. The methyl group is converted to haloform." and "R–C(O)–CH3 → (NaOX) R–C(O)–ONa + CHX3 (X = Cl, Br, I)" |
| Ketones need drastic oxidation, a C–C bond breaks | "Ketones are generally oxidised under vigorous conditions, i.e., strong oxidising agents and at elevated temperatures. Their oxidation involves carbon-carbon bond cleavage" |
| KMnO_4 as a reagent of vigorous oxidation | "Aromatic carboxylic acids can be prepared by vigorous oxidation of alkyl benzenes with chromic acid or acidic or alkaline potassium permanganate. The entire side chain is oxidised to the carboxyl group irrespective of length of the side chain." (said of alkyl benzenes; NCERT's own reagent for acetophenone in Example 8.4 is chromic acid) |
| Acetophenone to benzoic acid is in the book | Exercise 8.7: "Show how each of the following compounds can be converted to benzoic acid … (ii) Acetophenone" |
| Phenylethanal and 4-methylbenzaldehyde give Tollens' test | They are aldehydes (sentence on Tollens' test above). 4-Methylacetophenone going to benzene-1,4-dicarboxylic acid (Example 8.5 (iv)) shows a ring CH_3 is oxidised to –COOH |

Not found in the text table, so not used on screen: the IUPAC name of acetophenone, and NCERT's drawn equations for the iodoform reaction and the oxidation in Example 8.4 (they are pictures there). The bank's name "Acetophenone" and NCERT's "phenyl methyl ketone (acetophenone)" are enough.

**Answer unique?** A needs a C=O (2,4-DNP), must not be an aldehyde (Tollens'), must have CH_3CO– (iodoform) and must leave a 7-carbon acid C_7H_6O_2 with 5 degrees of unsaturation, which is benzoic acid. CH_3CO– (2 carbons) + C_6H_5– (6 carbons) = C_8H_8O. Acetophenone is the only such compound in the syllabus.

## 10. Words a student may not know

| Word | For the word card |
|---|---|
| 2,4-DNP test | 2,4-Dinitrophenylhydrazine is added. A coloured precipitate (orange-red) shows a C=O group: an aldehyde or a ketone |
| Tollens' test | Warming with ammoniacal silver nitrate. A silver mirror shows an aldehyde; a ketone gives nothing |
| Iodoform test | NaOH and I_2. A yellow precipitate of CHI_3 shows a CH_3CO– group |
| Iodoform | CHI_3, a yellow solid |
| Precipitate | A solid that separates out of a solution |
| Methyl ketone | A ketone with CH_3 on the C=O carbon: CH_3–CO–R |
| Drastic oxidation | Oxidation with a strong oxidising agent such as KMnO_4, with heating; a C–C bond is broken |
| Hydrazone | The product with a C=N–NH– link, formed when a C=O compound joins a hydrazine and loses H_2O |
| Acetophenone | C_6H_5–CO–CH_3, phenyl methyl ketone |
| Sodium benzoate | C_6H_5COONa, the sodium salt of benzoic acid; it stays dissolved |

How Sir says them: "two four D N P"; "C six H five, C O, C H three"; "C H I three"; "K M n O four"; "Tollens' test".
