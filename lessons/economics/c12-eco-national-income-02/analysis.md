# Analysis: c12-eco-national-income-02

Economics, Class 12 · Chapter 1, National Income and Related Aggregates · Numerical with a data table · 4 marks · teachers' bank Q4 (pages 2 and 3)

**Status: clear to plan.** The question is not ambiguous, not wrong and inside the syllabus (value added method). The teachers' model answer has **no error**: all four results were recomputed (part 9) and are right, the marks add up to 4, and the two formulas agree with NCERT. The copy below is the teachers' answer, word for word, in their order.

Seven things to know first (none is an error, nothing is changed):

1. **The source.** `question.json` says "Competency-based question · teachers' bank". The bank's page (p002.png, read) prints above the question "PYQ: CBSE 2026, set 58/1/1 Q13(A)", and the picks file keeps it as `bank_tag`. `data/pyq-bank/out/economics.json` holds the same question with the same five figures as `economics-ch01-q183` (2026, Set 58/1/1, the first choice of an either/or question), with the answers ₹ 600 crore and ₹ 700 crore. The lesson shows only what `question.json` says unless intake is changed; nothing here is invented.
2. **The marks.** The bank gives 1 mark to each of the four results. The scheme in the past-year bank gives ½ a line and uses another route: one long formula for each firm (Domestic Sales of Y = GVA of Y + (iv); Domestic Sales of X = GVA of X − (iii) − (v) + (ii)). Both routes give the same two answers (part 9). The board follows the teachers' bank: their steps, their marks (guide, section 2).
3. **Firm Y's last step rests on something the table does not say.** The table gives no exports and no change in stock for firm Y. The teachers write it as a sentence ("Firm Y has no exports and no change in stock, so all its output is sold at home.") and the scheme in the past-year bank reaches the same ₹ 700 crore. An item the table does not give is taken as nil. The sentence carries no mark but the last mark cannot be explained without it: it stays on the board, in full.
4. **Two names for one thing.** The table says "Additions to Stock of firm X"; the teachers' formula says "Change in Stock". They are the same ₹ 50 crore (closing stock − opening stock). The board keeps both as printed; Sir joins them in one spoken sentence, or the student will look for a sixth item.
5. **One label is left off the board.** The bank opens the solution with the bold label "Formulas used". The guide's layout for this question (section 2, Q4) writes the two formulas straight after the Given block, with no label. That label is the only text of the model answer not on the board. If the planner wants it, it is a `heading` with exactly those two words.
6. **Every item is used.** All five rows of the table go into the working, so there is no red "Not needed" line. (The other two sets of the same paper add "(vi) Consumption of fixed capital" as an item not needed; this set does not.) The "needed or not" sort does not fit here; the "firm X or firm Y" sort does.
7. **It is a long copy for 4 marks.** 1 Given block, 3 headings and 12 written lines, 152 words in all; `exam-first.md` allows 8 to 12 lines. Not a word of the teachers' answer may be cut to fit. This is the hard part named in `question.json` → `challenge`.

## 1. Pattern and format

- **Pattern: `multi-step-numerical`** (group: Application). Four linked steps, each with its own decision: whose cost is each purchase; the formula turned round to give output; what comes off output to give domestic sales; what to do for the firm whose row is missing. `question.json` and the past-year bank both mark it so. In Economics it is 8.8% of the past-year questions, 90 of 155 of them in this chapter (guide, section 4).
- **Format: `numerical`** (guide, section 2, row "Numerical with a data table (Q4)"; `formats.md`). The copy is Given and To find → the two formulas in words → three headed steps, each a formula line and a figures line → the answer with ₹ and crore. Marks sit on the four result lines.
- **What makes it competency-based.** The concept is the value added method for one firm: GVA = Value of Output − Intermediate Consumption, and Value of Output = Sales + Change in Stock, where sales are domestic sales plus exports. The textbook question gives one firm's sales, stock and purchases and asks for its value added. Here it is run the other way and across two firms:
  - Firm X's output is **not given**. The only bridge to it is the phrase "equal values of Gross Value Added (GVA)": go forward for Y (output to GVA), carry the GVA across, go backward for X (GVA to output to domestic sales).
  - The firms buy from each other, so each purchase row is one firm's intermediate consumption and the other firm's sale. The student must sort the five rows by firm before any formula works.
  - Firm Y has no row for exports or stock, and the student must still answer for it.
  No line of the working is a memorised line; each one is a decision about this table.
- **Length:** 4 marks, so 200 to 320 s on the main path and 3 to 4 asks (`pipeline/shared/subjects.py` → `LENGTH`; the Economics profile changes only the 1-mark row).

## 2. Answer

**Domestic sales of firm X = ₹ 600 crore. Domestic sales of firm Y = ₹ 700 crore.**

On the way: GVA of Y = ₹ 550 crore = GVA of X; Output of X = ₹ 750 crore.

## 3. The copy, line by line

The teachers' model answer, in their order and their words, laid out as the guide lays it out (section 2, Q4). The bank types an en dash for minus; the board writes −. A bank line with three or four "=" is split into a formula line and an indented figures line, or into two lines, with no word changed. Checked in part 9: the board lines read together give back the model answer exactly, apart from the label "Formulas used".

| # | Block | Text on the board | Mark |
|---|---|---|---|
| 1 | `given` | given: Output of Y = ₹ 700 crore · X buys from Y = ₹ 200 crore · Exports of X = ₹ 100 crore · Y buys from X = ₹ 150 crore · Addition to stock of X = ₹ 50 crore · GVA of X = GVA of Y | none |
|   |         | asked: Domestic sales of X · Domestic sales of Y | |
| 2 | `write`, wrap | GVA = Value of Output − Intermediate Consumption | none |
| 3 | `write`, wrap | Value of Output = Domestic Sales + Exports + Change in Stock | none |
| 4 | `heading` | Step 1: GVA of firm Y | |
| 5 | `write`, wrap | Intermediate consumption of Y = purchases from X = ₹ 150 crore | none |
| 6 | `write` | GVA of Y = 700 − 150 = **₹ 550 crore** | **1** |
| 7 | `heading` | Step 2: Output of firm X | |
| 8 | `write`, wrap | GVA of X = GVA of Y = ₹ 550 crore (given equal). | none |
| 9 | `write`, wrap | Intermediate consumption of X = purchases from Y = ₹ 200 crore | none |
| 10 | `write`, wrap | Output of X = GVA + Intermediate consumption | none |
| 11 | `write`, indent | = 550 + 200 = **₹ 750 crore** | **1** |
| 12 | `heading` | Step 3: Domestic sales | |
| 13 | `write`, wrap | Domestic sales of X = Output − Exports − Change in stock | none |
| 14 | `write`, indent | = 750 − 100 − 50 = **₹ 600 crore** | **1** |
| 15 | `write`, wrap | Firm Y has no exports and no change in stock, so all its output is sold at home. | none |
| 16 | `write`, wrap, green | Domestic sales of Y = Output of Y = **₹ 700 crore** | **1** |

Marks: 1 + 1 + 1 + 1 = **4**, the question's marks, on lines 6, 11, 14 and 16, where the bank prints its four [1].

How the bank's marks sit beside the scheme in the past-year bank (for the examiner; the board uses the left column):

| The result | Teachers' bank | Scheme in `economics-ch01-q183` |
|---|---|---|
| GVA of Y = ₹ 550 crore | 1 | ½ formula + ½ figures |
| Output of X = ₹ 750 crore | 1 | not written as a step (it is inside the formula for X) |
| Domestic sales of X = ₹ 600 crore | 1 | 1 formula + ½ figures + ½ answer |
| Domestic sales of Y = ₹ 700 crore | 1 | ½ formula + ½ figures |

Notes for the writer:

- **Lengths** (part 9). The three plain marked lines are 34, 25 and 30 characters (limit 40). The wrapped lines are 44 to 80 characters (limit 110). No line has more than two "=". The Given items are 19 to 35 characters.
- **The Given block.** The wording of the first two items and the last is the guide's ("Output of Y = ₹ 700 crore", "X buys from Y = ₹ 200 crore", "GVA of X = GVA of Y"); the other three follow the same shape. Each value carries ₹ and crore. The items are in the table's order, (i) to (v), then the condition from the question's sentence. "X buys from Y" does not yet say whose cost it is: that is left for the ask (part 7).
- **Capitals as the bank types them.** "Intermediate Consumption", "Change in Stock" and "Domestic Sales" have capitals in the two formula lines and small letters in the steps. Keep both as typed.
- **Never shortened.** "Intermediate consumption" is never IC, "Gross Value Added" is GVA only because the question itself prints "(GVA)". No subscript: the question says GVA with no MP or FC, and the board does not add one.
- **Unit.** The table's heading is "Amount (in ₹ crore)": every result is "₹ … crore", bold, as the bank prints it; inside a figures line the numbers are bare (guide, section 3).
- **"(given equal)"** on line 8 is the teachers' own bracket. It is the reason for the line; it stays.
- **Line 16 is the final answer line** (green). Line 14 is an answer of the question as well: the question asks for "both the firms". Both ₹ 600 crore and ₹ 700 crore must be on the board, bold, when the lesson ends.
- **Speech.** Sir says the formula in words, puts the figures in, and ends with the unit: "saat sau minus dedh sau, paanch sau pachaas crore rupaye". He says "minus", "plus", "equal", "output", "exports", "stock"; never a figure without "crore".
- **Time.** 152 words are written in at most 320 s, with 3 to 4 asks inside. Lines 5, 8 and 9 are the ones Sir can write quickly while saying one sentence each; lines 2, 3, 10 and 13 are the formula lines and need their one sentence of "why".

## 4. Concepts

Two ideas, both from NCERT Introductory Macroeconomics (Class 12), Chapter 2 "National Income Accounting", section 2.2.1 "The Product or Value Added Method" (Reprint 2026-27; the CBSE unit is named "National Income and Related Aggregates"):

1. **Value added of a firm.** What a firm adds is the value of what it produces less the value of what it bought from other firms and used up: GVA = Value of Output − Intermediate Consumption. "Gross" because depreciation is not taken off. Turned round: Value of Output = GVA + Intermediate Consumption. One firm's purchase from another firm is the buyer's intermediate consumption.
2. **Output and sales are not the same.** What a firm produces in a year is either sold or added to its stock: Value of Output = Sales + Change in Stock. Sales are to buyers at home and to buyers abroad: Sales = Domestic Sales + Exports. So Domestic Sales = Value of Output − Exports − Change in Stock.

The bridge between the firms is given in the question: GVA of X = GVA of Y.

What the student must already know: what a firm's "purchases" from another firm are; that a positive addition to stock means goods made this year and not sold this year; how to move a term across "=" (GVA = Output − IC gives Output = GVA + IC); that an amount in this table is in ₹ crore.

Two checks Sir can say in one breath (not for the board, both verified in part 9):
- X buys ₹ 50 crore more than Y buys (200 against 150). With equal GVA, X must produce ₹ 50 crore more than Y: 750 against 700.
- 600 + 100 + 50 = 750: domestic sales, exports and the addition to stock give back X's output.

Cut (the question does not ask for them): depreciation and Net Value Added; market price and factor cost; the GDP of this economy (it is ₹ 1,100 crore, but nobody asked); double counting as a topic; the income and expenditure methods; the circular flow; why stock is investment.

## 5. The trap

Five places, each in the question's own words:

- **"Purchases by firm X from firm Y"** (200) and **"Purchases by firm Y from firm X"** (150). The two rows differ only in the order of two letters. The first is X's cost, the second is Y's cost. Step 1 is about firm Y and must use row (iv), 150, although row (ii) stands nearer to row (i) in the table and also has "firm Y" in it. This is the trap the guide names for the pattern: "X's purchases from Y taken as Y's cost". One slip here makes three of the four results wrong.
- **"with equal values of Gross Value Added (GVA)"**. It reads like a passing remark in the first sentence, but it is the only way to firm X's output: "Value of Output" is given for firm Y alone. A student who misses it says firm X cannot be done. A student who half reads it takes equal **output**.
- **"Domestic Sales"**. Not Value of Output, not sales. Exports must come off, and so must the addition to stock.
- **"Additions to Stock of firm X"**. An addition, yet it is **subtracted**: these goods were produced but not sold. Students add it because the word says "addition" and because the formula they remember (Output = Sales + Change in Stock) has a plus.
- **"of both the firms (X and Y)"**. Two answers. Firm Y has no row for exports or stock, so its answer needs a sentence, not a calculation; many students stop after firm X.

There is no item to leave out and no trick in the unit: every row is in ₹ crore.

## 6. Real mistakes

Every figure below was computed in part 9.

| # | What the student does | What it produces |
|---|---|---|
| 1 | **Swaps the purchases.** Takes "Purchases by firm X from firm Y" (200) as firm Y's intermediate consumption, and then 150 as firm X's. | GVA of Y = 700 − 200 = **₹ 500 crore**; Output of X = 500 + 150 = **₹ 650 crore**; Domestic sales of X = 650 − 100 − 50 = **₹ 500 crore**. Firm Y still comes to ₹ 700 crore. 3 of 4 marks at risk. |
| 2 | **Does not turn the formula round at Step 2.** (a) Writes Output of X = GVA − Intermediate consumption. (b) Takes output as the GVA itself. (c) Reads "equal GVA" as equal output. | (a) Output of X = 550 − 200 = **₹ 350 crore**, Domestic sales of X = **₹ 200 crore**. (b) Output of X = **₹ 550 crore**, Domestic sales of X = **₹ 400 crore**. (c) Output of X = **₹ 700 crore**, Domestic sales of X = **₹ 550 crore**. |
| 3 | **Adds the addition to stock**, or leaves it out. "Addition hai, to plus." | 750 − 100 + 50 = **₹ 700 crore**; or 750 − 100 = **₹ 650 crore**. |
| 4 | **Stops at output**, or forgets the word "Domestic". Takes all output as sold at home, or takes off only the stock. | Domestic sales of X = **₹ 750 crore**; or 750 − 50 = **₹ 700 crore**. |
| 5 | **Goes wrong on firm Y.** (a) Gives the GVA as the sales. (b) Takes off what Y sold to X, thinking a sale to another firm is not a "domestic sale". (c) Writes "data not given" or leaves Y out. The same idea on firm X: takes off the ₹ 150 crore sold to Y. | (a) Domestic sales of Y = **₹ 550 crore**. (b) 700 − 200 = **₹ 500 crore**. (c) no answer, the last mark lost. On X: 600 − 150 = **₹ 450 crore**. |
| 6 | **Loses the line, not the sum.** Writes "= 600" with no ₹ and no crore, or "Rs. 600 cr"; puts figures in with no formula line; boxes only firm X's answer. | A right value with marks cut on the lines; one of the two answers missing. |

For the option writer:
- **The same number comes from different mistakes, and one wrong number is the other firm's right answer.** ₹ 700 crore is a wrong answer for X (mistakes 3 and 4) and the right answer for Y. ₹ 550 crore is the right GVA, a wrong answer for X (2c) and a wrong answer for Y (5a). ₹ 500 crore is the wrong GVA of Y (1), a wrong answer for X (1) and a wrong answer for Y (5b). So every prompt names the firm and the quantity in full ("Domestic sales of firm X"), and each wrong option's nudge speaks to the one slip that fits the step where the ask stands.
- **An option must be reachable from the board.** Once ₹ 750 crore is written, ₹ 500 crore (mistake 1) is no longer a believable answer for X's domestic sales; use 700, 650, 750 or 450 there. Mistake 1 belongs at Step 1 or before it.
- Facts behind the nudges: a purchase is the **buyer's** cost; "Domestic sales" are sales inside the country, to households and to other firms alike, so the ₹ 150 crore that Y buys is inside X's ₹ 600 crore and the ₹ 200 crore that X buys is inside Y's ₹ 700 crore (both fit, part 9); goods added to stock were produced, so they are in output, but they were not sold.

## 7. Where marks are won or lost

Four lines carry the marks: 6, 11, 14 and 16. `exam-first.md`: at least half of them, and always the final answer, are the student's. 4 marks allow 3 to 4 asks.

| Line | Decision | Ask? |
|---|---|---|
| 1 Given | which rows belong to firm X's working, which to firm Y's | **Yes: the sort.** It is the trap of the question (mistake 1) and it decides lines 5 and 9. |
| 2, 3 formulas | none: the question's standard formulas | No. Sir writes them, one sentence each. |
| 5, 6 Step 1, 1 mark | 150 or 200 as Y's intermediate consumption; then 700 − 150 | Settled by the sort. Routine after it: Sir writes it, or a quick `tiles` if the planner drops another ask. Wrong tiles: ₹ 500 crore (mistake 1), ₹ 850 crore (added), ₹ 700 crore (nothing taken off). |
| 8 | how do we get anything for X at all | A `catch` on the question card fits here: the phrase "equal values of Gross Value Added (GVA)". |
| 10, 11 Step 2, 1 mark | the formula turned round: plus, not minus | **Yes.** Mistake 2. `mcq` on the formula line, or `tiles` on the value: ₹ 750 crore; ₹ 350 crore (2a); ₹ 550 crore (2b); ₹ 700 crore (2c). |
| 13, 14 Step 3, 1 mark | what comes off output, and with which sign | **Yes: an answer of the question.** Mistakes 3 and 4. `tiles`: ₹ 600 crore; ₹ 700 crore (stock added); ₹ 650 crore (stock left out); ₹ 750 crore (nothing taken off). ₹ 450 crore (sale to Y taken off) is a fifth choice if one of these is dropped. |
| 15, 16 firm Y, 1 mark | no row for Y's exports or stock: what then | **Yes: the final line.** Mistake 5. `mcq`, with a bet if the planner wants: ₹ 700 crore; ₹ 550 crore (5a); ₹ 500 crore (5b); "Cannot be found: data not given" (5c). |

A set that fits the budget of 4: the **sort** at the Given block (the signature interaction), Step 2, Step 3 for firm X, the last line for firm Y. Then 3 of the 4 marked lines are the student's and Sir writes Step 1 in full. With 3 asks: sort, firm X's domestic sales, firm Y's domestic sales. The planner chooses the kinds against `lessons/VARIETY.md`; lessons 01 and 03 are in the same chapter.

The sort, checked:

| Card (the table's words) | Bin | Why |
|---|---|---|
| Value of Output of firm Y | Firm Y's working | Y's output |
| Purchases by firm X from firm Y | Firm X's working | X is the buyer: X's intermediate consumption |
| Exports by firm X | Firm X's working | a part of X's sales |
| Purchases by firm Y from firm X | Firm Y's working | Y is the buyer: Y's intermediate consumption |
| Additions to Stock of firm X | Firm X's working | a part of X's output that was not sold |

Three cards for X, two for Y. Only the two "Purchases" cards need thought; the planner may sort only those two into "Intermediate consumption of X" and "Intermediate consumption of Y". The rule Sir gives before the ask, on a different example (a mill that buys wheat from a farmer): a purchase is the buyer's cost. The ask must come **before** lines 5 and 9 are written, because those lines are its answer.

Other interactions that fit, if the sort is taken by a recent lesson:
- `examine`: a copy where the student has swapped the purchases (mistake 1: "GVA of Y = 700 − 200 = ₹ 500 crore"); find the wrong line.
- `two`: one student says "Y ka stock aur exports diye hi nahi, Y nahi nikal sakta", the other says "jo nahi diya woh nil hai, poora output ghar mein bika: ₹ 700 crore".
- `estimate`, before Step 2: X buys more than Y and adds the same value; is X's output more than, less than or equal to ₹ 700 crore? (More, by ₹ 50 crore.)

Never asked: the formula GVA = Value of Output − Intermediate Consumption once it is on the board; 700 − 150 as arithmetic after line 5 is written; what "crore" means; anything about depreciation or factor cost.

## 8. Figures and tables

- **The question's data table** is not a figure. It goes on the question card, in `question.table`, exactly as printed: cols "S. No." · "Items" · "Amount (in ₹ crore)"; five rows, (i) 700, (ii) 200, (iii) 100, (iv) 150, (v) 50. The heading carries the unit; the cells are bare. The item texts are 25, 31, 17, 31 and 28 characters and must not be shortened: the two 31-character rows are the trap. The screen reviewer should look at this card first at 360 × 640. With 42 words of question above it the card is tall, so the question is read in a scene of its own (guide, section 3, limits of the board).
- **Pieces to mark on the card** (`underline` for givens, `highlight` for what is asked, never `circle`):
  - `[[eq|equal values of Gross Value Added (GVA)]]`: the condition; underline at the read, and the right piece of a `catch` ask
  - `[[ask|Domestic Sales of both the firms (X and Y)]]`: what is asked; highlight
  - one key per row's item text, for example `[[r1|Value of Output of firm Y]]` to `[[r5|Additions to Stock of firm X]]`: Sir underlines each row as the working uses it, (i) and (iv) in Step 1, (ii) in Step 2, (iii) and (v) in Step 3. A row cannot be crossed out.
- **No table, statement or account on the board.** `answer_tables` is empty; the working is lines.
- **Figure: optional, not part of the copy, no mark.** The bank prints none. `figure_needs` and the guide (section 6, "Flow between producers") allow a small flow picture, and it helps exactly where the trap is, the direction of the two purchases. If the planner uses it:
  - an SVG computed in Python (`pipeline/rules/figure-guide.md`): 400 wide, 150 to 240 high (keep it near 150, the copy below is long), text 15 px or more, 8 px margin; one `data-p` part for each box and each arrow.
  - two boxes, "Firm X" and "Firm Y".
  - an arrow from X to Y, "₹ 150 crore": goods that Y buys from X. An arrow from Y to X, "₹ 200 crore": goods that X buys from Y. Each arrow runs from the seller to the buyer, the way the goods move. Draw goods only, never a second pair of arrows for money, and say the direction rule once in speech.
  - an arrow out of X, "Exports ₹ 100 crore"; a small stock box on X, "Stock + ₹ 50 crore".
  - on Y, "Output ₹ 700 crore" (given). On X, "Output ?".
  - every number on it at the start is a row of the table, nothing else.
- **What must not be visible, and until when:**

| Hidden | Until |
|---|---|
| the two purchase arrows of the figure, and lines 5 and 9 (whose intermediate consumption) | the sort is answered. If there is no sort, the arrows may appear as Sir reads rows (ii) and (iv). |
| ₹ 550 crore, anywhere | line 6 is written |
| lines 10 and 11, and "Output ₹ 750 crore" replacing "Output ?" on firm X in the figure | the Step 2 ask is answered |
| lines 13 and 14 (₹ 600 crore) | the Step 3 ask is answered |
| lines 15 and 16 (the sentence about firm Y and ₹ 700 crore as its domestic sales) | the last ask is answered. The sentence on line 15 gives the answer away, so it is written after the ask, as its reason. |

  The Given block never shows a computed value: only the five given amounts and "GVA of X = GVA of Y".

## 9. Checks

**Numbers.** Everything was recomputed in Python from the table in `question.json`: the teachers' route, the route of the scheme in the past-year bank, the wrong answers of part 6, the length of every board line, and that the board lines read together are the teachers' model answer. The script and its output follow.

```python
import json, re, sys
ROOT = '/Users/saumyaladdha/newFlow/physics'
q = json.load(open(f'{ROOT}/lessons/economics/c12-eco-national-income-02/question.json'))

# 1. the data, read from question.json (₹ crore)
rows = {r[0]: (r[1], int(r[2])) for r in q['question']['table']['rows']}
out_Y, X_from_Y, exp_X, Y_from_X, stock_X = (rows[k][1] for k in ('(i)', '(ii)', '(iii)', '(iv)', '(v)'))
print('data:', out_Y, X_from_Y, exp_X, Y_from_X, stock_X)

# 2. the teachers' route
ic_Y = Y_from_X;               gva_Y = out_Y - ic_Y
gva_X = gva_Y;  ic_X = X_from_Y; out_X = gva_X + ic_X
ds_X = out_X - exp_X - stock_X
ds_Y = out_Y - 0 - 0
print('IC of Y', ic_Y, '| GVA of Y', gva_Y, '| GVA of X', gva_X, '| IC of X', ic_X, '| Output of X', out_X)
print('Domestic sales of X', ds_X, '| Domestic sales of Y', ds_Y)
assert (gva_Y, out_X, ds_X, ds_Y) == (550, 750, 600, 700)

# 3. every figure printed in the model answer equals the recomputed one
model = ' '.join(l['line'] for l in q['model_answer']).replace('–', '−')
for want in ['= ₹ 150 crore', '700 − 150 = **₹ 550 crore**', '= ₹ 550 crore (given equal)', '= ₹ 200 crore',
             '550 + 200 = **₹ 750 crore**', '750 − 100 − 50 = **₹ 600 crore**', 'Output of Y = **₹ 700 crore**']:
    assert want in model, want
print('model answer figures: all 7 match')
marks = [float(l['mark']) for l in q['model_answer'] if l.get('mark')]
print('marks', marks, 'sum', sum(marks), 'question', q['marks']); assert sum(marks) == q['marks']

# 4. CBSE scheme's route (data/pyq-bank economics-ch01-q183): one formula per firm
assert gva_Y + Y_from_X == ds_Y == 700
assert gva_X - exp_X - stock_X + X_from_Y == ds_X == 600
print('CBSE route: Y =', gva_Y + Y_from_X, '| X =', gva_X - exp_X - stock_X + X_from_Y)

# 5. does the two-firm economy hold together?
assert out_X - ic_X == gva_X and ds_X + exp_X + stock_X == out_X
assert Y_from_X <= ds_X and X_from_Y <= ds_Y            # each firm's sale to the other fits inside its domestic sales
gdp_va = gva_X + gva_Y
final = (ds_X - Y_from_X) + exp_X + stock_X + (ds_Y - X_from_Y)   # final domestic sales + exports + addition to stock (no imports)
print('GDP by value added', gdp_va, '| by final expenditure', final); assert gdp_va == final == 1100
assert out_X - out_Y == ic_X - ic_Y == 50                 # equal GVA: the firm that buys ₹ 50 crore more must produce ₹ 50 crore more
print('Output of X − Output of Y =', out_X - out_Y, '= IC of X − IC of Y =', ic_X - ic_Y)

# 6. the wrong answers (for the options)
w = {}
w['M1 swap the purchases: GVA of Y'] = out_Y - X_from_Y
w['M1 ... Output of X'] = (out_Y - X_from_Y) + Y_from_X
w['M1 ... Domestic sales of X'] = (out_Y - X_from_Y) + Y_from_X - exp_X - stock_X
w['M2 addition to stock added: DS of X'] = out_X - exp_X + stock_X
w['M3a stock left out: DS of X'] = out_X - exp_X
w['M3b exports left out: DS of X'] = out_X - stock_X
w['M4 stops at output: DS of X'] = out_X
w['M5a output of X = GVA (IC not added back): Output of X'] = gva_X
w['M5a ... DS of X'] = gva_X - exp_X - stock_X
w['M5b output of X = GVA − IC: Output of X'] = gva_X - ic_X
w['M5b ... DS of X'] = gva_X - ic_X - exp_X - stock_X
w['M5c output of X = GVA + 150 (wrong purchase): Output of X'] = gva_X + Y_from_X
w['M5c ... DS of X'] = gva_X + Y_from_X - exp_X - stock_X
w['M6a equal GVA read as equal output: DS of X'] = out_Y - exp_X - stock_X
w['M7a DS of Y = GVA of Y'] = gva_Y
w['M7b DS of Y = output − sale to X'] = out_Y - X_from_Y
w['M7c DS of Y with X\'s exports and stock'] = out_Y - exp_X - stock_X
w['M8 DS of X less sale to Y'] = ds_X - Y_from_X
w['GVA of Y = 700 + 150'] = out_Y + Y_from_X
for k, v in w.items(): print(f'  {k}: {v}')

# 7. board lines of the copy: lengths against the limits (plain write 40 marked / 44; wrap 110; two "=" at most)
plain = lambda s: s.replace('**', '')
copy = [
 ('write wrap',   'GVA = Value of Output − Intermediate Consumption', ''),
 ('write wrap',   'Value of Output = Domestic Sales + Exports + Change in Stock', ''),
 ('heading',      'Step 1: GVA of firm Y', ''),
 ('write wrap',   'Intermediate consumption of Y = purchases from X = ₹ 150 crore', ''),
 ('write',        'GVA of Y = 700 − 150 = **₹ 550 crore**', '1'),
 ('heading',      'Step 2: Output of firm X', ''),
 ('write wrap',   'GVA of X = GVA of Y = ₹ 550 crore (given equal).', ''),
 ('write wrap',   'Intermediate consumption of X = purchases from Y = ₹ 200 crore', ''),
 ('write wrap',   'Output of X = GVA + Intermediate consumption', ''),
 ('write indent', '= 550 + 200 = **₹ 750 crore**', '1'),
 ('heading',      'Step 3: Domestic sales', ''),
 ('write wrap',   'Domestic sales of X = Output − Exports − Change in stock', ''),
 ('write indent', '= 750 − 100 − 50 = **₹ 600 crore**', '1'),
 ('write wrap',   'Firm Y has no exports and no change in stock, so all its output is sold at home.', ''),
 ('write wrap green', 'Domestic sales of Y = Output of Y = **₹ 700 crore**', '1'),
]
tot = 0
for kind, t, m in copy:
    n = len(plain(t)); lim = 110 if 'wrap' in kind else (40 if m else 44)
    ok = n <= lim and t.count('=') <= 2
    tot += float(m or 0)
    print(f'  {n:3d}/{lim:<3d} {"ok " if ok else "BAD"} {kind:17s} [{m or "-"}] {plain(t)}')
    assert ok
print('marks on the copy', tot); assert tot == q['marks']
print('write lines', sum(k.startswith('write') for k, _, _ in copy), '| headings', sum(k == 'heading' for k, _, _ in copy))

# 8. the copy gives back the teachers' model answer, word for word (their en dash written as the minus sign; "Formulas used" label left off)
norm = lambda s: re.sub(r'\s+', ' ', plain(s).replace('–', '−')).strip()
mine = norm(' '.join(t for _, t, _ in copy))
theirs = norm(' '.join(l['line'] for l in q['model_answer'] if l['line'] != '**Formulas used**'))
print('copy == model answer (minus the label "Formulas used"):', mine == theirs); assert mine == theirs

# 9. Given block and question card
given = ['Output of Y = ₹ 700 crore', 'X buys from Y = ₹ 200 crore', 'Exports of X = ₹ 100 crore', 'Y buys from X = ₹ 150 crore', 'Addition to stock of X = ₹ 50 crore', 'GVA of X = GVA of Y']
asked = ['Domestic sales of X', 'Domestic sales of Y']
for g in given + asked: print(f'  {len(g):3d} {g}')
for r in q['question']['table']['rows']: print(f'  card row {r[0]:6s} {len(r[1]):2d} chars: {r[1]}')
print('question text', len(q['question']['text']), 'characters;', len(q['question']['text'].split()), 'words')
words = sum(len(plain(t).split()) for k, t, _ in copy)
print('words on the copy', words)

# 10. the same question in the past-year bank
bank = json.load(open(f'{ROOT}/data/pyq-bank/out/economics.json'))['questions']
b = next(x for x in bank if x['id'] == 'economics-ch01-q183')
print('pyq-bank:', b['id'], b['year'], b['set'], b['marks'], 'marks,', b['nature'], '| cbq:', b['cbq'])
for want in ['700 − 150 = ₹ 550 crore', '550 + 150 = ₹ 700 crore', '550 − 100 − 50 + 200', '₹ 600 crore']:
    assert want in b['solution'], want
print('pyq-bank solution holds: 550, 700 and 600')

# 11. NCERT (leec102.pdf, Reprint 2026-27), phrases present
txt = re.sub(r'\s+', ' ', open(sys.argv[1]).read())      # sys.argv[1]: the text of leec102.pdf, taken out with PyMuPDF
for ph in ['the value added of a firm is, value of production of the firm – value of intermediate goods used by the firm',
           'Gross value of the output produced by the firm i (Qi) – Value of intermediate goods used by the firm (Zi)',
           'Value of sales by the firm (Vi) + Value of change in inventories (Ai) – Value of intermediate goods used by the firm (Zi)',
           'Change in inventories of a firm during a year ≡ Production of the firm during the year – Sale of the firm during the year',
           'the sales by the firm includes sales not only to domestic buyers but also to buyers abroad (the latter is termed as exports)',
           'Sum total of gross value added of all the firms in the economy']:
    print('  ', ph in txt, '|', ph[:70]); assert ph in txt
```

Output:

```
data: 700 200 100 150 50
IC of Y 150 | GVA of Y 550 | GVA of X 550 | IC of X 200 | Output of X 750
Domestic sales of X 600 | Domestic sales of Y 700
model answer figures: all 7 match
marks [1.0, 1.0, 1.0, 1.0] sum 4.0 question 4
CBSE route: Y = 700 | X = 600
GDP by value added 1100 | by final expenditure 1100
Output of X − Output of Y = 50 = IC of X − IC of Y = 50
  M1 swap the purchases: GVA of Y: 500
  M1 ... Output of X: 650
  M1 ... Domestic sales of X: 500
  M2 addition to stock added: DS of X: 700
  M3a stock left out: DS of X: 650
  M3b exports left out: DS of X: 700
  M4 stops at output: DS of X: 750
  M5a output of X = GVA (IC not added back): Output of X: 550
  M5a ... DS of X: 400
  M5b output of X = GVA − IC: Output of X: 350
  M5b ... DS of X: 200
  M5c output of X = GVA + 150 (wrong purchase): Output of X: 700
  M5c ... DS of X: 550
  M6a equal GVA read as equal output: DS of X: 550
  M7a DS of Y = GVA of Y: 550
  M7b DS of Y = output − sale to X: 500
  M7c DS of Y with X's exports and stock: 550
  M8 DS of X less sale to Y: 450
  GVA of Y = 700 + 150: 850
   48/110 ok  write wrap        [-] GVA = Value of Output − Intermediate Consumption
   60/110 ok  write wrap        [-] Value of Output = Domestic Sales + Exports + Change in Stock
   21/44  ok  heading           [-] Step 1: GVA of firm Y
   62/110 ok  write wrap        [-] Intermediate consumption of Y = purchases from X = ₹ 150 crore
   34/40  ok  write             [1] GVA of Y = 700 − 150 = ₹ 550 crore
   24/44  ok  heading           [-] Step 2: Output of firm X
   48/110 ok  write wrap        [-] GVA of X = GVA of Y = ₹ 550 crore (given equal).
   62/110 ok  write wrap        [-] Intermediate consumption of X = purchases from Y = ₹ 200 crore
   44/110 ok  write wrap        [-] Output of X = GVA + Intermediate consumption
   25/40  ok  write indent      [1] = 550 + 200 = ₹ 750 crore
   22/44  ok  heading           [-] Step 3: Domestic sales
   56/110 ok  write wrap        [-] Domestic sales of X = Output − Exports − Change in stock
   30/40  ok  write indent      [1] = 750 − 100 − 50 = ₹ 600 crore
   80/110 ok  write wrap        [-] Firm Y has no exports and no change in stock, so all its output is sold at home.
   47/110 ok  write wrap green  [1] Domestic sales of Y = Output of Y = ₹ 700 crore
marks on the copy 4.0
write lines 12 | headings 3
copy == model answer (minus the label "Formulas used"): True
   25 Output of Y = ₹ 700 crore
   27 X buys from Y = ₹ 200 crore
   26 Exports of X = ₹ 100 crore
   27 Y buys from X = ₹ 150 crore
   35 Addition to stock of X = ₹ 50 crore
   19 GVA of X = GVA of Y
   19 Domestic sales of X
   19 Domestic sales of Y
  card row (i)    25 chars: Value of Output of firm Y
  card row (ii)   31 chars: Purchases by firm X from firm Y
  card row (iii)  17 chars: Exports by firm X
  card row (iv)   31 chars: Purchases by firm Y from firm X
  card row (v)    28 chars: Additions to Stock of firm X
question text 220 characters; 42 words
words on the copy 152
pyq-bank: economics-ch01-q183 2026 Set 58/1/1, 4 marks, multi-step-numerical | cbq: yes
pyq-bank solution holds: 550, 700 and 600
   True | the value added of a firm is, value of production of the firm – value 
   True | Gross value of the output produced by the firm i (Qi) – Value of inter
   True | Value of sales by the firm (Vi) + Value of change in inventories (Ai) 
   True | Change in inventories of a firm during a year ≡ Production of the firm
   True | the sales by the firm includes sales not only to domestic buyers but a
   True | Sum total of gross value added of all the firms in the economy
```

What the output shows:
- The four results of the model answer are right: ₹ 550 crore, ₹ 750 crore, ₹ 600 crore, ₹ 700 crore. The intermediate figures ₹ 150 crore and ₹ 200 crore are the right rows.
- The other route (one formula per firm) gives the same ₹ 700 crore and ₹ 600 crore.
- The little economy holds together: the sum of the two GVAs (₹ 1,100 crore) equals final domestic sales plus exports plus the addition to stock (₹ 1,100 crore), and each firm's sale to the other is smaller than its domestic sales (150 within 600, 200 within 700). So "Domestic sales of Y = Output of Y" does not clash with any row.
- The copy carries 4 marks and gives back the model answer word for word.

**The bank's page.** `data/sme-cbq/pages/economics/p002.png` and `p003.png` were read: the question, the table, the four [1] marks and every line of the solution match `question.json`. The page prints "PYQ: CBSE 2026, set 58/1/1 Q13(A)" above the question (note 1 at the top).

**The past-year bank.** `data/pyq-bank/out/economics.json`, `economics-ch01-q183`: the same question and figures; its solution gives GVA of Y = 700 − 150 = ₹ 550 crore, Domestic Sales of Y = 550 + 150 = ₹ 700 crore, Domestic Sales of X = 550 − 100 − 50 + 200 = ₹ 600 crore (checked by the script). The sister questions `q184` (Set 58/1/2) and `q185` (Set 58/1/3) use the same method with other figures and add an item not needed, "Consumption of fixed capital".

**Facts, against NCERT.** `pipeline/tools/ncert.py` holds only Physics, Chemistry and Biology, so the official chapter was read from ncert.nic.in: NCERT *Introductory Macroeconomics*, Class 12, Chapter 2 "National Income Accounting" (file `leec102.pdf`, Reprint 2026-27, 27 pages; text taken out with PyMuPDF; page numbers are the printed ones). The script found each phrase in the text.

| Line of the copy | NCERT | Verdict |
|---|---|---|
| GVA = Value of Output − Intermediate Consumption | page 17: "the value added of a firm is, value of production of the firm – value of intermediate goods used by the firm"; page 20: "Gross value added of firm, i (GVAi) ≡ Gross value of the output produced by the firm i (Qi) – Value of intermediate goods used by the firm (Zi)" | agrees |
| Value of Output = Domestic Sales + Exports + Change in Stock | page 20, equation (2.1): "GVAi ≡ Value of sales by the firm (Vi) + Value of change in inventories (Ai) – Value of intermediate goods used by the firm (Zi)", from "Change in inventories of a firm during a year ≡ Production of the firm during the year – Sale of the firm during the year"; and "the sales by the firm includes sales not only to domestic buyers but also to buyers abroad (the latter is termed as exports)" | agrees: output = sales + change in stock, and sales = domestic sales + exports |
| Intermediate consumption of Y = purchases from X (and of X = purchases from Y) | page 17: "the raw materials that a firm buys from another firm which are completely used up in the process of production are called 'intermediate goods'" | agrees |
| Change in stock is subtracted from output to reach sales | page 19, NCERT's example: produced Rs 1,000, sold Rs 800, "This Rs 200 worth of goods is the change in inventories" | agrees |

NCERT says "inventories" and "intermediate goods"; CBSE's papers and the teachers' bank say "stock" and "intermediate consumption". The board keeps the question's and the bank's words.

**The model answer, line by line.**

| Model answer line | Checked how | Verdict |
|---|---|---|
| the two formulas | NCERT, above | right |
| Intermediate consumption of Y = purchases from X = ₹ 150 crore | row (iv) of the table: Y is the buyer | right |
| GVA of Y = 700 − 150 = ₹ 550 crore [1] | Python; past-year bank | right |
| GVA of X = GVA of Y = ₹ 550 crore (given equal) | the question: "equal values of Gross Value Added (GVA)" | right |
| Intermediate consumption of X = purchases from Y = ₹ 200 crore | row (ii) of the table: X is the buyer | right |
| Output of X = GVA + Intermediate consumption = 550 + 200 = ₹ 750 crore [1] | Python; the first formula turned round | right |
| Domestic sales of X = Output − Exports − Change in stock = 750 − 100 − 50 = ₹ 600 crore [1] | Python; the second formula turned round; past-year bank | right |
| Firm Y has no exports and no change in stock, so all its output is sold at home. | the table has no such row for Y; the past-year bank's scheme gives the same result | right, as an assumption stated in words |
| Domestic sales of Y = Output of Y = ₹ 700 crore [1] | Python; past-year bank | right |

## 10. Words a student may not know

| Word | For the word card |
|---|---|
| hypothetical economy | an imagined, very small economy made up for the question; here it has only two firms |
| firm | a business that produces goods or services to sell |
| Value of Output | the value of everything a firm produces in the year, whether sold or not: sales + change in stock |
| Purchases (by one firm from another) | goods and services a firm buys from another firm and uses up in production |
| Intermediate Consumption | the value of those purchases used up in the year; it is the buyer's cost |
| Gross Value Added (GVA) | what the firm itself adds: Value of Output − Intermediate Consumption; "gross" because depreciation is not taken off |
| Domestic Sales | goods sold to buyers inside the country, households and other firms alike |
| Exports | goods sold to buyers abroad |
| Additions to Stock (Change in Stock) | closing stock − opening stock: goods produced this year and not sold this year |
| estimate | here simply "calculate" |
| ₹ crore | the unit of every amount in the table; 1 crore = 1,00,00,000 |
