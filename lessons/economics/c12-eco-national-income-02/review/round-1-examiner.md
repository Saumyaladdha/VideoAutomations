# Round 1: examiner, c12-eco-national-income-02 (Economics, Q4, 4 marks)

Read: question.json (model_answer, 4 marks), lesson.json, script.md, subjects/economics/guide.md sections 2, 3 and 7, pipeline/rules/exam-first.md and formats.md. Screens checked: test/1280x720/17_1-1-s05-ok.png and 34_4-0-end.png.

## 1. The copy as the board shows it at the end

| Scene | Item | Text on the board | Mark |
|---|---|---|---|
| s01 | question card | the question and its five-row table; "equal values of GVA" underlined, "Domestic Sales of both the firms (X and Y)" highlighted | |
| s02 | given | Given: Output of Y = ₹ 700 crore · X buys from Y = ₹ 200 crore · Exports of X = ₹ 100 crore · Y buys from X = ₹ 150 crore · Addition to stock of X = ₹ 50 crore · GVA of X = GVA of Y. To find: Domestic sales of X · Domestic sales of Y | |
| s03 | write wrap | GVA = Value of Output − Intermediate Consumption | |
| s03 | write wrap | Value of Output = Domestic Sales + Exports + Change in Stock | |
| s04 | heading | Step 1: GVA of firm Y | |
| s04 | write red sm | A purchase is the buyer's cost | |
| s05 | copy (Kunal, examine ask) | GVA of Y = Output of Y − Y's purchases ✓ / Y's purchases = ₹ 200 crore ✗ / GVA of Y = 700 − 200 = ₹ 500 crore ✗ (a boxed card headed "Kunal's answer") | |
| s05 | write wrap | Intermediate consumption of Y = purchases from X = ₹ 150 crore | |
| s05 | write | GVA of Y = 700 − 150 = **₹ 550 crore** | 1 |
| s06 | heading | Step 2: Output of firm X | |
| s06 | write wrap | GVA of X = GVA of Y = ₹ 550 crore (given equal). | |
| s06 | write wrap | Intermediate consumption of X = purchases from Y = ₹ 200 crore | |
| s07 | write wrap | Output of X = GVA + Intermediate consumption | |
| s07 | write indent | = 550 + 200 = **₹ 750 crore** | 1 |
| s08 | heading | Step 3: Domestic sales | |
| s09 | write wrap | Domestic sales of X = Output − Exports − Change in stock | |
| s09 | write indent | = 750 − 100 − 50 = **₹ 600 crore** | 1 |
| s10 | write wrap | Firm Y has no exports and no change in stock, so all its output is sold at home. | |
| s10 | write wrap green | Domestic sales of Y = Output of Y = **₹ 700 crore** | 1 |

Marks on the copy: 1 + 1 + 1 + 1 = 4, the question's marks.

## 2. Model answer line → on the copy? → note

| Model answer line | On the copy? | Note |
|---|---|---|
| **Formulas used** (heading) | No, by design | The guide's Q4 copy (section 2) leaves this heading out and puts the two formulas straight after Given. It earns no mark. Accepted. |
| GVA = Value of Output – Intermediate Consumption | Yes (s03) | Word for word; the bank's en dash is written as −, as the guide asks. |
| Value of Output = Domestic Sales + Exports + Change in Stock | Yes (s03) | Word for word. |
| **Step 1: GVA of firm Y** | Yes (s04 heading) | |
| Intermediate consumption of Y = purchases from X = ₹ 150 crore | Yes (s05) | Word for word. |
| GVA of Y = 700 – 150 = ₹ 550 crore [1] | Yes (s05) [1] | Right figures, ₹ and crore, mark in place. |
| **Step 2: Output of firm X** | Yes (s06 heading) | |
| GVA of X = GVA of Y = ₹ 550 crore (given equal). Intermediate consumption of X = purchases from Y = ₹ 200 crore | Yes (s06, two lines) | The bank's two sentences are split into two lines, as the guide does. No words changed. |
| Output of X = GVA + Intermediate consumption = 550 + 200 = ₹ 750 crore [1] | Yes (s07, formula line + indented figures line) [1] | Split at the second "=", as the guide's Q4 copy says. Mark on the result line. |
| **Step 3: Domestic sales** | Yes (s08 heading) | |
| Domestic sales of X = Output – Exports – Change in stock = 750 – 100 – 50 = ₹ 600 crore [1] | Yes (s09, formula line + indented figures line) [1] | Same split. Mark on the result line. |
| Firm Y has no exports and no change in stock, so all its output is sold at home. | Yes (s10) | Word for word. |
| Domestic sales of Y = Output of Y = ₹ 700 crore [1] | Yes (s10, green) [1] | Word for word; green final line as in the guide. |

Every mark-earning line of the model answer is on the copy, in the teachers' order, with the teachers' keywords, numbers and units. The marks sit on the same four result lines and add up to 4.

Lines on the copy that the model answer does not have:
- the Given and To find block (s02): required by exam-first.md and guide section 3; it lists the five items and the equal-GVA condition, all of which the working uses, so no "Not needed" line is required;
- Kunal's copy (s05): the `examine` ask's card, boxed and labelled "Kunal's answer" with ✓/✗ beside each line, so it does not read as the student's own working. Accepted;
- "A purchase is the buyer's cost" (s04, red, small): a teaching note, not a line of the teachers' answer. See optional fix 1.

## 3. Format against the guide

- Rupees: "₹ 700 crore" etc., ₹ with a space, "crore" in full on every Given item and every result; figures lines bare. Correct.
- Operators: −, + as characters; no hyphens. Correct.
- Formula before figures at every step (reviewer's list 1): the word formula is written before each figures line in s07 and s09; s05's formula is on the board via s03 and the IC line. Correct.
- At most two "=" per line: every line has two at most. Correct.
- Step headings: "Step 1: GVA of firm Y", "Step 2: Output of firm X", "Step 3: Domestic sales", as in the bank. Correct.
- Final answer line green, marked, wraps past 40 characters (47 characters). As the guide's Q4 copy shows.
- Given labels: "X buys from Y", "Y buys from X" follow the guide's own Q4 copy. "Addition to stock of X" differs by one letter from the table's "Additions to Stock of firm X" (see optional fix 2).
- No aggregate needing MP/FC subscripts; no signs of NFIA or net indirect taxes involved.

## 4. Numbers recomputed in Python

| Quantity | Working | Copy | Check |
|---|---|---|---|
| GVA of Y | 700 − 150 | 550 | ✓ |
| GVA of X | = GVA of Y | 550 | ✓ |
| Output of X | 550 + 200 | 750 | ✓ (cross-check: 750 − 200 = 550 = GVA of X) |
| Domestic sales of X | 750 − 100 − 50 | 600 | ✓ |
| Domestic sales of Y | 700 − 0 − 0 | 700 | ✓ |
| Kunal's wrong line | 700 − 200 | 500 | ✓ (the arithmetic is right; the 200 is the wrong firm's purchase, as the ask says) |

Every fact matches the model answer: X's purchases from Y (200) are X's intermediate consumption; Y's purchases from X (150) are Y's; additions to stock are subtracted from output to get domestic sales; Y has no exports or stock change, so its domestic sales equal its output.

## 5. The asks

| Scene | Ask | Right option | Wrong options: real mistakes? | Already on the board? |
|---|---|---|---|---|
| s05 | examine Kunal's Step 1 | line 1 ✓, lines 2 and 3 ✗ | Line 1 is truly right (GVA = output − own purchases); line 2 takes X's purchase (200) as Y's cost, the guide's named trap; line 3 follows from it (500). Correct. | No: the right IC and GVA of Y are written only after the ask (ok:2.4, ok:3.6). |
| s07 | mcq: Output of X from GVA | GVA + Intermediate consumption | "GVA − IC" (sign not reversed, would give 350); "Same as Output of Y" (reads "equal GVA" as equal output, would give 700). Both real slips. | No: the s03 formula gives GVA, not output; the rearranged line appears only after the ask. |
| s09 | tiles: domestic sales of X | 600 | 700 (stock added: 750 − 100 + 50), 650 (stock forgotten: 750 − 100), 750 (whole output). All real mistakes and all wrong. | No: the line is written after the ask. |
| s10 | mcq: domestic sales of Y | ₹ 700 crore | ₹ 550 crore (GVA taken as sales), ₹ 500 crore (sales to X subtracted), "Cannot be found" (nil items not read as nil). All real mistakes and all wrong. | No: both s10 lines are written after the ask. |

All four mark-earning lines are the student's (s05 via examine, s07, s09, s10), including the final answer, as exam-first.md asks.

## 6. Problems and fixes

No mark-earning line is missing or wrong, the marks add up to 4, and every number and fact is right. Two optional clean-ups:

1. (optional) s04: the red line "A purchase is the buyer's cost" sits on the exam copy between the Step 1 heading and the working. It is not a line of the teachers' answer, and guide section 3 reserves a red line on a numerical for "Not needed: …" items. Sir already says the rule in s04 and the `remember` card carries it. Fix: remove the board item `{"at": 2.5, "type": "write", "text": "A purchase is the buyer's cost", "color": "red", "size": "sm"}` from s04, and keep the speech as it is. (If the writer wants a visual cue, mark the two purchase rows on the question card instead, e.g. `{"type": "mark", "target": "r2"}` / `"r4"`, which leaves the copy as the teachers wrote it.)
2. (optional) s02: Given item "Addition to stock of X = ₹ 50 crore" → "Additions to stock of X = ₹ 50 crore", to match the table's row (v) wording (guide section 7, item 13).

Examiner verdict: PASS

Optional fixes:
1. s04: remove the red board line "A purchase is the buyer's cost" (not in the teachers' answer; keep it in speech and the remember card).
2. s02: "Addition to stock of X" → "Additions to stock of X" in the Given block.
