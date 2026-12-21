# Examiner review, round 1: c12-bio-health-disease-01

Antibody: name P, Q and R. Biology, Class 12, Ch 7 Human Health and Disease. 2 marks ((a) [1], (b) [1]). Pattern standard-diagram, format diagram.

Read: question.json, lesson.json, script.md, subjects/biology/guide.md (sections 2, 3, 5, 6, 7), pipeline/rules/exam-first.md, pipeline/rules/formats.md, the bank page data/sme-cbq/pages/biology/p022.png, and test screenshots 1280x720 13, 18, 19.

## 1. The copy as the board shows it at the end

The figures come first: the question's Y with P, Q and R (s01, s02); after the praise in s02 the "Light chain" and "Heavy chain" labels appear on it; in s03 "Antigen-binding site" appears. In s04 NCERT Figure 7.4 has its printed labels covered and written again one by one.

| # | Scene | Block | Text on the copy | Colour | Mark |
|---|---|---|---|---|---|
| 1 | s02 (after the pick) | write | (a) P – Heavy chain; Q – Light chain. | green | 1 |
| 2 | s03 | write | (b) R – Antigen-binding site. | green | ½ |
| 3 | s04 | write (wrap) | The molecule has two heavy and two light chains, so it is represented as H₂L₂. | blue | none |
| 4 | s05 (after the mcq) | write (wrap) | Antibodies are produced by B-lymphocytes. | green | ½ |

Lines that are not part of the copy: status lines "4 peptide chains: 2 long, 2 small" (s02), "Pointer R touches no chain" (s03, red), and "(b): R ✓ symbol ✓ cells ?/✓" (s05).

Marks on the copy: 1 + ½ + 0 + ½ = 2, checked in Python with fractions. This matches the question's 2.

## 2. Model answer line, and whether it is on the copy

| Model answer line (teachers) | Teachers' mark | On the copy? | Note |
|---|---|---|---|
| (a) P – Heavy chain; Q – Light chain. | 1 | Yes, line 1, word for word (en dash, semicolon) | Mark 1, in the right place. The student decides it through the s02 pick. |
| (b) R – Antigen-binding site. | 1 (for all of part (b)) | Yes, line 2, word for word | The copy gives it ½ (a sample split). Sir writes it; the student is not asked. |
| The molecule has two heavy and two light chains, so it is represented as H₂L₂. | (inside (b)) | Yes, line 3, word for word, with subscripts (H_2L_2, as guide §3 requires) | **No mark, and the colour is blue.** It is one of the three things part (b) asks for. See fixes 1 and 2. |
| Antibodies are produced by B-lymphocytes. | (inside (b)) | Yes, line 4, word for word | ½. The student decides it through the s05 mcq. |

- Order: the same as the model answer.
- Keywords, names and symbols: they match the teachers' text exactly. A string comparison in Python returned True for all 4 lines.
- Nothing that the question did not ask for is on the copy.
- Every line of the model answer is present.

## 3. Format against the guide

- Guide §2, "Figure-based: P – Heavy chain; Q – Light chain", 1 per part: followed. Each part opens with its label, (a) or (b).
- Guide §3: H_2L_2 is written with subscripts. "B-lymphocytes" and "Antigen-binding site" are the teachers' spellings. No scientific names need italics.
- Guide §3 says "Red pen only for the trap, green for the answer line". The red is used only on the trap status, "Pointer R touches no chain", which is correct. But the H₂L₂ line is an answer line and is blue (fix 2).
- Marked lines: line 1 has 37 characters and line 2 has 29, both within the 40 limit. Line 4 has 41 characters, but it has `wrap: true`, which is allowed.
- Guide §7.10: the labels of the question figure (nL, nH, nS) stay hidden until after each is named. The printed labels of NCERT 7.4 are covered (m1 to m4) and revealed one by one in s04, after the names were already found in s02 and s03, so no answer is given away.
- Guide §7.11: the redrawn figure matches p022.png. P points to the stem of a long chain at the lower right, Q to the short grey chain of the right arm, and R to the tip of the left arm. The cross-bars and small ticks are present.
- Guide §7.12: both sub-parts are labelled, and the marks add up to 2.

## 4. Numbers and facts

- 4 peptide chains = 2 heavy + 2 light, so the symbol is H₂L₂ (both counts 2). This is correct (NCERT 7.3.1: "four peptide chains, two small called light chains and two longer called heavy chains. Hence, an antibody is represented as H₂L₂").
- "B-lymphocytes produce an army of proteins... into our blood", and "T-cells themselves do not secrete antibodies but help B cells produce them". Both appear as NCERT has them (s05 speech and praise).
- Mast cells release histamine and serotonin in allergy, which is correct (NCERT 7.3.2). Macrophages phagocytose and destroy microbes, which is correct (NCERT 7.3, innate immunity).
- R is the antigen-binding site at the tip of the arm, where the heavy and light chains end. This is correct and matches NCERT Fig. 7.4.
- The copy has no other numbers.

## 5. The asks

**s02, pick: "Which one is a light chain?"**
- The right option is "a short chain". This is correct.
- "A long chain" is the real heavy/light swap, so it is a real mistake.
- "Tip of an arm" is the real mistake of treating the region as a chain (the lesson's trap), so it is also wrong for a real reason.
- Before the ask, the "Light chain" and "Heavy chain" labels (nL, nH) are hidden. The status line gives only the lengths, not the names. Nothing asked is already on the board.

**s05, mcq: "Which cells produce antibodies in our blood?"**
- The right option is B-lymphocytes. This is correct.
- T-lymphocytes is the B/T swap of guide §7.6. Macrophages and mast cells are real confusions from the same chapter. All three are wrong for the reason given in the replies.
- The board does not show the answer before the ask: the status line says "cells ?".

Observation (no fix asked): the trap that the hook names, writing R as a chain, is never the student's own decision. R is written by Sir in s03, and it appears only as a wrong option in the s02 pick. The 2-mark limit of 2 asks is already used, so I leave this to the content reviewer.

## 6. Problems and exact fixes

**Problem 1 (s03, s04, s05): part (b)'s mark does not match its three asks.**
- Part (b) carries [1] for three things: region R, the symbol, and the cells. The teachers give the whole mark to part (b).
- The copy puts ½ on R, nothing on the H₂L₂ line, and ½ on the cells.
- Sir then says in the s05 praise "sample split me half aur half, poore do marks". On screen, the status line ticks "symbol ✓".
- A student learns that the symbol earns nothing. Leaving H₂L₂ out would really cost part of (b)'s mark, and the end card ("(b) asks three things: write all three") and the exam tip ("miss one and the mark is incomplete") say so too. So the marks contradict the lesson's own message.

Fix:
- s03, the write "(b) R – Antigen-binding site.": remove `"mark": "½"`.
- s04, the write of the H₂L₂ line: leave it without a mark.
- s05, the write "Antibodies are produced by B-lymphocytes." (at ok:1.25): change `"mark": "½"` to `"mark": "1"` (keep `wrap: true`). Part (b) then earns its 1 on the line that completes it, as the teachers give 1 for the whole part. The total stays 1 + 1 = 2.
- s05, the third sentence of the right-answer praise: replace it with
  - hi: "Part (b) ki teeno cheezein copy par aa gayin, tabhi (b) ka poora ek mark, total do marks."
  - en: "All three things of part (b) are on the copy; only then is (b)'s full one mark earned: two marks in all."
  - Update `dev` to match.

**Problem 2 (s04): the H₂L₂ line is an answer line but is written in blue.**
- Fix: in s04, on the write "The molecule has two heavy and two light chains, so it is represented as H_2L_2.", change `"color": "blue"` to `"color": "green"`. Guide §3: "green for the answer line".

Examiner verdict: FIX

1. s03, s05: put part (b)'s mark on the line that completes (b). Remove the "½" from "(b) R – Antigen-binding site.", and change the mark on "Antibodies are produced by B-lymphocytes." from "½" to "1". Rewrite the s05 praise sentence "sample split me half aur half…" as "Part (b) ki teeno cheezein copy par aa gayin, tabhi (b) ka poora ek mark, total do marks." (en and dev to match). Today the symbol H₂L₂, one of the three asks of (b), shows as worth nothing.
2. s04: the H₂L₂ answer line: change `"color": "blue"` to `"color": "green"`.
