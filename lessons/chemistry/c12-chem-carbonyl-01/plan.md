# Plan · c12-chem-carbonyl-01

Chemistry, Class 12 · Chapter 8 Aldehydes, Ketones and Carboxylic Acids · Identify A, B, C and write the reactions · 3 marks (6 × ½)
Pattern `identify-from-case` · format `reaction` · topic "Tests that identify a carbonyl compound" · title "Four clues name A, B and C" (26 characters)
Source line: "Competency-based question · teachers' bank" (Q4, pages 41 and 42 of the bank). No exam year anywhere.

## Before writing: what is carried over from the analysis

1. **The teachers' answer is right and is kept line for line**, in their order and with their marks (analysis, section 3). Nothing is added to the copy. The three drawn reactions become three figures, each with its typed equation under it; the typed line carries the ½.
2. **The oxidation line stays a skeleton equation** (8 carbon atoms on the left, 7 on the right), as the bank and NCERT write it. No CO_2, no H_2O. The reviewer's "every equation is balanced" rule does not apply to line 9.
3. **KMnO_4 stays** (NCERT's Example 8.4 says chromic acid; both are right).
4. **"Iodoform" is B.** Until B is on the board (end of s03) nobody says or writes "iodoform" or "CHI_3": Sir calls the test "NaOH aur I two wala test". The 2,4-DNP precipitate is never given a colour ("yellow" is B).
5. **Many students know "acetophenone" by heart.** So the lesson spends its asks on the reasoning (two compounds fit the formula), on which product is B, and on the balanced equation, where the marks are lost.

## Marks table

| # | Mark step (copy line) | Marks | Who |
|---|---|---|---|
| 1 | A = C_6H_5–CO–CH_3 (Acetophenone) | ½ | **student** (`two`, s02) |
| 2 | B = CHI_3 (Iodoform) | ½ | **student** (`mcq`, s03) |
| 3 | C = C_6H_5–COOH (Benzoic acid) | ½ | Sir (s04): once A is known it is a count from the card (C_7H_6O_2 is printed there), so asking it would only check reading |
| 6 | 2,4-DNP reaction | ½ | Sir (s05): the structure of a hydrazone is not a one-tap decision |
| 8 | NaOH + I_2 reaction, balanced | ½ | **student** (`tiles`, s06): the number before NaOH, where the ½ is lost |
| 9 | Drastic oxidation | ½ | Sir (s07): reagent and words on the arrow are given by the question, the product is line 3 |

3 of 6 mark steps are the student's (the rule asks for at least half). The identification the question turns on (A and B) is the student's; C follows from the student's own two answers and the formula on the card.

## The copy on the board (the exam answer)

| # | Block | Text | Mark | Written |
|---|---|---|---|---|
| – | `write`, red, `size: sm` | `C_8H_8O fits an aldehyde too: Tollens' decides` | | s02 praise (the trap, confirmed where it bit; not a copy line) |
| 1 | `write` | `A = C_6H_5–CO–CH_3 (Acetophenone)` | ½ | s02 praise |
| 2 | `write` | `B = CHI_3 (Iodoform)` | ½ | s03 praise |
| 3 | `write` | `C = C_6H_5–COOH (Benzoic acid)` | ½ | s04 |
| 4 | `write`, navy | `Reactions :` | | s05, first words |
| – | `fig` | `r1` acetophenone → acetophenone 2,4-dinitrophenylhydrazone | | s05 |
| 5 | `write`, blue | `C_6H_5COCH_3 + H_2N–NH–C_6H_3(NO_2)_2 \to{H^{+}}{}` | | s05 |
| 6 | `write`, blue, `indent: 1` | `C_6H_5C(CH_3)=N–NH–C_6H_3(NO_2)_2 + H_2O` | ½ | s05 |
| – | `fig` | `r2` acetophenone → sodium benzoate | | s06 |
| 7 | `write`, blue | `C_6H_5COCH_3 + 3I_2 + 4NaOH →` | | s06 praise |
| 8 | `write`, blue, `indent: 1` | `C_6H_5COONa + CHI_3 + 3NaI + 3H_2O` | ½ | s06 praise |
| – | `fig` | `r3` acetophenone → benzoic acid | | s07 |
| 9 | `write`, blue | `C_6H_5COCH_3 \to{KMnO_4}{drastic oxidation} C_6H_5COOH` | ½ | s07 |

- 9 written copy lines (a 3-mark copy has 10 to 14; the analysis shows it cannot be made longer without adding lines the teachers did not write). Marks: 6 × ½ = 3.
- Widths counted with the validator's `plain()`: lines 1 to 9 are 30, 19, 28, 11, 35, 32, 25, 30, 27 characters (limit 44; 40 beside a mark). The red line is 44.
- All on-screen strings of this plan (copy lines, note, student cards, status lines, prompts, options, remember points, end card) were run through `subjects/chemistry/checks.py` and the profile's `never_on_screen` list: 0 messages.
- "A = …" without brackets, as the bank writes it. Lines 1 to 3 are plain `write` lines, as in the guide's sample of this very answer (green is kept for a "∴" or "Answer :" line, and this copy has neither). No Given block: the bank's answer has none (format `reaction`, where it is optional).
- Line 9: the arrow carries a long under-label; the screen reviewer looks at it at 360 × 640.

## The question card

```
"text": "An organic compound ‘A’ (molecular formula [[formula|C_8H_8O]]) [[dnp|gives the 2,4-DNP test]]. It [[tollens|does not give Tollens' test]], but gives a [[ppt|yellow precipitate ‘B’]] with [[iodo|NaOH and I_2]]. On [[drastic|drastic oxidation]], it gives a [[acid|carboxylic acid ‘C’]] with formula [[cformula|C_7H_6O_2]]. [[ask|Identify ‘A’, ‘B’ and ‘C’ and write the reactions involved.]]"
```

With the markup removed it equals `question.json` word for word (checked in Python). No `circle` marks.

| When | Mark |
|---|---|
| s01, as Sir reads | underline `formula`, `dnp`, `tollens`, `iodo`, `cformula` · highlight `ask` |
| s03, first sentence | highlight `ppt` (B is the precipitate: this is what the ask is about) |
| s04, first sentence | underline `acid` |
| not used | `drastic` (kept as a piece so a reviewer can have it marked in s04) |

## Figures (three, all from the SMILES tool; one pinned per reaction section)

Section 1 has no figure: the question card, the note and the two student cards fill it, and the two candidates are typed the way the teachers type line 1.

| Name | Row | On the arrow | Parts, in the order Sir reaches them | Must not show |
|---|---|---|---|---|
| `r1` | acetophenone → acetophenone 2,4-dinitrophenylhydrazone | over "2,4-DNP" (no "H+": the tool cannot raise the charge; H^{+} is on typed line 5) | `m1` `n1` → `a1` → `m2` `n2` | – |
| `r2` | acetophenone → sodium benzoate (drawn as –C(=O)–O–Na) | over "NaOH + I2" (subscript last, so it sits clear of the arrow) | `m1` `n1` → `a1` → `m2` `n2` | any coefficient (3I_2, 4NaOH): the tiles ask is the 4 |
| `r3` | acetophenone → benzoic acid | over "KMnO4", under "drastic oxidation" | `m1` `n1` → `a1` → `m2` `n2` | CO_2 or any by-product |

Every part starts hidden. No figure appears before line 1 is on the board (each starts with acetophenone); `r2` appears only after B is written; `r3` only after C is written. So no figure can give an answer away.

## Scenes

Four sections. Turns: tell, **two**, **mcq**, tell, tell, **tiles**, tell.

| section | scene | tell / ask | what Sir explains or demonstrates | what is written on the board | ask kind + prompt | options (✓ / the mistake each one catches) | why this ask, here |
|---|---|---|---|---|---|---|---|
| question screen | intro | tell | Hook card (surprise): "A has 8 carbon atoms. The acid it gives has only 7. One carbon leaves, and the yellow precipitate shows which one." Two sentences: eight carbons in the compound, seven in its acid; where the one carbon went is told by the clues; "ghabrao mat, chalo saath me dekhte hain". He names no compound. | hook title "Class 12 · Aldehydes and Ketones · 3 marks" | | | |
| 1 · "Name A, B and C" | s01 Read the four clues | tell | Reads the question once, three sentences, one clue pair each: formula and 2,4-DNP; Tollens' not given, yellow precipitate B with NaOH and I_2; acid C with its formula, and what is asked. No decoding yet. | `question` at 0 · underline `formula` 0.25, `dnp` 0.7 · underline `tollens` 1.2, `iodo` 1.6 · underline `cformula` 2.4 · highlight `ask` 2.75 | | | |
| 1 | s02 Two students, one formula | **ask** | Set-up (3 sentences). (0) The tool: every test asks one question. 2,4-DNP: is there a C=O group? Tollens': is it an aldehyde? NaOH and I_2: is there a CH_3CO– group? (1) Two students wrote two different A's; both have the formula C_8H_8O and both have C=O. (2) The question. He does NOT say which clue removes whom, and does not call either compound an aldehyde or a ketone. | `note` at 0.15: title "Each test asks one question", lines "2,4-DNP test : C=O group?" · "Tollens' test : an aldehyde?" · "NaOH + I_2 : CH_3CO– group?" · `students` at 1.2: Riya "A = C_6H_5–CO–CH_3", Aman "A = C_6H_5–CH_2–CHO" · praise: red sm line (trap) `ok:1.3` · line 1 with ½ `ok:2.5` | **two**, device `compare-answers`. Prompt: "Whose A fits every clue on the card?" | "Riya" ✓ (1st of 3) · "Aman": takes "formula fits, C=O present, gives benzoic acid on oxidation" as enough (mistake 1); nudge: Aman's A ends in –CHO, read what the card says about Tollens' test · "Both": stops at the formula and the 2,4-DNP test (the trap); nudge: both pass those two, but two clues on the card are still unused | This is the decision of the whole question and the chapter's trap: a compound that fits the formula but fails a test. Two real answers that both fit C_8H_8O are exactly two interpretations of the same clues, which is what `two` is for; a plain mcq of names would be answered from memory. |
| 1 | s03 Which product is B? | **ask** | Bridge "Ab B dekho" (next step). (0) NaOH and I_2 break the CH_3CO– group into two products. (1) The CH_3 carbon goes into one product, the part with the ring into the other. (2) The question. He does not say which one dissolves, and does not say how many iodine atoms. | highlight `ppt` at 0.2 · praise: line 2 with ½ `ok:1.6` | **mcq**, device `next-step`. Prompt: "Which product is the yellow precipitate B?" | "C_6H_5COONa": names the product that keeps the ring (mistake 4); nudge: this is a sodium salt, and sodium salts stay dissolved in water; a precipitate does not · "CH_3I": one iodine for three (mistake 5); nudge: all three hydrogen atoms of CH_3 are replaced, count the iodine again · "CHI_3" ✓ (3rd of 3) | Line 2 carries ½ and students write the wrong product for it. The two products are described but not named, so every option is live. |
| 1 | s04 C: count the carbon atoms | tell | Bridge "To ab C" (the hook is answered here). (0) A has eight carbon atoms, the acid C has seven. (1) On drastic oxidation the same CH_3 carbon is lost and –COOH is left on the ring: C_6H_5–COOH, benzoic acid. (He does not say the carbon leaves "as iodoform" here: that was the other test.) | underline `acid` at 0.5 · line 3 with ½ at 1.6 | | | |
| 2 · "Reaction 1 · 2,4-DNP test" | s05 The C=N link | tell | Bridge "Ab reactions". (0) The C=O of acetophenone meets the –NH_2 end of 2,4-dinitrophenylhydrazine. (1) Water leaves and carbon joins nitrogen by a double bond: he points at C=N–NH in the drawing. (2) In the exam: H^{+} on the arrow and + H_2O at the end. | `fig r1` at 0 · line 4 "Reactions :" at 0.1 · show `m1` `n1` 0.35 · show `a1` 0.6 · line 5 at 0.8 · show `m2` `n2` 1.4 · `pulse` `m2` 1.8 · line 6 with ½ at 2.5 | | | |
| 3 · "Reaction 2 · the yellow precipitate" | s06 Count the sodium | **ask** | Bridge "Ab NaOH aur I two wali reaction". (0) The ring part becomes sodium benzoate, the CH_3 carbon becomes iodoform. (1) Three iodine atoms go into CHI_3 and three into NaI, so 3I_2 are needed. (2) Count the sodium atoms on the right: how many NaOH on the left? | `fig r2` at 0 · show `m1` `n1` 0.2 · show `a1` 0.4 · show `m2` `n2` 0.6 · `status` (blue) "Right side : C_6H_5COONa + CHI_3 + 3NaI" at 1.5 · praise: `status` (green) "Na : 1 + 3 = 4, so 4NaOH" `ok:1.4` · line 7 `ok:1.7` · line 8 with ½ `ok:2.3` | **tiles**, device `compute`. Prompt: "How many NaOH for the Na on the right?" | "3": matches NaOH to 3I_2 or counts only the NaI (the common slip, mistake 7); nudge: three are used up by 3NaI, the salt has a sodium too · "4" ✓ (2nd of 3) · "1": writes the equation unbalanced (mistake 7); nudge: one makes only the salt, count the sodium in NaI as well | The ½ of this line is lost on the coefficients. The right-hand side is in the status line, so the student does the count (1 + 3) and nothing shows the 4: lines 7 and 8 are written only after the answer. |
| 4 · "Reaction 3 · drastic oxidation" | s07 KMnO_4 on the arrow | tell | Bridge "Last reaction". (0) A ketone is not oxidised easily, which is why the question says drastic oxidation. (1) KMnO_4 breaks the bond between C=O and CH_3; –COOH stays on the ring. (2) KMnO_4 above the arrow, "drastic oxidation" below it. | `fig r3` at 0 · show `m1` `n1` 0.2 · show `a1` 1.2 · show `m2` `n2` 1.6 · line 9 with ½ at 2.3 | | | |
| end | end | tell | Bridge "To yaad rakho". Three sentences: (0) the formula can be the same, the tests decide; (1) the yellow precipitate is CHI_3 and not the salt, and the equation takes 3I_2 with 4NaOH; (2) next-topic link: the same tests come again in "distinguish between" questions, for example acetophenone and benzophenone. | end title "A, B, C and three reactions" · remember points as he says them (`remember_at` 0.5, 1.2, 1.7) · end card "Next: acetophenone or benzophenone?" with `card_at` 2.5 | | | |

**Praise lines (they write the copy, so their content is fixed):**
- s02: "Kya baat hai!" · A does not give Tollens' test, so it is not an aldehyde, and Aman's –CHO compound is out here (red line) · a yellow precipitate means a CH_3CO– group, which Riya's A has: A is acetophenone (line 1).
- s03: "Ye hui na baat!" · the three hydrogen atoms of CH_3 are replaced by three iodine atoms: CHI_3, iodoform, the yellow precipitate B (line 2). First time the word "iodoform" is said.
- s06: "Shabaash!" · one sodium in the salt and three in NaI: four NaOH (line 7) · three H_2O are formed with them; this balanced line is what earns the ½ (line 8).

**Hints:** s02: look at the card, what is written about Tollens' test, and which formula has an aldehyde group? · s03: a precipitate is the product that does not dissolve. · s06: on the right, sodium sits in two places, the salt and NaI.

**Remember (3):** "Same formula? The tests decide" · "Yellow precipitate B is CHI_3, not the salt" · "Iodoform equation: 3I_2 and 4NaOH".

**Word cards (none may give an answer):** 2,4-DNP test · Tollens' test · precipitate · drastic oxidation · molecular formula. No card may contain "acetophenone", "iodoform", "CHI_3", "benzoic acid" or "sodium benzoate".

## Explain-before-ask

- **s02 (two):** Sir has read and underlined all four clues. He then gives the tool, on a sticky note that is plainly not part of the copy: each test asks one yes-or-no question about one group. He shows the two answers and says what they share (formula, C=O). The student applies the two remaining clues. Nothing on the board says who is right: the note asks questions and does not answer them, the names "aldehyde" and "ketone" are not attached to either card, and line 1 is written only in the praise.
- **s03 (mcq):** A is on the board. Sir says what NaOH and I_2 do to the CH_3CO– group (two products, where each carbon goes) and highlights "yellow precipitate ‘B’" on the card. He names neither product and says nothing about solubility or the number of iodine atoms, so the three options stay open.
- **s06 (tiles):** B and C are on the board and `r2` shows acetophenone becoming sodium benzoate. Sir accounts for the six iodine atoms (hence 3I_2) and the status line lists the right-hand side. The student counts the sodium. The figure's arrow has no coefficients.
- **The trap** (C_8H_8O fits an aldehyde too) bites in s02: it is the option "Both". Sir names it in one red line in the praise, above line 1. No wrong answer is announced by Sir.
- **The second trap** (B is the precipitate, not the product with the ring) is the wrong option of s03 and the second remember point.

## Variety

| Choice | Value | Why |
|---|---|---|
| hook | `surprise` (assigned) | It fits: a compound with 8 carbon atoms gives an acid with 7, and the precipitate B holds the carbon that leaves. Ledger (14 lessons): surprise 1, in another subject (budget 1 in 3) |
| opening | `given-first` | fixed for exam-first. This copy has no Given block, so the first scene reads and marks the clues |
| skeleton | `exam-copy` | fixed |
| exam | `copy-on-board` | fixed |
| ending | `next-topic-link` (assigned) | The same three tests are the whole of the chapter's "distinguish between" questions. Ledger: next-topic-link 0 of 14 |
| s02 | `two` · `compare-answers` | The assigned first choice, and it truly fits (above). Ledger: two 2 of 14, 3 of 15 with this one (budget 1 in 3); compare-answers 2 of 14 |
| s03 | `mcq` · `next-step` | plain mcq, staple device |
| s06 | `tiles` · `compute` | plain tiles, staple device: a count |

- **One special interaction** (`two`). No slider: nothing here changes continuously. No catch, bet, estimate or examine: those were given to the subject's other two lessons, and `two` fits without them.
- **Ask kinds and positions:** the 2nd, 3rd and 6th of 7 scenes (two, mcq, tiles); no kind twice in a row. Right option 1st of 3, 3rd of 3, 2nd of 3.
- **Against the other lessons:** no other lesson of Chapter 8 exists, and no Chemistry lesson is in the ledger yet; the two planned alongside (Solutions, d- and f-Block) have other hooks, endings and special interactions. The two lessons that already use `two` are Physics (c10-electricity-parallel-01, answer "Neither"; c12-tir-three-liquids-01, answer "Aman"): there the cards hold worked numbers; here they hold two compounds for one formula and the answer is "Riya". The surprise hook used once elsewhere is in another subject and chapter.
- **Praise openers:** "Kya baat hai!", "Ye hui na baat!", "Shabaash!", once each; none is in more than half the lessons.
- The run of `compare.py` after the first draft is the check.

## Length

About 3.8 minutes. A draft of every main-path sentence was counted in Python: intro 33 words · s01 52 · s02 61 + praise 40 · s03 45 + praise 27 · s04 45 · s05 48 · s06 52 + praise 33 · s07 48 · end 46 = **530 words, about 230 s** (target 165 to 255 s, which is 380 to 586 words; the validator fails above 286 s). 3 asks (2 to 3 for 3 marks). The longest stretch of speech in one scene is s02's set-up, about 27 s. Keep the main path under 560 words: every added word replaces another.

Not in the lesson, on purpose: the mechanism of any reaction, the colour of the 2,4-DNP precipitate, the silver mirror, Fehling's test, CO_2 in the oxidation, 4-methylbenzaldehyde (the third C_8H_8O compound: one wrong candidate is enough for a `two`), and NCERT's extra clue about bromine water.

## Notes for the writer

- `"pattern": "identify-from-case"`, `"format": "reaction"`, `"topic": "Tests that identify a carbonyl compound"`, `"source": {"label": "Competency-based question · teachers' bank"}` (the `source_text` of `question.json`, as the other bank lessons write it; never a year), `style` as in the table. Figures are named `r1`, `r2`, `r3` and come from the figure artist's `fig_r1.svg`, `fig_r2.svg`, `fig_r3.svg`.
- **The word "iodoform" and the formula CHI_3 appear nowhere before the praise of s03**: not in a scene title, a section title, a word card, the note or Sir's speech. The same holds for "acetophenone" before the praise of s02 and "benzoic acid" before s04.
- Section 1 is the long one: card, note, two student cards, the red line and lines 1 to 3. If it is crowded at 360 × 640, put a `heading` "B and C" before s03 (the highlight of `ppt` then moves to s01 as a second highlight, since the card scrolls away); do not drop the note or a copy line.
- If "Reactions :" looks lost under the pinned figure of section 2, write it as the last item of s04 instead; its place in the copy (after line 3, before line 5) is the same either way.
- Sir says formulas letter by letter ("C six H five C O C H three", "C H I three", "N a O H" as "NaOH"), "2,4-DNP" as "two four D N P", and "H plus". He says "CH three C O group", never "methyl ketone" before it is on the board.
- Sir never says a colour, test or name that is not written: "silver mirror" and "orange-red" are not said. "Benzophenone" is said only in the last sentence, as the end card writes it.
- Line 9 is not balanced by design (carry-over 2): say so in `review.md` if a reviewer's balance count complains; do not change the bank's line.
- Timing: 26 of the 30 items with a sentence time above land mid-sentence (the rule asks for 40% or more); the four at 0 are the question card and the three figures.

## Writer's notes (lesson.json, 2026-12-16)

- **Validator warning, justified:** `s05 board[4]` "leave a space between a number and its unit" on `C_6H_5COCH_3 + H_2N–NH–C_6H_3(NO_2)_2 \to{H^{+}}{}`. The shared validator reads the subscript 2 after `(NO_2)` as a number before a unit. It is a formula, written exactly as the guide's sample of this answer; the chemistry guide (section 3) records this false alarm.
- **Changes from the plan:** s05 and s07 each end with one short added sentence ("To pehli reaction poori hui." / "Bas, isi line par last half mark milta hai."), so that lines 6 and 9, which carry the ½, are on the board for a full sentence before the section changes. Without these sentences each line was still being written when the scene ended. Line 6 is at 2.45 and line 9 at 2.3. Main path: 484 words, about 210 s.
- **Figures:** pinned `fig` per reaction section, as planned (not the new `draw` block), because the plan reveals each figure part by part (`m1 n1` → `a1` → `m2 n2`), and `draw` shows all of its parts at once. The ½ of each reaction sits on the typed line under its figure, as the guide says.
- The generator is `make_lesson.py`, which reads `fig_r1.svg` to `fig_r3.svg` from this folder.

## Needs

- The SMILES figures are about 520 units wide with text of 11 to 12 units, so on a phone the compound names and arrow labels show at about 8 px, below the 15 px that the figure guide asks for. All of them were still readable at 360 × 640 in the screenshots. The fix belongs in the shared `smiles.py`, which a single lesson does not change.

## Reshaped for rules version 2 (21 December 2026)

After the teachers' review (`pipeline/rules/teacher-review.md`) and the ask review (`review/ask-review-1.md`, verdict PASS). The question and the model answer are unchanged.

- **Length:** 268 s of voice → 149 s recorded on the main path, 139 s of speech (limit 150 s for 3 marks). **Asks:** 4 (two, mcq, order, tiles) → 3 (sort, mcq, tiles). First ask at 78 s → 18 s. Longest talk 78 s → 45 s (the limit).
- **Cut:** the two-students ask and the order ask (the exam lines are now written once, as the copy), the long reading of the question before the first ask, the recap at the end.
- **Ask 1 (sort):** the three groups (–CHO, C=O, CH_3CO–) go into "A has it" or "A does not". The figure shows only the results of the tests; which group each test detects comes from the chapter. The cards are not in the order of the tubes.
- **Ask 2 (mcq):** which product is the yellow precipitate B (C_6H_5COONa, CH_3I, CHI_3). Sir no longer describes the two products before the ask; that the sodium salt stays dissolved is said in the praise.
- **Ask 3 (tiles):** how many I_2 react with one molecule of A (1, 3, 3/2). Counting the iodine atoms of CHI_3 gives 3/2; 3 needs the substitution step, where the second iodine of each I_2 ends in NaI. The earlier ask ("how many NaOH for the Na on the right?") was only counting and was removed (the outsider test); Sir now counts the sodium himself and writes "Na : 1 + 3 = 4, so 4NaOH".
- **Feedback:** praise is one word and the reason (15 words at most); each nudge points to a test tube or a line and ends "phir socho". The end is the two things to remember: B is CHI_3, and 3I_2 with 4NaOH.
- **Board:** the teachers' answer line for line: A, B, C at ½ each, then the three reactions at ½ each. Each equation is one marked line (wrapped), so the model answer on the end board shows every equation whole (`end.answer`). The side workings Sir speaks are written: C_8H_8O − CH_3CO = C_6H_5, the substitution of 3 H by I, the sodium count.
- **Figures:** `fig_clues` now shows only the four test tubes: the tiled wall, the bench and the wooden rack are gone (they carried nothing from the question), and each tick or cross sits in its own free space beside the mouth of its tube. In the three reaction figures the conditions over the arrow were lifted clear of the arrowhead (`fig_gap.py`, the last line of each `fig_rN.sh`).
- **Taps:** every prompt says what to do ("Does A have the group? Tap a group, then tap its box", "Tap the product that is the yellow precipitate B", "Tap the number of I_2 molecules that react with one molecule of A").
- **Small screen:** in s04 the marks on the question card were removed: at 360x640 they pulled the view up to the card and a line sat under the subtitles.
- **No guessing:** no confidence step and no estimate (the user's instruction for Chemistry).
- **Validator warnings kept:** "the lesson should open with Sir talking" (the first ask must come within 20 s); "leave a space between a number and its unit" on the formula C_6H_3(NO_2)_2 (a formula, not a value with a unit). `compare.py`: sort asks are now in 2 of the 4 Chemistry lessons (budget 1 in 3).
