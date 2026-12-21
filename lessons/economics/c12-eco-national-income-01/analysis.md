# Analysis: c12-eco-national-income-01

Economics, Class 12 · Chapter 1, National Income and Related Aggregates · Assertion–Reason · 1 mark · teachers' bank Q2 (pages 1 and 2)

**Status: clear to plan.** The question is not ambiguous and is inside the syllabus. The teachers' model answer has **no error**: both checks and the answer (D) are right. Each sentence was checked against the NCERT chapter, and the answer against CBSE's own marking scheme for this paper (part 9). The copy below is the teachers' answer, word for word.

Five things to know first (none is an error, nothing is changed):

1. **The order.** The bank prints the answer line first and the two checks after it. The board writes Check A, Check R and then the answer line (guide, section 2, Q2). The words are the same; only the answer line moves to the end, so that it is not on the board before the student has judged the statements.
2. **The heads.** The bank heads its two paragraphs "Assertion (A):" and "Reason (R):". The board heads are "Check Assertion (A)" and "Check Reason (R)", as the guide writes them. The text under each head is the bank's, complete.
3. **The source.** `question.json` says "Competency-based question · teachers' bank". The bank file and its page print one more line above the question: "SQP: CBSE Sample Question Paper 2026-27 (Economics 030) Q7". I checked it: CBSE's paper has this question as Q7 with the same words, and CBSE's marking scheme gives "(D) Assertion (A) is false, but Reason (R) is true." The lesson shows only what `question.json` says unless intake is changed; no year is to be added by hand.
4. **Once A is false, only (D) is left.** Options (A), (B) and (C) all say that A is true. So the option is decided the moment A is judged false, and "which option?" is not a real question after Check A is on the board. This decides where the asks sit (part 7).
5. **One thing Sir must not say.** A is false because of one word, "non-durable". Its second half, "regardless of whether they are used by households or firms", is right about durability: a car lasts for years with either. But by use the car is not the same good in both places: with a household it is a consumer durable, with a firm it is a capital good. Sir must not say "car to car hi hai, kisi ke paas bhi same good hai".

## 1. Pattern and format

- **Pattern: `misconception-check`** (group: Reasoning). Two statements are given and the student judges each. In Economics this pattern is 11.1% of the past-year questions (197 of 1,770), and 146 of the 197 are of 1 mark (checked in part 9).
- **Format: `assertion-reason`** (guide, section 2, row "Assertion and Reason (Q2)"; `formats.md`). The copy is Check A → Check R → answer line with the option's full text. **No Link step**, because A is false (guide, section 2 and section 7, item 9). No Given block, no formula, no figure.
- **What makes it competency-based.** The concept is that goods are classified in two different ways: by **how long they last** (durable, non-durable) and by **who uses them and for what** (consumer goods with households, capital goods with firms). Durability is the one feature that consumer durables and capital goods share. The situation is not the textbook's line. Students have practised "a car with a household is a consumer good, a car used as a taxi is a capital good". Here the same car and refrigerator are placed with both users at once, and the clause "regardless of whether they are used by households or firms" pulls the eye to the question of the user. The word that decides A, "non-durable", sits before that clause. The student has to see that the user changes the second classification and not the first, and then judge R on its own although A has just turned out false.
- **Length:** 1 mark, so 40 to 100 s on the main path and 1 or 2 asks (`subjects/economics/profile.json` → `length`). 3 to 6 lines on the copy: this copy has 3 blocks.

## 2. Answer

**Answer: (D) Assertion (A) is false, but Reason (R) is true.** [1]

Cars and refrigerators last for many years, so they are durable goods with any user; consumer durable goods and capital goods share this durability and differ only in their end users.

## 3. The copy, line by line

The teachers' model answer, in their words. The order follows the guide: the answer line is written last.

| # | Block | Head | Text on the board | Mark |
|---|---|---|---|---|
| 1 | `point`, appears at `"at": "ans"` | Check Assertion (A) | Cars and refrigerators are not non-durable goods. They last for many years, so they are durable goods, whether households or firms use them. So A is **false**. | none |
| 2 | `point`, appears at `"at": "ans"` | Check Reason (R) | Consumer durable goods (used by households) and capital goods (used by firms) both last for many years. Only their end users are different. So R is **true**. | none |
| 3 | `write`, `"wrap": true`, green | | Answer: (D) Assertion (A) is false, but Reason (R) is true. | **1** |

Marks: 0 + 0 + 1 = **1**, the question's marks. The bank puts its [1] on the answer. In the examination only the option earns the mark; the two checks are the reasoning the teachers want the student to go through.

Notes for the writer:
- Heads are 19 and 16 characters (limit 48). Texts are 155 and 153 characters without the bold marks (limit 200). The answer line is 59 characters: more than 40, so it is a `write` with `"wrap": true` (limit 110), as the guide shows.
- The guide prints the Check R text with "…" in two places to save space. Those are not for the board: the board carries the full sentence with "(used by households)" and "(used by firms)".
- The only bold is the teachers' own: **false** and **true**. The answer line is plain green text with the option's full words, never the letter alone (guide, section 7, item 9).
- "not non-durable" is the teachers' wording and stays. It answers the question's own word.
- The teachers say "last for many years". No line of the copy gives a number of years, and Sir should not give one ("kai saal chalti hain" is enough). NCERT gives no cut-off either.
- The copy is 71 words for 1 mark, about 400 characters written in at most 100 s. Sir does not read the points aloud; he says one or two sentences while each is written.
- No rupee figure, no unit, no aggregate with a subscript appears in this lesson.

## 4. Concepts

Two ideas, both from NCERT *Introductory Macroeconomics*, Chapter 2, National Income Accounting (Reprint 2026-27), pages 10 to 12. This is the bank's Chapter 1 (guide, section 5).

1. **Durable and non-durable.** A durable good is not used up in one use or in a short time; it has "a relatively long life as compared to articles such as food or even clothing". A car and a refrigerator are durable. A non-durable good, like food, is used up soon.
2. **Consumer durables and capital goods share durability; the user differs.** NCERT: "some commodities like television sets, automobiles or home computers, although they are for ultimate consumption, have one characteristic in common with capital goods – they are also durable... That is why we call these goods consumer durables." Capital goods are "goods that are of durable character which are used in the production process". So R is nearly NCERT's own sentence.

What the student must already know: final goods are either consumption goods or capital goods; a household buys for its own use and a firm buys to produce; how an Assertion and Reason question is answered (judge A, judge R, and look for the link only when both are true).

How the two classifications sit together, for the planner (not for the board):

| | With a household | With a firm |
|---|---|---|
| By use | consumer good | capital good |
| By life | durable | durable |

The first row changes with the user. The second row does not. A gets the second row wrong; R states the second row correctly.

## 5. The trap

The trap is one flipped word in the Assertion: "Goods such as cars, refrigerators etc. are **non-durable** in nature, regardless of whether they are used by households or firms."

- The sentence is the true textbook statement with "durable" changed to "non-durable". A student who reads fast sees "cars, refrigerators … durable … households or firms" and takes it as true.
- The long clause "regardless of whether they are used by households or firms" is the bait. It makes the student think about consumer goods against capital goods, which is the well-practised topic, and away from the word that decides.
- R then repeats "durable" and "durability" correctly, which makes a fast reader even surer that A also said "durable". Read that way, both are true and R explains A, and the student marks (A).
- The second, smaller trap is in R's last words, "even though they may have different end users": a student who believes consumer goods and capital goods are opposites in every way calls R false.

## 6. Real mistakes

Each mistake gives a wrong verdict on a statement, and so a wrong option.

| # | What the student does | Verdicts | Option marked |
|---|---|---|---|
| 1 | Reads "non-durable" as "durable". R gives the reason for durability, so it "explains" A. | A true, R true, linked | **(A)** the commonest wrong answer |
| 2 | Same misreading, but treats R as a separate fact about capital goods. | A true, R true, not linked | **(B)** |
| 3 | Thinks a consumption good is one that gets consumed, that is, used up, so goods with households are non-durable; and that only capital goods are durable, so R's "common feature" is wrong. | A true, R false | **(C)** |
| 4 | Calls A false for the wrong reason: "a car is a consumer good at home and a capital good in a firm, so 'regardless' is wrong". The verdict is right, the reason mixes use with life. The same student then doubts R, because R also puts the two together. | A false, R false | no such option; guesses **(C)** |
| 5 | Decides that since A is false, R must be false too, or that a Reason for a false Assertion cannot be true. | A false, R false | no such option; guesses **(C)** or **(B)** |
| 6 | Judges correctly but writes only the letter, or copies the wrong letter's words. | A false, R true | "(D)" alone: the guide wants the option's full text on the answer line |

For an ask with reasons in the options, these are the plausible lines (the writer fits them to the option length):

- On A. Right: "False: they last for many years, so they are durable". Wrong: "True: a car lasts for years with a household or a firm" (mistake 1); "True: goods that households consume get used up" (mistake 3); "False: a car is a consumer good at home but a capital good in a firm" (mistake 4, right verdict with the wrong reason).
- On R. Right: "True: both last for many years; only the user differs". Wrong: "False: only capital goods are durable" (mistake 3); "False: consumer goods and capital goods have nothing in common" (mistake 4); "False: A is false, so R cannot be true" (mistake 5).

## 7. Where marks are won or lost

The mark is on the answer line, and the answer line follows from two decisions. Both are the student's. The profile allows 1 or 2 asks at 1 mark; this lesson needs both.

1. **Ask 1, on Check A: is the Assertion true or false?** This is where the mark is lost (mistakes 1, 2 and 3). The guide's way is an `mcq`. A `catch` on the question card also fits this line: the student taps the word that makes A wrong, "non-durable", with "regardless", "households or firms" and "cars, refrigerators" as the other pieces. In both cases the Check A point appears only after the answer.
2. **Ask 2, on Check R: is the Reason true or false?** With the `bet`, as the guide says. This is a real decision even though the option is already fixed (note 4 at the top): mistakes 4 and 5 live here, and a student who has just seen A fall expects R to fall too. The Check R point appears only after the answer.
3. **The answer line** is then written by Sir. Both verdicts are on the board and only (D) fits, so asking for the option would ask what is already on the board (`exam-first.md`). The final answer is still the student's: it is made of the two verdicts the student gave.

Not to be asked: "does R explain A?" (there is no Link step when A is false); which option, as a first ask (`formats.md`: never the options themselves first).

One sentence Sir can say when the answer line is written, as the caution that closes the trap: A galat nikla to (A), (B), (C) teeno gaye, kyunki teeno A ko true maante hain.

## 8. Figures and tables

- **No figure and no table on the board.** `figure_needs` and `answer_tables` are empty, and the guide says most lessons need none. The small table in part 4 is for the planner's understanding; putting it on the board would add a block the teachers' answer does not have.
- **The question card** carries the opening line, the two statements with their labels (141 and 137 characters) and the four options (106, 111, 51 and 51 characters). All of it is the question and is visible from the start. It is a tall card on a phone: the reading scene needs its own time (`question.json` → `challenge`).
- **Marking on the card while reading:** underline the labels or the two statements as Sir reads them; highlight "Choose the correct option". Do **not** underline or highlight "non-durable" before Ask 1: that would give the answer away. If Ask 1 is a `catch`, "non-durable" is a marked piece of the statement (guide, section 3: `[[nd|non-durable]]`), shown like every other piece until the student taps.
- **What must stay hidden until which ask:**
  - Check A (with "So A is false") until Ask 1 is answered.
  - Check R (with "So R is true") until Ask 2 is answered.
  - The answer line, and any tick or colour on option (D) on the card, until Ask 2 is answered.
  - No line anywhere before Ask 1 may say "durable goods" of the car or the refrigerator, in speech or on the board.

## 9. Checks

There is no number to compute in this question. The checks are: the wording against the bank, the lengths against the board's limits, the marks, the logic of the options, and each fact against NCERT and CBSE.

**Python** (run from the project root):

```python
import json, re
q = json.load(open('lessons/economics/c12-eco-national-income-01/question.json'))
bank = open('data/sme-cbq/raw/economics.md', encoding='utf-8').read()

# 1. question.json against the bank file, word for word
norm = lambda s: re.sub(r'\s+', ' ', s.replace('\\', '')).strip()
qa, qr = q['text'].split('\n')[1], q['text'].split('\n')[2]
print('1. A in bank word for word:', norm(qa) in norm(bank))
print('   R in bank word for word:', norm(qr) in norm(bank))
print('   options in bank        :', all(norm(o) in norm(bank) for o in q['question']['options']))
print('   model lines in bank    :', [norm(m['line']).replace('** ', '**') in norm(bank).replace('** ', '**').replace('(D) **', '(D) **') or norm(m['line'])[:40] for m in q['model_answer']])

# 2. lengths against the board limits
plain = lambda s: s.replace('**', '')
print('2. statement lengths      :', len(qa), len(qr))
print('   option lengths         :', [len(o) for o in q['question']['options']])
heads = ['Check Assertion (A)', 'Check Reason (R)']
texts = [plain(q['model_answer'][1]['text']), plain(q['model_answer'][2]['text'])]
for h, t in zip(heads, texts):
    print('   point head %2d (limit 48) | text %3d (limit 200) | %s' % (len(h), len(t), h))
ans = 'Answer: ' + q['question']['options'][3]
print('   answer line %d chars (plain line 40, wrapped line 110):' % len(ans), ans)
print('   words on the copy      :', sum(len(x.split()) for x in heads + texts + [ans]))

# 3. marks
marks = [0, 0, 1]
print('3. marks', marks, '=', sum(marks), '| question marks', q['marks'], '| equal:', sum(marks) == q['marks'])

# 4. the option that follows from each pair of verdicts
def option(a, r, explains=None):
    if a and r:  return '(A)' if explains else '(B)'
    if a and not r: return '(C)'
    if (not a) and r: return '(D)'
    return 'no option'
print('4. A false, R true  ->', option(False, True))
print('   A true,  R true, R explains ->', option(True, True, True), '| not the explanation ->', option(True, True, False))
print('   A true,  R false ->', option(True, False))
print('   A false, R false ->', option(False, False))
print('   options that need A true:', [o[:3] for o in q['question']['options'] if 'Assertion (A) is false' not in o])

# 5. how common the pattern is
p = json.load(open('data/pyq-bank/patterns.json'))
def find(x, path=''):
    if isinstance(x, dict):
        for k, v in x.items():
            if k == 'economics': yield path + '/' + k, v
            else: yield from find(v, path + '/' + k)
for path, v in find(p):
    s = json.dumps(v)
    i = s.find('misconception-check')
    print('5.', path, '...', s[max(0, i-20):i+220])
d = json.load(open('data/pyq-bank/out/economics.json'))['questions']
mc = [x for x in d if x.get('nature') == 'misconception-check']
print('   past-year economics:', len(d), '| misconception-check:', len(mc), '= %.1f%%' % (100*len(mc)/len(d)), '| at 1 mark:', sum(1 for x in mc if x.get('marks') == 1))
```

Output:

```
1. A in bank word for word: True
   R in bank word for word: True
   options in bank        : True
   model lines in bank    : ['**Answer:** (D) **Assertion (A) is false', True, True]
2. statement lengths      : 141 137
   option lengths         : [106, 111, 51, 51]
   point head 19 (limit 48) | text 155 (limit 200) | Check Assertion (A)
   point head 16 (limit 48) | text 153 (limit 200) | Check Reason (R)
   answer line 59 chars (plain line 40, wrapped line 110): Answer: (D) Assertion (A) is false, but Reason (R) is true.
   words on the copy      : 71
3. marks [0, 0, 1] = 1 | question marks 1 | equal: True
4. A false, R true  -> (D)
   A true,  R true, R explains -> (A) | not the explanation -> (B)
   A true,  R false -> (C)
   A false, R false -> no option
   options that need A true: ['(A)', '(B)', '(C)']
5. /economics ...  "4": 8, "6": 2}}, "misconception-check": {"group": "Reasoning", "count": 197, "share": 11.1, "cbq": 55, "marks": {"1": 146, "3": 21, "4": 21, "6": 9}}, "conceptual-reasoning": {"group": "Reasoning", "count": 184, "share": 10.4, "cbq": 35, 
   past-year economics: 1770 | misconception-check: 197 = 11.1% | at 1 mark: 146
```

Reading the output:
- Line 1: the statements, the options and the two check paragraphs in `question.json` are the bank's, word for word. The answer line differs from the bank's only in spaces around the bold marks ("(D)   **… true. **" in the bank).
- Line 4: the two verdicts give (D), and (A), (B), (C) all need A to be true. "Both false" has no option.
- Line 5: the pattern's share in the guide (11.1%, 146 of 197 at 1 mark) matches `data/pyq-bank`.

**Facts, each against its source:**

| Fact in the copy | Source | Result |
|---|---|---|
| Cars and refrigerators are durable goods; they last for many years | NCERT *Introductory Macroeconomics*, Chapter 2, page 11 (Reprint 2026-27): "some commodities like television sets, automobiles or home computers ... are also durable. That is, they are not extinguished by immediate or even short period consumption; they have a relatively long life as compared to articles such as food or even clothing." | right |
| They are durable whether households or firms use them | Same page: consumer durables have "one characteristic in common with capital goods – they are also durable". Page 10: capital goods are "goods that are of durable character which are used in the production process". | right |
| Consumer durable goods are used by households, capital goods by firms; only the end users differ | Pages 10 and 11: consumption goods are "consumed when purchased by their ultimate consumers"; capital goods are those "in which a productive enterprise has invested". Page 12: "capital goods or consumer durables once produced do not wear out or get consumed in a delineated time period." | right |
| The answer is (D) | CBSE Marking Scheme 2026-27, Economics (030), answer 7: "(D) Assertion (A) is false, but Reason (R) is true." [1] | matches |
| The question's wording | CBSE Sample Question Paper 2026-27, Economics (030), Q7: same Assertion, Reason and four options | matches |

Where the sources were read:
- NCERT: the chapter PDF from ncert.nic.in (`textbook/pdf/leec102.pdf`), text taken out with PyMuPDF and searched for "durable". `pipeline/tools/ncert.py` does not hold Economics.
- CBSE: `Economics-SQP.pdf` and `Economics-MS.pdf` from cbseacademic.nic.in (`web_material/SQP/ClassXII_2026_27/`), the folder named in `pipeline/research/pyq-sources.md`.
- The bank's page text (`data/sme-cbq/pages/economics/text.txt`, lines 43 to 57) agrees with `data/sme-cbq/raw/economics.md`.

The past-year bank agrees with the same ideas (`data/pyq-bank/out/economics.json`): `economics-ch01-q004` (a car bought by a household is a durable consumer good), `economics-ch01-q057` (a car used as a taxi and a refrigerator in a hotel are capital goods), `economics-ch01-q049` (cars and refrigerators as examples of durable consumption goods). This question itself is not in the past-year bank.

## 10. Words a student may not know

| Word | Meaning for the word card |
|---|---|
| Durable | lasting for a long time; used again and again for years |
| Non-durable | used up in one use or in a short time, like milk or bread |
| Consumer durable goods | long-lasting goods that a household buys for its own use, like a car, a refrigerator, a television set |
| Capital goods | long-lasting goods that a firm uses to produce other goods and services, like machines and tools |
| End user | the one who finally uses the good: a household or a firm |
| Household | a family that buys goods for its own use |
| Firm | a business that produces goods or services |
| Regardless of | whoever it may be; it makes no difference |
| Feature | a quality that something has |
| Assertion; Reason | Assertion: a statement to be judged. Reason: a second statement, which may or may not explain the first |
