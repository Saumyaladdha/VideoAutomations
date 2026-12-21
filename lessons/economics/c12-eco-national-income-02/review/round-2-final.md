# Round 2 (final review): c12-eco-national-income-02 (Economics, Q4, 4 marks)

Reviewer: fresh final reviewer (did not write or fix this lesson).
Read: step09 README, examiner / content-reviewer / screen-reviewer agent files, subjects/economics/guide.md §2 (Q4 copy), §3, §7, question.json, lesson.json, script.md, review/round-1-*.md, review.md.

## 1. Round-1 fixes: did they land?

| Round-1 fix | Status | Evidence |
|---|---|---|
| Examiner opt. 1: drop red "A purchase is the buyer's cost" (s04) | Refused, reason accepted | It is the question's named trap (guide §4), told once in red as lesson-rules asks; it earns no mark and does not change any teachers' line. The examiner rated it optional and PASS. |
| Examiner opt. 2: "Additions to stock of X" (s02) | Landed | lesson.json s02 given[4] = "Additions to stock of X = ₹ 50 crore". |
| Content 1: s05 examine nudges gave the answer | Landed | Line 1: "Red line ko is formula se milao … phir socho." Line 3: "Is subtraction ka do sau kahan se aaya … phir socho." Neither states which line is right/wrong; both end "phir socho". dev fields updated. Fit the bubble at 360 (360x640-wrong/18_after-s05.png, 19_1-1-ask.png). |
| Content 2: s08 "baaki stock me" (wrong relation) | Landed | Now "kuch desh me bika, sau crore export hua, kuch stock me raha." |
| Content 3: s01 translated phrase | Landed | "… isi se hum firm X tak pahunchenge." |
| Content 4: s03 "jodti" → "add karti" | Landed | script.md s03 sentence 2. |
| Screen 1: Step 3 opened on an empty board | Landed | s08 writes "Domestic sales of X = Output − Exports − Change in stock" at 2.1; tiles ask sits under it (390x844/31_3-1-ask.png, 360x640-wrong/37_3-1-ask.png). |
| Screen 2: s10 on an empty board in its own section | Landed | s10 is in section step3; "Firm Y" (sm) written at 0.85; Y's lines sit under X's working (390x844/39_3-2-s10-ok.png). Nothing about Y's exports/stock before the ask. |
| Screen 3: marked results written too late | Landed | s05 ok:3.05, s07 ok:2.05, s10 ok:2.05 (sentence at ok:1.1), each followed by a bridge sentence. All three results are whole on phone screens: 390x844/20_2-0-s06.png (₹ 550 ✓1), 26_2-1-s07-ok.png (₹ 750 ✓1), 39_3-2-s10-ok.png (₹ 700 ✓1); same at 360 (23, 32, 51). End title carries both answers. |
| Screen 4: values split from "crore" | Landed | NBSP in every Given value and every result line; at 360/390 each "₹ N crore" stays together (360x640-wrong/10_0-2-s03.png). Narrow Given/To find column is a [player] item; writer logged it in plan.md "Needs", orchestrator to add to KNOWN-ISSUES. |

## 2. Checks run

- `validate.py c12-eco-national-income-02`: PASS, 0 errors, 0 warnings, 31 voice clips.
- `compare.py c12-eco-national-income-02`: PASS, 0 errors, 0 warnings (2 chapter peers).
- Test reports: 390x844, 360x640 (wrong-first, 8 taps), 1280x720: all finished, errors/overflow/hidden/sizeChanges empty, 4 asks found.
- Sheet freshness: index.html mtime 18:38; every sheet*.png is newer (390: 18:39, 360: 18:41, 1280: 18:43). No rebuild needed.
- Looked at all 13 contact sheets (390 ×4, 360 ×5, 1280 ×4) and the full shot 1280x720/39_3-2-s10-ok.png. Nothing cut off or overlapping; no answer visible before its ask; no Devanagari on screen; options and tiles fit at 360; Kunal's copy fits one row per line at 360; the board only grows.

## 3. The copy against the teachers' model answer

| Model answer line | On the copy | Note |
|---|---|---|
| Formulas used (heading) | not written | as guide §2 Q4 copy; no mark |
| GVA = Value of Output – Intermediate Consumption | s03 | word for word, − |
| Value of Output = Domestic Sales + Exports + Change in Stock | s03 | word for word |
| Step 1: GVA of firm Y | s04 heading | |
| Intermediate consumption of Y = purchases from X = ₹ 150 crore | s05 ok:2.4 | word for word |
| GVA of Y = 700 – 150 = ₹ 550 crore [1] | s05 ok:3.05 [1] | |
| Step 2: Output of firm X | s06 heading | |
| GVA of X = GVA of Y = ₹ 550 crore (given equal). / IC of X = purchases from Y = ₹ 200 crore | s06, two lines | split as guide §2 |
| Output of X = GVA + IC = 550 + 200 = ₹ 750 crore [1] | s07 formula + indent [1] | split at 2nd "=" as guide §2 |
| Step 3: Domestic sales | s08 heading | |
| Domestic sales of X = Output – Exports – Change in stock = 750 – 100 – 50 = ₹ 600 crore [1] | s08 formula + s09 indent [1] | |
| Firm Y has no exports and no change in stock, so all its output is sold at home. | s10 ok:1.1 | word for word |
| Domestic sales of Y = Output of Y = ₹ 700 crore [1] | s10 ok:2.05, green [1] | word for word |

Every mark-earning line is present, in the teachers' order and wording; marks 1+1+1+1 = 4. Extra lines: Given/To find (required), Kunal's boxed copy (ask card), red trap line, small "Firm Y" label: none contradicts the answer.

## 4. Numbers recomputed (Python)

GVA_Y = 700 − 150 = 550; GVA_X = 550; Output_X = 550 + 200 = 750; DS_X = 750 − 100 − 50 = 600; DS_Y = 700 − 0 − 0 = 700. All match board, voice and end title.
Distractors: Kunal 700 − 200 = 500; s07 GVA − IC = 350 / "same as Y" = 700; s09 700 (stock added), 650 (stock forgotten), 750 (whole output); s10 550 (GVA), 500 (200 taken off), "cannot be found". All real slips, all wrong.
Hook "one row read wrongly costs three of the four marks": swapping rows (ii)/(iv) gives 500, 650, 500 with Y still 700: true.

## 5. Remaining problems

None that needs a FIX. Notes only (no change required):
- s10: the small label "Firm Y" is followed by a line that also starts "Firm Y …"; slightly redundant, harmless.
- End board at 360/390: the "Earlier boards" pill overlaps the top of the last scrolled line (390x844/40_3-2-end.png): existing [player] item, not a lesson fix.
- Add the narrow Given/To find column split at ≤390 to pipeline/KNOWN-ISSUES.md as a [player] item (orchestrator).

Final verdict: PASS
