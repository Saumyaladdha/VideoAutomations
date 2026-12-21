# Analysis: c12-bst-nature-of-mgmt-01

Business Studies, Class 12 · Chapter 1, Nature and Significance of Management · 1 mark · teachers' bank Q1 (MCQ on a mini case)

**Status: clear to plan.** The question is not ambiguous, is inside the syllabus, and the teachers' model answer has **no error**. Every line was checked against NCERT and the figures against Python (part 9). The copy below is the teachers' answer, word for word, in their order.

Two notes on wording (neither is an error, nothing is changed):
- "on time" in the teachers' definition of effectiveness is not in NCERT's own sentence ("finishing the given task ... concerned with the end result"). It is right here because the given task itself has a time limit: "within six months".
- "with the right use of resources" stands for NCERT's "doing the task correctly and with minimum cost ... fewer resources are used". Same meaning.

One note on the source: `question.json` says "Competency-based question · teachers' bank". The bank's own page (p001.png) prints "PYQ: CBSE 2026, set 66/1/1 Q9" above this question, and `data/pyq-bank/out/business-studies.json` holds the same question as `business-studies-ch01-q001` with the same answer, (C). The lesson should show only what `question.json` says unless intake is changed.

## 1. Pattern and format

- **Pattern: `situation-application`** (group: Application). The question tells a short real-life story and the student must see which of two ideas each fact of the story touches. `question.json` and the past-year bank both mark it so. It is not `identify-from-case`: the two concepts are already named in the options; nothing has to be named or quoted. It is not `direct-fact`: no definition is asked.
- **Format: `mcq`** (guide section 2, row "MCQ on a mini case (Q1)", and section 4: situation-application takes `mcq` at 1 mark). The copy is: term, clue, verdict, twice; then the answer line. No `given` block (profile: `mcq.given = never`).
- **Why it is competency-based:** the student must use the pair **effectiveness** (is the task finished, the goal reached?) and **efficiency** (was it done at minimum cost?) on a software project that NCERT never mentions. The textbook's own example is 5,000 units made on double shifts. Here the facts are "on time" and "an additional expense of ₹ 2,00,000 for outsourcing". A student who has only memorised the two definitions still has to decide which fact goes with which word.
- **Length:** 1 mark, so 45 to 100 s on the main path and 1 to 2 asks (`subjects/business-studies/profile.json` → `length`), 3 to 6 lines on the copy.

## 2. Answer

**Answer: (C) Effective but not efficient**

The team finished the software on time (within six months), so it was effective. It spent ₹ 2,00,000 more than the budget of ₹ 12,00,000, so it was not efficient.

## 3. The copy, line by line

The teachers' model answer has three lines. The first two are one definition plus one verdict each and are longer than a board line, so each is split at its full stop, exactly as the guide lays out Q1. No word is changed (checked in part 9: the joined lines equal the model answer).

| # | Block | Text on the board | Mark |
|---|---|---|---|
| 1 | `write wrap` | `**Effectiveness** means completing the given task (achieving the goal) on time.` | none |
| 2 | `write wrap` | `The team finished the software within six months, so it was **effective**.` | none |
| 3 | `write wrap` | `**Efficiency** means doing the task at minimum cost, with the right use of resources.` | none |
| 4 | `write wrap` | `The team spent ₹ 2,00,000 more than the budget of ₹ 12,00,000, so it was **not efficient**.` | none |
| 5 | `write green` | `Answer: (C) Effective but not efficient` | **1** |

Marks: 1 on the answer line = 1, the question's marks.

Notes for the writer:
- Each scoring term is bold once per line: Effectiveness, effective, Efficiency, not efficient.
- Line 5 is 39 characters, inside the 40-character limit of a marked line, so it needs no `wrap`. It carries the letter as printed, "(C)", and the option's full text, unchanged.
- Lines 1 to 4 are 75, 70, 81 and 87 characters, inside the 110 of a `write wrap`.
- The two ₹ figures are quoted as the case prints them (₹, a space, Indian commas). They are clues. No sum, no total and no percentage goes on the board or into Sir's speech.
- In an examination hall only line 5 earns the mark. Lines 1 to 4 are the reasoning the teachers want the student to run through; they stay short and carry no mark.
- Sir says the amounts as "barah lakh" and "do lakh". The company's name stays `'CARO Tech Solutions'`, in single quotes, never shortened.

## 4. Concepts

1. **Effectiveness** (NCERT, Chapter 1, "Concept", page 4): "Being effective or doing work effectively basically means finishing the given task. Effectiveness in management is concerned with doing the right task, completing activities and achieving goals. In other words, it is concerned with the end result."
2. **Efficiency** (same page): "Efficiency means doing the task correctly and with minimum cost." It is about inputs against outputs: "for the same benefit or outputs, fewer resources are used and less costs are incurred."

The two are judged apart. NCERT, page 5, gives this very case: the manager who makes the target of 5,000 units on double shifts "was effective but not so efficient, since for the same output, more inputs ... were used"; and "it is easier to be effective and ignore efficiency i.e., complete the given task but at a high cost."

What the student must already know: that management means getting things done "effectively and efficiently", and that a budget is the cost planned for a task. Nothing else from the chapter is needed (no features, objectives, levels or functions: these are cut).

## 5. The trap

The two words look alike and the case puts one clue for each in a single sentence:

> "... successfully completed its project **on time** by outsourcing a part of the project, leading to an **additional expense of ₹ 2,00,000**."

- "on time" answers the effectiveness question (the target was "within six months").
- "additional expense of ₹ 2,00,000" answers the efficiency question (the target was "a budget of ₹ 12,00,000").

Students lose the mark in two ways: they swap the words (cost with effective, time with efficient), or they let one clue decide both words ("successfully completed", so both; "over budget", so neither). The second trap of the item is the pair of rupee figures: they look like a sum, but they are only clues.

## 6. Real mistakes

Each one gives a wrong option of the question. All four options are covered.

| # | What the student thinks | What it produces |
|---|---|---|
| 1 | Swaps the two words: "efficient means fast, on time; effective means within cost." Time is matched with efficient, the extra cost with effective. | (B) Efficient but not effective |
| 2 | Reads "successfully completed its project on time" and stops. The work is done, and outsourcing looks like a clever use of resources, so the team is both. | (A) Efficient and Effective |
| 3 | Treats the budget as part of the goal: "the target was six months and ₹ 12,00,000; the budget was crossed, so the goal was not achieved." Effectiveness is the end result (the task finished); the cost belongs to efficiency. | (D) Neither efficient nor effective |
| 4 | Misses the word "additional": takes the ₹ 2,00,000 for outsourcing as a part of the ₹ 12,00,000 budget, so nothing was overspent. | (A) Efficient and Effective |
| 5 | Works on the figures: writes 12,00,000 + 2,00,000 = 14,00,000, or a percentage. No mark is given for it, time is lost, and a slip in the sum can change the verdict. | A sum on the copy; the option may still be right |
| 6 | Writes only the letter "(C)", or rewords the option ("Effective, not efficient"). CBSE wants the option written out; a wrong or unclear letter with no text loses the mark. | The mark at risk on the answer line |

The same item comes again and again in `data/pyq-bank` with these very wrong options: 'GEO Builders' (on time, cost up by 10%), Akash at 'Elite Enterprises' (100 units in 5 days at ₹ 220 against ₹ 200), Aparna and Priyanka at 'Shreya Industries'. In each, the board's answer is "effective but not efficient" for the one who finished the task at a higher cost.

## 7. Where marks are won or lost

Only line 5 carries the mark, and the final answer is always the student's. Two decisions stand behind it, one of which is easy and one of which is the trap.

| Line | Decision | Ask? |
|---|---|---|
| 1 and 3 (the two definitions) | none: recall | No. Sir writes them, one sentence each. They must be on the board before any ask. |
| 2 (on time, so effective) | which word "on time" earns | The easier half. Can be half of one ask, never an ask alone. |
| 4 (₹ 2,00,000 extra, so not efficient) | which word the extra cost touches, and that it does not undo "effective" | **Yes: the deciding idea.** This is where mistakes 1, 3 and 4 happen. |
| 5 (the answer line, 1 mark) | the option, with its full text | **Yes: the student's.** It comes after the deciding idea, never as the first ask. |

What fits (the planner chooses; profile allows 1 to 2 asks):
- **The deciding idea, first.** Either a `two` ask: one student says "₹ 2,00,000 extra, so the goal was missed: not effective", the other says "on time, so effective; the extra cost is about efficiency" (the guide calls this pair the trap itself). Or a `catch` on the question card for the words that decide efficiency, `additional expense of ₹ 2,00,000`. For a `catch`, ask for the **result** words, not the target: "on time" and "additional expense" are results; "within six months" and "budget of ₹ 12,00,000" are the targets they are measured against. Keep the prompt to one of the two words so that only one piece is right.
- **Then the option:** an `mcq` with the four options as printed. The reasons for the wrong ones are in part 6: (B) mistake 1, (A) mistakes 2 and 4, (D) mistake 3. A `bet` fits here.
- If the lesson has only one ask, it is the option, placed after Sir has pointed at the two clues on the question card and written lines 1 and 3; the verdict words of lines 2 and 4 are then written after the answer, as the reason.

Never asked: the company's name, the two figures as a sum, the meaning of outsourcing, anything already written on the board.

## 8. Figures and tables

- **Figure: none.** `figure_needs` is empty and the guide says not to add one for decoration.
- **Table: none.** `answer_tables` is empty. The copy is five lines.
- **Question card.** The case goes in `question.source.text` as printed, the ask ("From the following, identify whether the software development team is :") in `question.text`, the four options in `options`. Pieces to mark, each one clause, `underline` for clues and `highlight` for the ask, never `circle`:
  - `[[goal|within six months]]` and `[[bud|budget of ₹ 12,00,000]]`: the two targets
  - `[[time|on time]]`: the clue for effectiveness
  - `[[cost|additional expense of ₹ 2,00,000]]`: the clue for efficiency
  - `[[ask|identify whether the software development team is]]`: what is asked
- **What must not be visible before an ask:**
  - Before the ask on the deciding idea: the verdict words of line 2 ("so it was effective") and of line 4 ("so it was not efficient"), and line 5. The definitions (lines 1 and 3) are shown first.
  - Before the ask on the option: line 5, and no tick or colour on option (C) of the question card.
  - At no time: ₹ 14,00,000, 16.67%, or any other figure the case does not print.

## 9. Checks

**Numbers and the copy** (Python, run from the project root):

```python
import json, re
q = json.load(open('lessons/business-studies/c12-bst-nature-of-mgmt-01/question.json'))

def indian(n):
    s = str(n)
    if len(s) <= 3: return s
    head, tail = s[:-3], s[-3:]
    parts = []
    while len(head) > 2:
        parts.insert(0, head[-2:]); head = head[:-2]
    if head: parts.insert(0, head)
    return ','.join(parts) + ',' + tail

# 1. The two figures of the case (clues, not a sum on the copy)
budget, extra = 1200000, 200000
print('budget      ₹', indian(budget), '=', budget/100000, 'lakh')
print('extra       ₹', indian(extra), '=', extra/100000, 'lakh')
print('total spent ₹', indian(budget + extra), '(not written on the copy)')
print('over budget by', round(extra/budget*100, 2), '% (not written on the copy)')
print('spent > budget:', budget + extra > budget, '-> not at minimum cost -> not efficient')
for a in (indian(budget), indian(extra)):
    assert ('₹ ' + a) in q['question']['text'], a
print('both amounts are printed in the question as "₹ " + Indian commas: True')

# 2. The copy: the model answer split as the guide lays it out
copy = [
 ('write wrap',  "**Effectiveness** means completing the given task (achieving the goal) on time.", None),
 ('write wrap',  "The team finished the software within six months, so it was **effective**.", None),
 ('write wrap',  "**Efficiency** means doing the task at minimum cost, with the right use of resources.", None),
 ('write wrap',  "The team spent ₹ 2,00,000 more than the budget of ₹ 12,00,000, so it was **not efficient**.", None),
 ('write green', "Answer: (C) Effective but not efficient", '1'),
]
ma = [m['line'] for m in q['model_answer']]
print('model line 1 == copy 1 + copy 2:', ma[0] == copy[0][1] + ' ' + copy[1][1])
print('model line 2 == copy 3 + copy 4:', ma[1] == copy[2][1] + ' ' + copy[3][1])
print('model line 3 == answer line    :', ma[2].replace('**', '') == copy[4][1])
for kind, text, mark in copy:
    plain = text.replace('**', '')
    print(f'{len(plain):3d} chars | bold terms {text.count("**")//2} | mark {mark or "-"} | {kind:11s} | {plain}')
    assert len(plain) <= (40 if mark else 110)
print('marks on the copy:', sum(int(m) for _, _, m in copy if m), '| question marks:', q['marks'])
print('words on the copy:', sum(len(t.replace('**','').split()) for _, t, _ in copy))

# 3. The answer line carries the option exactly as printed
opt = [o for o in q['question']['options'] if o.startswith('(C)')][0]
print('option as printed:', opt, '| on the answer line:', copy[4][1].endswith(opt))

# 4. The question in question.json is the bank's question, word for word
raw = open('data/sme-cbq/raw/business-studies.md').read()
for para in q['question']['text'].split('\n'):
    assert para in raw, para
print('question text found word for word in the bank file: True')
for o in q['question']['options']:
    assert o in raw, o
print('four options found word for word in the bank file: True')

# 5. The same question in the past-year bank: the board's answer
py = json.load(open('data/pyq-bank/out/business-studies.json'))['questions']
hit = [x for x in py if 'CARO' in x['question']][0]
print('past-year bank:', hit['id'], '| nature', hit['nature'], '| form', hit['form'], '| solution:', ' '.join(hit['solution'].split()))

# 6. Truth table of the four options
facts = {'goal reached on time': True, 'cost kept at or below budget': budget + extra <= budget}
effective, efficient = facts['goal reached on time'], facts['cost kept at or below budget']
table = {'(A) Efficient and Effective': efficient and effective,
         '(B) Efficient but not effective': efficient and not effective,
         '(C) Effective but not efficient': effective and not efficient,
         '(D) Neither efficient nor effective': (not efficient) and (not effective)}
for k, v in table.items(): print(' ', k, '->', v)
assert [k for k, v in table.items() if v] == ['(C) Effective but not efficient']
```

Output:

```
budget      ₹ 12,00,000 = 12.0 lakh
extra       ₹ 2,00,000 = 2.0 lakh
total spent ₹ 14,00,000 (not written on the copy)
over budget by 16.67 % (not written on the copy)
spent > budget: True -> not at minimum cost -> not efficient
both amounts are printed in the question as "₹ " + Indian commas: True
model line 1 == copy 1 + copy 2: True
model line 2 == copy 3 + copy 4: True
model line 3 == answer line    : True
 75 chars | bold terms 1 | mark - | write wrap  | Effectiveness means completing the given task (achieving the goal) on time.
 70 chars | bold terms 1 | mark - | write wrap  | The team finished the software within six months, so it was effective.
 81 chars | bold terms 1 | mark - | write wrap  | Efficiency means doing the task at minimum cost, with the right use of resources.
 87 chars | bold terms 1 | mark - | write wrap  | The team spent ₹ 2,00,000 more than the budget of ₹ 12,00,000, so it was not efficient.
 39 chars | bold terms 0 | mark 1 | write green | Answer: (C) Effective but not efficient
marks on the copy: 1 | question marks: 1
words on the copy: 60
option as printed: (C) Effective but not efficient | on the answer line: True
question text found word for word in the bank file: True
four options found word for word in the bank file: True
past-year bank: business-studies-ch01-q001 | nature situation-application | form mcq | solution: Answer: (C) Effective but not efficient
  (A) Efficient and Effective -> False
  (B) Efficient but not effective -> False
  (C) Effective but not efficient -> True
  (D) Neither efficient nor effective -> False
```

**Facts against NCERT.** `pipeline/tools/ncert.py` holds only Physics, Chemistry and Biology, so the official textbook PDF was read: NCERT, Business Studies Part I (Principles and Functions of Management), Chapter 1, reprint 2026-27, `https://ncert.nic.in/textbook/pdf/lebs101.pdf`, text taken out with PyMuPDF.

| Line of the copy | NCERT's words | Page | Result |
|---|---|---|---|
| 1. Effectiveness means completing the given task (achieving the goal) on time. | "Being effective or doing work effectively basically means finishing the given task. Effectiveness in management is concerned with doing the right task, completing activities and achieving goals. In other words, it is concerned with the end result." | 4 | Correct. "on time" is the teachers' word; the task here has a time limit |
| 3. Efficiency means doing the task at minimum cost, with the right use of resources. | "Efficiency means doing the task correctly and with minimum cost." and "Efficiency is also increased when for the same benefit or outputs, fewer resources are used and less costs are incurred." | 4 | Correct |
| 2 and 4. Task finished at a higher cost: effective, not efficient | "The manager is able to produce 5000 units but at a higher production cost. In this case, the manager was effective but not so efficient, since for the same output, more inputs (labour cost, electricity costs) were used." | 5 | Correct: the same shape as the case |
| The two words are judged apart | "it is easier to be effective and ignore efficiency i.e., complete the given task but at a high cost." | 5 | Correct |

**Facts against the case.**

| Line of the copy | Words of the case | Result |
|---|---|---|
| 2. "finished the software within six months" | "The project was to be completed within six months" and "successfully completed its project on time" | Follows from the two together; nothing added |
| 4. "spent ₹ 2,00,000 more than the budget of ₹ 12,00,000" | "with a budget of ₹ 12,00,000" and "leading to an additional expense of ₹ 2,00,000" | Matches; both figures as printed |
| 5. "(C) Effective but not efficient" | option (C) as printed | Matches, word for word |

**Other checks.** The bank's page image `data/sme-cbq/pages/business-studies/p001.png` was read: question, options, solution and the mark [1] on the answer line match `question.json`. The past-year bank gives the same answer, (C). Syllabus: Unit 1, "Management: concept" (effectiveness and efficiency), in the 2026-27 textbook.

## 10. Words a student may not know

| Word | Meaning in one line |
|---|---|
| Effectiveness | Finishing the given task; reaching the goal. It looks at the end result |
| Efficiency | Doing the task at minimum cost, with fewer resources. It looks at inputs against outputs |
| Budget | The amount of money planned for a task before it starts: here ₹ 12,00,000 |
| Additional expense | Money spent over and above what was planned: here ₹ 2,00,000 |
| Outsourcing | Giving a part of your work to an outside firm and paying it for the job |
| Software system | A set of computer programs made to run a company's work |
| Operations | The day-to-day working of a company |
