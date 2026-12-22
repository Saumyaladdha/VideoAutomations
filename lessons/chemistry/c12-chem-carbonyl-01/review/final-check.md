# Final check · c12-chem-carbonyl-01

3 marks · identify A, B, C and write the reactions · "Four clues name A, B and C" · checked 21 Dec 2026, about 19:15.
Independent check; nothing was edited except this file.

What was judged: `lesson.json` (saved 17:54), `index.html` (built 18:56), screenshots at all three sizes taken 19:03 to 19:07 (current).

## The asks

| Scene | Kind | On the board and said before it | Verdict | Why |
|---|---|---|---|---|
| s01 | sort (3 group cards, 2 boxes) | Figure: three tubes with results only (2,4-DNP: orange ppt ✓; Tollens': no mirror ✗; NaOH + I₂: yellow ppt B ✓). Sir reads the three results and asks which group A has. The labels "C=O ?", "–CHO ?", "CH₃CO– ?" appear above the tubes only after the answer. | pass | Which test detects which group is chapter knowledge; the screen shows results, not groups. It is the reasoning that names A (½). |
| s03 | mcq (3 options) | Board: "A = C₆H₅–CO–CH₃ (Acetophenone) ½", "NaOH + I₂ : CH₃CO– → two products". Sir: the group is split into two products; which one is the yellow precipitate B? | pass as an ask, **fail on the card** | Needs the iodoform reaction; C₆H₅COONa and CH₃I are real slips; CHI₃ is right and is B's ½. But the card letters its options A, B, C in a question about compounds A, B and C: see screen fault 1. |
| s06 | tiles (1, 3, 3/2) | Figure: acetophenone → sodium benzoate over "NaOH + I₂". Board: "A + ? I₂ + NaOH → C₆H₅COONa + CHI₃ + …" and "–CH₃ → –CI₃ : substitution of 3 H by I". Sir: all three hydrogens are replaced by substitution; how many I₂? | pass, weak | Counting the iodine in CHI₃ gives 3/2, a real mistake; 3 needs the fact that the second iodine of each I₂ ends in NaI, which is not on the screen. It is weak because the board says "3 H" just before the answer "3". It earns the ½ of the balanced equation. |

Checked and right:
- Python: C₆H₅COCH₃ + 3I₂ + 4NaOH → C₆H₅COONa + CHI₃ + 3NaI + 3H₂O balances (C 8, H 12, O 5, I 6, Na 4). The 2,4-DNP line balances (C 14, H 14, N 4, O 5). C₈H₈O − CH₃CO = C₆H₅.
- A, B, C, their names and the three reactions are the teachers' answer, ½ each, 3 of 3 on the end card. H⁺ above the first arrow, KMnO₄ above and "drastic oxidation" below the third, as in the bank.
- As typeset on the screenshots: every subscript and charge is right on the board lines, the figure labels (NaOH + I₂, KMnO₄, 2,4-DNP / H⁺, CH₃CO–) and the end card. The drawn structures are right: acetophenone, sodium benzoate (ring–C(=O)–O–Na), benzoic acid, and the hydrazone with the nitro groups at positions 2 and 4.
- No confidence step (`bet` is not used), no guessing ask. Three asks, one choose-one. Nudges are 12 to 16 words and end "phir socho"; praise lines are 8 to 13 words.

Earlier review (`ask-review-1.md`, verdict PASS): point 1 applied (the 3/2 nudge now says NaI). Point 2 applied (Sir no longer describes the two products before the ask). Point 3 respected (voice 139 s of 150 s; longest talk 45 s of 45 s).

## Screen faults

1. `360x640-wrong/12_ask-s03.png`, `13_after-s03.png`, `16_after-s03.png`, `1280x720/09_ask-s03.png`: **the option letters clash with the compounds of the question.** The prompt asks for "the yellow precipitate B" and the card reads "A C₆H₅COONa · B CH₃I · C CHI₃". Row B is a wrong option; the right answer sits in row C, and compound C of the question is benzoic acid. In a question whose whole task is to identify A, B and C, the card looks like a wrong answer key, and a student can tap row B because the prompt says B. The letters are added by the option card; the tile card of s06 has none.
2. `360x640-wrong/12_ask-s03.png` (small): the bottom border of the last option row is shaved by a few pixels at 360x640 (the test does not report it; the words are complete). Same cause as option D in the d-block lesson. It goes away with fix 1.
3. `1280x720/23_end.png` (small): on the end card at 1280x720 two formulas are broken across lines inside the molecule ("H₂N–NH–" / "C₆H₃(NO₂)₂" and "=N–" / "NH–C₆H₃(NO₂)₂"), and the product of reaction 3 drops to a line of its own. The card is narrower than the board at this size. At 360x640 (`33_end.png`) the same card breaks only at "+" and at the arrow, which is fine.
4. `360x640-wrong/20_1-0-ask.png` (small): in the hydrazone drawing the atom labels (O⁻, N⁺, NH, N) are about 9 px on the smallest phone. The typed equation under it carries the same information, so nothing is lost.
5. `360x640-wrong/18_0-3-s04.png` (small): while Sir talks about C, the question line "gives a carboxylic acid ‘C’ with formula" slides half under the pinned figure and is cut through the middle. The figure itself shows "8 C → 7 C" and "KMnO₄ · acid C", so the point is still on screen.

Not faults: the end screen at 360x640 (`33_end.png`) has no line cut at the right edge; the model answer block gives A, B and C with names, the three reactions and 3 of 3, which a student can copy. Each ask says what to tap and how ("Tap a card, then its box", "Tap a tile"); the question is one tap away when a card is open. The figures are textbook figures (test tubes with results, ring structures with the reagent on the arrow). No Devanagari, no draft tag.

## The numbers

- `validate.py`: PASS, 0 errors, 2 warnings (a false "space before the unit" on the formula C₆H₃(NO₂)₂; "open with Sir talking": the lesson does, the first ask is at 17 s).
- Voice 139 s of 150 s; 3 asks (2 or 3 allowed); first ask at 17 s; longest talk 45 s (at the limit); 1 choose-one in 3.
- `report.json` at 360x640 (wrong answers first), 390x844 and 1280x720: finished, no errors, no overflow, nothing hidden, no size changes, figure clean.

## Fixes

1. **s03, remove the option letters (needed).** Change the ask to `"kind": "tiles"`, keeping the prompt, the three options, their nudges, the praise and the hint as they are (three options of at most 9 characters, so they qualify as tiles; the tile font also makes the iodine "I" unmistakable). No voice line changes. After the build, check at 360x640 that "C₆H₅COONa" fits inside its tile. If it does not fit, keep the option card and give the player a switch that hides the letter badges for this ask; do not reorder the options so that CHI₃ lands on row B, because the letter would then give the answer away.
2. **s02, one word (small, needs one clip again).** "Tollens' test hi use hatata hai" (only Tollens' test rules it out) is too strong: the iodoform test also rules out every C₈H₈O aldehyde. Say "C_8H_8O ek aldehyde par bhi fit hota hai; Tollens' test use hatata hai." / "C_8H_8O fits an aldehyde too; Tollens' test rules it out." The board line "C₈H₈O fits an aldehyde too: Tollens' decides" can stay. This can wait for the next voice run; it does not change the answer.
3. **s06, optional, no voice change.** Move the board line "–CH_3 → –CI_3 : substitution of 3 H by I" from `at: 1.4` to `at: "ok:0.3"`, so the figure "3" is not written on the board just before the student is asked for 3. Sir still says it.
4. **End card at 1280x720, optional (shared player).** Let the model answer card use the full width of the board at this size, so a formula is not broken inside the molecule.

The chemistry, the three asks and the exam copy are right. The lesson goes back for fix 1 only; the others are polish.

Verdict: FIX

## Re-check after the fixes

Checked 21 Dec 2026, about 19:30, by a fresh agent that did not write or review this lesson before. Nothing was edited except this file (running `validate.py` rewrote `validate.json`, as it always does).

What was judged: `lesson.json` and `index.html` (both 19:16), voice re-recorded at 19:15 with the speech check at 19:15, screenshots at all three sizes taken 19:17 to 19:19 (after the build, so current), `review/writer-notes.md` (its claims checked below, not taken on trust).

### The fixes from the first check

1. **s03, the option letters: done.** In `lesson.json` the ask is now `"kind": "tiles"`. The prompt, the three options in the same order (C₆H₅COONa, CH₃I, CHI₃), their nudges, the praise and the hint are unchanged. On screen (`360x640-wrong/12_ask-s03.png`, `15_ask-s03.png`, `1280x720/09_ask-s03.png`) there are three tiles and no letter badges, so no letter clashes with compounds A, B and C. "C₆H₅COONa" fits whole inside its tile at 360x640, and the bottom edges of the tiles are whole, so the shaved last row (old fault 2) is gone as well.
2. **s02, "hi" (only): done.** The line is now "C_8H_8O ek aldehyde par bhi fit hota hai; Tollens' test use hatata hai." / "C_8H_8O fits an aldehyde too; Tollens' test rules it out." `script.md` matches. Clip `s02` was recorded again at 19:15, and `status.json` gives the speech check as 0 wrong.
3. **s06, the "3 H" line (optional): done.** The line is now at `ok:0.3`. Both times the ask opens (`360x640-wrong/23_ask-s06.png`, `26_ask-s06.png`), the board shows only the figure and "A + ? I₂ + NaOH → C₆H₅COONa + CHI₃ + …". The substitution line is written after the right answer (`27_after-s06.png`).
4. **End card at 1280x720 (optional): done.** In `1280x720/24_end.png` the lines break only at "+" and at the arrows, so no formula is split inside the molecule. The card is still narrower than the board, so reactions 1 and 3 take two or three lines each, but every line is whole and can be copied.

### The asks, judged fresh

| Scene | Kind | On the board and said before it | Verdict | Why |
|---|---|---|---|---|
| s01 | sort (3 group cards, 2 boxes) | Figure: three tubes that show results only (2,4-DNP: orange ppt ✓; Tollens': no mirror ✗; NaOH + I₂: yellow ppt B ✓). The question card. Sir reads the three results and asks which group A has and which it does not. The labels "C=O ?", "–CHO ?" and "CH₃CO– ?" are not on screen when the ask opens (`03_ask-s01.png`); they appear only after the answer. | pass | Which test detects which group is chapter knowledge, and an outsider cannot match three groups to three tests. There is one right sort: C=O and CH₃CO– in "A has it", –CHO in "A does not". It is the reasoning that names A (½). |
| s03 | tiles (C₆H₅COONa, CH₃I, CHI₃) | Board: "C₈H₈O − CH₃CO = C₆H₅ (phenyl)", "A = C₆H₅–CO–CH₃ (Acetophenone) ½", "C₈H₈O fits an aldehyde too: Tollens' decides", "NaOH + I₂ : CH₃CO– → two products". Sir: NaOH and I₂ split the group into two products; which one is the yellow precipitate B? | pass | The student needs the iodoform reaction: all three hydrogens of the CH₃ are replaced, and the sodium salt stays dissolved. CH₃I (one iodine) and the salt are real slips. Nothing names CHI₃ or iodoform before the tap. It earns B's ½. |
| s06 | tiles (1, 3, 3/2) | Figure: acetophenone → sodium benzoate, with "NaOH + I₂" on the arrow. Status: "A + ? I₂ + NaOH → C₆H₅COONa + CHI₃ + …". Sir: all three hydrogens of the CH₃ are replaced by iodine, by substitution; how many I₂ molecules does one CHI₃ need? | pass | Plain counting gives 3/2, the trap. Getting 3 needs the substitution fact that the second iodine of each I₂ ends up in NaI, and since fix 3 that is no longer written on the board before the answer. It earns the ½ of the balanced equation. |

Rechecked in Python: C₆H₅COCH₃ + 3I₂ + 4NaOH → C₆H₅COONa + CHI₃ + 3NaI + 3H₂O balances (C 8, H 12, O 5, I 6, Na 4). The 2,4-DNP line balances (C 14, H 14, N 4, O 5). C₆H₅COCH₃ is C₈H₈O and C₆H₅COOH is C₇H₆O₂. A, B, C and the three reactions match the model answer in `question.json`, ½ each. No confidence step and no guessing ask. The prompts say what to tap. The nudges are 12 to 16 words and end "phir socho". The praise lines are 8 to 13 Hinglish words.

### Screens

- No screen fault found. When each ask opens, the figure is clear of the card and every tile or card is whole (`03_ask-s01.png`, `12_ask-s03.png`, `23_ask-s06.png`, and the same asks at 1280x720). The board ends each part with its answer line and ½ mark.
- End screen, settled: `360x640-wrong/33_end.png` and `1280x720/24_end.png`. The model answer gives A, B and C with names and the three reactions, ½ each, "Marks: 3 of 3". Both remember lines are whole, and nothing is cut at the right edge.
- No Devanagari and no draft tag on any screen.

### The numbers

- `validate.py` (run again at 19:25): PASS, 0 errors, 3 warnings. The "space before a unit" warning on C₆H₃(NO₂)₂ is false. "Two tiles asks in a row (s03, s06)" comes from fix 1. "Open with Sir talking" is a false alarm: the intro plays first and the first ask opens at 17 s.
- `compare.json`: 0 errors, 1 warning (sort asks are in 2 of 4 Chemistry lessons).
- `report.json` at 360x640 (wrong answers first), 390x844 and 1280x720: finished, and `errors`, `overflow`, `hidden`, `sizeChanges` and `figure` are all empty.
- Voice 137 s of 150 s; 3 asks (2 or 3 allowed); first ask at 17 s; longest talk 45 s (at the limit); choose-one 0 of 3.

### Polish (does not block)

- s03 and s06 are both tiles. The decisions differ (a compound, then a number), so this is not a fault, but it weakens variety. Bear it in mind for the next Chemistry lesson.
- s01: the nudge for the C=O card ends "aur A ne ye test diya", which settles that card for the student. "2,4-DNP test C=O group ka test hai; tube one ka result dekho, phir socho." would leave the step with the student. It needs one clip recorded again; optional.
- The hydrazone atom labels are about 9 px at 360x640 (`20_1-0-s05.png`). The typed equation under the drawing carries the same information.
- In the shared player, half a line of the question card shows under the pinned figure (`360x640-wrong/18_0-3-s04.png`, `1280x720/09_ask-s03.png`). The question is one tap away, so this misleads no one. It belongs in `pipeline/KNOWN-ISSUES.md`.
- The praise clips `s01_ok` and `s06_ok` have about 6.5 s of speech. R8 allows about 6 s, so each is half a second over. The C11 row of the checks table says `validate.py` tests "praise over 6 s", but the code does not test it.

Verdict: PASS
