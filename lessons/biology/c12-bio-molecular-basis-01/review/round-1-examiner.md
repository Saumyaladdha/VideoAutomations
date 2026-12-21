# Examiner review, round 1: c12-bio-molecular-basis-01

Biology, Class 12, Ch 5 Molecular Basis of Inheritance. Assertion–Reason, 1 mark (teachers' bank Q2, p. 14).
Read: question.json, lesson.json, script.md, subjects/biology/guide.md §2, §3, §7, pipeline/rules/exam-first.md, formats.md; the figure (fig_fork.py, fig_fork.svg, NCERT fig_fork_ncert.svg) and the test end screens.

## 1. The copy as the board shows it at the end

| # | Scene | Block | Text | Mark |
|---|---|---|---|---|
| 0 | s02-s05 | figure `fork` | NCERT Fig. 5.8, cropped. Left template 5′ (top) / 3′ (bottom); right template 3′ (top) / 5′ (bottom). Left new strand one unbroken arrow, 5′ at the bottom, 3′ at the fork. Right new strand three pieces, 5′ at the top, 3′ at the bottom, arrowheads pointing away from the fork. Tags "Continuous synthesis" (left), "Discontinuous synthesis" (right). "DNA ligase" with a dot in each of the two gaps. | – |
| 1 | s02 | row | A: True | – |
| 2 | s04 | row | R: False | – |
| 3 | s04 | point | **Direction of polymerisation: 5′→3′**: DNA polymerases catalyse polymerisation only in the 5′→3′ direction. | – |
| 4 | s05 | point | **Continuous and discontinuous synthesis**: Because of this, replication is continuous on the template with 3′→5′ polarity and discontinuous on the template with 5′→3′ polarity. | – |
| 5 | s05 | point | **DNA ligase**: The discontinuous fragments are later joined by DNA ligase. | – |
| 6 | s05 | write (wrap, green) | Correct option: (C) Assertion (A) is true, but Reason (R) is false. | 1 |

Status lines (not part of the copy): s03 "New strand grows 5′→3′" (green); s04 "New strand: 5′→3′ · R says: 3′→5′" (amber), "R has the direction reversed" (red).
Marks on the copy: 1. Question marks: 1. They add up.

## 2. Model answer line → on the copy?

| Model answer line | On the copy? | Note |
|---|---|---|
| Correct option: (C) Assertion (A) is true, but Reason (R) is false. [1] | Yes, item 6, mark "1" | Word for word, full option text (67 characters, wrapped; limit 130). Green. |
| Explanation: A is true. R is false: DNA polymerases catalyse polymerisation only in the 5′→3′ direction. | Yes, items 1, 2, 3 | Verdicts as rows (guide §2 A–R example), corrected fact word for word as the text of point 3. |
| Because of this, replication is continuous on the template with 3′→5′ polarity and discontinuous on the template with 5′→3′ polarity. | Yes, item 4 | Word for word, primes and arrows correct. |
| The discontinuous fragments are later joined by DNA ligase. | Yes, item 5 | Word for word. |

Order: the model answer puts the option first; the copy puts it last. This follows the subject guide's Assertion–Reason layout (verdict on A, verdict on R, the corrected fact, then "Correct option: … full text"), which opens with the verdict. Accepted, no fix.
Nothing on the copy goes beyond the question: no Okazaki fragments, leading/lagging strand, primer or helicase (the figure script asserts this). The end card's line about RNA polymerase is spoken only and is NCERT-true (5′→3′); it is not on the copy.

## 3. Format against the guide

- A–R layout (guide §2): rows A and R, then the corrected fact, then the full option line with the mark. Correct.
- Strand ends (§3): every 5′ and 3′ on the board and on the figure is a true prime (U+2032) with →; no apostrophe anywhere (checked on every board text and all 8 figure labels).
- Spelling and terms: polymerisation, catalyse, template, polarity, DNA ligase, all NCERT's. No reworded definition.
- Point heads are keywords, not underlined; marks sit in `mark`, not typed as "[1]". Red is used only for the trap (status "R has the direction reversed"), green for the answer line.
- Reviewer's list §7: item 3 (direction): polymerisation shown only as 5′→3′, and R's 3′→5′ called false. Item 8: the answer line has the full option text; "does R explain A" does not arise because R is false, and the (B) feedback says so. Item 10: NCERT's printed labels (5′/3′ in the fork, "Continuous/Discontinuous synthesis", "Newly synthesised strands") are covered; the new strands' own ends (eL, eR) stay hidden until the s03 ask is answered.

## 4. Facts and numbers

No arithmetic. I checked the facts against NCERT Fig. 5.8 (rendered side by side with the lesson's figure) and the model answer:
- Left template 5′ at the top and 3′ at the bottom; right template 3′ at the top and 5′ at the bottom. Both match NCERT.
- Left new strand: 5′ at the bottom and 3′ at the fork. It grows towards the fork and is continuous, which matches NCERT. Read in the direction of synthesis, its template runs 3′→5′, so this agrees with item 4.
- Right new strand: 5′ at the top and 3′ at the bottom. The pieces grow away from the fork and are discontinuous, which matches NCERT.
- Ligase sits at the gaps between the pieces, which matches the model answer.
- The question text and all four options match question.json exactly; only the [[mark]] targets are added.

## 5. The asks

- **s03, tiles, "In which direction is the new strand built?"**
  - Right answer: 5′→3′. It is not already on the board: eL is shown only after the answer, and the arrowhead ahL shows the growth direction but not the ends.
  - 3′→5′ is wrong and is a real mistake: it reads the template's ends, which is exactly R's error.
  - "Both" is wrong and is a real mistake: it doubts "only". Its feedback rightly says the "only" in R is correct.
  - The hint reasons correctly: the lower end of the template is 3′, so the anti-parallel strand has 5′ at that end.
- **s04, mcq, "A is true. Which option do you mark?"**
  - Right answer: (C). On the board at this point are row A and the amber status setting 5′→3′ against 3′→5′, but no verdict on R, so the student still decides R.
  - (A) and (B) are wrong and are real mistakes: both accept R as true.
  - (D) is wrong and is a real mistake: it swaps which statement is false.
  - All feedback lines end "phir socho", and each one is correct.
- The option line, which carries the mark, follows from the student's s04 choice. The planner's two asks are within the Biology profile's limit of 1 to 2 asks for 1 mark.

## 6. Problems

No mark-earning line is missing or wrong. The marks add up, and every fact checks.

Optional note, not required for PASS:
- **s05, point p2.** The figure prints the left template's ends as 5′ above and 3′ below. A student who reads top to bottom may find "template with 3′→5′ polarity" puzzling.
  - The s03 feedback for the 3′→5′ tile already reads this template bottom-to-top, so the lesson is consistent with itself, and with NCERT.
  - If the writer reopens s05 for another reason, Sir's first sentence could add "neeche se fork ki taraf padho" ("read from the bottom towards the fork"). The board text must stay as the model answer has it.

Examiner verdict: PASS

Fixes: none.
