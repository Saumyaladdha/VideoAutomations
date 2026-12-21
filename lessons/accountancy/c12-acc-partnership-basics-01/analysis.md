# Analysis: c12-acc-partnership-basics-01

Accountancy, Class 12 · Chapter 1, Accounting for Partnership: Basic Concepts · Assertion–Reason · 1 mark · teachers' bank Q2 (pages 1 and 2)

**Status: clear to plan.** The question is not ambiguous and is inside the syllabus. The teachers' model answer has **no error**: the three checks and the answer (A) are right. Every sentence was checked against the NCERT chapter and against the past-year bank (part 9). The copy below is the teachers' answer, word for word, in their order.

Five things to know first (none is an error, nothing is changed):

1. **The answer line.** The bank writes only "Answer: (A)". The board adds the option's words (guide, section 2, Q2). The option as printed makes the line 117 characters; a wrapped line holds 110. So the line uses the guide's short form, which is the printed option with "Assertion (A)" written as "A" and "Reason (R)" as "R". The word stays **"correct"**, as this paper prints it, not "true".
2. **The source.** `question.json` says "Competency-based question · teachers' bank", and the bank's page (p001.png, read) prints no year for it. `data/pyq-bank/out/accountancy.json` holds the same question, with the same four options and the same answer, as `accountancy-ch01-q133` (2025, Set 67/4/1). The lesson shows only what `question.json` says unless intake is changed.
3. **How far it is competency-based.** The past-year bank marks this very question `cbq: no` ("a standard memorised line"). It sits in the teachers' competency bank all the same. What can be tested beyond memory is said in part 1; the ask should use it.
4. **One exception Sir must not talk over.** A deed can say that salary is to be treated as a charge. NCERT has such a question (exercise, numerical question 5, page 38: "As per partnership deed, salary and interest on capital appropriation treated as charge on profit"; the answer is a loss shared by the partners). A and R state the general rule, and the answer stays (A). Sir should not say "always" or "kabhi nahi" about it, and the exception does not go on the board.
5. **Check A already leans on the reason.** The teachers' Check A says salary "is allowed only out of profits, **so** it is shown on the debit side of the Profit and Loss Appropriation Account". That is the idea of R. Once Check A is on the board, the Link is nearly given away. This decides where the one ask can sit (part 7).

## 1. Pattern and format

- **Pattern: `misconception-check`** (group: Reasoning). Two statements are given; the student judges each one and then judges whether the second is the reason for the first. `question.json` and the past-year bank both mark it so. In Accountancy this pattern is 3.8% of past-year questions, 78 of them at 1 mark (guide, section 4).
- **Format: `assertion-reason`** (guide, section 2, row "Assertion–Reason (Q2)"; `formats.md`). The copy is Check A → Check R → Link → Answer with the option's words. No Given block, no working note, no account, no number.
- **What makes it competency-based.** The concept is the test that separates a **charge against profit** from an **appropriation of profit**: a charge must be paid whether there is profit or not, and comes off in the Profit and Loss Account; an appropriation is a division of profit among the owners, and is shown in the Profit and Loss Appropriation Account. The situation is the word **salary**. Everywhere else in the subject (Class 11 final accounts) salary is an expense in the Profit and Loss Account. Here the person paid is an owner, so the same word lands in a different account. The student must run the test on the item instead of going by its name, and must then decide that R is the cause of A and not just a second true line. As printed, the pair is close to a textbook line (note 3 above). The lesson can still make the student **use** the test: on items the question does not name (rent paid to a partner, interest on a partner's loan, a manager's commission), or on the (A) against (B) decision.
- **Length:** 1 mark, so 40 to 100 s on the main path and exactly 1 ask (`pipeline/shared/subjects.py` → `LENGTH`; the Accountancy profile changes only the 6-mark row). 3 to 6 lines on the copy: this copy has 4 blocks.

## 2. Answer

**Answer: (A) Both A and R are correct and R is the correct explanation of A.** [1]

Partners' salary is debited to the Profit and Loss Appropriation Account, and it goes there because it is an appropriation of profit, not a charge against profits.

## 3. The copy, line by line

The teachers' model answer, in their order and their words. Each check is a `point`: the head carries the verdict, the text is their sentence. Their closing words "A is correct.", "R is correct." and "So R correctly explains A." move into the heads, as the guide does (section 2, Q2). Checked in part 9: head and text together give back each model line.

| # | Block | Head | Text on the board | Mark |
|---|---|---|---|---|
| 1 | `point` | Check A: correct | Salary to a partner is allowed only out of profits, so it is shown on the debit side of the Profit and Loss Appropriation Account, not in the Profit and Loss Account. | none |
| 2 | `point` | Check R: correct | An appropriation is a division of profit among the owners; a charge (like rent or interest on a partner's loan) must be paid whether there is profit or not. Partners' salary is an appropriation. | none |
| 3 | `point` | Link: R explains A | Salary goes to the Appropriation Account **because** it is an appropriation. | none |
| 4 | `write`, `"wrap": true`, green | | Answer: (A) Both A and R are correct and R is the correct explanation of A. | **1** |

Marks: 0 + 0 + 0 + 1 = **1**, the question's marks. The bank puts its [1] on the answer line. In the examination only the option earns the mark; the three checks are the reasoning the teachers want the student to run through.

Notes for the writer:
- Heads are 16, 16 and 18 characters (limit 48). Texts are 166, 194 and 72 characters (limit 200): Check R has 6 characters to spare, so not a word can be added to it. The answer line is 75 characters (limit 110 for a wrapped line), so it is a `write` with `"wrap": true`, as the guide shows.
- "**because**" in the Link is the teachers' own bold. Other bold is not needed. If the planner wants the keywords to stand out, the words an examiner looks for are: "only out of profits", "debit side", "division of profit among the owners", "whether there is profit or not".
- Names as the question spells them: "Profit and Loss Appropriation Account" and "Profit and Loss Account" in full on the board; the teachers shorten to "the Appropriation Account" only in the Link. No "P&L", no "A/c" in these sentences (the teachers write "Account").
- The copy is 103 words for 1 mark. Sir does not read the points aloud; he says one or two sentences while each is written. This is the tight spot of the lesson (`question.json` → `challenge`): about 430 characters are written in at most 100 s. Nothing may be cut from the teachers' sentences silently; if a point has to be shortened for time, that is a change to report, not to make.
- No Section number: the bank writes none for this question (guide, section 3, "Deed, case, law").
- Sir says "debit", "account", "P and L Appropriation account". He never calls debit "minus".

## 4. Concepts

Two ideas, both from NCERT Class 12 Accountancy, Part I, Chapter 1 (Reprint 2026-27), section 1.5:

1. **Charge against profit, appropriation of profit.** A charge is an expense of the business: it is paid whether there is profit or not, and it is debited to the Profit and Loss Account before the net profit is struck (rent paid to a partner, interest on a partner's loan, a manager's commission). An appropriation is a division of the profit already earned among the partners: it exists only when there is profit (partners' salary, partners' commission, interest on capital, the share of profit).
2. **The Profit and Loss Appropriation Account.** It is "merely an extension of the Profit and Loss Account" and "shows how the profits are appropriated or distributed among the partners". It starts with the net profit. Partners' salary is on its debit side: "Profit and Loss Appropriation A/c Dr. To Salary to Partner's A/c".

What the student must already know: a Profit and Loss Account gives the net profit after all expenses; what "debited" means; that a partner is an owner, not an employee; that salary is allowed to a partner only when the deed provides for it.

How to test the Link (guide, section 4: "both true, R not the reason" is the usual trap): read it as one sentence, "A **because** R". "Partners' salary is debited to the Profit and Loss Appropriation Account and not to the Profit and Loss Account **because** it is an appropriation of profit and not a charge." It reads true, and the two halves of A answer the two halves of R:

| In A | In R |
|---|---|
| "debited to Profit and Loss Appropriation Account" | "an appropriation of profit" |
| "and not to Profit and Loss Account" | "it is not a charge against profits" |

So it is (A), not (B).

Cut (the question does not ask for them): the format of the Appropriation Account, the journal entries, interest on capital and drawings, the rule for a year of loss as a topic of its own, the Act's provisions, any amount.

## 5. The trap

For this pattern the trap is always the same: **both statements are correct, and the student must still decide whether R is the reason for A.** Here it bites on these words of the question:

- **"salary"** in "Partners' salary is debited to …". The word pulls the student to the Profit and Loss Account, where every other salary goes. The deciding word is the one before it, **"Partners'"**: an owner is being paid, out of profit.
- **"and not to Profit and Loss Account"** in A, and **"it is not a charge against profits"** in R. Each statement carries a "not". A student who is unsure of the word "charge" reads the "not" in R as the false part and marks (C).
- **"is the correct explanation of"** in option (A) against **"is not the correct explanation of"** in option (B). R looks like a definition, a second fact about salary, and not like a cause. A student who sees it so marks (B).

There is no word that makes a statement false. Both are correct and the answer is the plain (A). The danger is talking oneself out of it.

## 6. Real mistakes

| # | What the student thinks | What it produces |
|---|---|---|
| 1 | "Both lines are correct, but R only says what kind of item salary is. The **reason** salary is shown there is that the partnership deed allows it." The deed explains why salary is allowed at all, not which account shows it. | **(B)** |
| 2 | "Salary is a **fixed** amount, due every month whether the firm earns or not, like an employee's. So it is a charge. R is incorrect; but I remember the format, salary is in the Appropriation Account." | **(C)** |
| 3 | "Salary is an **expense**. Expenses are debited to the Profit and Loss Account, as in Class 11." The partner is treated as an employee: A is taken as incorrect, and R with it. | **(D)** |
| 4 | "The partner **receives** the salary, so it is credited, not debited." The credit to the Partner's Capital Account is mixed up with the debit to the Appropriation Account. A is taken as incorrect and R as correct; no option says that, so the student falls back on (D) or guesses. | **(D)**, or a guess |
| 5 | "**Anything paid to a partner** is an appropriation: salary, commission, interest on capital, rent, interest on his loan." The option comes out right here, but the rule is wrong: rent paid to a partner and interest on a partner's loan are charges. This is the wrong card in a sort, and it costs marks in the 6-mark account (bank Q6). | (A) by luck; a wrong bin for rent and loan interest |
| 6 | Reads the "not … not" of A and R as cancelling, or mixes up the letters: writes only "(A)" or "(B)" with no words, or rewords the option. A wrong or unclear letter with no text loses the mark. | the mark at risk on the answer line |

Facts behind the nudges, all checked in part 9:
- Mistake 1: salary is allowed only if the deed provides for it (NCERT 1.2.1(e)). That is true, and it is a different question from where the salary is shown.
- Mistake 2: partners' salary is not due in a year of loss. NCERT, page 9: "In case firm suffers a loss, no interest on capital, salary, remuneration is to be allowed to partners." An employee's salary is due in any year. That is the whole difference.
- Mistake 3: the Appropriation Account starts with the net profit as per the Profit and Loss Account; partners' salary is debited after that point (NCERT 1.5.1).
- Mistake 4: there are two entries. Salary to Partner A/c Dr. To Partner's Capital A/c; then Profit and Loss Appropriation A/c Dr. To Salary to Partner's A/c (NCERT page 9, entry 4). The partner's own account is credited; the Appropriation Account is debited. A speaks of the second.
- Mistake 5: NCERT page 15: "Payment of Rent to Reena is an expense for the business. Hence, it is [charge] against profits." Past paper 2023, Set 67/3/1 (`accountancy-ch01-q134`): "Interest on partners' loan is debited to Profit and Loss Account" because it "is a charge against profits".

## 7. Where marks are won or lost

Only line 4 carries the mark. Three decisions stand behind it: is A correct, is R correct, does R explain A. The lesson has **one ask** (part 1), and it must be a signature interaction.

| Line | Decision | Ask? |
|---|---|---|
| 1 Check A | is partners' salary debited to the Appropriation Account? | Not by itself. Most students know the format. Mistakes 3 and 4 live here. |
| 2 Check R | charge or appropriation? | **The concept of the question.** Mistakes 2 and 5. |
| 3 Link | does R explain A? | **Where the option is won or lost:** (A) against (B). Mistake 1. |
| 4 Answer, 1 mark | the option, with its words | The marked line. `exam-first.md`: the final answer is the student's. |

Because Check A already contains the reason (note 5 at the top), an ask placed after the checks are written is an ask whose answer is on the board (reviewer's list, item 12). So the ask comes **before** the verdict heads and the Link are written. Two ways fit; the planner chooses one.

- **Way 1: the option, with a bet** (`mcq`, `"bet": true`, the four options as printed). Sir first reads A and R on the question card, underlines the two halves of each, and says the test in one sentence each (a charge is paid profit ho ya na ho; an appropriation comes only out of profit). Then the student picks the option. After the answer, the three points and the answer line are written as the reason. This keeps the marked line in the student's hands. Wrong options: (B) mistake 1, (C) mistake 2, (D) mistakes 3 and 4. The printed order of the options cannot change, so the right one is first.
- **Way 2: sort, Charge / Appropriation, before the checks** (the guide's own suggestion for this pattern). The student uses the test on items the question does not name; "Partners' salary" is one of the cards, so the sort settles R. Sir then writes the three points and the answer line. The option itself is then Sir's, which bends "the final answer is the student's"; the guide allows it for this pattern.

A `two` ask also fits Way 1's place (one student: "(A), salary comes out of profit, so Appropriation"; the other: "(B), both correct, but the reason is the deed"), if its lines can be kept short.

Cards checked for a sort (each one a debit item; three to six are used):

| Card | Bin | Source |
|---|---|---|
| Partners' salary | Appropriation | NCERT 1.5.1, entry 4; the question's R |
| Interest on partners' capital | Appropriation | NCERT 1.5.1, entry 2; proforma, Fig. 1.3 |
| Commission to a partner | Appropriation | NCERT 1.5.1, entry 5; proforma, Fig. 1.3 |
| Rent paid to a partner | Charge | NCERT page 15, note; the teachers' Check R |
| Interest on a partner's loan | Charge | NCERT Illustration 4; PYQ 2023 Set 67/3/1; the teachers' Check R |
| Manager's commission | Charge | NCERT Illustration 4 (taken off before the Appropriation Account) |

Not for a card: interest on drawings (it is on the credit side of the Appropriation Account: neither a charge nor an appropriation to a partner) and drawings (not in either account).

Statements checked for a true/false use (a `lightning` round, or a nudge):

| Statement | Verdict | Source |
|---|---|---|
| Partners' salary is shown on the debit side of the Profit and Loss Appropriation Account. | True | NCERT page 9, entry 4(b); page 35, summary point 5 |
| Partners' salary is allowed only if the partnership deed provides for it. | True | NCERT 1.2.1(e) |
| In a year of loss, salary is still allowed to a partner. | False | NCERT page 9, note (unless the deed makes it a charge) |
| Interest on a partner's loan is an appropriation of profit. | False | PYQ 2023 Set 67/3/1; NCERT Illustration 4 |
| Rent paid to a partner for his building is a charge against profit. | True | NCERT page 15, note |
| The Profit and Loss Appropriation Account starts with the net profit. | True | NCERT 1.5.1 |

Changes of R that give the other letters, with A as printed (for a closing line or a nudge, not for the board):
- R′: "Salary is allowed to a partner only if the partnership deed provides for it." Correct, but not the reason → (B).
- R′: "Partners' salary is a charge against profits." Incorrect → (C).

Never asked: which side "debit" is, the meaning of "Assertion", anything about the format of the account, any number, anything already written on the board.

## 8. Figures and tables

- **Figure: none.** `figure_needs` is empty, and the guide (section 6) says a lesson of this kind needs none.
- **Table or account: none.** `answer_tables` is empty. The guide's "Cut" for this pattern is "drawing the account": no Profit and Loss Appropriation Account, no journal entry and no amount goes on the board. The copy is three points and one line.
- **Question card.** A and R go in `question.text` as printed, each on its own line, then "Choose the correct option from the following :"; the four options in `options`, with their letters, unchanged. They are 109, 114, 58 and 52 characters, so each sits on its own row and the card is tall at 360 × 640: the screen reviewer should look at it first. Pieces to mark, `underline` for the statements' halves and `highlight` for what is asked, never `circle`:
  - `[[dr|debited to Profit and Loss Appropriation Account]]` and `[[notpl|not to Profit and Loss Account]]`: the two halves of A
  - `[[app|an appropriation of profit]]` and `[[notchg|not a charge against profits]]`: the two halves of R
  - `[[ask|Choose the correct option]]`: what is asked
- **What must not be visible before the ask:**
  - Way 1 (the option): the three heads ("Check A: correct", "Check R: correct", "Link: R explains A"), the text of Check A (it holds the reason), the answer line, and any tick or colour on option (A) of the question card.
  - Way 2 (the sort): the text of Check R (it names rent and interest on a partner's loan as charges and salary as an appropriation, which are three of the cards), and the answer line.
  - At no time: a year or paper code, a Section number, an amount.

## 9. Checks

**The teachers' answer, sentence by sentence, against NCERT.** The look-up tool `pipeline/tools/ncert.py` holds only Physics, Chemistry and Biology, so the official chapter PDF was read instead: NCERT Class 12 Accountancy, Part I (Partnership Accounts), Chapter 1 "Accounting for Partnership: Basic Concepts", `ncert.nic.in/textbook/pdf/leac101.pdf`, Reprint 2026-27, 47 pages (text taken out with PyMuPDF; page numbers are the printed ones).

| The teachers' words | NCERT | Verdict |
|---|---|---|
| "Salary to a partner is allowed only out of profits" | page 9, note under the journal entries: "In case firm suffers a loss, no interest on capital, salary, remuneration is to be allowed to partners." | right |
| "it is shown on the debit side of the Profit and Loss Appropriation Account" | page 9, entry 4(b): "Profit and Loss Appropriation A/c Dr. To Salary to Partner's A/c". Fig. 1.3 lists "Salary to Partner" on the debit side. Page 35, summary: "It is usually debited with interest on capital and salary/commission allowed to the partners" | right |
| "not in the Profit and Loss Account" | page 8, 1.5.1: "Profit and Loss Appropriation Account is merely an extension of the Profit and Loss Account … All adjustments in respect of partner's salary, partner's commission, interest on capital, interest on drawings, etc. are made through this account. It starts with the net profit/net loss as per Profit and Loss Account." | right |
| "An appropriation is a division of profit among the owners" | page 8, 1.5.1: "It shows how the profits are appropriated or distributed among the partners." | right |
| "a charge (like rent …) must be paid whether there is profit or not" | page 15, note to question 2: "Payment of Rent to Reena is an expense for the business. Hence, it is change against profits." ("change" is a misprint for "charge" in the book.) | right |
| "a charge (like … interest on a partner's loan)" | Illustration 4, pages 13 and 14: profit ₹ 22,250, a partner's loan of ₹ 50,000 "without any agreement", manager's commission ₹ 5,000; the Appropriation Account opens with ₹ 14,250, that is, after the commission and 6% on the loan are taken off (recomputed below). Past paper 2023, Set 67/3/1: loan interest "is a charge against profits … allowed even if the firm suffers a loss". | right |
| "Partners' salary is an appropriation." | all of the above; also 1.2.1(e), page 4: "No partner is entitled to get salary or other remuneration … unless there is a provision for the same in the Partnership Deed." | right |
| "Salary goes to the Appropriation Account because it is an appropriation." | the past-year bank's solution to the same question (2025, Set 67/4/1): "Partners' salary is an appropriation of profit, so it is debited to the Profit and Loss Appropriation Account." | right |
| "Answer: (A)" | the same solution: "(A) Both Assertion (A) and Reason (R) are correct and Reason (R) is the correct explanation of Assertion (A)." | right |

The exception in note 4: NCERT page 38, numerical question 5 (Rakhi and Shikha), "As per partnership deed, salary and interest on capital appropriation treated as charge on profit"; answer "Loss transferred to Rakhi's Capital Rs. 34,720 and Shikha's Capital Rs. 52,080" (recomputed below). NCERT does not print the words "charge against profits" as a definition anywhere in the chapter; the two places above (page 15 and page 38) are its only uses of "charge" in this sense.

Not re-checked in a book: that an employee's salary is debited to the Profit and Loss Account (Class 11, financial statements). It is used only in the nudge for mistake 3; Illustration 4 shows the same thing for a manager's commission.

**The bank's page.** `data/sme-cbq/pages/accountancy/p001.png` and `p002.png` were read: the two statements, the four options, the three checks and "Answer: (A) [1]" match `question.json` word for word. No year is printed for Q2.

**The copy, the sources and the figures of the NCERT examples** (Python, run from the project root):

```python
import json, re, collections
L = 'lessons/accountancy/c12-acc-partnership-basics-01/'
q = json.load(open(L + 'question.json'))

# 1. The copy: the teachers' model answer as board blocks (guide section 2, Q2)
copy = [
 ('point', 'Check A: correct', "Salary to a partner is allowed only out of profits, so it is shown on the debit side of the Profit and Loss Appropriation Account, not in the Profit and Loss Account.", None),
 ('point', 'Check R: correct', "An appropriation is a division of profit among the owners; a charge (like rent or interest on a partner's loan) must be paid whether there is profit or not. Partners' salary is an appropriation.", None),
 ('point', 'Link: R explains A', "Salary goes to the Appropriation Account **because** it is an appropriation.", None),
 ('write wrap green', None, "Answer: (A) Both A and R are correct and R is the correct explanation of A.", '1'),
]
ma = [m['line'] for m in q['model_answer']]
tails = [' A is correct.', ' R is correct.', ' So R correctly explains A.']
labels = ['**Check A:** ', '**Check R:** ', '**Link:** ']
for i in range(3):
    kind, head, text, mark = copy[i]
    same = ma[i] == labels[i] + text + tails[i]
    plain = text.replace('**', '')
    print(f'{kind:6} head {len(head):2} (limit 48)  text {len(plain):3} (limit 200)  model line {i+1} = label + text + "{tails[i].strip()}": {same}')
    assert same and len(head) <= 48 and len(plain) <= 200
kind, head, text, mark = copy[3]
print(f'{kind}: {len(text)} chars (wrapped line limit 110), mark {mark}')
assert len(text) <= 110
print('bank answer line:', ma[3], '| mark', q['model_answer'][3]['mark'])
print('marks on the copy:', sum(int(c[3]) for c in copy if c[3]), '| question marks:', q['marks'])
assert sum(int(c[3]) for c in copy if c[3]) == q['marks']
print('blocks on the copy:', len(copy), '(a 1-mark copy has 3 to 6)')
print('words on the copy:', sum(len((c[2]).replace('**', '').split()) + len((c[1] or '').split()) for c in copy))

# 2. The answer line against option (A) as printed
optA = q['question']['options'][0]
full = 'Answer: ' + optA
print('option (A) as printed:', len(optA), 'chars; "Answer: " + option =', len(full), 'chars (limit 110) -> does not fit:', len(full) > 110)
short = re.sub(r'Assertion \(A\)', 'A', optA); short = re.sub(r'Reason \(R\)', 'R', short)
print('short form = printed option with "Assertion (A)" -> "A", "Reason (R)" -> "R":', 'Answer: ' + short == text)
print('option lengths on the question card:', [len(o) for o in q['question']['options']])

# 3. question.json against the bank file and against the past-year bank
raw = open('data/sme-cbq/raw/accountancy.md').read()
for para in q['question']['text'].split('\n'):
    assert para in raw, para
for o in q['question']['options']:
    assert o in raw, o
for m in ma:
    assert m.split(':**')[1].strip()[:60] in raw, m
print('question, four options and four answer lines found in data/sme-cbq/raw/accountancy.md: True')
py = json.load(open('data/pyq-bank/out/accountancy.json'))['questions']
norm = lambda s: re.sub(r'[^a-z]', '', s.lower())
hit = [x for x in py if norm("Partners' salary is debited to Profit and Loss Appropriation Account") in norm(x['question'])]
for h in hit:
    print('past-year bank:', h['id'], '|', h['year'], h['set'], '| form', h['form'], '| nature', h['nature'], '| cbq', h['cbq'])
    print('   solution:', ' '.join(h['solution'].split()))
    for o in q['question']['options']:
        assert norm(o) in norm(h['question']), o
    print('   the four options are the same as in question.json: True')
twin = [x for x in py if x['id'] == 'accountancy-ch01-q134'][0]
print('twin question:', twin['id'], '|', twin['year'], twin['set'], '|', ' '.join(twin['question'].split())[:150])
print('   solution:', ' '.join(twin['solution'].split())[:215])
ar = [x for x in py if x.get('form') == 'assertion-reason']
c = collections.Counter((re.search(r'Answer:\s*\(([A-D])\)', x.get('solution') or '') or [None, '?'])[1] for x in ar)
print('Accountancy assertion-reason PYQs:', len(ar), '| chapter 1:', sum(x['ch'] == 1 for x in ar), '| correct letters:', dict(sorted(c.items())))

# 4. The logic of the four options
A_true = True    # NCERT 1.5.1, entry 4(b): Profit and Loss Appropriation A/c Dr. To Salary to Partner's A/c
R_true = True    # NCERT 1.5.1: appropriated among the partners; note: no salary in a loss
R_explains_A = True
table = {'(A)': A_true and R_true and R_explains_A, '(B)': A_true and R_true and not R_explains_A,
         '(C)': A_true and not R_true, '(D)': (not A_true) and (not R_true)}
print('truth of each option:', table)
assert [k for k, v in table.items() if v] == ['(A)']
print('"A incorrect, R correct" is not among the four options:', not any('(A) is incorrect' in o for o in q['question']['options']))

# 5. NCERT Illustration 4 (Amitabh and Babul): which items come off before the Appropriation Account
profit, mgr_comm, loan = 22250, 5000, 50000
loan_int = loan * 6 // 100
opening = profit - mgr_comm - loan_int
print('NCERT Illustration 4: 22,250 - manager commission 5,000 - interest on partner loan', loan_int, '=', opening, '(NCERT opens the Appropriation A/c with 14,250)')
assert opening == 14250
sal, ioc_a, ioc_b = 2500, 50000 * 6 // 100, 30000 * 6 // 100
div = opening - sal - ioc_a - ioc_b
print('   appropriations inside it: salary', sal, '+ interest on capital', ioc_a, '+', ioc_b, '-> divisible', div, '-> 3 : 2 =', div * 3 // 5, div * 2 // 5, '(NCERT: 6,950; 4,170; 2,780)')
assert (div, div * 3 // 5, div * 2 // 5) == (6950, 4170, 2780)

# 6. NCERT exercise, numerical question 5 (Rakhi and Shikha): the deed makes salary a charge
p, sal5, ioc5 = 23200, 5000 * 12, (200000 + 300000) * 10 // 100
loss = p - sal5 - ioc5
print('NCERT exercise Q5: 23,200 - salary', sal5, '- interest on capital', ioc5, '=', loss, '-> 2 : 3 =', loss * 2 // 5, loss * 3 // 5, '(NCERT answer: loss 34,720 and 52,080)')
assert (loss * 2 // 5, loss * 3 // 5) == (-34720, -52080)

# 7. Screen rules on the copy (subjects/accountancy/profile.json never_on_screen)
prof = json.load(open('subjects/accountancy/profile.json'))
bad = [(pat, why) for pat, why in prof.get('never_on_screen', []) for c_ in copy for t in (c_[1] or '', c_[2]) if re.search(pat, t)]
print('never_on_screen hits on the copy:', bad)
```

Output:

```
point  head 16 (limit 48)  text 166 (limit 200)  model line 1 = label + text + "A is correct.": True
point  head 16 (limit 48)  text 194 (limit 200)  model line 2 = label + text + "R is correct.": True
point  head 18 (limit 48)  text  72 (limit 200)  model line 3 = label + text + "So R correctly explains A.": True
write wrap green: 75 chars (wrapped line limit 110), mark 1
bank answer line: **Answer:** (A) | mark 1
marks on the copy: 1 | question marks: 1
blocks on the copy: 4 (a 1-mark copy has 3 to 6)
words on the copy: 103
option (A) as printed: 109 chars; "Answer: " + option = 117 chars (limit 110) -> does not fit: True
short form = printed option with "Assertion (A)" -> "A", "Reason (R)" -> "R": True
option lengths on the question card: [109, 114, 58, 52]
question, four options and four answer lines found in data/sme-cbq/raw/accountancy.md: True
past-year bank: accountancy-ch01-q133 | 2025 Set 67/4/1, | form assertion-reason | nature misconception-check | cbq no
   solution: Answer: (A) Both Assertion (A) and Reason (R) are correct and Reason (R) is the correct explanation of Assertion (A). Explanation: Partners' salary is an appropriation of profit, so it is debited to the Profit and Loss Appropriation Account.
   the four options are the same as in question.json: True
twin question: accountancy-ch01-q134 | 2023 Set 67/3/1, | Assertion (A): Interest on partners' loan is debited to Profit and Loss Account. Reason (R): Interest on partners' loan is a charge against profits. (
   solution: Answer: (C) Both Assertion (A) and Reason (R) are correct. Explanation: Interest on partners' loan is a charge against profits, so it is debited to the Profit and Loss Account and is allowed even if the firm suffers
Accountancy assertion-reason PYQs: 46 | chapter 1: 15 | correct letters: {'A': 20, 'B': 5, 'C': 10, 'D': 11}
truth of each option: {'(A)': True, '(B)': False, '(C)': False, '(D)': False}
"A incorrect, R correct" is not among the four options: True
NCERT Illustration 4: 22,250 - manager commission 5,000 - interest on partner loan 3000 = 14250 (NCERT opens the Appropriation A/c with 14,250)
   appropriations inside it: salary 2500 + interest on capital 3000 + 1800 -> divisible 6950 -> 3 : 2 = 4170 2780 (NCERT: 6,950; 4,170; 2,780)
NCERT exercise Q5: 23,200 - salary 60000 - interest on capital 50000 = -86800 -> 2 : 3 = -34720 -52080 (NCERT answer: loss 34,720 and 52,080)
never_on_screen hits on the copy: []
```

What it shows:
- Head and text of each point give back the teachers' line exactly; lengths are inside the limits; the marks add up to 1.
- The printed option does not fit the answer line (117 against 110); the short form is the printed option with only the two labels shortened.
- The question, the options and the answer are the bank's, and the same question in the past-year bank has the same answer.
- Only option (A) is true. "A incorrect, R correct" is not offered, which is why mistake 4 ends in (D) or a guess.
- NCERT's own example takes interest on a partner's loan and a manager's commission off before the Appropriation Account (charges) and shows the partner's salary inside it (appropriation). The amounts are NCERT's; none of them goes on the board.

## 10. Words a student may not know

| Word | Meaning for the word card |
|---|---|
| Assertion | a statement that is claimed to be correct |
| Reason | a second statement, offered as the cause of the first |
| correct explanation | R is why A happens: "A because R" reads true |
| partners' salary | an amount a partner gets for working in the firm, only if the deed allows it |
| appropriation of profit | a division of the profit already earned among the partners |
| charge against profits | an expense that must be paid whether there is profit or not |
| Profit and Loss Account | the account that takes all expenses from income and gives the net profit |
| Profit and Loss Appropriation Account | the extension of the Profit and Loss Account that shows how the net profit is divided among the partners |
| debited | written on the debit (left) side of an account |
| partnership deed | the written agreement among the partners |
