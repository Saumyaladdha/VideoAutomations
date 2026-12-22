# Plan: c12-eco-national-income-03

Economics, Class 12, Chapter 1 (National Income and Related Aggregates). Teachers' bank Q6, 6 marks (3 + 3).
Pattern `opinion-or-evaluation`, format `points`, topic "Expenditure method precautions; GDP as an index of welfare".
Title on the header: "Higher GDP, more per head?" (26 characters; it does not give the verdict away).
Source label exactly as `question.json` gives it: "Competency-based question · teachers' bank" (no year, although the raw bank prints one; analysis note 5).

The answer of record is the teachers' model answer, unchanged (analysis: no error found). Marks 1½ + 1½ + 1 + 1 + 1 = 6. The bank's bracketed "Other valid precautions" line is not written (it is a note to the teacher; "any two"). The bank's word "refuted" and the four headings are the only bold.

## 1. The copy on the board (planned first)

Ten blocks, the analysis section 3 layout, word for word (the analysis checked in Python that the blocks join back to the bank's words). Nothing else of the copy is written: no `given` block (no data, no working; guide row Q6), no introduction, no conclusion.

| # | Block | Content | Mark | Written in |
|---|---|---|---|---|
| 1 | `write` + `wrap` | (i) Precautions in the expenditure method (any two) | none | s02, at 2.4 (as Sir names the part) |
| 2 | `point`, n `1)` | head: Expenditure on intermediate goods is not included · text: Only final expenditure (consumption, investment, government and net exports) is counted. Adding spending on raw materials would count their value twice (double counting). | **1½** | s02, at `ok:1.4` |
| 3 | `point`, n `2)` | head: Transfer payments are not included · text: Expenditure such as old-age pensions, scholarships and unemployment allowances is not made in return for any good or service, so it is not part of national income. | **1½** | s03, at `ok:1.3` |
| 4 | `write` | (ii) Refuted | none | s04, at `ok:0.6` (never before the verdict ask is answered: analysis note 3) |
| 5 | `write` + `wrap`, green | The statement is **refuted**: a higher GDP does not always mean more goods per person. | **1** | s04, at `ok:1.4` |
| 6 | `point` | head: Population growth · text: Per capita availability = GDP ÷ population. If population grows faster than GDP, each person gets fewer goods even though GDP has risen. | (on block 7) | s05, at `ok:1.3` |
| 7 | `write` + `wrap` | Example: GDP rises by 5% but population rises by 7%, so GDP per head falls. | **1** | s05, at `ok:2.4` |
| 8 | `point` | head: Distribution of GDP · text: If the extra GDP goes mainly to a small rich section, most people do not get more goods. | (on block 10) | s06, at `ok:1.4` |
| 9 | `write` + `wrap` | Also GDP ignores non-monetary exchanges and harmful externalities (such as pollution), | none | s07, at 1.5 |
| 10 | `write` + `wrap` + `indent` | so it is not a perfect index of welfare. | **1** | s07, at 3.5 |

Lengths (analysis section 9): block 1 is 51 of 110; point 1 head 49 (schema 48, validate warns past 56: the teachers' heading is kept); texts 170, 163, 136, 88 of 200; block 5 82, block 7 75, block 9 86, block 10 40. Between block 6 and block 7, and between block 8 and blocks 9 and 10, nothing else may be written (a `heading` or another line would break the point from its marked line for the subject's checks); the `heading` "Reason 2: who gets it" therefore goes in s06 **before** block 8, and s07 adds only blocks 9 and 10. "Per capita" and "If" start with a capital as point texts (layout only, analysis section 3). The point 2 text keeps "old-age": it is the word that makes a pension a transfer (mistake 10).

## 2. Marks table

| Mark step | Marks | Who | How |
|---|---|---|---|
| (i) Point 1): intermediate goods not included, with its reason (double counting) | 1½ | **student** decides; Sir writes | ask 1, `mcq`: a mill buys wheat to make flour: counted or not, and why |
| (i) Point 2): transfer payments not included, with its reason (nothing given in return) | 1½ | **student** decides the "because"; Sir writes | ask 2, `mcq`: why an old-age pension is left out |
| (ii) The verdict line: refuted | 1 | **student** | ask 3, `two`: two students' verdict lines (defended; partly true): neither earns the mark |
| (ii) Reason 1, population growth, mark on its example line | 1 | **student** works the counter-case; Sir writes | ask 4, `tiles`: GDP +5%, population +7%: GDP per head falls |
| (ii) Reason 2, distribution of GDP, mark on the "index of welfare" line | 1 | **student** chooses the reason; Sir writes and adds what GDP leaves out | ask 5, `mcq`: per head rose, yet most families got nothing more: why |

All five marked blocks (6 of 6 marks) hang on a student decision, and the verdict (the final answer of part (ii)) is the student's. Sir writes the sentences in the teachers' words; asking for wording would test memory, not economics (formats.md, `points`). Five asks: inside the 4 to 6 of a 6-mark lesson.

## 3. The question card

Two sub-questions in `question.subs` (no options), so each part can be shown alone later with `{"type": "question", "only": k}`. No `question.text`. With the pieces removed, the two texts joined by a new line equal `question.json` character for character (checked in Python):

```
subs[0].text: (i) Explain [[two|any two precautions]] to be adopted while estimating National Income by [[exp|Expenditure method]]. (3)
subs[1].text: (ii) "Higher Gross Domestic Product (GDP) [[alw|always]] means higher [[pc|per capita availability]] of goods in the economy." [[dor|Defend or refute]] the given statement as the [[wel|index of welfare]] of the people of that country. (3)
```

| Key | Words | Style | When |
|---|---|---|---|
| `two` | any two precautions | `underline` | s01, at 1.4 |
| `exp` | Expenditure method | `underline` | s01, at 1.8 |
| `dor` | Defend or refute | `highlight` | s01, at 2.5 |
| `wel` | index of welfare | `highlight` | s01, at 3.5 |
| `pc` | per capita availability | `underline` | s04, at 1.3, on the small card of part (ii) |
| `alw` | always | `underline` | s04, at 2.4, on the small card of part (ii) |

Never `circle`. `alw` and `pc` are marked only once, on the small card in section 3, where they decide the verdict; in s01 Sir only says the two parts are separate and names what each asks. (If the writer finds that a key on a `subs` small card cannot be marked, mark `alw` and `pc` in s01 instead and have Sir say "always" again in s04; tell the planner's reason in the lesson notes.) The card is short: it is read inside s01.

## 4. Scenes

Four sections, seven scenes, five asks (scenes 2 to 6). Sentence numbers are 0-based, as `at` counts them.

| Section | Scene | Tell / ask | What Sir explains or demonstrates | Written on the board | Ask kind + prompt | Options (✓ / mistake each catches) | Why this ask, here |
|---|---|---|---|---|---|---|---|
| 1 · Two parts, 3 marks each | s01 Read the question | tell | (0) Two separate parts, 3 marks each, each with its own label in the copy. (1) Part (i): "any two" precautions of the "Expenditure method": exactly two, of this method, not of the income or value-added method (mistake 7). (2) "Defend or refute": pick one side; the side itself is a line with a mark. (3) "index of welfare": the answer must come back to the people's well-being (mistake 6). (4) "To chalo, pehle part (i)." (5 sentences) | `question` card at 0; marks `two` 1.4, `exp` 1.8, `dor` 2.5, `wel` 3.5 | none | | The traps are named at the read step (`exam-first.md`): wrong method, a third precaution, no verdict, welfare left out |
| 2 · (i) What the method leaves out | s02 Final spending only | **ask 1** | Bridge (next step). (0) The small card of part (i) comes on top. (1) Expenditure method: add up the final spending of the year: households' consumption, firms' investment, government's spending, and net exports (said, not written: it is inside point 1's text). (2) Writes the part label. (3) The small story: a farmer grows wheat, a mill turns it into flour, a bakery sells bread to a family; the bread's price already holds the flour's and the wheat's value. (4) Question: the mill's spending on wheat, counted or not? | `question` `only: 0` at 0; block 1 at 2.4, as Sir says "copy mein pehle part ka label" | `mcq`, device `predict-then-see`. Prompt: "A mill buys wheat for flour. Counted?" | "Counted: it is spending by a firm" (any spending is counted; the error behind mistake 9's mirror) · **"Not counted: its value is already in the flour" ✓** (position 2) · "Counted: wheat is a consumer good" (the good decides, not its use; NCERT: end use decides). Hint: the family pays for bread; what is inside that price? | The 1½ of point 1 rides on knowing why intermediate spending is kept out. The ok line shows it (count wheat at the mill and again inside bread = twice) and writes block 2 at `ok:1.4` |
| 2 · (i) What the method leaves out | s03 Money with nothing in return | **ask 2** | Bridge (bank and point ahead): "Ek precaution, 1½ marks, copy mein; ab doosri." `heading` "Second precaution" at 0.3. (1) The government also pays out money: a teacher's salary is paid for a service; an old-age pension, a scholarship, an unemployment allowance are paid too. (2) These are called transfer payments. (3) Question: why is the old-age pension left out of national income? | `heading` at 0.3 | `mcq`, device `why`. Prompt: "Why is an old-age pension left out?" | "It is paid by the government, not by households" (government's purchases are counted, so the payer is not the reason) · "It is too small an amount to matter" (size is never the test) · **"No good or service is given in return" ✓** (position 3). Hint: the teacher gives classes for the salary; what does the pension buy? | The "because" is where the 1½ is won or lost (mistake 8: headings with no reason). ok lines: (0) praise + reason; (1) block 3 at `ok:1.3`; (2) caution: the bank writes **old-age** pension; a retired employee's pension pays for past work and is different (mistake 10); (3) second-hand goods and shares are also kept out, but "any two": a third earns nothing |
| 3 · (ii) Defend or refute? | s04 The verdict | **ask 3** | Bridge (next step): "Part (i) ke 3 marks ho gaye; ab part (ii)." (0) The small card of part (ii) comes on top. (1) "per capita availability" means goods per head: GDP divided among the population (said only). (2) "always" means every year, no exception: one case where it fails breaks the statement. (3) The first line of the answer is the verdict, alone, and it carries 1 mark. (4) Two students wrote their first line: read both. (5) Question: whose verdict line earns the mark? | `question` `only: 1` at 0; marks `pc` at 1.3, `alw` at 2.4; `students` at 4.4: **Arjun**: "(ii) Defended." / "Higher GDP means more goods," / "so each person gets more." · **Tanvi**: "(ii) Partly true." / "It may or may not be true;" / "it depends on the year." (every line 28 characters or fewer) | `two`, device `compare-answers`. Prompt: "Whose verdict line earns the mark?" | "Arjun" (mistake 2: "always" overlooked, the statement defended; nudge: GDP is shared by how many people? can that number grow too? phir socho) · "Tanvi" (mistake 3: a hedged verdict; nudge: the question says defend **or** refute; "partly" is no side, phir socho) · "Both" (nudge: the two lines say opposite things; can both earn one mark? phir socho) · **"Neither" ✓** (position 4). Hint: "always": if one year exists where GDP rises and each person gets less, what happens to the statement? | The verdict is a marked line and a pure decision, and the two commonest wrong first lines both exist; the answer "Neither" is where `two` teaches best (variety.md). ok lines: (0) praise: one counter-case breaks "always", so the verdict is refuted; block 4 at `ok:0.6`; (1) "exam mein ise akela, pehli line pe likho"; block 5 at `ok:1.4` |
| 4 · (ii) Two reasons | s05 More people at the table | **ask 4** | Bridge (bank and point ahead): "Verdict likh diya, 1 mark; ab reasons, ek-ek mark." `heading` "Reason 1: more people" at 0.4. (1) The real-life scene of the hook: a family's income rises, but the family also grows; each person's share depends on both. (2) Same for a country: GDP on top, population below. (3) Question with the numbers: GDP up 5%, population up 7%: what happens to GDP per head? | `heading` at 0.4 | `tiles`, device `what-if`. Prompt: "GDP +5%, population +7%: GDP per head?" | **"Falls" ✓** (position 1) · "Rises by 5%" (mistake 4: the division forgotten, population ignored) · "Rises by 2%" (mistake 5: the case turned round; or 7 − 5 read the wrong way) · "No change" (both "went up", so they cancel). Hint: 105 shared by 107 people: more than 1 each, or less? | The example line carries the reason's mark and is the counter-case that refutes "always"; the student works it before it is written (analysis section 7). ok lines: (0) praise + 105 ÷ 107: each gets about two percent less ("lagbhag do percent kam", never "exactly 2%": the value is 1.87%); (1) block 6 at `ok:1.3`; (2) block 7 at `ok:2.4` |
| 4 · (ii) Two reasons | s06 Who gets the extra | **ask 5** | Bridge (pre-empt a doubt): "Tum soch rahe hoge: agar GDP population se tez badhe, tab to statement sahi?" `heading` "Reason 2: who gets it" at 0.6. (1) Even then: think of who receives the extra GDP. (2) Question: GDP per head rose, yet most families got nothing more: which reason fits? | `heading` at 0.6 | `mcq`, device `next-step`. Prompt: "Per head GDP rose; most got nothing more. Why?" | "Pollution is deducted from GDP" (wrong in fact: pollution is not counted at all, which is why GDP overstates welfare) · **"The extra GDP went mainly to a few rich people" ✓** (position 2) · "GDP also counts old-age pensions" (wrong in fact, and part (i) just showed it: a transfer is not counted). Hint: "per head" is an average: does an average say who got it? | The second marked reason, and the one that answers "index of welfare". The analysis's caution is kept: no valid reason (prices, composition, non-monetary, externality) is used as a wrong option. ok lines: (0) praise + reason; (1) block 8 at `ok:1.4` |
| 4 · (ii) Two reasons | s07 What GDP leaves out | tell | Bridge (next step): "Ab is reason ko welfare tak le jao." (0) Some work has no money price: a homemaker's cooking, a barter; GDP does not count it. (1) Writes block 9 as Sir says "non-monetary exchanges … externalities". (2) A factory that pollutes the river harms people, and GDP takes no account of it. (3) So GDP is not a perfect index of welfare: block 10 with its mark. (4) "Yahi line question ke 'index of welfare' ka jawab hai, aur part (ii) ke 3 marks poore." (5 sentences) | block 9 at 1.5; block 10 at 3.5 | none | | Sir writes the bank's last sentence; the welfare idea is a tell, not another ask (5 asks already; analysis: no ask on wording) |

**The end** (`end`): title "Two precautions, one verdict". `remember` (said and written in this order, `remember_at` on the words):
1. Expenditure method: leave out intermediate goods and transfer payments, each with its "because".
2. "Defend or refute": the verdict alone on the first line; one case breaks "always".
3. Per head = GDP ÷ population: if population grows faster, per head falls.

Then the what-if challenge, written with `end.card_at` as Sir says it: card "What if GDP grew 7% and population 5%?" (38 characters). Sir: per head would rise; would the statement then be defended? He leaves it to the student with one hint ("reason 2 ko yaad karo") and does not answer it.

**Hook** (`hook.text`, question screen): "The family's income grew. So did the family. Does each person get more?" (71 characters). `hook.title`: "Class 12 · National Income · 6 marks". `intro`, two sentences: the family scene in Hinglish (income up, two more people at home: more roti for each, or less?), and "yahi sawaal GDP par: is 6 marks ke answer ko exam copy ki tarah saath mein likhte hain." Never "Aaj hum padhenge".

**Word cards** (`words`, from analysis section 10): Precaution; Intermediate goods; Double counting; Transfer payment; Per capita; Defend / refute; Index of welfare; Externalities. Each with "use in this question".

## 5. Explain before every ask

- **Ask 1:** Sir first names the four parts of final spending and tells the wheat → flour → bread story, ending on the bread's price holding everything before it. The ask is then the step the story points to.
- **Ask 2:** Sir sets a salary (paid for a service) beside a pension, a scholarship and an allowance and names them transfer payments; the ask is only the reason.
- **Ask 3:** Sir explains "per capita" as GDP shared by the population, that "always" falls to one counter-case, and that the verdict is a marked first line. The two copies appear only then.
- **Ask 4:** Sir has the family scene and the fraction (GDP over population) in words; the ask gives the numbers.
- **Ask 5:** Sir raises the doubt (what if GDP grows faster) and points at who receives the extra; the ask names the reason.

**Bridges:** s02 next step (part (i) begins); s03 bank-and-point-ahead (one precaution banked); s04 next step (part (ii)); s05 bank-and-point-ahead (verdict banked, reasons next); s06 pre-empt a doubt; s07 next step to welfare; end recall. After every ask the ok line writes the copy block it earned.

## 6. Variety

| Choice | Value | Reason |
|---|---|---|
| hook | `real-life` | Assigned for this subject's three lessons. It fits: a growing family sharing a bigger income is the per capita idea itself. The ledger shows it at 4 of 25 (the most used hook, but under its 1-in-3 budget); kept because it was assigned to keep the chapter's three apart and it truly fits |
| opening | `given-first` | fixed by `exam-first.md` (no `given` block here: the format has no data; the copy starts with the label) |
| skeleton | `exam-copy` | fixed |
| exam | `copy-on-board` | fixed |
| ending | `what-if-challenge` | Assigned. It fits better than any other: reversing the example (GDP 7%, population 5%) tests whether the student sees that "refuted" still stands on reason 2. Ledger 7 of 25, under the 1-in-2 budget |

| Ask | Kind | Device | Scene |
|---|---|---|---|
| 1 | mcq | predict-then-see | s02 |
| 2 | mcq | why | s03 |
| 3 | **two** (the special interaction) | compare-answers | s04 |
| 4 | tiles | what-if | s05 |
| 5 | mcq + bet | confidence-bet | s06 |

_Round 1 review: ask 1's story is now a car maker buying tyres (not the mill and wheat of -02); ask 5 is an mcq with `bet` (`confidence-bet`), its lead-in a village whose income rose while 99 of 100 homes stayed the same; s03's title is "Pensions and scholarships" and its heading is removed. `why` (ask 2) stays: it is the one ask whose whole job is the reason behind 1½ marks, and -01's `why` is in a different part of the chapter._

- **Special interaction: `two`.** First choice of the two given, and it truly fits: the verdict line carries a mark, and the two commonest wrong first lines (defended because GDP rose; "partly true") both exist, so the right answer is "Neither", which is where `two` teaches best (variety.md). `order` was the alternative (lines of part (ii) in order), but the order of reasons earns no mark (analysis: "both orders earn the marks"), and only the verdict-first rule would be tested. No `sort`, `catch`, `lightning`, `examine`, `slider` or `bet`: one special per lesson, and sort, examine, lightning and tiles-as-special were given to the other two lessons. The analysis's `sort` of spending items and the `catch` on "always" are replaced by mcq ask 1 and by Sir's underline in s04.
- Ledger: `two` is in 5 of 25 lessons (6 of 26 with this one, under 1 in 3); `compare-answers` 7 of 25 (under half). Kind order mcq, mcq, two, tiles, mcq: no kind twice in a row except mcq. Correct positions: 2, 3, 4, 1, 2.
- **Against the chapter's other lessons** (`c12-eco-national-income-01`, `-02`, planned at the same moment; none has a plan yet): their hooks and endings were assigned differently, their special kinds are lightning, sort, examine or tiles; this lesson's students are Arjun and Tanvi (the Political Science lesson c12-pol-bipolarity-02 used Meera and Kabir in its `two`, and its right answer was a student, here it is "Neither").
- **Possible compare.py warning:** c12-pol-bipolarity-02 also has `two` + `compare-answers` with an opinion-or-evaluation verdict. If it is one of the last two lessons made, compare.py may warn "same signature set". Reason to keep: assigned by the orchestrator, different subject and chapter, and the ask here judges two wrong verdicts (answer "Neither") rather than picking the right student.
- The check: `python3 pipeline/steps/step05_validate/compare.py c12-eco-national-income-03` after the first draft.

## 7. Length

| Part | Speech (main path) |
|---|---|
| intro | 14 s |
| s01 | 40 s |
| s02 set-up + ok | 40 + 18 s |
| s03 set-up + ok | 28 + 25 s |
| s04 set-up + ok | 45 + 15 s |
| s05 set-up + ok | 30 + 20 s |
| s06 set-up + ok | 25 + 15 s |
| s07 | 35 s |
| end | 40 s |
| **Total** | **about 390 s (6.5 minutes)**, inside 330 to 500 s for 6 marks; about 900 words of Hinglish at 2.3 words a second |

Gaps between asks stay at 25 to 45 s; s04's set-up is the longest (six sentences) and has three board events in it (card, two marks, the students), so it never runs 45 s without something new.

## 8. Checks for the writer

- Every number spoken: 105 ÷ 107 = 0.9813 (per head about 1.9% lower); reversed 107 ÷ 105 = 1.019. Never "exactly 2%".
- No option uses a valid reason as wrong (analysis section 6 caution): prices, composition of GDP, non-monetary exchanges, externalities, second-hand goods, shares.
- Screen rules: − and ÷ as characters, no space before %, British spelling, "Answer" never shortened. No ₹ anywhere (none is needed).
- Blocks 4 and 5 appear only at `ok:` of ask 3; block 7 only at `ok:` of ask 4; nothing of point 8 before ask 5.
- No figure.

## Writer's notes (step 4)

- **Question card: `question.text`, not `question.subs`.** The Economics checks (`subjects/economics/checks.py`, rules 6 and 8) find the parts (i) and (ii) only in `question.text` lines or `question.parts`, not in `subs`. With `subs` they took point 1) as the first marked line of the whole answer and failed the verdict rule. So the card is the two-line text of `question.json`, and s04 shows the full card again (`question` at 0.3) so that "per capita availability" and "always" are underlined with the card in view. No small per-part card.
- **The `two` ask has three options** (Arjun, Tanvi, Neither): with four, the last option was cut off on every screen size. The "Both" nudge was dropped. Student lines are 18 characters or fewer (longer ones overflowed the two narrow columns at 390 px).
- **Tiles** read Falls, +5%, +2%, Same: two-word tiles wrapped and were cut off at 1280×720.
- **s03 ok line**: the sentence on second-hand goods and shares was cut (five sentences made the praise too long); "bilkul do" is already said in s01.
- **compare.py warning kept:** device `why` is also in c12-eco-national-income-01. Kept, because ask 2 is literally the "because" of the precaution, where its 1½ marks are won (analysis section 7).

## Needs

- `subjects/economics/checks.py` should read part labels from `question.subs` too, so that a two-part answer can use the small per-part card (`{"type": "question", "only": k}`).

## Reshaped for rules version 2 (21 December 2026)

The teachers' review (`pipeline/rules/teacher-review.md`) set 300 s of voice and 4 or 5 asks for a 6-mark question, and the Economics teacher wrote of this lesson: "fine (tap on figure: confusion)". An independent ask review (`review/ask-review-1.md`) then asked for the changes marked "review" below. What changed, and why:

- **Voice:** 333 s on the main path before, 145 s now as recorded (limit 300 s). The first ask moved from 83 s to 18 s; the longest stretch of talk fell from 83 s to about 42 s.
- **Asks: 7 → 4.** Before: mcq, tiles, catch, two, tiles, mcq with a bet, lightning. Now: `sort`, `tiles`, `mcq`, `mcq`.
  - Cut: the `catch` ("tap the word in the question"). This is the tap the teacher found confusing, and the tap itself earned no mark.
  - Cut: the `two` ask on two students' first lines, the closing true-or-false round (`lightning`) and the bet. None earned a mark.
  - Cut (review): the ask on the counter-case numbers. Sir writes the counter-case himself (GDP +5%, population +7%, GDP per head = 105 ÷ 107 ≈ 0.98 < 1).
- **The outsider test (R7).** Each ask is a step that needs the chapter, and nothing on the screen gives the answer away.
  - `sort` (first ask): "Is this spending counted in national income (expenditure method)? Put each item in its box." Four items into Counted and Not counted, before either precaution is taught. It needs final against intermediate expenditure, and a payment for a service against a transfer.
  - `tiles` (review): "Which payment is left out for the same reason as the old-age pension?" Scholarship (right), Doctor's salary, Used car. The figure shows the salary with "classes" coming back and the pension with "nothing in return"; the student carries the reason to a new case. The term "transfer payments" and point 2 are written after the answer, in the book's words. (The tiles say "Doctor's salary" and "Used car" so that three tiles fit one row at 360 wide.)
  - `mcq` (review): the verdict, asked before the formula GDP ÷ population is written. "Defend or refute: choose your first line." The nudge points to the word "always".
  - `mcq` (review): "Which of these raises GDP but can lower welfare?" A factory that pollutes a river (right), A mother teaching her own child, An old-age pension. It needs what is inside GDP and what is not. It comes before the village so that the marked point on distribution is the last line of part (ii).
- **Side working (review, R9):** "₹ 10,00,000 ÷ 100 homes = ₹ 10,000" is written beside the village figure.
- **Cut for the register (R8, R12):** the "you are the national income officer" role-play, the desk figure with the bills and the leader's speech. The lesson opens on the question's own words.
- **Cut as side topics:** the retired employee's pension against the old-age pension; the long end that repeated the lesson (47 s → two sentences).
- **Figures.** In the chain figure the label "counted twice" has its own line above the arrow. The share figure no longer has an "Each gets ?" box. Nothing covers anything else at 360 wide.
- **Board (R9, R10):** each of the five marked blocks is complete by itself, so the end card (`end.answer`) shows the whole model answer by part. The teachers' words are unchanged.
- **Parts:** the lesson declares its two parts, (i) and (ii), 3 marks each.
- **Feedback (R8):** every right-answer line is one word and the reason; every nudge is one sentence ending "phir socho"; hints are at most 11 words.
- **Style:** hook `predict`, opening `predict-first`, ending `what-if-challenge` (lessons 01 and 02 use other choices). `compare.py` passes with warnings that are kept on purpose: `predict-then-see` on a `sort` and `why` on `tiles` name what the student does there.
