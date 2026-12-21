# Analysis: c12-eco-national-income-03

Economics, Class 12, Chapter 1 (National Income and Related Aggregates). Teachers' bank Q6, long answer in two parts, 6 marks (3 + 3).

**Status of the teachers' answer: no error found.** Every sentence agrees with NCERT (Introductory Macroeconomics, Chapter 2 "National Income Accounting", Reprint 2026-27) and with the teachers' own past-year solution to the same question. The one example with numbers is right: GDP up 5% and population up 7% gives GDP per head down by 1.87%. The marks (1½ + 1½ + 1 + 1 + 1) add up to 6, and to 3 in each part. The copy below is the teachers' answer word for word.

The question is clear, correct and inside the syllabus. Nothing stops this lesson.

Five notes for the planner (none is an error):
1. **"Population growth" is not one of NCERT's three reasons** (NCERT section 2.5 gives distribution of GDP, non-monetary exchanges and externalities). It is still the right first reason here: the quoted statement itself says "per capita availability", and the teachers' past-year solution to the 2019 form of this statement gives "Growth of population" as reason 1. Keep it, in the bank's order.
2. **"GDP" in "per capita availability = GDP ÷ population" means real GDP** (NCERT: "to account for price changes, we may take the value of real GDP instead of nominal GDP"). The board keeps the bank's words. Because of this, "GDP rose only because prices rose" is a valid reason too and must never be a wrong option (see the caution in section 6).
3. **The label "(ii) Refuted" gives the verdict away.** The bank prints it above the verdict line. On the board it must appear only when the verdict ask is answered, never before.
4. **Two lengths to watch** (section 9): the heading "Expenditure on intermediate goods is not included" is 49 characters (the schema says 48; `validate.py` warns only past 56), and the bank's last point is 216 characters, so it is one point and two lines.
5. **Source.** The raw bank file prints above this question "PYQ: CBSE 2025, set 58/1/1 Q17(a)", and the past-year bank holds the same question under 2025, Set 58/1/1 (`economics-ch01-q225`). `question.json` gives the source as "Competency-based question · teachers' bank". The lesson should show the source as `question.json` gives it.

---

## 1. Pattern and format

- **Pattern: `opinion-or-evaluation`** (Evaluation group), as `question.json` names it. Part (ii) decides the shape of the lesson: a quoted statement, the words "Defend or refute", and a verdict line that earns a mark by itself. Part (i) alone is `definition-or-statement` ("Explain any two precautions"): recall in headed points. The past-year bank marks this question the other way round (`definition-or-statement` first, `opinion-or-evaluation` second); both parts take the same format, so the copy is the same either way.
- **Format: `points`.** Guide, section 2, row "Long answer, two parts (Q6)": (i) a label and two headed points; (ii) a label, the verdict on one green line, two headed reasons. No `given` block (there is no data and no working). No introduction and no conclusion: CBSE gives them no marks.
- **Is it competency-based?**
  - Part (i): no. It is the textbook list of precautions; the past-year bank marks the question `cbq: no`, skill "understand".
  - Part (ii): yes, as an Evaluation question. The concept to use: per capita availability = GDP ÷ population, and the limits of GDP as an index of welfare (how GDP is distributed; what GDP leaves out). The unfamiliar situation: a confident claim with the absolute word "always" that the student must judge and then break with one counter-case. The 2019 form of the same statement is marked `cbq: yes` in the past-year bank ("reject the tempting idea").
  - What the lesson can make the student do, not recall: sort real spending items into counted and not counted (the precaution used, not recited); spot "always"; give the verdict; work the 5% against 7% case.
- **Why it is hard to show** (from `question.json`): about 170 words of writing, no figure and no working; two parts with their own labels and marks must stay apart on one board; the marks are uneven (1½ + 1½ + 1 + 1 + 1); the verdict must stand alone before any reason.

## 2. Answer

- **(i)** Two precautions of the expenditure method, each with its reason (1½ + 1½):
  1. **Expenditure on intermediate goods is not included**: only final expenditure is counted, or the value of raw materials is counted twice (double counting).
  2. **Transfer payments are not included**: old-age pensions, scholarships and unemployment allowances are not paid in return for any good or service.
- **(ii)** **The statement is refuted**: a higher GDP does not always mean more goods per person (1). Two reasons (1 + 1):
  - **Population growth**: per capita availability = GDP ÷ population; if population grows faster than GDP, each person gets fewer goods. Example: GDP up 5%, population up 7%, so GDP per head falls.
  - **Distribution of GDP**: the extra GDP may go mainly to a small rich section; GDP also ignores non-monetary exchanges and harmful externalities such as pollution, so it is not a perfect index of welfare.

## 3. The copy, line by line

The teachers' answer, in their order and their words, laid out as the guide's section 2 shows for Q6. Ten board items.

```
write wrap         (i) Precautions in the expenditure method (any two)

point 1)           head: Expenditure on intermediate goods is not included   [mark 1½]
                   text: Only final expenditure (consumption, investment, government and net exports) is counted. Adding spending on raw materials would count their value twice (double counting).

point 2)           head: Transfer payments are not included   [mark 1½]
                   text: Expenditure such as old-age pensions, scholarships and unemployment allowances is not made in return for any good or service, so it is not part of national income.

write              (ii) Refuted

write wrap green   The statement is **refuted**: a higher GDP does not always mean more goods per person.   [mark 1]

point              head: Population growth
                   text: Per capita availability = GDP ÷ population. If population grows faster than GDP, each person gets fewer goods even though GDP has risen.
write wrap         Example: GDP rises by 5% but population rises by 7%, so GDP per head falls.   [mark 1]

point              head: Distribution of GDP
                   text: If the extra GDP goes mainly to a small rich section, most people do not get more goods.
write wrap         Also GDP ignores non-monetary exchanges and harmful externalities (such as pollution),
write wrap indent  so it is not a perfect index of welfare.   [mark 1]
```

| Block | Mark |
|---|---|
| (i) Point 1), intermediate goods | 1½ |
| (i) Point 2), transfer payments | 1½ |
| **Part (i)** | **3** |
| (ii) The verdict line | 1 |
| (ii) Population growth, mark on its example line | 1 |
| (ii) Distribution of GDP, mark on its last line | 1 |
| **Part (ii)** | **3** |
| **Total** | **6** |

Notes on the layout (none changes a word of the bank):
- **Not written:** the bank's bracketed line "(Other valid precautions: purchase of second-hand goods and of financial assets such as shares and bonds is excluded, because no new output is produced.)". It is a note to the teacher. The question says "any two", so the copy has exactly two. Sir may say in one sentence that these two also count.
- **The last point is split.** The bank's text is 216 characters and a point holds 200. The first sentence stays in the point (88 characters). The second sentence is 127 characters, more than one wrapped line holds (110), so it breaks at its comma into a line of 86 and an indented line of 40. If the screen test shows the indent reads badly, the fallback is one wrapped line of 127 characters (`validate.py` fails only past 130). Never shorten the sentence.
- **Capital letters.** The bank writes "**Population growth:** per capita availability ..." and "**Distribution of GDP:** if the extra GDP ...". As a point's text each starts a sentence, so the guide writes "Per capita" and "If". Layout only.
- **The mark of each reason in (ii)** sits on the last line of that reason (the example line; the "index of welfare" line), as the guide shows, so each point block above it carries no mark. `exam-first.md` asks for marked lines of at most 40 characters; the guide puts these marks on wrapped lines of 82, 75 and 40 characters, and the guide's layout is the one this subject uses.
- **Bold:** the bank bolds the four headings and the word "refuted". Nothing else.
- **Labels:** each part opens with its label, "(i)" and "(ii)", in the question's order. The subject's checks read the marks between the labels: 3 and 3.
- **Words:** part (i) 70, part (ii) 98, 168 in all. CBSE asks for 60 to 80 words at 3 marks; part (ii) is a little over because it carries an example. Keep the bank's words.
- **The numbers 5% and 7%** are an example. They are the only figures in the answer; no ₹ and no unit is involved.

## 4. Concepts

The question rests on two ideas:

1. **The expenditure method adds only final expenditure on goods and services produced this year.** GDP = C + I + G + (X − M). Two kinds of spending look like expenditure but are kept out:
   - spending on an intermediate good (its value is already inside the final good: counting it again is double counting);
   - a transfer payment (money given with no good or service in return: nothing was produced for it).
2. **GDP is a total; welfare is about what each person gets.**
   - Per capita availability = GDP ÷ population. A fraction rises only if the top grows faster than the bottom.
   - An average says nothing about who gets the extra (distribution), and GDP leaves out what has no market price (non-monetary exchanges, externalities).

What the student must already know:
- final good and intermediate good (decided by end use, not by the good itself);
- the four parts of final expenditure: consumption, investment, government, net exports;
- what "per capita" means (per head);
- that one counter-case is enough to refute a statement that says "always".

## 5. The trap

The exact words of the question that decide the marks:

- **"always"** in "Higher Gross Domestic Product (GDP) *always* means higher per capita availability". The statement is true in many years; "always" makes it false. One case where it fails (population growing faster than GDP) refutes it. On the question card this is the marked piece: `"Higher Gross Domestic Product (GDP) [[alw|always]] means higher per capita availability …"`.
- **"Defend or refute"**. The answer must open with the verdict, alone on its line; it earns 1 of the 3 marks. Students start with the definition of GDP or with a reason and never write the verdict.
- **"as the index of welfare"**. The answer must come back to welfare. A student who writes only about population has answered "per capita" and left "welfare" out: that is why the second reason ends "so it is not a perfect index of welfare".
- **"per capita"**. It means divided by population. Students read the statement as "more GDP, more goods" and miss the division.
- **"any two"** and **"Explain"**. Exactly two precautions, each with its "because". A third earns nothing; a precaution with no reason earns only its heading's share.
- **"Expenditure method"**. Each of the three methods has its own list of precautions. Students write those of the income method (windfall gains, illegal incomes) or of the value-added method (count only value added).

## 6. Real mistakes

Each is a wrong option in waiting. The wrong sentence is what the student writes; the result is what the examiner does.

| # | The mistake | What the student writes | Result |
|---|---|---|---|
| 1 | No verdict line | "(ii) GDP is the money value of all final goods and services ... population may grow faster ..." (reasons only, no "refuted") | Loses the verdict mark: 2 of 3 at most |
| 2 | "always" overlooked: the statement defended | "(ii) Defended. A higher GDP means more goods are produced, so every person gets more goods." | 0 of 3 for part (ii) |
| 3 | A hedged verdict | "(ii) The statement is partly true." or "It may or may not be true." | Verdict mark lost: the question says defend **or** refute |
| 4 | The division forgotten | "GDP rises by 5%, so the goods available per person also rise by 5%." (population +7% ignored) | The example proves the opposite: the reason's mark is lost. True change: −1.87% |
| 5 | The example turned round | "Example: GDP rises by 7% but population rises by 5%, so GDP per head falls." | Wrong: per head **rises** by 1.90%. The example contradicts the point |
| 6 | Only one reason, or welfare never mentioned | The verdict and the population reason only; nothing on distribution or on what GDP leaves out | 2 of 3; "as the index of welfare" is unanswered |
| 7 | Precautions of another method | "(i) 1) Windfall gains such as lottery prizes are not included. 2) Only the value added by each firm is counted, not the value of its output." | 0 for each: correct sentences, but of the income method and the value-added method |
| 8 | A precaution with no "because" | "(i) 1) Intermediate goods are not included. 2) Transfer payments are not included." | About ½ each of 1½: the question says "Explain" |
| 9 | Investment taken as intermediate | "Expenditure by firms on machines is not included, because it is spending by producers, not by consumers." | Wrong: investment is final expenditure (NCERT: "unlike the expenditure on intermediate goods ..., expenditure on investments is included") |
| 10 | Every pension called a transfer | "Pension paid to a retired employee is a transfer payment, so it is not included." | Wrong: a retirement pension is paid for past work (part of compensation of employees). Only an **old-age** pension is a transfer; the bank's word "old-age" matters |

A caution on tempting wrong options. These are **valid** and must not be used as wrong answers:
- For (i): purchase of second-hand goods is excluded; purchase of shares and bonds is excluded (both in the bank's bracketed line); the imputed value of output kept for self-consumption is included (teachers' past-year solution).
- For (ii): "GDP rose only because prices rose" (nominal against real GDP) and "the extra GDP is in capital, defence or export goods" (composition of GDP): the teachers' past-year solution to the 2019 form accepts both. Non-monetary exchanges and externalities as reasons by themselves: the 2025 past-year solution gives each 1 mark.
- A wrong option about externalities must be wrong in fact, for example "pollution is deducted from GDP" (it is not counted at all, so GDP overstates welfare).

## 7. Where marks are won or lost

Five lines carry the 6 marks. A 6-mark lesson takes 4 to 6 asks and 330 to 500 s of speech; at least half the marked lines and the verdict must be the student's. Sir writes the sentences; the student makes the decisions (`formats.md`, "points").

| Line of the copy | Ask that fits | Why here |
|---|---|---|
| (i), before the two points are written | `sort`: spending items into "Counted" and "Not counted" (cards in section 8) | "Sorting items is the precaution itself" (playbook). It earns both headings: the not-counted cards are intermediate goods and transfer payments. Use fresh items, not the bank's sentences |
| (i), point 2), the reason | `mcq`: why is an old-age pension left out? Right: nothing is given in return, no good or service. Wrong: "it is paid by the government"; "it is already counted in the government's expenditure"; "it is too small to matter" | The "because" is where the 1½ is won or lost (mistake 8). One such ask is enough; point 1)'s reason, double counting, is an equal choice |
| The question card, part (ii) | `catch` on **"always"** | The deciding word (guide, section 4: "a `catch` on the absolute word"). It must come before the verdict |
| (ii), the verdict line | `mcq` with `bet`: Defended / Refuted / Partly true | A marked line that is a pure decision. The label "(ii) Refuted" and the green line appear only with the answer |
| (ii), the example line | `mcq`: GDP up 5%, population up 7%: GDP per head? Right: falls (by about 1.9%). Wrong: rises by 5% (mistake 4); stays the same; rises by 2% | The counter-case that refutes "always"; the playbook asks for the student to work it. Ask before the Example line is written |
| (ii), the whole of part (ii), at the end | `order` (put the exam lines in order: verdict, reason, example, reason) or `examine` (a copy with no verdict line and three precautions) | The lesson's signature interaction: the order of the lines is itself a mark (mistake 1). Choose one; the planner checks `lessons/VARIETY.md` |

Not to be asked:
- the four items of final expenditure one by one; the formula GDP ÷ population once it is on the board;
- "which reason comes first": both orders earn the marks;
- anything from the bank's bracketed line;
- an exact percentage typed by the student: the copy says only "falls".

## 8. Figures and tables

- **Figure: none.** `figure_needs` in `question.json` is empty; the guide says the writing is the picture for this type. The playbook rules out a slider here (no graph in this chapter's lesson).
- **Table: none on the copy.** The answer is points; a table of "counted and not counted" would be a teaching aid, and the `sort` ask already does that work.
- **Question card:** the text as printed, both parts with their marks "(3)". The quoted statement keeps its double quotes. Pieces to mark:
  - `[[alw|always]]`: the `catch` piece; underline or highlight, never circle;
  - "any two" and "Expenditure method" in part (i): underline when the question is read;
  - "Defend or refute" and "index of welfare" in part (ii): highlight as what is asked.
- **Cards for the `sort`** (each verdict checked in section 9; none repeats a sentence of the copy):

  | Card | Box | Why |
  |---|---|---|
  | A family buys bread | Counted | Final consumption expenditure |
  | A bakery buys a new oven | Counted | Investment expenditure: final |
  | The government builds a road | Counted | Government expenditure on final goods |
  | A mill buys wheat to make flour | Not counted | Intermediate good |
  | The government pays an old-age pension | Not counted | Transfer payment |
  | A student gets a scholarship | Not counted | Transfer payment |

- **If Sir shows the example with numbers** (speech, or a wrong-answer nudge; not on the copy): GDP 100 → 105, population 100 → 107, GDP per head 1.00 → 0.98. Say "lagbhag do percent kam", never "exactly 2%": the value is 1.87%.
- **What stays hidden until its ask:**
  - the headings and texts of points 1) and 2) until the `sort` is answered;
  - the label "(ii) Refuted" and the green verdict line until the verdict ask is answered;
  - the line "Example: GDP rises by 5% but population rises by 7%, so GDP per head falls." until the example ask is answered; the ask's own stem gives the 5% and the 7%;
  - for an `order` or `examine` ask at the end, the lines are already on the board above: the ask must show them as cards or as a second copy, with the board's part (ii) out of view.

## 9. Checks

**Numbers.** One example carries numbers (5% and 7%). Recomputed, with the marks, the lengths of every board block, the word count, and a check that the split into blocks keeps every word of the bank.

```python
import json, re
from fractions import Fraction as F
q = json.load(open('lessons/economics/c12-eco-national-income-03/question.json'))

# 1. marks
val = {'½': F(1, 2), '1': F(1), '1½': F(3, 2)}
marks = [val[m['mark']] for m in q['model_answer'] if 'mark' in m]
print('marks on the bank lines:', [str(m) for m in marks], 'total =', sum(marks), '| question:', q['marks'])
print('part (i) =', sum(marks[:2]), '| part (ii) =', sum(marks[2:]))

# 2. the one example with numbers: GDP +5%, population +7%
g, p = F(5, 100), F(7, 100)
ratio = (1 + g) / (1 + p)
print('GDP per head, new/old = 1.05/1.07 =', float(ratio), '-> change =', round(float(ratio - 1) * 100, 2), '%')
print('with index numbers: GDP 100 -> 105, population 100 -> 107, per head 1.0000 ->', round(105 / 107, 4))
print('falls?', ratio < 1, '| rule: per head falls whenever population growth > GDP growth:',
      all(((1 + F(a, 100)) / (1 + F(b, 100)) < 1) == (b > a) for a in range(0, 15) for b in range(0, 15)))
print('wrong options: 5 - 7 =', 5 - 7, '% (rough difference; true value', round(float(ratio - 1) * 100, 2), '%); "rises by 5%" (population ignored);',
      'reversed, GDP +7% and population +5%:', round(float((1 + p) / (1 + g) - 1) * 100, 2), '%')

# 3. the copy as board blocks (guide, section 2, Q6), bank words in full
copy = [
 ('write wrap', None, '(i) Precautions in the expenditure method (any two)', None),
 ('point 1)', 'Expenditure on intermediate goods is not included', 'Only final expenditure (consumption, investment, government and net exports) is counted. Adding spending on raw materials would count their value twice (double counting).', '1½'),
 ('point 2)', 'Transfer payments are not included', 'Expenditure such as old-age pensions, scholarships and unemployment allowances is not made in return for any good or service, so it is not part of national income.', '1½'),
 ('write', None, '(ii) Refuted', None),
 ('write wrap green', None, 'The statement is **refuted**: a higher GDP does not always mean more goods per person.', '1'),
 ('point', 'Population growth', 'Per capita availability = GDP ÷ population. If population grows faster than GDP, each person gets fewer goods even though GDP has risen.', None),
 ('write wrap', None, 'Example: GDP rises by 5% but population rises by 7%, so GDP per head falls.', '1'),
 ('point', 'Distribution of GDP', 'If the extra GDP goes mainly to a small rich section, most people do not get more goods.', None),
 ('write wrap', None, 'Also GDP ignores non-monetary exchanges and harmful externalities (such as pollution),', None),
 ('write wrap indent', None, 'so it is not a perfect index of welfare.', '1'),
]
plain = lambda s: s.replace('**', '')
tot = F(0)
print()
for kind, head, text, mark in copy:
    lim = 200 if kind.startswith('point') else (110 if 'wrap' in kind else 40)
    n = len(plain(text)); h = len(head) if head else 0
    flag = '' if n <= lim and h <= 48 else '  <-- over'
    if mark: tot += val[mark]
    print(f'{kind:18} head {h:2}  text {n:3} (limit {lim})  mark {mark or "-":2}{flag}')
print('marks on the copy =', tot)
one = 'Also GDP ignores non-monetary exchanges and harmful externalities (such as pollution), so it is not a perfect index of welfare.'
print('the "Also ..." sentence as one line:', len(one), 'characters (a wrapped line holds 110; validate.py fails past 130)')

# 4. no word of the bank lost or changed (letters compared, case and markup ignored)
squash = lambda s: re.sub(r'[^a-z0-9%÷=½]+', ' ', plain(s).lower()).strip()
bank = ' '.join(squash(m['line']) for m in q['model_answer'] if not m['line'].startswith('(Other valid'))
mine = ' '.join(squash(' '.join(x for x in (kind.split()[1] if kind.startswith('point ') else '', head or '', text) if x)) for kind, head, text, mark in copy)
print('copy == bank words (bracketed "other valid precautions" line left out):', bank == mine)

# 5. words
words = lambda s: len(re.findall(r"[A-Za-z0-9%÷=½'-]+", plain(s)))
w1 = sum(words((h or '') + ' ' + t) for k, h, t, m in copy[:3]); w2 = sum(words((h or '') + ' ' + t) for k, h, t, m in copy[3:])
print('words: part (i)', w1, '| part (ii)', w2, '| total', w1 + w2)
print('bank text of the Distribution point:', len(q['model_answer'][7]['text']), 'characters')
```

Output:

```
marks on the bank lines: ['3/2', '3/2', '1', '1', '1'] total = 6 | question: 6
part (i) = 3 | part (ii) = 3
GDP per head, new/old = 1.05/1.07 = 0.9813084112149533 -> change = -1.87 %
with index numbers: GDP 100 -> 105, population 100 -> 107, per head 1.0000 -> 0.9813
falls? True | rule: per head falls whenever population growth > GDP growth: True
wrong options: 5 - 7 = -2 % (rough difference; true value -1.87 %); "rises by 5%" (population ignored); reversed, GDP +7% and population +5%: 1.9 %

write wrap         head  0  text  51 (limit 110)  mark - 
point 1)           head 49  text 170 (limit 200)  mark 1½  <-- over
point 2)           head 34  text 163 (limit 200)  mark 1½
write              head  0  text  12 (limit 40)  mark - 
write wrap green   head  0  text  82 (limit 110)  mark 1 
point              head 17  text 136 (limit 200)  mark - 
write wrap         head  0  text  75 (limit 110)  mark 1 
point              head 19  text  88 (limit 200)  mark - 
write wrap         head  0  text  86 (limit 110)  mark - 
write wrap indent  head  0  text  40 (limit 110)  mark 1 
marks on the copy = 6
the "Also ..." sentence as one line: 127 characters (a wrapped line holds 110; validate.py fails past 130)
copy == bank words (bracketed "other valid precautions" line left out): True
words: part (i) 70 | part (ii) 98 | total 168
bank text of the Distribution point: 216 characters
```

The one "over" is the heading of point 1): 49 characters against the schema's 48. It is the teachers' heading and the guide prints it as it is; `validate.py` warns only past 56. Keep it.

**Facts, against NCERT.** `pipeline/tools/ncert.py` holds only Physics, Chemistry and Biology, so the official PDF was read: Introductory Macroeconomics, Chapter 2 "National Income Accounting" (`leec102.pdf` from ncert.nic.in, Reprint 2026-27; text read with PyMuPDF). CBSE's syllabus calls this unit "National Income and Related Aggregates".

| Line of the bank | NCERT's words (printed page) | Verdict |
|---|---|---|
| "Expenditure on intermediate goods is not included. Only final expenditure ... is counted." | "In this method we add the final expenditures ... Final expenditure is that part of expenditure which is undertaken not for intermediate purposes." (p. 21); "final expenditure is the spending on final goods, it does not include spending on intermediate goods" (p. 22) | Correct |
| "(consumption, investment, government and net exports)" | "GDP ≡ ... ≡ C + I + G + X – M (2.4). Equation (2.4) expresses GDP according to the expenditure method." (p. 22) | Correct |
| "Adding spending on raw materials would count their value twice (double counting)." | "we shall commit the mistake of 'double counting'. This is because Rs 50 worth of wheat will be counted twice." (p. 17, section 2.2.1) | Correct |
| "old-age pensions, scholarships and unemployment allowances" as transfer payments | "transfer payments from government and firms (pensions, scholarship, prizes, for example)" (p. 26) | Correct |
| "The statement is refuted" | "we may be tempted to treat higher level of GDP of a country as an index of greater well-being ... But there are at least three reasons why this may not be correct." (p. 30) | Correct |
| "if the extra GDP goes mainly to a small rich section, most people do not get more goods" | "the rise in GDP may be concentrated in the hands of very few individuals or firms. For the rest, the income may in fact have fallen." (p. 30) | Correct |
| "GDP ignores non-monetary exchanges" | "Non-monetary exchanges: Many activities in an economy are not evaluated in monetary terms ... generally not counted in the GDPs" (p. 31) | Correct |
| "and harmful externalities (such as pollution)" | "the refinery may also be polluting the nearby river ... the GDP is not taking into account such negative externalities" (p. 31) | Correct |
| "so it is not a perfect index of welfare" | "if we take GDP as a measure of welfare of the economy we shall be overestimating the actual welfare" (p. 31) | Correct |

**Facts NCERT does not print, against the teachers' past-year solutions** (`data/pyq-bank/parsed/economics-ch01.json`). NCERT has no list of "precautions" (the word does not occur in the chapter); they come from CBSE's marking.

| Point | Source | Verdict |
|---|---|---|
| Both precautions, their reasons, and 1½ each | `economics-ch01-q225` (this question, 2025, Set 58/1/1): "Expenditure on intermediate goods is not included ... double counting"; "Transfer expenditure is not included ... old-age pensions, scholarships and unemployment allowance ... no goods or services are received in return"; "Write any two of these. [1½ × 2 = 3]" | Agrees |
| The bracketed "other valid precautions" (second-hand goods, shares and bonds) | The same solution, points 2 and 3 | Agrees |
| "Refuted", then 1 mark for each reason | The same solution: "The given statement is refuted. ..." with [1] on each reason | Agrees |
| Population growth as a reason | `economics-ch01-q191` (2019, Set 58/2/1, the same statement without "always"): "Growth of population: If the rate of population growth is more than the rate of growth of GDP, the per capita availability of goods and services will fall, even though GDP rises." | Agrees |
| Per capita availability = GDP ÷ population | The definition of "per capita" (per head); arithmetic checked above | Correct |

**The `sort` cards** (section 8): bread bought by a family is final consumption; an oven bought by a bakery is investment ("expenditure on investments is included", p. 21); a road built by the government is "the expenditure that the government makes on the final goods and services" (p. 21); wheat bought by a mill is NCERT's own intermediate good (the farmer and baker example); an old-age pension and a scholarship are transfer payments (p. 26 and `economics-ch01-q225`).

## 10. Words a student may not know

| Word | Meaning, in one line |
|---|---|
| Precaution | A care taken while adding up, so that nothing is counted wrongly or twice |
| Expenditure method | Finding national income by adding all final spending in a year |
| Final expenditure | Spending on goods and services for end use: consumption or investment |
| Intermediate goods | Goods bought to be used up in making other goods, or for resale (wheat for a mill) |
| Double counting | Counting the value of the same good more than once |
| Net exports | Exports minus imports |
| Transfer payment | Money given with nothing taken in return (old-age pension, scholarship) |
| Unemployment allowance | Money the government pays to a person who has no job |
| Per capita | Per head: the total divided by the population |
| Availability | How much there is to use |
| Defend / refute | Defend: show the statement is right. Refute: show it is wrong |
| Index of welfare | A measure of how well off the people are |
| Welfare | The well-being of people |
| Distribution of GDP | How the country's income is shared among its people |
| Non-monetary exchanges | Work or exchange done without money (barter; a homemaker's services), so not counted in GDP |
| Externalities | Good or harm done to others for which nothing is paid (pollution from a factory) |
