# Examiner review, round 1: c12-chem-carbonyl-01

Chemistry · Class 12 · Ch 8 Aldehydes, Ketones and Carboxylic Acids · Q4 (bank p041–042) · 3 marks · identify-from-case · format reaction

Read: question.json (question, model_answer, figure_needs), lesson.json, script.md, subjects/chemistry/guide.md sections 2, 3 and 7, pipeline/rules/exam-first.md, pipeline/rules/formats.md, validate.json. Screenshots checked: 1280x720/25_end, 390x844/27–28 (s07), 360x640-wrong/26 (s05), 35 (s06).

## 1. The copy as the board shows it at the end

| # | Scene | Block | Text on the board | Mark |
|---|---|---|---|---|
| – | s02 | note (working) | Each test asks one question: 2,4-DNP test : C=O group? · Tollens' test : an aldehyde? · NaOH + I_2 : CH_3CO– group? | – |
| – | s02 | students (working) | Riya: A = C_6H_5–CO–CH_3 · Aman: A = C_6H_5–CH_2–CHO | – |
| – | s02 | write, red, sm (working) | C_8H_8O fits an aldehyde too: Tollens' decides | – |
| 1 | s02 | write | A = C_6H_5–CO–CH_3 (Acetophenone) | ½ |
| 2 | s03 | write | B = CHI_3 (Iodoform) | ½ |
| 3 | s04 | write | C = C_6H_5–COOH (Benzoic acid) | ½ |
| – | s05 | fig r1 (pinned) | Acetophenone →(2,4-DNP) Acetophenone 2,4-dinitrophenylhydrazone, names under both | – |
| 4 | s05 | write | Reactions : | – |
| 5 | s05 | write | C_6H_5COCH_3 + H_2N–NH–C_6H_3(NO_2)_2 \to{H^{+}}{} | – |
| 6 | s05 | write, indent | C_6H_5C(CH_3)=N–NH–C_6H_3(NO_2)_2 + H_2O | ½ |
| – | s06 | fig r2 (pinned) | Acetophenone →(NaOH + I_2) Sodium benzoate, names under both | – |
| – | s06 | status (replaced) | Right side : C_6H_5COONa + CHI_3 + 3NaI, then Na : 1 + 3 = 4, so 4NaOH | – |
| 7 | s06 | write | C_6H_5COCH_3 + 3I_2 + 4NaOH → | – |
| 8 | s06 | write, indent | C_6H_5COONa + CHI_3 + 3NaI + 3H_2O | ½ |
| – | s07 | fig r3 (pinned) | Acetophenone →(KMnO_4 / drastic oxidation) Benzoic acid, names under both | – |
| 9 | s07 | write | C_6H_5COCH_3 \to{KMnO_4}{drastic oxidation} C_6H_5COOH | ½ |

Marks on the copy: six lines at ½ = **3**, equal to the question's 3 marks. Copy lines: 9 (plus 1 working line) for 3 marks, within the 10–14 band once the working line is counted; no marked line is over 40 characters (longest, line 6, is 32 characters as rendered).

## 2. Model answer line → on the copy?

| Model answer line (mark) | On the copy? | Note |
|---|---|---|
| A = C_6H_5–CO–CH_3 (Acetophenone) (½) | Yes, line 1, s02 | Word for word; ½ on the line. |
| B = CHI_3 (Iodoform) (½) | Yes, line 2, s03 | Word for word; ½. |
| C = C_6H_5–COOH (Benzoic acid) (½) | Yes, line 3, s04 | Word for word; ½. |
| Reactions : | Yes, line 4, s05 | Label at the start of the line, as in guide §3. |
| Acetophenone + 2,4-DNP →(H^{+}) hydrazone + H_2O, drawn (½) | Yes, fig r1 + lines 5–6 | Typed in condensed form exactly as guide §2 "Identify, with drawn reactions" prescribes; H^{+} above the arrow; + H_2O after the product; ½ on the products line. The reagent is not drawn as a third ring (figure_needs: three rings too wide for a phone); the typed line carries it in full. Acceptable. |
| Acetophenone + 3I_2 + 4NaOH → Sodium benzoate + CHI_3 + 3NaI + 3H_2O (½) | Yes, fig r2 + lines 7–8 | Same coefficients and products, same order; arrow carries nothing in the typed line, as in the bank. ½ on the products line. |
| Acetophenone →(KMnO_4 above, drastic oxidation below) Benzoic acid (½) | Yes, fig r3 + line 9 | KMnO_4 above, "drastic oxidation" below, no by-products, as in the bank. ½. |

Order: A, B, C, Reactions, R1, R2, R3: same as the teachers'. Nothing mark-earning is missing; no number, name, coefficient or reagent differs.

Not asked by the question, on the board: the note, the two-students card, the status lines and the red line "C_8H_8O fits an aldehyde too: Tollens' decides". These are working, not answer lines, and carry no marks; a student who wrote the red line as a justification would lose nothing. No extra reaction or side topic is on the copy.

## 3. Format against the chemistry guide

- Identify A, B, C (guide §2): one `write` per compound "A = formula (name)", one equation per reaction, ½ per compound and ½ per equation: matches, and matches the guide's own worked block for this very question line for line.
- Formulas (§3): subscripts everywhere, also after brackets (C_6H_3(NO_2)_2, C(CH_3)); charge in braces (H^{+}); long dash – for bonds; no "=" used as an arrow; reagent above and condition below the arrow (\to{KMnO_4}{drastic oxidation}).
- Long lines (§3): both equations over 40 characters break after the arrow, products on an indented second `write` that carries the ½. Line 9 is 20 characters plus the arrow labels; it fits at 390 px (screenshot 28_3-0-s07).
- Names: Acetophenone, Iodoform, Benzoic acid, Sodium benzoate, Acetophenone 2,4-dinitrophenylhydrazone: the bank's and NCERT's names.
- Colour (§7.8): iodoform yellow, stated as a word in the question and in s03.

## 4. Numbers and facts recomputed (Python, RDKit)

- Formulas from the figures' SMILES: acetophenone C8H8O; 2,4-DNP C6H6N4O4; hydrazone C14H12N4O4; sodium benzoate C7H5NaO2; benzoic acid C7H6O2: all match question.json. Aman's C_6H_5–CH_2–CHO is C8H8O too, so the "same formula" trap is real.
- Reaction 1 balance: C14 H14 N4 O5 on both sides. Balanced.
- Reaction 2 balance: C8 H12 O5 I6 Na4 on both sides. Balanced. Na count 1 + 3 = 4 and I count 3 + 3 = 6 (so 3I_2) as Sir states.
- Reaction 3: unbalanced skeleton, exactly as the bank writes it (no by-products). Not a fault.
- Carbon count 8 → 7: correct; the methyl carbon is lost (as CO_2) in drastic oxidation, as s04 and s07 say.
- Substituent positions in r1 (§7.10): the hydrazone ring carries NO_2 ortho and para to –NH– (2,4-), checked on the 360 px screenshot and in the SMILES.
- Marks: 6 × ½ = 3.

Facts in Sir's lines and feedback: 2,4-DNP tests for C=O; Tollens' negative rules out an aldehyde; NaOH + I_2 tests for CH_3CO–; CH_3 → CHI_3 by replacing all three H; ketones need drastic oxidation; KMnO_4 cleaves the C(=O)–CH_3 bond and leaves –COOH on the ring; sodium benzoate is soluble, so it is not the precipitate. All correct and in line with NCERT Ch 8. The second-valid-answer check (§7.12): no other C8H8O compound passes all four clues (the tolualdehydes are aldehydes and fail Tollens'), so no valid answer is called wrong.

## 5. The asks

| Scene | Kind | Right option | Wrong options: real mistake? | Already on the board before the ask? |
|---|---|---|---|---|
| s02 | two | Riya (C_6H_5–CO–CH_3): right | Aman (C_6H_5–CH_2–CHO): the classic formula-fits-but-fails-Tollens' error; Both: stopping after formula + 2,4-DNP. Both really wrong. | No: line 1 and the red line come during the praise. |
| s03 | mcq | CHI_3: right | C_6H_5COONa (picking the other product, the salt); CH_3I (one iodine instead of three). Both real and wrong. | No: line 2 comes during the praise; no figure shows CHI_3. |
| s06 | tiles | 4: right | 3 (matching NaOH to 3I_2, forgetting the salt's Na); 1 (only the salt's Na). Both real and wrong. | No: the status line shows the right side, not the count; lines 7–8 come during the praise. |

Students supply three of the six marked lines (A, B, the balanced iodoform equation): half, as exam-first.md asks.

## 6. Problems

No mark-earning line is missing or wrong, the marks add up to 3, and no fact or number is wrong. Nothing blocks.

Notes, not fixes (for the round summary or the writer's next touch; none changes the copy):

- N1 (s05, fig r1): the figure's arrow shows only "2,4-DNP", while figure_needs and the bank put H^{+} on the arrow. The typed line 5 already carries H^{+}, so no mark is affected. If the figure is redrawn for any other reason, label its arrow "2,4-DNP, H^{+}" so the drawing and the typed line agree.
- N2 (s05, validate.json): the single warning "leave a space between a number and its unit" on line 5 is the shared validator's known false positive on chemical formulas (guide §3 says to record it in review.md). Record it there; do not change the line.
- N3 (for the screen reviewer, not an examiner item): at 360x640 (360x640-wrong/35_2-0-ask.png) the green status "Na : 1 + 3 = 4, so 4NaOH" sits inside the pinned figure card of r2, and the "Earlier boards" tab covers part of the section heading.

Examiner verdict: PASS

Fixes: none (0).
