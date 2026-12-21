# Examiner, round 1: c12-geo-world-population-01

Geography, Class 12, Ch 2 Q1 of the teachers' bank (MCQ with a diagram, 1 mark). Format `mcq`: the reason; why the tempting option fails; the answer line. Marks sit on the answer line (guide.md section 2).

## The copy as the board shows it at the end (scene s04)

| # | Item | Text | Mark |
|---|---|---|---|
| fig | `fig curve` | CBR/CDR against Time, ticks 35 and 15 only; birth rate solid blue, death rate dashed red; dotted columns P, Q, R, S; Stage I / II / III bands (shown after the s03 pick); green ring on S; red gap bracket on R (shown in s04) | |
| 1 | `write wrap` | Country Z is in the **last stage**, where both fertility and mortality have declined considerably | |
| 2 | `write wrap indent` | and the population is either stable or grows slowly. | |
| 3 | `write wrap` | At S, both the birth rate and the death rate are low (near 15) and almost equal. | |
| 4 | `write wrap red` | At R, the birth rate is still above the death rate, so the population is still growing. | |
| 5 | `write wrap green` | Ans. (D) S | 1 |

Total on the copy: 1 mark = the question's 1 mark. Five lines (1-mark band: 3 to 6). Longest line 97 characters (limit 110); the marked line is 10 characters (limit 40). Checked against the 390x844 screenshot `test/390x844/11_1-0-s04.png`: all five lines and the figure are on the board, nothing cut.

## Model answer line → on the copy? → note

| Model answer line (bank, ch02-text.txt p. 1) | On the copy? | Note |
|---|---|---|
| "Ans. (D) S" [1] | Yes, line 5, green, mark 1 | Letter + the option's full text ("S"). Placed last, as the guide says (reason first on the board). |
| "Country Z is in the last stage, where both fertility and mortality have declined considerably and the population is either stable or grows slowly." | Yes, lines 1 and 2, word for word | Split at "considerably / and"; no word changed. "last stage" bolded once as the scoring term. |
| (format) the reason read on the figure | Line 3 | Ties the bank's sentence to the diagram: at S both rates low and almost equal. Matches the figure (15.5 and 15.0). |
| (format) why the tempting option fails | Line 4, red | R: birth rate fallen but still above the death rate (18.7 against 15.1), so still growing. A real trap; true to the figure and NCERT. |

Nothing on the copy the question did not ask for. No Given block, no sum, no "%", no fourth stage, no names to spell.

## Format (guide sections 2, 3, 7)

- Answer line: "Ans.", letter, option's full text, green, with the mark. OK (list item 10).
- Tempting option answered (R). OK (item 10).
- Scoring term in NCERT's words, bold once, in the opening line. OK.
- Exactly three stages on the figure (Stage I, II, III); stage names hidden until after the s03 pick (`bands` has no `data-on`; shown at `ok:2.5`). OK (items 9, 13).
- Death rate falls before the birth rate (t = 0.15 against t = 0.41). OK (item 13).
- Only numbers on the figure are 35 and 15, as in the bank's diagram. OK.
- Marks: 1 on the answer line only, adds up to 1. No ½. OK (item 3).

## Numbers recomputed (Python, copy of `fig_curve.py` run in scratch)

| Position | t | Birth rate | Death rate | Gap | Guide wants |
|---|---|---|---|---|---|
| P | 0.10 | 35.0 | 34.5 | 0.5 | 35.0 / 34.5 |
| Q | 0.33 | 34.7 | 24.2 | 10.6 | 34.7 / 24.2 |
| R | 0.66 | 18.7 | 15.1 | 3.7 | 18.7 / 15.1 |
| S | 0.94 | 15.5 | 15.0 | 0.5 | 15.5 / 15.0 |

All checks in the script pass; the SVG it writes equals `lesson.json → figures.curve`. Line 3 "low (near 15) and almost equal" and line 4 "birth rate still above the death rate" agree with these values. P is placed in Stage I (edge t = 0.15), R in late Stage II, S in Stage III: consistent with NCERT's three stages.

## Asks against the copy

- s02 `mcq` "How does 'almost stable' look on this curve?": right option "The two lines almost meet" is right (stable = births about equal to deaths). Wrong options are real mistakes: "birth rate runs flat" (flat at Q, yet a wide gap), "both lines are low" (the other clue; P is stable but high), "the death rate has fallen" (opens the gap). Each nudge ends "phir socho". OK.
- s03 `pick` "Which position best represents Country Z?": S right. P (lines meet but at 35: no family-size control), Q (wide gap), R (gap still open, 3.7 per 1000, 13.6 units of clear board between the strokes) are each a real wrong reading. OK.
- Neither ask's answer is already on the board when it is asked (stage bands and the ring on S appear only after the pick).

## Problems

None that cost a mark or misstate a fact.

Non-blocking notes (writer may take them or leave them; they do not change the verdict):
- s02: the blue status "Growth = gap between the two lines" is written at 1.7, just before the ask, so "the lines almost meet" is one short step from the line above. Acceptable as teach-then-ask; if the writer wants the ask harder, write that status after the answer (`ok:`) and let Sir only say it.
- s04 line 3: "(near 15)" has no unit; guide section 3 writes rates as "per 1000". The bank's own diagram prints no unit, so leaving it is fine; if changed, write "(about 15 per 1000)".

Examiner verdict: PASS

Fixes: none.
