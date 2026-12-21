# Final review, round 2: c12-chem-carbonyl-01

Chemistry · Class 12 · Ch 8 Aldehydes, Ketones and Carboxylic Acids · Q4 (bank p041–042) · 3 marks · identify-from-case

Reviewer: fresh final reviewer (did not write or fix the lesson). Read: step09_review/README.md, the examiner, content-reviewer and screen-reviewer briefs, subjects/chemistry/guide.md §2, §3 and §7, question.json, lesson.json, script.md (18:32, newer than lesson.json 18:27), review/round-1-*.md, review.md.

## 1. Round-1 fixes: did they land?

| Round-1 fix | Landed? | Evidence |
|---|---|---|
| Content 1 (Blocking): s03 CHI_3 count, set-up sentence, praise, CH_3I nudge | Yes | script.md s03 say[1] "CH_3 ke teeno hydrogen atoms pehle iodine se replace hote hain, phir wo carbon ring wale part se alag ho jaata hai."; praise "…alag hote hi ek hydrogen le leta hai: CHI_3…"; CH_3I nudge "sirf ek iodine atom hai, aur teeno hydrogen atoms waise hi bache hain" + "Maine bataya tha… phir socho" (does not name CHI_3). Board line `CH_3 : all 3 H → I, then it leaves the ring` at 1.45, as a `write` and not a `status`. The writer's reason holds: section 1 has no figure, so a status line would not show. Screens: 360 `14_0-2-s03`, `15_0-2-ask`. |
| Content 2: s06 3I_2 written as said | Yes | Status `3I_2 + ?NaOH → C_6H_5COONa + CHI_3 + 3NaI` at 1.7. It does not show 4 (360 `28_2-0-s06`, `29_2-0-ask`). |
| Content 3: s07 bridge | Yes | "Ab last reaction: ketone easily oxidise nahi hota, …". |
| Content 4: s01 Hinglish | Yes | "Pehle question dekhte hain: …"; "A, B, C identify karo aur reactions likho". Underlines are re-timed and the 390 `00`–`02` screens show them in place. |
| Content 5: 2,4-DNP word card | Yes | "2,4-Dinitrophenylhydrazine gives a precipitate with an aldehyde or a ketone (their C=O group)." |
| Screen 1: figure text readable on a phone | Yes | At 360 the names are about 11–12 px and the conditions about 9–10 px: `26_1-0-ask` (r1, product name on two lines, "2,4-DNP / H^{+}" over the arrow), `28_2-0-s06` (r2), `38_3-0-s07` (r3, "drastic / oxidation" under the arrow). Nothing is clipped or touches a bond. |
| Screen 2: finish each ½ line before the scene moves on | Yes for s02, s05 and s06 | s02 A line complete on 390 `10_0-2-s03`. s05 hydrazone line complete on 360 `26_1-0-ask`. s06 products line complete on 360 `36_2-0-ask`. For s07, see note N1. |
| Examiner N1: H^{+} on the r1 arrow | Yes | Shown in r1. |
| Examiner N2: validator false positive recorded | Yes | Recorded in review.md. |

## 2. Checks run

- `validate.py`: PASS, 0 errors, 1 warning. The warning is s05 board[4] "(NO_2)_2" read as a number and a unit, which is the shared validator's known false positive on chemical formulas (guide §3). Pattern T A:two A:mcq T T A:tiles T.
- `compare.py`: PASS, 0 errors, 0 warnings.
- Tests: index.html is from 18:28:00. Every sheet and report is newer: 390x844 at 18:29, 360x640-wrong at 18:31 and 1280x720 at 18:32. No rebuild was needed. Every report says finished: true, with 0 errors, 0 overflow, 0 hidden and 0 size changes, and all asks were found. The 360 run takes Aman, C_6H_5COONa and 3 first, and their nudges show correctly.
- I looked at all 10 contact sheets: 360 sheet0–3, 390 sheet0–2 and 1280 sheet0–2. I also opened 360 `26_1-0-ask` and `38_3-0-s07` at full size.
  - No text is cut off or overlapping, and no Devanagari shows.
  - Reaction arrows show their reagent above and condition below.
  - No answer is visible before its ask: the A line comes only in the s02 praise, B only in the s03 praise, and 4NaOH only in the s06 praise.
  - The answer cards leave the asked-about lines visible.
  - The "Earlier boards" chip over the part heading is the shared player issue already noted (not a lesson fix).

## 3. The copy marked against the teachers' model answer

| Model answer line (mark) | Board (scene) | Match |
|---|---|---|
| A = C_6H_5–CO–CH_3 (Acetophenone) (½) | s02, ½ | word for word |
| B = CHI_3 (Iodoform) (½) | s03, ½ | word for word |
| C = C_6H_5–COOH (Benzoic acid) (½) | s04, ½ | word for word |
| Reactions : | s05 | yes |
| Acetophenone + 2,4-DNP →(H^{+}) hydrazone + H_2O (½, drawn) | fig r1 + `C_6H_5COCH_3 + H_2N–NH–C_6H_3(NO_2)_2 \to{H^{+}}{}` / `C_6H_5C(CH_3)=N–NH–C_6H_3(NO_2)_2 + H_2O` ½ | yes, guide §2 form |
| Acetophenone + 3I_2 + 4NaOH → Sodium benzoate + CHI_3 + 3NaI + 3H_2O (½, drawn) | fig r2 + `C_6H_5COCH_3 + 3I_2 + 4NaOH →` / `C_6H_5COONa + CHI_3 + 3NaI + 3H_2O` ½ | yes |
| Acetophenone →(KMnO_4 / drastic oxidation) Benzoic acid (½, drawn) | fig r3 + `C_6H_5COCH_3 \to{KMnO_4}{drastic oxidation} C_6H_5COOH` ½ | yes, no by-products, as in the bank |

- The order matches the bank and no mark-earning line is missing.
- The unmarked working lines are the note, the two-students card, the red trap line, the s03 "CH_3 : all 3 H → I" line and the s06 status lines. None is an extra answer.
- Format: subscripts and braced charges are correct. Long equations break after the arrow, and the indented line carries the ½. The longest marked line is 32 characters as rendered.

## 4. Numbers recomputed (Python + RDKit)

- Formulas:
  - acetophenone C8H8O;
  - phenylacetaldehyde (Aman) C8H8O;
  - 2,4-DNP C6H6N4O4;
  - hydrazone C14H12N4O4;
  - sodium benzoate C7H5NaO2;
  - benzoic acid C7H6O2;
  - CHI3 and CH3I as named.
- Reaction 1 is balanced: C14 H14 N4 O5 on each side.
- Reaction 2 is balanced: C8 H12 O5 I6 Na4 on each side.
- Iodine: 3 on CHI_3 + 3 on NaI = 6, so 3I_2. Sodium: 1 + 3 = 4, so 4NaOH.
- The tiles 3 and 1 leave Na unbalanced (3 and 1 against 4), so both are real mistakes.
- Carbon count: 8 in A, 7 in C.
- Reaction 3 is a skeleton, as in the bank.
- Marks: 6 × ½ = 3, equal to the question's marks.
- Facts checked:
  - CI_3^{−} leaves and takes a proton, giving CHI_3.
  - Sodium benzoate is soluble, so it is not the precipitate.
  - KMnO_4 cleaves the C(=O)–CH_3 bond.
  - Benzophenone gives no iodoform test.

## 5. Remaining problems

None that blocks.

Notes (not fixes):
- N1 (s07, timing): on the last s07 test screen, the KMnO_4 line is still being written at 3x. At 360 (`38_3-0-s07`) it reads "C_6H_5COC…" and at 390 (`28_3-0-s07`) it is almost complete. The capture is mid-sentence and at test speed, so this is not a broken screen. The video check should confirm that the line is complete before the end card. If it is not, move the write from 2.0 to about 1.8.
- N2 (voice): s01, s03, s03_ok and s03_w1 still play the old takes, and s07 has no audio yet. `voice.py` must record them again before the video step (the speech check would fail otherwise).

Final verdict: PASS (0 fixes)
