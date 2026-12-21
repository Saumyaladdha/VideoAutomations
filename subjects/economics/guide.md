# Economics (CBSE Class 12): guide

The paper: 80 marks, 34 questions (20 of 1 mark, 4 of 3, 6 of 4, 4 of 6); Macroeconomics 40 marks, Indian Economic Development 40. Of 1,770 past-year questions, recall in headed points is the largest group (21.8%); numericals are 15.2%, nearly all in Chapters 1 and 3. The teachers' bank holds one chapter (National Income and Related Aggregates): six questions, 19 marks. Section 2 copies its answers.

## 1. Who Sir is here

- A commerce teacher. He starts from a small story (a farmer, a mill, a bakery), says the formula in words, puts the figures in, and ends with the unit: "paanch sau pachaas crore rupaye".
- For theory he gives the verdict or the term first, then the reason as a chain: "repo rate badha, to loans mehenge, to demand kam".
- He never skips the formula line, never says a figure without its unit, never teaches the whole chapter, never invents data or a year.

## 2. How a full-marks answer looks

CBSE's marking (`pipeline/research/cbse-commerce-humanities.md`): a numerical earns ½ per line (formula with item numbers, figures, answer with unit); theory earns ½ for the term and 1 or 1½ for its meaning; "defend or refute" opens with the verdict; an introduction or conclusion earns nothing. Words: 3 marks 60 to 80, 4 marks 80 to 100, 6 marks 100 to 150. The bank marks whole steps and points: put the bank's marks on the board.

| Type in the bank | Marks | Format | The copy, in order | Marks sit on |
|---|---|---|---|---|
| MCQ with statements (Q1) | 1 | `mcq` | deciding idea; a point per statement; answer line | the answer line |
| Assertion and Reason (Q2) | 1 | `assertion-reason` | Check A; Check R; answer line | the answer line |
| Story, "which is better" (Q3) | 3 | `case` | the two terms; verdict and reason; second reason with example | 1 + 1 + 1 |
| Numerical with a data table (Q4) | 4 | `numerical` | Given and To find; formulas; three headed steps | each result: 1 |
| Case with four MCQs (Q5) | 4 | `case` | per part: label, working or reason, answer line | each answer line: 1 |
| Long answer, two parts (Q6) | 6 | `points` | (i) two headed points; (ii) verdict, two headed reasons | 1½ + 1½ + 1 + 1 + 1 |

Each row below is one board item. `write wrap` holds up to 110 characters; `indent` continues the line above. "…" marks bank words left out here (the full text is in `data/sme-cbq/raw/economics.md`), never on the board. The bank types an en dash for minus; the board writes −.

**Q1, 1 mark.** Doubt: the past-year bank's solution gives (A), not (D). Ask the teachers before it becomes a lesson.

```
write wrap        GDP is under-estimated when some real production takes place but is **not counted**.
point (i)         head: Barter transactions
                  text: Goods are produced and exchanged, but without money, so they are left out. Under-estimation.
point (ii) to (iv) the same shape; (iv) ends "… so excluding it does not change GDP."
write green       Answer: (D) (i), (ii) and (iii)   [mark 1]
```

**Q2, 1 mark.** The bank prints the answer first; the board writes it last. Each point appears at `"at": "ans"`, after the student has judged that statement. No Link step: A is false.

```
point             head: Check Assertion (A)
                  text: Cars and refrigerators are not non-durable goods. They last for many years, so they are durable goods, whether households or firms use them. So A is **false**.
point             head: Check Reason (R)
                  text: Consumer durable goods … and capital goods … both last for many years. Only their end users are different. So R is **true**.
write wrap green  Answer: (D) Assertion (A) is false, but Reason (R) is true.   [mark 1]
```

**Q3, 3 marks.** The bank's third paragraph has no heading: it is written as lines, the mark on the last.

```
point             head: Meaning   [mark 1]
                  text: GDP at current prices is **Nominal GDP**. GDP adjusted for inflation, i.e. at constant (base year) prices, is **Real GDP**.
point             head: Better indicator: Real GDP (Shahid's view)   [mark 1]
                  text: Nominal GDP can rise only because prices rise, … Such a rise does not make people better off.
write wrap        Real GDP values output at constant prices, …
write wrap        Example: if output stays the same and prices double, … people are no better off.   [mark 1]
```

**Q4, 4 marks.** A bank line with three "=" becomes a formula line and an indented figures line.

```
given             given: Output of Y = ₹ 700 crore · X buys from Y = ₹ 200 crore · … (five items) · GVA of X = GVA of Y
                  asked: Domestic sales of X · Domestic sales of Y
write wrap        GVA = Value of Output − Intermediate Consumption
write wrap        Value of Output = Domestic Sales + Exports + Change in Stock
heading           Step 1: GVA of firm Y
write wrap        Intermediate consumption of Y = purchases from X = ₹ 150 crore
write             GVA of Y = 700 − 150 = **₹ 550 crore**   [mark 1]
heading           Step 2: Output of firm X
write wrap        GVA of X = GVA of Y = ₹ 550 crore (given equal).
write wrap        Intermediate consumption of X = purchases from Y = ₹ 200 crore
write wrap        Output of X = GVA + Intermediate consumption
write indent      = 550 + 200 = **₹ 750 crore**   [mark 1]
heading           Step 3: Domestic sales
write wrap        Domestic sales of X = Output − Exports − Change in stock
write indent      = 750 − 100 − 50 = **₹ 600 crore**   [mark 1]
write wrap        Firm Y has no exports and no change in stock, so all its output is sold at home.
write wrap green  Domestic sales of Y = Output of Y = **₹ 700 crore**   [mark 1]
```

**Q5, 4 marks.** The card uses `question.subs`; each part is solved under `{"type": "question", "only": k}`. The bank's running line in (ii) becomes a table with a total row.

```
write wrap        (i) Value added = Value of output − Intermediate consumption
write indent      = 80,000 − 50,000 = **₹ 30,000**
write green       Answer: (B) ₹ 30,000   [mark 1]
table             title: (ii) Value added · cols: Producer | Value added (₹)
                  rows: Farmer | 50,000 − 0 = 50,000 · Mill | 30,000 · Bakery | 1,20,000 − 80,000 = 40,000 · total: Total | 1,20,000
write wrap red    The student's ₹ 2,50,000 counts wheat and flour more than once. This error is called **double counting**.
write green       Answer: (A) ₹ 1,20,000   [mark 1]
write wrap        (iii) NVA_FC = GVA_MP − Depreciation − Net indirect taxes
(iii), (iv)       figures and reasons as lines, then each answer line   [mark 1 each]
```

**Q6, 6 marks.** A label opens each part. The bank's bracketed "other valid precautions" is not written. Text past 200 characters continues as lines.

```
write wrap        (i) Precautions in the expenditure method (any two)
point 1)          head: Expenditure on intermediate goods is not included   [mark 1½]
                  text: Only final expenditure (consumption, investment, government and net exports) is counted. … (double counting).
point 2)          head: Transfer payments are not included   [mark 1½]
                  text: Expenditure such as old-age pensions, … is not made in return for any good or service, so it is not part of national income.
write             (ii) Refuted
write wrap green  The statement is **refuted**: a higher GDP does not always mean more goods per person.   [mark 1]
point             head: Population growth
                  text: Per capita availability = GDP ÷ population. If population grows faster than GDP, each person gets fewer goods …
write wrap        Example: GDP rises by 5% but population rises by 7%, so GDP per head falls.   [mark 1]
point             head: Distribution of GDP
                  text: If the extra GDP goes mainly to a small rich section, most people do not get more goods.
write wrap        Also GDP ignores non-monetary exchanges … so it is not a perfect index of welfare.   [mark 1]
```

## 3. Screen rules

| Thing | Rule | How it is written |
|---|---|---|
| Rupees | ₹, a space, Indian commas. Never Rs., INR, "/-" | `₹ 1,20,000` |
| Unit | "crore" or "lakh" in full on every Given line and every result. Inside a figures line the numbers are bare. A table heading carries the unit; its cells are bare | `= 700 − 150 = ₹ 550 crore`; `Amount (in ₹ crore)` |
| Aggregates | MP and FC are subscripts; the full name at first use | `GDP_MP`, `NNP_FC`, `Net Value Added at Factor Cost (NVA_FC)` |
| Symbols, fractions | Δ for a change; a bar for autonomous consumption; a fraction always in braces (`auto_fractions` is off, so 58/1/1 stays as typed) | `C = \bar{C} + bY`, `MPC = {ΔC/ΔY}`, `K = {1/1 − MPC}`, `{Nominal GDP/Price Index} × 100` |
| Operators, per cent | −, ×, ÷ as characters, never a hyphen or x. No space before %. A ratio has no unit | `750 − 100 − 50`, `LRR = 10%`, `K = 5` |
| Formula and figures | Formula in words (or item numbers, as CBSE's scheme does): `write` with `wrap`. Figures: the next line, `indent`. At most two "=" on a line. A `heading` item names each step | `NDP_FC = (iv) − (iii) − (vii)`; `Step 1: GVA of firm Y` |
| Given and To find | A `given` block with only the items the working uses. An item not needed gets one red line | `Not needed: (vi) Consumption of fixed capital` |
| Statement, schedule | `table` with `hold` and `reveal`. A statement ends with a `"total": true` row. At most 5 columns (Y, C, S, APC, APS), then a second table | |
| "Distinguish" | `table`, `"kind": "compare"`; an example in the last row | `["Basis", "Revenue receipts", "Capital receipts"]` |
| Verdict | One green `write` line with its mark, before any reason | `The given statement is refuted.` |
| Heading of a point | `point.head`: the term or the precaution, about 48 characters, no full stop | `"head": "Transfer payments are not included"` |
| Quotes | The statement to judge keeps its double quotes on the card; its deciding word is a marked piece (see below). Case words go in `point.quote`. Data keep their units | `103 per 1 lakh births` |
| Names, spelling | People as printed; policies as NCERT writes them, with the year; British spelling | Shahid; Industrial Policy Resolution, 1956; Liberalisation |
| Answer line | "Answer:", the letter, the option's full text; green; `wrap` past 40 characters | `Answer: (C) ₹ 31,000` |

The deciding word of a quoted statement, on the question card: `"Higher GDP [[alw|always]] means …"`.

Limits of the board:
- A word formula passes one line: use `wrap`; never shorten "Intermediate Consumption" to IC. A point holds 200 characters: continue in `write wrap` lines; never cut the teachers' words to fit.
- A data table of eight items makes a tall card: read it in its own scene; Sir underlines each row as the formula uses it. A row cannot be crossed out yet.

## 4. Pattern by pattern

Shares are of 1,770 past-year questions (`data/pyq-bank/patterns.json`); all 16 patterns occur. A 1-mark lesson has one or two asks. `circuit` and `aim` never fit.

What to cut, in every pattern: the introduction and the conclusion; definitions of terms the question already uses; a second example or a second method; points beyond the number asked; the story retold.

**definition-or-statement: 21.8%** (3, 4 and 6 marks). `points`; `mcq` at 1 mark. Student: a `sort` of examples ("included", "not included") before the points are written; an `examine` on a copy with headings but no reasons. Trap: points of the wrong method; "not included" with no "because"; three points for "any two".

**direct-fact: 14.6%** (196 of 258 at 1 mark). `mcq`. Student: a `catch` on the deciding word of the stem ("under estimation", "gross"); for statements (i) to (iv), a `sort` into two bins; then the option. Trap: one statement that only sounds right (depreciation); in Section B, a year one step off.

**misconception-check: 11.1%** (146 of 197 at 1 mark). `assertion-reason`. Student: an `mcq` (true or false) on A, then on R with `bet`; the Link only when both are true. Trap: one word flipped (non-durable for durable); a true R about something else. "Statement 1 / Statement 2" items have no Link.

**conceptual-reasoning: 10.4%.** `points`, as a cause-and-effect chain. Student: an `order` ask on the links; an `mcq` for one link's direction. Trap: a link skipped (repo rate straight to Aggregate Demand); a direction reversed; stopping before the variable asked.

**multi-step-numerical: 8.8%** (90 of 155 in Chapter 1). `numerical`. Student: a `sort` of the data items (needed or not; firm X or firm Y) as the Given block is built; an `mcq` for the formula; `tiles` or `mcq` for the results, always the last. Trap: an item not needed; NFIA or net indirect taxes with the wrong sign; X's purchases from Y taken as Y's cost.

**formula-numerical: 6.4%** (70 of 114 in Chapter 3). `numerical`; `mcq` at 1 mark. Student: an `mcq` for the formula; an `estimate` before the multiplier; `tiles` for the value. Trap: MPC for MPS in K; "increase in income" read as the new income; × 100 forgotten in the deflator; ₹ on a ratio.

**identify-from-case: 5.9%** (Chapters 4, 2, 12). `case`; `mcq` at 1 mark. Student: a `catch` on the clue words; an `mcq` naming the concept, its neighbour among the options. Trap: the neighbour (revenue for capital receipt, repo for reverse repo, autonomous for accommodating); no reason from the case.

**situation-application: 5.5%** (Chapters 1, 5). `case`. Student: a `sort` of the items (included or not; factor or transfer income; credit or debit); a `two` ask on the story's two students. Trap: a reason with no verdict; the resale left out but the dealer's commission forgotten; a retired employee's pension called a transfer (an old-age pension is one).

**compare-or-differentiate: 4.6%.** `table`, kind compare. A `sort` of statements into the two columns. Trap: no Basis column; a basis filled on one side; no example when asked.

**graph-or-data-interpretation: 4.0%** (25 of 71 in Chapter 13). `case`. A `catch` on the figure in the table, or a `pick` on the curve. Trap: no figures quoted; an HDI rank read as "bigger is better"; the consumption curve's slope not named as MPC.

**opinion-or-evaluation: 2.8%** (Chapters 7 to 10). `points`. A `catch` on the absolute word ("always"), then the verdict (`mcq` with `bet`); a `sort` for "for and against". Trap: no verdict line; one side only.

**what-if-prediction: 1.2%** (Chapter 2). `points`. The direction first (`mcq`: rises, falls, no change), then an `order` ask on the chain. Trap: RBI's lending to banks mixed up with banks' lending to the public.

**source-analysis: 1.2%** (17 of 21 at 6 marks). `case`, part by part; one `catch` on the passage per part. Trap: the passage copied with no textbook idea; a 1-mark part answered at length.

**procedure-or-format: 1.1%** (Chapters 2, 3). `table`: three rounds of deposit creation or of the multiplier, a "…" row, a total row, then the formula line. `tiles` for the next round's figure. Trap: total credit given for total deposits.

**standard-derivation-or-proof: 0.5%** (Chapter 3). `derivation`: S = −\bar{C} + (1 − b)Y from Y = C + S; S = I from AD = AS. An `order` ask on the steps. Trap: the minus sign on \bar{C}.

**standard-diagram: 0.1%.** `diagram`. A `pick` on the gap. Trap: unnamed axes; the gap drawn along the X-axis, not as the vertical distance at full employment output.

## 5. Chapter by chapter

In brackets: past-year questions in `data/pyq-bank`, which uses NCERT's names for Chapter 1 (National Income Accounting) and Chapter 5 (Open Economy Macroeconomics).

| Chapter | Ideas asked | Usual trap | The board needs | Hook |
|---|---|---|---|---|
| 1. National Income and Related Aggregates (297) | Three methods and their precautions; GDP_MP to NNP_FC; real and nominal GDP | An item not needed; NFIA or net indirect taxes with the wrong sign; double counting | Given, formula, figures; value-added table | Three producers sell ₹ 2,50,000; the town made ₹ 1,20,000 |
| 2. Money and Banking (173) | Money supply; credit creation; repo, reverse repo, CRR, SLR | Total deposits for total credit; repo for reverse repo | Rounds table with a total; ordered chain | A ₹ 10,000 deposit becomes ₹ 1,00,000 of money |
| 3. Determination of Income and Employment (326) | C and S functions; equilibrium; multiplier; excess and deficient demand | MPC for APC; K = {1/MPC}; ΔY read as Y | Equation solved line by line; schedule; 45° line figure | ₹ 100 crore invested, ₹ 500 crore of income |
| 4. Government Budget and the Economy (121) | Revenue and capital receipts; revenue, fiscal, primary deficit | Borrowing or disinvestment called a revenue receipt | `sort` into revenue and capital; compare table | The government sells its shares: income? |
| 5. Balance of Payments (137) | Current and capital account; autonomous and accommodating items; exchange rate systems | Balance of trade for current account; devaluation (government) for depreciation (market) | `sort` by account and side; foreign exchange figure | The rupee slips from 80 to 85 a dollar: who gains? |
| 6. Indian Economy on the Eve of Independence (61) | Zamindari; decline of handicrafts; export surplus; demography | Export surplus read as a gain; 1881 (first census) for 1921 (great divide) | Points: term, then fact; timeline | India sold more than it bought, and stayed poor |
| 7. Indian Economy 1950-1990 (92) | Plan goals; Green Revolution; subsidies; import substitution | Goals mixed up; one side of the subsidy debate | For-and-against table | Why shield Indian firms for forty years? |
| 8. Liberalisation, Privatisation and Globalisation: An Appraisal (72) | The 1991 crisis; reforms by sector; disinvestment; outsourcing; WTO | A measure under the wrong head | `sort` under L, P and G | In 1991 the reserves covered two weeks of imports |
| 9. Human Capital Formation in India (75) | Sources; human and physical capital; human development | Human capital (a means) for human development (an end) | Compare table | A worker's training: expense or investment? |
| 10. Rural Development (98) | Credit and NABARD; marketing; diversification; organic farming | Institutional and non-institutional sources mixed | Points; `sort` of sources | The bank is cheaper, yet the farmer goes to the moneylender |
| 11. Employment: Growth, Informalisation and Other Issues (95) | Worker-population ratio; labour force and workforce; jobless growth | Labour force for workforce; informalisation for casualisation | Ratio formula; data table; bar chart | GDP grew fast, jobs did not |
| 12. Environment and Sustainable Development (80) | Functions of the environment; absorptive capacity; strategies | Ozone depletion for global warming; a strategy with no "how" | Points with the passage's words | City buses move to CNG: which strategy? |
| 13. Comparative Development Experiences of India and its Neighbours (143) | Strategies of India, China, Pakistan; development indicators | Great Leap Forward for the Cultural Revolution; figures not quoted | Data table on the card; points with figures | China reformed in 1978, India in 1991 |

In Section B, take figures and years from the question's data or NCERT, never from memory.

## 6. Figures

Most lessons need no figure: the data table and the working are the picture. Every figure is an SVG computed in Python (`pipeline/rules/figure-guide.md`) from the question's own numbers.

| Figure | When | How it is made |
|---|---|---|
| Flow between producers | Value added (bank Q4, Q5) | Up to three boxes in a row; computed arrows with ₹ on each; one part per box and arrow |
| Circular flow, two sectors | Chapter 1 | Two boxes, four computed arcs: real flows above, money flows below |
| Consumption and saving functions | Chapter 3 | Lines from \bar{C} and b; the 45° line; the break-even point computed and checked against the copy |
| AD and AS; S and I | Chapter 3 | Straight lines; the script asserts the crossing equals the copy's equilibrium; a shifted AD as a `swap` or `slider` state |
| Inflationary or deflationary gap | Chapter 3 | Two AD lines; a vertical brace between them at full employment output |
| Demand and supply of foreign exchange | Chapter 5 | A falling D, a rising S; axes "Exchange rate (₹ per $)" and "Quantity of US $"; a shifted curve as a second state |
| Bar chart of the question's data; timeline | Chapters 11, 13; 6 to 8 | Heights and positions computed to scale; six bars at most |

Every script checks: labels inside the 400-wide canvas with 8 px margin, text 15 px or more, height 150 to 240, both axes named.

What cannot be drawn well yet:
- A picture the paper prints (a cartoon, a news clip): describe it in words on the question card.
- A circular flow with three or four sectors: too many arrows at 15 px. Use two sectors.
- Two aligned panels (saving curve under consumption curve): draw both lines on one pair of axes.
- A curve the student drags: use a `slider` over three to five drawn states.

## 7. Reviewer's list

1. Figures go in before the formula is written in words, or a step is skipped.
2. A result without ₹ or the table's unit; a unit on a ratio; crore where the table says lakh.
3. GDP_MP, NNP_FC or NVA_FC without the subscript, or the wrong aggregate answered (domestic for national, market price for factor cost).
4. Net indirect taxes, depreciation or NFIA with the wrong sign; an item not needed used in the working.
5. A numerical without Given and To find, or a Given block that copies the whole table.
6. "Defend or refute" or "do you agree" with no verdict on the first line.
7. A chain with a missing link or a wrong direction, or one that stops before the variable asked.
8. More points than asked; a precaution with no reason; a point with no heading.
9. An Assertion and Reason copy with a Link step when A or R is false; an answer line with only the letter.
10. A statement with no total row; a schedule where C + S is not Y or APC + APS is not 1.
11. A comparison in paragraphs, or without the example asked for; a lesson that teaches the whole chapter.
12. A data answer that quotes no figure; a year, name or number from memory in Section B.
13. A name, figure or word of the story changed, or the bank's answer reworded to fit a line.
14. A figure whose crossing point or labels do not match the copy.

## From the teachers' review (21 December 2026)

Subject teachers reviewed the first lessons. Their comments are rules now: `pipeline/rules/teacher-review.md` (rules version 2), with the full analysis in `docs/teacher-review-2026-12.md`. Every new lesson declares `"rules": 2`.

For every subject:
- **Length follows the marks.** 1 mark: at most 75 s of voice and 1 or 2 asks. 6 marks: at most 300 s and 4 or 5 asks. The first ask comes within 20 s.
- **Every ask earns a mark** or is the trap of the question. No warm-up asks. At most one ask in three is choose-one.
- **Short feedback.** After a right answer: one word and the reason, 6 s at most. After a wrong answer: one nudge of 7 s at most that points to a place on the board.
- **Everything Sir works out is written.** Each part ends with its exam answer in points, with the marks.
- **The paper's own options and letters** when a part is an MCQ. Sir names an option by its words and its letter.
- **Class 12 register.** The student is 17, a few weeks from the board exam. No childish stories; the book's term first, in the book's words.
- **A clean screen:** the figure, the lines being written, one card.

What the Economics teacher said, and what it means here:
- "Q3: fine (tap on figure: confusion)." A tap on the question's words or on a figure needs a prompt that names exactly what to tap; drop it if it earns no mark.
- Q1 and Q3 were judged fine: keep the way a formula is written before the numbers and each line of the working carries its mark.
- "Q2: lag while playing." Keep pages light (few, simple figures) and check every clip for a wrong cut; the slow-phone check runs before sharing.
