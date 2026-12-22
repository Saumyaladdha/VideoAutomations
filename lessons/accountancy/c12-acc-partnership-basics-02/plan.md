# Plan: c12-acc-partnership-basics-02

Accountancy, Class 12 · Chapter 1, Accounting for Partnership: Basic Concepts · 4 marks (1 × 4) · teachers' bank Q5 · pattern `situation-application` · format `case` · topic "Interest on capital against profit"

**Answer of record** (teachers' model answer; the analysis found no error): (i) `Answer: (D) ₹ 30,000` · (ii) `Answer: (C) Nil` · (iii) `Answer: (B) ₹ 30,000` · (iv) `Answer: (C) Nil`.

**In one line:** one firm is seen in three years (a short profit, a big profit, a loss). Sir reads the case, writes the routine lines, and the student takes one decision in each part: marks a wrong copy of part (i) (`examine`), gives the value of part (ii) (`tiles`), chooses the working of part (iii) (`mcq`) and decides part (iv) (`mcq`). The copy is the guide's layout for Q5, line for line.

## 1. Marks table

The examiner gives 1 mark to each answer line. Each needs one decision, and the four decisions are different.

| Part | Line that carries the mark | Marks | The decision behind it | Who |
|---|---|---|---|---|
| (i) | L7 `Answer: (D) ₹ 30,000` | 1 | the short profit is divided in the ratio of interest due, not 2 : 1 | **student**: ask 1, `examine` (finds the wrong ratio and the wrong value in a copy); Sir then writes L5 to L7 |
| (ii) | L10 `Answer: (C) Nil` | 1 | the whole profit has gone as interest, so nothing is left to share | **student**: ask 2, `tiles` (the value itself) |
| (iii) | L15 `Answer: (B) ₹ 30,000` | 1 | interest comes off first; Babita is the "1" of 2 : 1 | **student**: ask 3, `mcq` (the working) |
| (iv) | L18 `Answer: (C) Nil` | 1 | the deed gives a rate, but a loss year allows nothing | **student**: ask 4, `mcq` (the decision) |

All four mark lines follow from a student's decision; the last answer of the question is the student's. Sir does without asking: capital × 10% (L2, L3), the total due against the profit (L4), the subtraction (L12, L13). Marks on the copy: 1 + 1 + 1 + 1 = 4.

## 2. The copy on the board (fixed: do not reword, do not add lines)

Guide, section 2, "Q5 · Case-based · 4 marks". Blue working, green answer lines, no red line, no Given block, no table, no account.

| # | Block | Text | Mark | Written |
|---|---|---|---|---|
| L1 | `heading` | `(i) Interest on capital allowed to Abha` | | s02, at 0 |
| L2 | `write` | `Abha: ₹ 5,00,000 × 10% = ₹ 50,000` | | s02, at 1.4 |
| L3 | `write` | `Babita: ₹ 10,00,000 × 10% = ₹ 1,00,000` | | s02, at 2.4 |
| L4 | `write`, `wrap` | `Total due ₹ 1,50,000, but the profit is only ₹ 90,000.` | | s03, at 1.4 |
| L4a | `write`, `wrap` | `Interest on capital is an appropriation, so it cannot exceed the profit.` | | s03, at 2.4 (round 1, examiner fix 3: the model answer gives "appropriation" as the reason) |
| L5 | `write` | `Ratio of interest due = 1 : 2` | | s04, `"ok:1.6"` |
| L6 | `write` | `Abha = ₹ 90,000 × {1/3} = ₹ 30,000` | | s04, `"ok:2.3"` |
| L7 | `write`, green | `Answer: (D) ₹ 30,000` | `"1"` | s04, `"ok:3.4"` |
| L8 | `heading` | `(ii) Babita's share in profit` | | s05, at 0 |
| L9 | `write`, `wrap` | `The entire ₹ 90,000 goes as interest on capital (Abha ₹ 30,000, Babita ₹ 60,000). Nothing is left to share.` | | s05, `"ok:1.2"` |
| L10 | `write`, green | `Answer: (C) Nil` | `"1"` | s05, `"ok:3.3"` |
| L11 | `heading` | `(iii) If the profit had been ₹ 2,40,000` | | s06, at 0 |
| L11a | `write`, `wrap` | `Profit ₹ 2,40,000 is more than the full interest of ₹ 1,50,000, so full interest is allowed.` | | s06, at 1.3 (round 1: the model answer's own first line for (iii)) |
| L12 | `write` | `Remaining = ₹ 2,40,000 − ₹ 1,50,000` | | s07, `"ok:1.2"` |
| L13 | `write`, `indent` 1 | `= ₹ 90,000` | | s07, `"ok:1.7"` |
| L14 | `write` | `Babita = ₹ 90,000 × {1/3} = ₹ 30,000` | | s07, `"ok:2.4"` |
| L15 | `write`, green | `Answer: (B) ₹ 30,000` | `"1"` | s07, `"ok:3.3"` |
| L16 | `heading` | `(iv) If the firm had a loss of ₹ 30,000` | | s08, at 0 |
| L17 | `write`, `wrap` | `Interest on capital comes only out of profits: none in a loss year, even if the deed provides for it.` | | s08, `"ok:1.2"` |
| L18 | `write`, green | `Answer: (C) Nil` | `"1"` | s08, `"ok:3.3"` |

- Lengths were checked in the analysis (section 9): plain lines 44 or less, marked lines 40 or less, wrapped lines 110 or less. 16 written lines and 4 headings (after round 1).
- L5 to L7, L9, L10, L12 to L15, L17 and L18 are written only after the ask of their part: each holds the answer, or the reasoning that gives it away.
- `{1/3}` is stacked. It is Abha's part of 1 : 2 in L6 and Babita's part of 2 : 1 in L14: Sir names the ratio each time.

## 3. The question card

The case, the four stems and the 16 options exactly as the bank prints them (compared with `question.json` in Python: word for word). The four sub-questions use `question.subs`.

```json
"question": {
  "source": {"text": "Abha and Babita were partners in a clay toy making firm [[ratio|sharing profits in the ratio of 2 : 1]]. On 1st April, 2023, their capital accounts showed balances of [[capA|₹ 5,00,000]] and [[capB|₹ 10,00,000]] respectively. The partnership deed provides for [[rate|interest on capital @ 10% p.a.]] The firm [[profit|earned a profit of ₹ 90,000]] during the year."},
  "text": "Read the following hypothetical situation and answer the questions that follow.",
  "subs": [
    {"text": "(i) The amount of [[q1|interest on capital allowed]] to Abha will be :", "options": ["(A) ₹ 50,000", "(B) ₹ 1,00,000", "(C) ₹ 60,000", "(D) ₹ 30,000"]},
    {"text": "(ii) Babita's [[q2|share in profit]] will be :", "options": ["(A) ₹ 60,000", "(B) ₹ 30,000", "(C) Nil", "(D) ₹ 1,00,000"]},
    {"text": "(iii) If the firm's profit had been [[p3|₹ 2,40,000]], Babita's share in the [[q3|remaining profit (after interest on capital)]] would be :", "options": ["(A) ₹ 80,000", "(B) ₹ 30,000", "(C) ₹ 60,000", "(D) ₹ 1,30,000"]},
    {"text": "(iv) If the firm had suffered a [[p4|loss of ₹ 30,000]] during the year, interest on capital allowed to Abha would be :", "options": ["(A) ₹ 50,000", "(B) ₹ 10,000", "(C) Nil", "(D) ₹ 16,667"]}
  ]
}
```

Lesson `source`: `{"label": "Competency-based question · teachers' bank"}`, as `question.json` gives it. No year, no board.

**Two kinds of card.** The full card (case and all four sub-questions) is read once, in section 1. Each later section opens with the small card of its own part, `{"type": "question", "only": n}` (n = 0 to 3), so the stem and its four printed options stay in view while that part is solved. The small card holds only the sub-question, so the pieces of the case can be marked only in section 1.

| Piece | Style | When | Card |
|---|---|---|---|
| `ratio` sharing profits in the ratio of 2 : 1 | underline | s01, sentence 0, as Sir says "2 is to 1" | full |
| `capA` ₹ 5,00,000 · `capB` ₹ 10,00,000 | underline | s01, sentence 1, on "paanch lakh" and "das lakh" | full |
| `rate` interest on capital @ 10% p.a. | underline | s01, sentence 2 | full |
| `profit` earned a profit of ₹ 90,000 | underline | s01, sentence 3: the figure that decides parts (i) and (ii) | full |
| `q1` interest on capital allowed | highlight | s02, sentence 0 | small, part (i) |
| `q2` share in profit | highlight | s05, sentence 1, as Sir says "share in profit" | small, part (ii) |
| `p3` ₹ 2,40,000 | underline | s06, sentence 0 | small, part (iii) |
| `q3` remaining profit (after interest on capital) | highlight | s07, sentence 0 | small, part (iii) |
| `p4` loss of ₹ 30,000 | underline | s08, sentence 0 | small, part (iv) |

Never `circle`. No tick or colour on any option of a card at any time.

## 4. Scenes

Five sections, eight scenes, four asks. Pattern: tell, tell, tell, ask, ask, tell, ask, ask. Section titles are this question's own; the copy's part labels are the `heading` lines L1, L8, L11, L16.

| section | scene | tell / ask | what Sir explains or demonstrates | what is written on the board | ask kind + prompt | options (✓ / the mistake each one catches) | why this ask, here |
|---|---|---|---|---|---|---|---|
| 1 · `case` "The firm's year" | s01 Read the case | tell (5 sentences) | The case as it is printed, one fact a sentence: two partners, profits 2 : 1; capitals paanch lakh and das lakh; the deed gives interest on capital at 10% per annum; this year's profit is nabbe hazaar ("ise yaad rakhna"); four small questions, 1 mark each. No rule yet, no sum. | `question` (full card) at 0 · underline `ratio` at 0.6 · `capA` at 1.4 · `capB` at 1.7 · `rate` at 2.4 · `profit` at 3.5 | none | | A long card is read in its own scene. The four givens are marked as Sir says them. The stems are not read here: each is read in its own part. |
| 2 · `p1` "Due or allowed?" | s02 Interest due | tell (3 sentences) | Part (i) asks the interest "allowed" to Abha. First what is due: paanch lakh ka 10%, pachaas hazaar; das lakh ka 10%, ek lakh. | **L1** at 0 · small card `only: 0` at 0.2 · highlight `q1` at 0.6 · **L2** at 1.4 · **L3** at 2.4 | none | | Capital × rate is routine multiplication: Sir writes it (guide, reviewer's list 13). |
| | s03 Due against profit | tell (4 sentences) | The trap, at the moment it bites: Tanvi stopped here and ticked pachaas hazaar. But the two dues add to dedh lakh and the firm earned only nabbe hazaar. Interest on capital is an appropriation, given out of profit, so it cannot be more than the profit. So "due" is pachaas hazaar; "allowed" will be less. | **L4** (wrap) at 1.4 | none | | Comparing the due with the profit is the step students skip (mistake 1). Sir shows it once here; the student repeats the same comparison alone in parts (iii) and (iv). |
| | s04 Mark Rohan's copy | **ask 1** (3 sentences: Rohan saw this too, yet got saath hazaar; these are the next three lines of his copy; "examiner bankar batao, kaunsi line sahi hai aur kaunsi galat?") | Sir only sets the copy up. He does not say which ratio is right. | `copy` (`who`: "Rohan") at 0.3 with 3 lines: `The whole ₹ 90,000 goes as interest` · `It is divided in the ratio 2 : 1` · `Abha = ₹ 90,000 × {2/3} = ₹ 60,000` · then **L5** at `"ok:1.6"` · **L6** at `"ok:2.3"` · **L7** (green, mark 1) at `"ok:3.4"` | `examine`, device `be-the-examiner`. Prompt: "Mark each line of Rohan's answer" | line 1 ✓ (a student who marks it wrong thinks a short profit means no interest at all) · line 2 ✗: the profit sharing ratio used for interest (mistake 2, the figure the story gives and this part never uses) · line 3 ✗: ₹ 60,000 is more than Abha's own due of ₹ 50,000 | The mark of part (i) is lost on the ratio. In a copy the student has to find the line where it goes wrong; a plain mcq on "which ratio" would put 1 : 2 in front of them. Before the ask the board shows the two dues and L4, never 1 : 2 or ₹ 30,000. |
| 3 · `p2` "Interest or share?" | s05 What is left | **ask 2** (3 sentences) | Bridge (next step, round 1): "Ab part (ii): yahan Babita ka share in profit poocha hai." Then the order of appropriation: interest on capital goes first, and only the profit left after it is shared 2 : 1. Sir does not say where the ₹ 90,000 went or that the ₹ 60,000 is interest: the student finds that. "To Babita ka share in profit kitna hoga?" | **L8** at 0 · small card `only: 1` at 0.2 · highlight `q2` at 0.6 · then **L9** (wrap) at `"ok:1.2"` · **L10** (green, mark 1) at `"ok:3.3"` | `tiles`, device `compute`. Prompt: "What is Babita's share in profit?" | `₹ 60,000`: what she receives, taken as her share (mistake 4, printed option A) · `Nil` ✓ · `₹ 30,000`: ₹ 90,000 shared 2 : 1 with no interest given first (mistake 5, printed option B) | The answer is one value and needs no working line, so the value is the decision. Sir has shown where the ₹ 90,000 went but has not added the two amounts or said that nothing remains: L9 is written only after the tile. |
| 4 · `p3` "A bigger profit" | s06 Full interest now | tell (3 sentences) | Bridge (next step): now suppose the profit were do lakh chaalees hazaar. The interest due is the same dedh lakh, and this time the profit is more than that. So the full interest is allowed: Abha pachaas hazaar, Babita ek lakh. | **L11** at 0 · small card `only: 2` at 0.2 · underline `p3` at 0.6 | none | | Round 1: the bank's sentence "Profit ₹ 2,40,000 is more than the full interest of ₹ 1,50,000, so full interest is allowed." is now written as L11a at 1.3 (all three reviewers). It is the same comparison as s03, so it is told, not asked again. |
| | s07 Babita's working | **ask 3** (2 sentences) | The stem asks Babita's share in the "remaining profit", that is, after the interest is given. "To Babita ka share kaunsi working se niklega?" | highlight `q3` at 0.5 · then **L12** at `"ok:1.2"` · **L13** at `"ok:1.7"` · **L14** at `"ok:2.4"` · **L15** (green, mark 1) at `"ok:3.3"` | `mcq`, device `choose-formula`. Prompt: "Which working gives Babita's share?" | `₹ 2,40,000 × {1/3}`: interest not taken off first (mistake 5, gives printed option A) · `(₹ 2,40,000 − ₹ 1,50,000) × {2/3}`: Abha's fraction, or the two-third Babita had in part (i) carried over (mistake 6, gives option C) · `(₹ 2,40,000 − ₹ 1,50,000) × {1/3}` ✓ | The value ₹ 30,000 is already on the board from part (i), and so is ₹ 90,000, so neither can be asked (guide, reviewer's list 12). The working is not on the board: L12 to L14 come after the answer. It also makes the student use {1/3} for the other partner and the other ratio. |
| 5 · `p4` "A year of loss" | s08 Loss year | **ask 4** (3 sentences) | Bridge (next step): last part. Suppose the firm made a loss of tees hazaar this year (round 1: Sir no longer says "profit hua hi nahi", which the right option echoed). The deed still says interest on capital at 10% per annum. "To loss ke saal me Abha ko interest on capital milega ya nahi?" | **L16** at 0 · small card `only: 3` at 0.2 · underline `p4` at 0.8 · then **L17** (wrap) at `"ok:1.2"` · **L18** (green, mark 1) at `"ok:3.3"` | `mcq`, device `what-if`. Prompt: "A loss year: is Abha allowed interest on capital?" | `None: there is no profit to pay it` ✓ · `Full ₹ 50,000: the deed provides it` (mistake 8, printed option A) · `A part of it, worked as in part (i)` (mistake 9, printed options B and D) | "Nil" is on the board from part (ii), so the ask is the decision and its reason, not the word (analysis, section 7). The deed against the loss is the real pull here. This is the final answer of the question, and it is the student's. |

Right option positions, in the order listed above: tiles 2nd of 3 (s05), mcq 3rd of 3 (s07), mcq 1st of 3 (s08). The examine copy runs right, wrong, wrong.

**Sir's lines when the student is right** (a praise word, then the reason; one sentence per entry; each line of the copy is written on the words that say it):
- s04 (`ok_say`, 4 sentences): praise · 2 : 1 is the profit sharing ratio; a short profit is divided in the ratio of interest due, pachaas hazaar is to ek lakh, that is 1 : 2 (L5) · so Abha gets one-third of nabbe hazaar, tees hazaar (L6) · neither Tanvi nor Rohan: answer option D, tees hazaar (L7).
- s05 (4 sentences): praise · the whole nabbe hazaar went as interest on capital, nothing is left to share (L9) · the saath hazaar is Babita's interest on capital, not her share of profit (the bank's bracket: it must be spoken) · answer option C, Nil (L10).
- s07 (4 sentences): praise · first take the interest off: do lakh chaalees hazaar minus dedh lakh, nabbe hazaar is left (L12, L13) · what is left is shared 2 : 1, so Babita gets one-third, tees hazaar; in part (i) one-third was Abha's, from the ratio of interest due (L14) · answer option B, tees hazaar (L15).
- s08 (4 sentences): praise · interest on capital is given only out of profit; in a loss year none at all, even when the deed provides it (L17) · the loss of tees hazaar is simply shared 2 : 1 (spoken only: do not write ₹ 20,000 and ₹ 10,000) · answer option C, Nil (L18).

**Nudges** (each names the mistake, never gives the answer, ends "phir socho." or "phir dekho."):
- s04 line 1 marked ✗: the profit is short, but is it zero? Whatever profit there is can still go as interest.
- s04 line 2 marked ✓: 2 : 1 is the ratio for which thing? Read the case: "sharing profits". Here interest is being divided, and the two partners' dues are not in that ratio.
- s04 line 3 marked ✓: the multiplication is fine, but Abha's own due is pachaas hazaar. Can she be allowed more than her due?
- s04 hint (idle): ask of each line, "which ratio is this, and what is it meant for?"
- s05 `₹ 60,000`: Babita did get saath hazaar, but under which name? The stem asks her share in profit, not her interest.
- s05 `₹ 30,000`: you shared nabbe hazaar straight in 2 : 1; the deed gives interest on capital first. How much is there after it?
- s05 hint: add what Abha and Babita got as interest, and set it against the profit.
- s07 `₹ 2,40,000 × {1/3}`: you shared the whole profit; the stem says "remaining profit (after interest on capital)".
- s07 `… × {2/3}`: in 2 : 1 whose is the 2? The ratio is written in the order Abha, Babita.
- s07 hint: two steps: what remains, then whose fraction.
- s08 `Full ₹ 50,000`: the deed fixes the rate; but out of what is interest on capital given? Is that there this year?
- s08 `A part of it`: in part (i) there was nabbe hazaar of profit to divide. What is there to divide this year?
- s08 hint: go back to L4: interest on capital cannot exceed the profit. What is the profit now?

**Bridges:** s01 → s02 "To part (i)…" (next step) · s02 → s03 "Tanvi yahin ruk gayi…" (caution) · s03 → s04 "Rohan ne ye baat pakad li thi…" (pre-empt a doubt) · s04 → s05 "Ab part (ii): nabbe hazaar me se…" (bank and point ahead) · s05 → s06 "Ab part (iii): maan lo…" (next step) · s06 → s07 "Question … 'remaining profit' me…" (recall the stem) · s07 → s08 "Ab last part…" (next step) · s08 → end "To chaaron marks…" (bank).

## 5. Hook, intro and end

- **Title** (header): `Interest on capital vs profit` (29 characters).
- **Hook** (`two-students`): card title "Class 12 · Accounting for Partnership: Basic Concepts · 4 marks"; text: "Tanvi ticked ₹ 50,000 and Rohan ₹ 60,000 for part (i). Both showed working. Who gets the mark? Try it yourself first!" Both amounts are printed options of part (i). The answer is "neither", and the student finds that out in s03 (Tanvi) and s04 (Rohan). Sir himself never announces a wrong answer.
- **Intro** (2 sentences): in part (i) of this case Tanvi ticked pachaas hazaar and Rohan saath hazaar, and both had working; it is a 4-mark case, let us see whose working stands before the examiner. No rule, no "Aaj hum padhenge".
- **End** (`what-if-challenge`), title `One firm, three profits, three rules`. Four sentences; each point is written as Sir says it (`remember_at`):
  1. `Allowed interest can never exceed the profit`
  2. `Short profit: use the ratio of interest due`
  3. `Loss year: no interest on capital at all`
  - Sentence 0: all four marks are on the copy. Sentence 1: points 1 and 2 (the profit sharing ratio is only for what remains after interest). Sentence 2: point 3. Sentence 3, the challenge: "Ab khud try karo: agar profit theek dedh lakh hota, to Abha ka interest aur Babita ka share in profit kya hota?" Sir does not answer it.
  - `end.card` with `card_at` in the last sentence: `Try: if the profit is exactly ₹ 1,50,000?` (41 characters). It stays inside the question's own idea: the edge between part (i) and part (iii). (For the reviewers: full interest, ₹ 50,000 to Abha, and Babita's share in profit Nil.)
- **Word cards** (English): Partnership deed (the written agreement among the partners; what it says is followed) · Interest on capital (a return on the money a partner keeps in the firm, at the rate the deed gives) · p.a. (per annum: for one full year) · Appropriation (a division of the firm's profit among the partners: interest on capital, salary, commission, share of profit) · Profit sharing ratio (the ratio in which partners share profit and loss; here 2 : 1, Abha first) · Respectively (in the same order: ₹ 5,00,000 is Abha's, ₹ 10,00,000 is Babita's).
  - No card may hold the word "Nil", the ratio 1 : 2, "ratio of interest due", ₹ 30,000, ₹ 60,000, "no profit", or the sentence "only out of profit": a card can be opened before the ask it would answer, and `validate.py` fails a right option that is visible in a card.

## 6. Explain-before-ask

- **Ask 1 (examine, s04):** Sir has written both dues (L2, L3), added them against the profit and written the rule (L4), and has said that "allowed" will be less than "due". The copy starts from that point. Not on the board or spoken: 1 : 2, "ratio of interest due", ₹ 30,000.
- **Ask 2 (tiles, s05):** L1 to L7 are on the board, and Sir has said where the ₹ 90,000 went (Abha ₹ 30,000, Babita ₹ 60,000) and highlighted "share in profit". Not on the board or spoken: "nothing is left", "Nil" (it is only a printed option on the small card, which is the exam paper).
- **Ask 3 (mcq, s07):** Sir has compared ₹ 2,40,000 with the ₹ 1,50,000 due, said that full interest is allowed, and highlighted "remaining profit (after interest on capital)". Not on the board: the subtraction, any fraction for part (iii).
- **Ask 4 (mcq, s08):** the rule of L4 is on the board from part (i), Sir has underlined the loss and repeated what the deed says. Not on the board: L17.
- Never asked: capital × rate, the total ₹ 1,50,000, the subtraction, a value already on the board (₹ 30,000 in part (iii), Nil in part (iv)), the clay toys, the date, a journal entry or an account.
- Never visible or spoken: ₹ 20,000 and ₹ 10,000 (the partners' shares of the loss), ₹ 45,000, a charge against profit, an Appropriation Account. None is asked.

## 7. Variety

| Choice | This lesson | Why |
|---|---|---|
| hook | `two-students` | assigned; 1 use in the ledger (a Physics lesson, another chapter). True here: ₹ 50,000 and ₹ 60,000 are the two printed wrong options of part (i), each the result of a named mistake |
| opening | `given-first` | fixed for exam-first lessons (Accountancy has no Given block; the first scene reads the case) |
| skeleton | `exam-copy` | fixed |
| exam | `copy-on-board` | fixed |
| ending | `what-if-challenge` | assigned; 2 uses in the ledger, none in this subject. The variant is the one profit level the case leaves out: exactly the interest due |
| ask 1 | `examine` · `be-the-examiner` | both 0 uses in the ledger |
| ask 2 | `tiles` · `compute` | plain; a staple |
| ask 3 | `mcq` · `choose-formula` | plain; a staple |
| ask 4 | `mcq` · `what-if` | plain kind; the device has 1 use in the ledger, and part (iv) is itself a what-if |

- **Special interaction: `examine`, not `estimate`.** Estimate was the first choice given to this lesson. It does not truly fit this question, for three reasons:
  1. Every part prints its four options, and the small card keeps them in view. A guess on a number line is then a pick among four printed amounts, not an estimate.
  2. The marks here are lost on a rule (which ratio, interest or share, allowed in a loss or not), not on the size of a number. The estimate ask has one `far_say` for every far guess, so it cannot tell the student who stopped at ₹ 50,000 from the one who used 2 : 1. `examine` gives each line its own nudge.
  3. The number line prints plain numbers with the unit after them ("30000 ₹", ticks "25000"): against the guide's money rule (`₹ 30,000`). The player is shared and cannot be changed for one lesson.
  - `examine` is the second choice given to this lesson and is what the planner's rules name for "a student's wrong answer". It finishes the hook: the second student's copy is marked by the viewer. It leaves sort, lightning, two and tiles-as-special to the other two lessons.
- **No slider and no figure.** The profit bar of the guide (section 6) is optional and drives a slider; the three profit levels here are three separate cases, not something that moves, and the lesson already has its one special interaction.
- **Kinds and positions:** tell, tell, tell, examine, tiles, tell, mcq, mcq. One special interaction, on lines of the copy (L5 to L7). No bet (4 of 9 in the ledger, over its budget).
- **Against the chapter's other lessons:** `c12-acc-partnership-basics-01` (1 mark, assertion–reason) and `-03` (6 marks, two accounts) had no `plan.md` or `lesson.json` when this was written; they are being planned at the same time with other hooks, endings and special interactions (sort, lightning, two, tiles as their first choices). This lesson is the chapter's only case with sub-questions: four small cards, four answer lines, no account or journal. **Note for both:** `variety.py` gives an error if the next lesson of this chapter also uses `examine`, `two-students` or `what-if-challenge`.
- **Praise openers:** four different ones, chosen from the less used: "Kya baat hai!" (s04), "Perfect!" (s05), "Ye hui na baat!" (s07), "Wah!" (s08). None twice.
- **Prompts:** no bare "X = ?" prompt.
- **Check:** `python3 pipeline/steps/step05_validate/compare.py` after the first draft.

## 8. Length

Limit for 4 marks: 200 to 320 s on the main path, 3 to 4 asks (`formats.md`; the profile changes only the 6-mark row). `validate.py` fails the lesson above 358 s.

| Part | Sentences | Words (Hinglish), at most |
|---|---|---|
| intro | 2 | 34 |
| s01 | 5 | 62 |
| s02 | 3 | 34 |
| s03 | 4 | 52 |
| s04 + its right-answer line | 3 + 4 | 28 + 48 |
| s05 + its right-answer line | 3 + 4 | 36 + 40 |
| s06 | 3 | 34 |
| s07 + its right-answer line | 2 + 4 | 24 + 44 |
| s08 + its right-answer line | 3 + 4 | 32 + 42 |
| end | 4 | 60 |
| **Total** | 44 | **570 words: about 248 s** at 2.3 words a second |

About 4.1 minutes of voice; with the four answers, near 5 minutes of video. About a minute for part (i), 35 to 45 s for each other part. If a draft runs over, cut from s01 (the story) and s06 first, never a line of the copy and never the spoken bracket of part (ii).

## 9. Notes for the writer

- **Figures: none.** No `fig`, no `figures`.
- **Order inside each part's section:** the `heading` (L1, L8, L11, L16) at 0, then the small card under it, then the lines. Check the 360×640 ask screenshots of s04, s05, s07 and s08: the small card's stem and options, and in s04 all three copy lines, must be visible with the answer card open. If a heading pushes the small card out of view, place the small card first and the heading right after it.
- **Examine:** the `copy` item sits in section 2, before the ask; `lines` has three entries (`ok`: true, false, false), each with its own `say`; `ok_say` and `hint` are given. Copy lines are 35, 32 and 32 characters (about 38 fit beside the mark box).
- **Tiles in s05**, in this order: `₹ 60,000`, `Nil`, `₹ 30,000`. All 9 characters or less.
- **Options in s07**, in this order: `₹ 2,40,000 × {1/3}`, `(₹ 2,40,000 − ₹ 1,50,000) × {2/3}`, `(₹ 2,40,000 − ₹ 1,50,000) × {1/3}` (31 characters; `−` is the minus sign).
- **Options in s08**, in this order: `None: there is no profit to pay it`, `Full ₹ 50,000: the deed provides it`, `A part of it, worked as in part (i)`.
- **Spoken amounts** must equal the board: pachaas hazaar (₹ 50,000), ek lakh (₹ 1,00,000), dedh lakh (₹ 1,50,000), nabbe hazaar (₹ 90,000), tees hazaar (₹ 30,000), saath hazaar (₹ 60,000), do lakh chaalees hazaar (₹ 2,40,000), paanch lakh, das lakh. Ratios "2 is to 1", "1 is to 2"; fractions "one-third", "two-third"; "10% per annum"; "account" is never needed here.
- Sir says "appropriation" once (s03) with its meaning in the same sentence. He does not bring in "charge against profit": the question does not ask it (analysis, note 2).
- "Tanvi" and "Rohan" are not names from this subject's bank (Mala, Vaibhav, Jain, Gupta, Agarwal, Aarav, Kabir, Zoya) or from the other lessons' student pairs (Riya, Aman).
- Each ask scene ends on the question itself; no ask scene has more than four sentences. At least 40% of the timed board items land mid-sentence (the `at` values above do).
- British spelling, "Answer:", never "Ans."; `₹ 30,000` with the sign, a space and Indian commas; `2 : 1` with spaces.

## Needs

Found by the lesson-writer on 2026-12-16. These are shared-player issues; the lesson uses the nearest correct form.

1. **The copy pen runs past the row** (`pipeline/player/player.css`: `.cpl .hw{flex:1}`, and `.pen` ends at `left:100%` with `animation … both`). The mark box `.cpm` is hidden until the ask opens, so each copy line's box fills the whole row. The pen then travels to the row's right edge, however short the text is. At the end its tilted tip sticks about 23 px past the row, and it stays there, invisible, until the ask opens. `test.js` reports this as "too wide" whenever the lines finish writing before the ask opens. Workaround in this lesson: s04 now has two say lines (the copy line and the "be the examiner" line are one), and the copy appears at `at: 1.6`, so the ask opens about 0.9 s after it at test speed. A player fix (pen measured against `.hwt`, or `padding-right` on `.cpl`) would let the copy appear earlier, when Sir says "ye uski copy ki agli teen lines hain".
2. **The marks chip is clipped on phones.** With the source label "Competency-based question · teachers' bank", the "4 MARKS" chip is pushed past the question card's right edge at 390×844 and 360×640: only "4 M" shows. The test does not flag it. Every teachers'-bank lesson is affected.
3. **The full question card is taller than the board in s01** (case plus 4 parts with 16 options). While Sir reads the case, part (iv) is below the board's bottom edge. Each part's small card shows it later, so nothing is lost; the test accepts a block taller than the board.
4. **₹ torn from its amount at line ends** (round 1, screen review): a wrapped line or card could break between `₹` and the digits. This lesson writes U+00A0 (no-break space) after `₹` in every on-screen string (question card, board, copy, options, hook, end card). Player fix for every Accountancy and Economics lesson: `MX()` joins `₹` to the next digit with a no-break space. For the orchestrator to add to `pipeline/KNOWN-ISSUES.md` (the writer does not edit `pipeline/`).
5. **Guide Q5 template** (round 1, examiner): `subjects/accountancy/guide.md` section 2, Q5, should gain the (iii) line "Profit ₹ 2,40,000 is more than the full interest of ₹ 1,50,000, so full interest is allowed.", the split s03 lines (with "appropriation") and the (iv) clause "even if the deed provides for it". Shared file: orchestrator.
- Item 2 is worked around in this lesson (round 1): every `question` item has `"label": "CBQ · Teachers' bank"`, and the four part cards `"sub": "1 mark"`.


## Reshaped for rules version 2 (21 December 2026)

The teachers' report on this lesson (Accountancy Q2): "tap not working", "not playing properly". The pick ask had invisible 40 x 34 tap spots. The whole lesson was also over the 4-mark budget.

| | before | now | budget |
|---|---|---|---|
| Voice on the main path | 235 s recorded | 107 s by words (VOICE02) | 210 s |
| Asks | 6: mcq, pick, mcq with a bet, tiles, mcq, lightning | 4: pick, then the paper's MCQ for (i), (ii) and (iii) | 3 or 4 |
| First ask | 40 s | 18 s by words | 20 s |
| Longest talk | 47 s | 39 s by words | 45 s |

**What was cut and why**
- The opening section "You keep the books" (Tanvi and Rohan, "accountant ji", the clay-toy firm and cash-box picture) and its warm-up mcq: no mark, and a childish frame for Class 12.
- The bet and the lightning round: gut calls that prove nothing.
- The tiles ask on (ii) and the "which working" mcq: each part is now asked once, on a card with the paper's own options and letters.
- Long praise lines: now a word and the reason (13 words at most); the working moved into the tell scenes s04 and s07, where it is written as Sir says it.
- The end: 26 s cut to 8 s.
- Part (iv) is written by Sir without an ask (after part (i) the board already says interest cannot exceed the profit, so the ask would be read off the board).

**Figures: `fig_case.py` replaces `fig_firm.py`** (kept, marked superseded). Three plain bar figures to scale: `due` (interest due against profit), `flow` (the year's profit, interest first, nothing left), `big` (profit of ₹ 2,40,000, full interest, the remaining ₹ 90,000). No firm picture, no people. Every label is inside its bar or on a line of its own; what appears later (the shortfall, the limit line, the split) appears in space that was empty. The old `flow` (three boxes "Profit, 1st: interest, 2nd: the rest") gave the order of appropriation away before the ask and is gone.

**The pick ask (the teachers' fault report).** Three boxes in a row of their own under the bars: ₹ 1,50,000 "the full 10%", ₹ 90,000 "the whole profit", Nil "profit too small". Each box is the tap spot: 99 x 50 px at 360 wide (the rule: at least 48), outlined by the player while the ask is open, and named on the card ("₹ 1,50,000, ₹ 90,000 or Nil"). The right box keeps a green outline afterwards.

**The asks, by the outsider test (R7)**
1. s02, pick: how much interest can the firm allow in all? Needs the chapter: interest on capital is an appropriation, allowed only up to the profit. ₹ 1,50,000 is the mistake of treating it as a charge (the firm would show a loss); Nil is the rule for a year of loss. (The first version of this ask, "tap the bar that limits the interest", had two choices and the word "limits" pointed at the smaller bar: replaced.)
2. s03, the paper's (i): the short profit is divided in the ratio of interest due (1 : 2). ₹ 60,000 is the profit sharing ratio 2 : 1, ₹ 50,000 is Abha paid in full. Sir no longer says "in what ratio" and the due bars no longer pulse before the ask.
3. s05, the paper's (ii): a share in profit is what is left after the appropriations; interest is not a share. Before this change Sir said "interest comes out first, only what is left is shared" and the figure showed the order, so the answer was one subtraction. Now Sir only reads the part; the reason is written after the answer.
4. s06, the paper's (iii): the student decides that full interest is now allowed, takes it out, and shares the rest in 2 : 1. Before this change Sir said "so full interest is allowed" and the figure showed the remaining piece. ₹ 80,000 shares the whole profit, ₹ 60,000 is Abha's share, ₹ 1,30,000 adds Babita's interest.

**Warning left (validate.py):** "the right answer ₹ 30,000 may already be visible before the s06 ask". The paper's own numbers repeat: ₹ 30,000 is the answer of (i) and of (iii). In (iii) it comes from a different working (₹ 2,40,000 - ₹ 1,50,000, then one-third), and part (i)'s line is in another section, off the screen.

**Screens.** A line written in the last second of one ask and left without a new line in the next scene was cut off at 360 x 640 when the card closed. So the red line "Total due ... only ₹ 90,000 can be allowed" is written at the start of s03 (as Sir says it), and s04 and s07 write their first line at once.
