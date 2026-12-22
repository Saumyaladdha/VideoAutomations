# Plan · c12-math-determinants-01

Mathematics, Class 12, Chapter 4 Determinants · teachers' bank, Chapter 4 · Case Based Q2 · 4 marks (1 + 1 + 2)
Pattern `situation-application` · format `case` · OR path taught: **(iii) (a), Find A^{−1}** · topic: "Inverse of a matrix by the adjoint"

Source for the lesson: `{"label": "Practice question"}` (the bank gives no exam year).

## 1. Marks table

Part totals are the bank's (1 + 1 + 2). The ½ steps inside a part are the pipeline's working rule (guide, section 2), as in `analysis.md`.

| # | Mark step (the line that carries it) | Marks | Who |
|---|---|---|---|
| 1 | (i) the three equations, mark on `x+2y+4z = 250` | ½ | Sir (routine once the row is decided) |
| 2 | (i) the matrix equation `\mat{5,3,1;2,1,3;1,2,4}\mat{x;y;z} = \mat{160;190;250}` | ½ | **student** (ask 1: which numbers make a row of A) |
| 3 | (ii) `\|A\| = 5(4−6)−3(8−3)+1(4−1)` | ½ | Sir (he says the signs +, −, + as he writes) |
| 4 | (ii) `= −22` | ½ | **student** (ask 2: opens the brackets) |
| 5 | (iii) (a) the nine cofactors, mark on the third cofactor line | 1 | Sir (each working said aloud; one worked on the board) |
| 6 | (iii) (a) `adj A = \mat{−2,−10,8;−5,19,−13;3,−7,−1}` | ½ | **student** (ask 3, the special one: where a cofactor goes) |
| 7 | (iii) (a) `= {1/22} \mat{2,10,−8;5,−19,13;−3,7,1}` | ½ | **student** (ask 4: the final answer) |

Total 4. The student does 4 of the 7 mark steps (2 of the 4 marks), one in every part, and the final answer.

## 2. The copy (the board), block by block

The teachers' lines, in their order and their words. Only line breaks differ from the bank (reasons in `analysis.md`, section 3). 21 teachers' lines + 1 working line.

```
write (wrap)  Let the cost of one pen, one bag and one instrument box be ₹ x, ₹ y and ₹ z respectively.
heading       (i)
write         According to the given information,
write         5x+3y+z = 160
write         2x+y+3z = 190
write         x+2y+4z = 250                                               [½]
write         In matrix form,
write         \mat{5,3,1;2,1,3;1,2,4}\mat{x;y;z} = \mat{160;190;250}      [½]
write         that is, AX = B, where
write         A = \mat{5,3,1;2,1,3;1,2,4}, X = \mat{x;y;z}, B = \mat{160;190;250}
heading       (ii)
write         |A| = 5(4−6)−3(8−3)+1(4−1)                                  [½]
write >       = −10−15+3
write > green = −22                                                       [½]
heading       (iii) (a)
write         Since |A| = −22 ≠ 0, A^{−1} exists.
write         Cofactors of the elements of A:
write         A_{11} = −2, A_{12} = −5, A_{13} = 3
write (sm)    A_{21} = (−1)^{2+1} \det{3,1;2,4} = −(12−2)                  (the one working line, not in the bank)
write         A_{21} = −10, A_{22} = 19, A_{23} = −7
write         A_{31} = 8, A_{32} = −13, A_{33} = −1                       [1]
fig           "adj": the cofactors in their places, and the grid of adj A being filled (carries no marks)
write         adj A = \mat{−2,−10,8;−5,19,−13;3,−7,−1}                    [½]
write         ∴ A^{−1} = {1/|A|} adj A
write >       = −{1/22} \mat{−2,−10,8;−5,19,−13;3,−7,−1}
write > green = {1/22} \mat{2,10,−8;5,−19,13;−3,7,1}                      [½]
```

Marks on the copy: ½ + ½ + ½ + ½ + 1 + ½ + ½ = 4.

Notes for the writer:

- **No "Hence, …" line.** The bank ends each part of this question on its result (analysis, note 3). The copy keeps the teachers' wording and adds none; reviewers read item 14 of the guide's list with this in mind.
- **No `given` block.** The bank opens with the "Let …" line (guide: `given` is optional in Mathematics). `style.opening` stays `given-first`: the "Let" line is this copy's Given.
- **The one added line** is the `sm` working of A_{21}, the first cofactor that needs new working and a sign change. Without it Sir would speak six workings for about 30 s with nothing of the method on the board. A student may write it in the exam; it carries no mark.
- **Three "=" on a cofactor line** will draw the validator's "one operation per line" warning three times. Reason to give: these are three values in the bank's own row grouping, not a chain of operations. If the reviewer still objects, fall back to the bank's nine lines in `sm`.
- **The A, X, B line** has three grids. If it is cut off at 360 × 640, break it back into the bank's three lines (A, then X, then B).
- **Lines over the 8 to 12 of `exam-first.md`**: all are the teachers' lines; the time is saved in the speech (section 6).
- Grids: `\mat{…}` for A, X, B, adj A and A^{−1}; `\det{…}` only for the 2 × 2 minor. The fraction in front of a grid is stacked: `{1/|A|}`, `−{1/22}`, `{1/22}`.
- Nothing about the prices x = 10, y = 20, z = 50 is written on the copy: no part asks for them.

## 3. Question card

`question.text` and `question.parts` exactly as the bank prints them, the OR and (iii) (b) included (the card shows the paper; the copy works only (iii) (a)).

| Key | Words | Mark | When |
|---|---|---|---|
| `g` | "5 pens, 3 bags and 1 instrument box and pays a sum of ₹ 160" | underline | s01, as Sir reads Gautam's bill |
| `v` | "2 pens, 1 bag and 3 instrument boxes and pays a sum of ₹ 190" | underline | s01 |
| `a` | "1 pen, 2 bags and 4 instrument boxes and pays a sum of ₹ 250" | underline | s01 |
| `p1` | "matrix equation of the form AX = B" | highlight | s01, as Sir names part (i) |
| `p2` | "Find \|A\|" | highlight | s01 |
| `p3` | "Find A^{−1}" | highlight | s01, as Sir says which OR path is taken |

No `circle`. No `catch` ask in this lesson, so the keys are only for marking.

## 4. Scenes

Five sections, nine scenes, four asks (mcq, tiles, pick, mcq). Right option positions: 2nd, 3rd, 4th, 1st.

| section | scene | tell / ask | what Sir explains or demonstrates | what is written on the board | ask kind + prompt | options (✓ / mistake each one catches) | why this ask, here |
|---|---|---|---|---|---|---|---|
| 1 · The three bills | s01 Read the bills | tell (3 sentences) | Reads the story as three bills from one shop, then names what is asked: (i) AX = B, (ii) \|A\|, and of the OR, part (iii) (a), A^{−1}. One clause says the other OR part is not needed. | `question` card at 0; underline `g`, `v`, `a` as each buyer is read; highlight `p1`, `p2`, `p3` as each part is named (all mid-sentence) | none | | A long case is read in its own scene |
| 1 | s02 Name the prices | tell (2 sentences) | The first line of the copy gives the three prices their letters, in the story's order: pen x, bag y, instrument box z. "Respectively" means in the same order. | `write (wrap)` the "Let …" line, on the words "pen x" | none | | Bridge to (i): "Ab in teen letters se part (i) banega." |
| 2 · (i) AX = B | s03 One row of A | **ask 1** (3 sentences) | A is the grid of the numbers that multiply x, y and z: three buyers, three items, nine numbers. X is the column x, y, z of the "Let" line. The only decision is how the nine numbers sit in the grid. Sir does NOT say "one buyer is one row" before the ask: that is the answer. | `heading` "(i)"; `write` "According to the given information," · at `ans`: `5x+3y+z = 160` (written during the praise, `ok:1.3`) | `mcq` (short options, side by side) · device `next-step` · prompt: "Which three numbers make row 1 of A?" | `5, 2, 1` (the pens of all three buyers: that is a column, and the row would say 5x+2y+z = 160, nobody's bill) · **`5, 3, 1` ✓** (Gautam's bill is one equation, one equation is one row) · `160, 190, 250` (the amounts paid: they are the right-hand sides, so they make B) | The competency of the whole question and its hidden trap: A written item by item is the transpose, its determinant is still −22, so part (ii) never shows the mistake. Asked before any equation is on the board, so nothing gives it away |
| 2 | s04 The matrix equation | tell (4 sentences) | Bridge: "To har bill ek equation, aur har equation ek row." Vikram's and Ankur's bills the same way; "1 pen", "1 bag" have coefficient 1, written x and y. Then the three equations as one product: the grid of coefficients, into the column x, y, z, equal to the column of amounts. That is AX = B; A, X and B are named separately because the part asks for the form. | `2x+y+3z = 190` · `x+2y+4z = 250` [½] · "In matrix form," · the grid equation [½] · "that is, AX = B, where" · the A, X, B line (one item per clause Sir says) | none | | Routine lines, written in full, one sentence each |
| 3 · (ii) \|A\| | s05 Expand along row 1 | **ask 2** (4 sentences) | \|A\| by the first row, signs +, −, +. For 5, cross out its row and column: 1, 3, 2, 4 are left, so (4−6). For 3 the sign is minus and the bracket is (8−3). For 1 it is (4−1). The line is written piece by piece as he says each term. Then the question: open the brackets. | `heading` "(ii)" · `\|A\| = 5(4−6)−3(8−3)+1(4−1)` [½] · at `ans`: `= −10−15+3`, then `= −22` [½] green (during the praise) | `tiles` · device `compute` · prompt: "Open the brackets: what is \|A\|?" | `8` (−3 × 5 taken as +15: the minus of the middle term lost) · `−28` (the last 3 subtracted) · **`−22` ✓** · `22` (the sign of the answer lost) | The final value of part (ii) is the student's. The line `= −10−15+3` stays hidden until the answer, so the working is not on the board. The three wrong tiles are the analyst's mistakes 2 and 3 |
| 4 · (iii) (a) Cofactors | s06 Does A^{−1} exist? Row 1 | tell (4 sentences) | Bridge (bank and point ahead): "\|A\| = −22, zero nahi: isi se A inverse exists, aur ye line likhni hoti hai." A cofactor: cross out the element's row and column, take the 2 × 2 determinant left, and give it the sign of its place, +, −, + along row 1. The first row costs nothing: its three cofactors are the three brackets of part (ii), with their signs: (4−6) = −2, −(8−3) = −5, (4−1) = 3. | `heading` "(iii) (a)" · "Since \|A\| = −22 ≠ 0, A^{−1} exists." · "Cofactors of the elements of A:" · `A_{11} = −2, A_{12} = −5, A_{13} = 3` | none | | The pay-off of the speed hook: three of the nine cofactors are already on the board |
| 4 | s07 Rows 2 and 3 | tell (5 sentences) | Row 2 has signs −, +, −. A_{21}: cross out row 2 and column 1, left 3, 1, 2, 4, so 12−2 = 10, sign minus, −10 (this one is written as the `sm` line). A_{22}: 20−1 = 19. A_{23}: 10−3 = 7, sign minus, −7. Row 3 has signs +, −, +: 9−1 = 8; 15−2 = 13 with minus, −13; 5−6 = −1. Every working is said; none is skipped. | `sm` working line of A_{21} · `A_{21} = −10, A_{22} = 19, A_{23} = −7` · `A_{31} = 8, A_{32} = −13, A_{33} = −1` [1] (each line lands as Sir says its last value) | none | | 1 mark of routine but sign-heavy working: Sir writes it in full. A fifth ask would break the 3 to 4 for 4 marks |
| 5 · (iii) (a) adj A and A^{−1} | s08 Rows become columns | **ask 3, the special one** (4 sentences) | Bridge: "Nau cofactors mil gaye; ab inhe sahi jagah rakhna hai." The figure shows the nine cofactors in their own places and an empty grid for adj A. adj A is the cofactor grid with rows turned into columns. Demonstration on the figure: the diagonal three stay where they are (−2, 19, −1); the corner pair change places (3 goes to row 3, column 1; 8 goes to row 1, column 3). Four cells are still empty. Then −5 is highlighted: where does it go? | `fig` "adj" at 0 with the cofactor grid and the empty adj A grid · `show` the diagonal, then the two corners, as Sir says them · `show` the highlight on −5 and the four dashed cells with the question · at `ans`: −5 appears in row 2, column 1 (green) · during the praise: the other three cells fill, `status` "Rows of cofactors → columns of adj A" (green), then `write` `adj A = \mat{−2,−10,8;−5,19,−13;3,−7,−1}` [½] | `pick` · device `where-on-figure` · prompt: "Where does −5 (A_{12}) go in adj A?" | `c12` "row 1, column 2" (the same place: that grid is the cofactor matrix, not adj A; analyst's mistake 5) · `c23` "row 2, column 3" (turned about the other diagonal) · `c32` "row 3, column 2" (flipped top to bottom: the column number did not change) · **`c21` ✓ "row 2, column 1"** (row and column numbers change places) | The answer is a place, which is what `pick` is for. The trap of this line is position, not arithmetic: every value is right and the grid is still wrong if nothing moves. The four tappable cells are exactly the four cells still empty after the demonstration, so the figure does not narrow the choice by itself |
| 5 | s09 The sign of \|A\| | **ask 4** (3 sentences) | Bridge: "adj A ready hai; ab bas formula." A^{−1} = 1 by \|A\| into adj A. Put \|A\| = −22: minus 1 by 22 in front of adj A. Taking that minus sign inside the grid gives the answer line: what does row 1 become? | `∴ A^{−1} = {1/\|A\|} adj A` · `= −{1/22} \mat{−2,−10,8;−5,19,−13;3,−7,−1}` · at `ans`: `= {1/22} \mat{2,10,−8;5,−19,13;−3,7,1}` [½] green | `mcq` (short options, side by side; `−2, −10, 8` is 10 characters, one too long for a tile) · device `units-or-sign` · prompt: "The minus sign goes inside. Row 1 becomes?" | **`2, 10, −8` ✓** (every entry changes sign) · `−2, −10, 8` (the minus of \|A\| dropped: analyst's mistake 6, every entry of the answer wrong) · `2, 10, 8` (only the negative entries changed: "minus makes it positive") | The final answer is the student's. Three 3 × 3 grids as options would not fit a phone card, so the decision is asked on row 1 and Sir writes the whole grid on the answer |
| End | end | tell (4 sentences) | "Dekha? Teen bills se seedha A, aur A se A inverse: ek bhi equation solve nahi karni padi." Then the three points in order, then the real-life link (below). | end title "Three bills, one matrix, its inverse" · the three `remember` points, each on the words that say it (`remember_at`) · `end.card` on the link sentence (`card_at`) | none | | Ending `real-life-link` |

**Remember** (in the order Sir says them):
1. `One bill = one equation = one row of A`
2. `adj A: rows of cofactors become columns`
3. `{1/|A|}: the sign of |A| reaches every entry`

**Real-life link (ending).** One sentence, no numbers: the same A^{−1} multiplied by B gives all three prices in one step, and that is how any set of bills, or a factory's three products made from three raw materials, is worked out: many unknowns at once. `end.card`: "Any three bills: X = A^{−1}B" (27 characters). The prices themselves are not said or written: no part asks for them.

**Hook (speed).** Hook card: title "Class 12 · Determinants · 4 marks"; text on the lines of "Three bills, three prices, and nothing to solve. Read the bills row by row and the matrix is ready." Intro, two sentences: the question looks long, but no equation is ever solved; the bills are read straight into a grid, and part (ii) already holds three of the nine cofactors of part (iii). The promise is kept twice: s03 to s04 (A read off the story) and s06 (row 1 of the cofactors comes free).

**Words** (cards): instrument box, respectively, coefficient, minor, cofactor, adjoint (adj A), non-singular. The card for "adjoint" must not name a cell ("row 2, column 1"), which is the answer of ask 3.

**Praise openers**, four different ones, none of the three the ledger shows most used ("Bilkul!", "Bahut badhiya!", "Ekdum sahi!"): for example "Sahi row pakdi!", "Hisaab pakka!", "Sahi cell!", "Shabaash!".

## 5. The figure "adj" (one figure, section 5 only)

Computed SVG (Python script `fig_adj.py` in the lesson folder), 400 wide, about 190 high. It carries no marks; the `adj A` line under it does. Full brief in the return to the orchestrator; the essentials:

- Left grid, in matrix brackets, titled "Cofactors": the nine values in their places, row 1 −2, −5, 3; row 2 −10, 19, −7; row 3 8, −13, −1. Right grid, in matrix brackets, titled "adj A": nine empty cells. Small index labels 1, 2, 3 above the columns and beside the rows of both grids, so that "row 2, column 1" can be read off.
- Parts in the order Sir names them: `cof` and `adj` (both grids, at the start) → `diag` (−2, 19, −1 on the diagonal of adj A) → `corn` (3 in row 3, column 1; 8 in row 1, column 3) → `h12` (yellow highlight on −5 in the left grid) and `q` (dashed outlines on the four empty cells) → `v21` (−5 in row 2, column 1, green) → `rest` (−10 in row 1, column 2; −13 in row 2, column 3; −7 in row 3, column 2).
- Tappable cells: `data-pick="c12"`, `"c21"`, `"c23"`, `"c32"`, each with a transparent rect over the whole cell. No other cell is tappable.
- Nothing of the answer before the ask: the four empty cells hold no value until `v21` and `rest`.

No figure in any other section. No table block.

## 6. Explain-before-ask

- **Ask 1 (row of A).** Sir first says what A and X are: the grid of the numbers multiplying x, y, z, and the column x, y, z from the "Let" line. He then puts the decision in words ("nine numbers, how do they sit?"). The question card with the three underlined bills is in the same section, so the student reads the row from the story. The rule "one bill, one row" is the praise, not the set-up.
- **Ask 2 (\|A\|).** Sir writes the whole expansion line, saying the sign of each term and which row and column he crosses out. The student only opens the brackets; `= −10−15+3` is hidden until the answer.
- **Ask 3 (pick).** Sir states the rule (rows become columns) and shows it on the figure with five of the nine cells: the diagonal that stays and the corner pair that change places. The student applies it to a sixth.
- **Ask 4 (final answer).** The formula and the substituted line are on the board; Sir says that the minus sign must go inside the grid. The student decides what that does to a row; the full grid is written on the answer.

Bridges after each answer: after ask 1, "to har bill ek equation, har equation ek row" (next step); after ask 2, "\|A\| zero nahi hai, ye abhi kaam aayega" (bank and point ahead, picked up in s06); after ask 3, "adj A ready hai, ab bas formula" (next step); after ask 4, the end.

## 7. Variety

| Choice | This lesson | Why |
|---|---|---|
| hook | `speed` | Assigned; 0 uses in the ledger. It fits: nothing is solved, A is read off the story, and the brackets of part (ii) are the first three cofactors |
| opening | `given-first` | Fixed for exam-first lessons; here the "Let …" line |
| skeleton | `exam-copy` | Fixed |
| exam | `copy-on-board` | Fixed; no separate exam sheet |
| ending | `real-life-link` | Assigned; 1 use in the ledger (a Ray Optics lesson), inside the 1-in-2 budget. X = A^{−1}B is the natural next sentence of this story |
| ask 1 | `mcq` · `next-step` | staple |
| ask 2 | `tiles` · `compute` | staple |
| ask 3 | `pick` · `where-on-figure` | the special interaction (below) |
| ask 4 | `mcq` · `units-or-sign` | special device, 1 use in the ledger |

- **The special interaction is `pick`,** the first choice given to this lesson. It truly fits: the mistake on the adj A line is a mistake of place (the cofactor grid copied without the transpose), and a tap on a cell is that decision itself. `sort` (cofactors into "sign changes" and "sign stays") was the second choice; it also fits, but it is over its budget sooner (2 of 5 lessons, limit 1 in 3) and it teaches the smaller trap. Budgets: `pick` is in 2 of 5 lessons and becomes 3 of 6, inside 1 in 2; `where-on-figure` becomes 3 of 6, at its limit of half, and both earlier uses are Physics lessons. If the count is over when the other subjects' lessons land, the reason stands: the answer here is a place.
- **Ask kinds and positions:** scenes T T **mcq** T **tiles** T T **pick** **mcq**. No kind twice in a row. Bet, order, estimate and examine are left to the other two Mathematics lessons; no slider (nothing here changes continuously); no catch.
- **Against the other lessons of the chapter:** there is no other Determinants lesson. The two other Mathematics lessons (Integrals, Vector Algebra) are being planned at the same moment and have no `plan.md` yet; the orchestrator gave them other hooks, endings and first-choice interactions (bet, order, estimate, examine), and this plan keeps to its own. Against the five finished lessons (all Physics): none uses the speed hook; two use `pick`, both on a ray or circuit figure, never on a grid.
- **Two asks in part (iii) (a).** The `case` format asks for one ask per sub-part at most. This sub-part carries 2 of the 4 marks and has two different decisions (the place of a cofactor, the sign of \|A\|); the final answer must be the student's, and the special interaction belongs on the adj A line. So (iii) (a) has two asks and the lesson has 4, the upper end for 4 marks.
- **Check:** the run of `python3 pipeline/steps/step05_validate/compare.py` after the first draft.

## 8. Length

A 4-mark lesson: 200 to 320 s on the main path, 3 to 4 asks.

| Piece | Words (about) |
|---|---|
| intro (2 sentences) | 28 |
| s01 · s02 | 45 · 22 |
| s03 + praise | 38 + 30 |
| s04 | 55 |
| s05 + praise | 50 + 25 |
| s06 · s07 | 60 · 75 |
| s08 + praise | 50 + 35 |
| s09 + praise | 38 + 28 |
| end (4 sentences) | 55 |
| **Total** | **about 635 words, 275 s (4.6 min)** |

Inside the 320 s limit with about 45 s to spare. Where the writer must hold the line: s07 (six workings, two short clauses each, no commentary) and s04 (one sentence per routine line). If the draft runs over, cut words in s01 and the end, never a working.

## Needs

- **A pick card with four options.** The player lists every pick option in the card, but gives a pick card no "tall" size (only listed mcq options get one), so with four options the fourth was cut off under the controls at 390 × 844 (test: hidden "row 2, column 1"). The lesson therefore offers three cells, c12 (no transpose), c21 (the answer) and c32 (only the row moved); the fourth empty cell (2,3) keeps no dashed outline and is not tappable, and Sir says "in teen dashed cells". Option labels are "row 1, col 2" so three fit side by side at 360 px. When the player sizes a pick card by its options, c23 ("both indices new, not exchanged") can come back.
- **[player] Part labels in capitals** (examiner and screen review, round 1). `.slab` in `pipeline/player/player.css` has `text-transform:uppercase`, so the part headings "(i)", "(ii)", "(iii) (a)" show as "(I)", "(II)", "(III) (A)"; in a matrix lesson "(A)" reads like the matrix A and "(I)" like the identity. Keep uppercase for section titles but not for a part `heading` (e.g. `.slab.sb span{text-transform:none}`). Shared player: not changed for this lesson.
- **[player] QHEAD does not wrap** (screen review, round 1). A long `source.label` chip pushes "4 marks" past the card's edge at 360 and 390. This lesson works around it with the card label "Case-based · teachers' bank" (the `source.label` stays exactly as `question.json` gives it). Every bank lesson has the same long label, so `QHEAD` should wrap the marks under the chip.
- **[player] Half a matrix left under a pinned figure** (screen review, round 1). When the board glides under a pinned figure it can leave one row of a multi-row block visible below the caption. This lesson avoids it by giving s09 its own section with no figure; the glide should move whole blocks out of sight.
- **Round 1 changes to the plan:** s09 is now its own section "The inverse and the sign of |A|" (no figure), and the adj A line is written at its start; s03 has a sticky note "Matrix A" (not part of the copy) while sentence 1 plays.

## Reshaped for rules version 2 (21 December 2026)

After the teachers' review (`pipeline/rules/teacher-review.md`; Maths: "solutions are all correct, but many things spoken were not written; every step of the solution should be written"; all subjects: too long, too many easy asks, long feedback). The lesson declares `"rules": 2`. This section replaces what sections 4 to 8 above say about the scenes, the asks and the figures.

| | Before | Now | Limit for 4 marks |
|---|---|---|---|
| Voice on the main path | 304 s | 137 s recorded (130 s by its words) | 210 s |
| Asks | 5 (estimate, mcq, mcq, pick, mcq) | 4 (cell, mcq on paper, tiles, mcq) | 3 or 4 |
| First ask | after 31 s | after 19 s | 20 s |
| Longest talk | 116 s | 43 s | 45 s |

What was cut, and why:
- **The shop story and the estimate ask** (guess a price): a warm-up that earned no mark (R7, R12).
- **Sir reading out all nine cofactors**: the 116 s talk. He now says one or two of a row and writes all of them; the student works one out.
- **The `pick` ask on the adjoint figure** and the long praise after every ask (R8). Praise is one word and the reason; one nudge ending "phir socho".
- **The ending** cut to two sentences (the trap: columns of cofactors become rows of adj A).

The asks, after the independent ask review (`review/ask-review-1.md`): each comes before Sir writes the line or says the rule, and the written working that follows is the proof.
1. **s02, cell (where-in-grid), part (i).** Before "one row for each bill" is said: "Vikram bought 3 instrument boxes. Tap the cell of A where this 3 goes". Right: row 2, column 3. Wrong cells answered: row 3, column 2 (a bill taken as a column) and row 1, column 3. The three bills stand side by side in the figure, so A cannot be read off it. This is the build ask of the lesson. (The review offered a choice of three whole matrices; three 3 × 3 matrices do not fit the card on a 360 × 640 screen, so the same decision is asked on the empty grid.)
2. **s04, mcq on paper (compute), part (ii).** The board holds only the heading and |A|. "Expand |A| along row 1 on paper, then tap its value (one of 4)": −22 (right); 8 (middle term taken +); −28 (last term taken −); 22 (each minor as bc − ad). All four are computed and asserted in `make_lesson.py`.
3. **s07, tiles (units-or-sign), part (iii).** After Sir does A21 and A22: "Work out the cofactor A23 on paper. Tap its value (one of 3)": −7 (right); 7 (sign missed); −13 (A32, row and column swapped). The sign row and the shading for A23 appear only after the answer.
4. **s09, mcq (next-step), adj A.** Before "transpose" is said or written: "Tap row 1 of adj A (one of 3)": −2, −10, 8 (right); −2, −5, 3 (row 1 of the cofactors copied); −2, 10, 8 (signs dropped). The figure then shows column 1 of the cofactors becoming row 1 of adj A.

What was added to the board (R9): the three equations before the matrix equation; "(A : one row a bill; columns x, y, z)"; the sign note for row 1; the three 2 × 2 determinants and the products inside each (1×4−3×2, …) before the teachers' line; −10−15+3; "since |A| ≠ 0, A⁻¹ exists"; the definition of a cofactor; all nine cofactors with their products, for example A21 = −(3×4−1×2) = −(12−2) = −10; "(adj A : transpose of the cofactor matrix)"; the formula A⁻¹ = adj A / |A|. Every line of the teachers' model answer is on the copy in their order and words (`make_lesson.py` asserts it); `end.answer` shows the model answer with "Marks: 4 of 4".

Figures (redrawn for the figure rule: nothing covers anything, no decoration, every shape carries information from the question):
- `three`: the three bills side by side as plain text columns, with "1 pen = ₹ x", "1 bag = ₹ y", "1 box = ₹ z" above. The shop scene and the bills table are gone.
- `expand`: |A| with the signs of row 1; the element in use is highlighted and its row and column are shaded behind the numbers (no cross-out lines over them); the 2 × 2 minor is drawn at the right in its own place.
- `minor`: A with the three sign rows, each in its own cells; the same highlight and shading for the cofactor in use; no captions.
- `adj`: the cofactor matrix and adj A side by side; column 1 of the cofactors is highlighted with row 1 of adj A, then rows 2 and 3 fill in. No tap cells.
- `three`, `expand` and `minor` keep an empty band of 14 units at the top, so the player's "Earlier boards" chip never sits on a label.
- `fig_shop.svg` and `fig_bills.svg` are no longer used and were removed from the folder.

Accepted warnings: nine "three or more =" warnings on the cofactor lines (the review asked for the products in the written line) and the "lines on the copy" advice (the teacher asked for every step).

Style: hook `real-life`, opening `real-scene-first`, ending `exam-tip`. `validate.py` 0 errors, `compare.py` passes, the three screen tests pass.
