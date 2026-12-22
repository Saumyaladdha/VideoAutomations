# Plan · c12-acc-partnership-basics-01

Accountancy, Class 12 · Chapter 1 Accounting for Partnership: Basic Concepts · Assertion–Reason · 1 mark (teachers' bank Q2)
Pattern `misconception-check` · format `assertion-reason` · topic "Charge and appropriation" · title "Partners' salary: which account?" (32 characters)
Source on screen: `{"label": "Competency-based question · teachers' bank"}`. No exam year anywhere.
Answer of record: **(A)**. The teachers' model answer has no error (analysis); it goes on the board word for word.

**In one line:** every salary the student has met is an expense in the Profit and Loss Account; this question says one salary never goes there. The student settles it with one test, "must it be paid even in a year of loss?", used on four payments that all go to a partner. Sir then writes the three checks and the option from the box the student chose.

- **Figures:** none (analysis part 8; guide section 6). Nothing for the figure artist.
- **Special interaction:** `sort`, Charge or Appropriation (the assigned first choice, and the guide's own suggestion for this pattern). It is the only ask.
- **Length:** about 100 s of speech on the main path (1 mark: 40 to 100 s, 1 ask).

## 1. Marks table

The bank puts the whole mark on the answer line. In the exam only the option earns it.

| Mark step | Marks | Who | How |
|---|---|---|---|
| `Answer: (A) Both A and R are correct and R is the correct explanation of A.` | 1 | Sir writes it, as the read-out of the student's sort | s04, last sentence |

The decisions behind that one mark (none has marks of its own):

| Decision | Who | How |
|---|---|---|
| The test: is this payment due even in a year of loss? | **Student** | the sort, on four payments |
| R is correct: partners' salary is an appropriation, not a charge | **Student** | the card "Partners' salary" goes into "No: appropriation" |
| A is correct: so it is on the debit side of the Profit and Loss Appropriation Account | Sir, from the student's box | s03, as Check A is written |
| R explains A: (A), not (B) | Sir | s04, by reading "A because R" aloud |

**What this plan bends, said plainly.** The planner's rule is "always the final answer is the student's". Here the one ask the marks allow is the deciding idea, and Sir writes the option. Reasons: (1) the subject guide gives exactly this for the pattern ("one ask: does R explain A? Or `sort` Charge / Appropriation before the checks"; for a 1-mark option question "one ask on the deciding rule; Sir writes the option"); (2) a 1-mark lesson has one ask (`exam-first.md`, and the Accountancy profile keeps that row); (3) the analysis says the option is close to a memorised line and that the ask should make the student *use* the test on items the question does not name. The student's sort decides R outright and gives Sir the ground for A; nothing in s03 and s04 is a new fact.

**Ready if the reviewers want the letter in the student's hands** (not planned, costs no speech): end s04 sentence 0 as a plain `mcq`, prompt "Both are correct. Which option?", options "(A) R explains A" ✓ and "(B) R does not explain A" (the mistake: "the reason is the deed"; nudge: the deed says whether salary is allowed, not which account shows it; read "A because R" once, phir socho). Sentences 1 and 2 of s04 then become its praise line and write the Link and the answer. Cost: the validator's warning "2 asks for 1 mark" and about 8 s of the student's time.

## 2. The copy on the board

The teachers' four lines, in their order. "A is correct.", "R is correct." and "So R correctly explains A." move into the heads, as the guide does (section 2, Q2). Checked in Python: head + text gives back each model line.

| # | Block | Head | Text | Mark | Written |
|---|---|---|---|---|---|
| 1 | `point` | Check A: correct | Salary to a partner is allowed **only out of profits**, so it is shown on the debit side of the Profit and Loss Appropriation Account, not in the Profit and Loss Account. | | s03, sentence 0 |
| 2 | `point` | Check R: correct | An appropriation is a division of profit among the owners; a charge (like rent or interest on a partner's loan) must be paid **whether there is profit or not**. Partners' salary is an appropriation. | | s03, sentence 1 |
| 3 | `point` | Link: R explains A | Salary goes to the Appropriation Account **because** it is an appropriation. | | s04, sentence 1 |
| 4 | `write`, green, `"wrap": true` | | Answer: (A) Both A and R are correct and R is the correct explanation of A. | **1** | s04, sentence 2 |

- 4 blocks (a 1-mark copy has 3 to 6). Marks: 1 = 1.
- Lengths: heads 16, 16, 18 (limit 48); texts 166, 194, 72 (limit 200); answer line 75 (limit 110 wrapped). Check R has 6 characters to spare: not a word may be added.
- **Bold:** "because" is the teachers' own. The two other bolds ("only out of profits", "whether there is profit or not") are added by this plan so the two long points can be scanned on a phone; they are the words an examiner looks for (analysis part 3) and they are the test the student has just used. No word is changed. If a check objects to them, drop the bold, never the words.
- **No red line and no extra line.** The trap of this pattern ((A) against (B)) is said by Sir at the Link; the bold "because" carries it on the copy. No test line, no note, no account, no journal entry, no amount, no Section number.
- The word is "correct", as this paper prints it, not "true". "Profit and Loss Appropriation Account" and "Profit and Loss Account" in full; the teachers shorten to "the Appropriation Account" only in the Link.
- **Nothing of the copy is visible before the sort.** Check A holds "only out of profits" and Check R names rent and loan interest as charges and salary as an appropriation: three of the four cards.

## 3. The question card

```
"text": "Assertion (A) : Partners' salary is [[dr|debited to Profit and Loss Appropriation Account]] and [[notpl|not to Profit and Loss Account]].\nReason (R) : Partners' salary is [[app|an appropriation of profit]], it is [[notchg|not a charge against profits]].\n[[ask|Choose the correct option]] from the following :"
"options": the four options of question.json, unchanged, with their letters
```

Checked in Python: with the markup taken out, the text is `question.json` → `question.text` exactly.

| Piece | Style | When |
|---|---|---|
| `dr` | underline | s01, as Sir reads the first half of A |
| `notpl` | underline | s01, as he reads the second half of A |
| `ask` | highlight | s01, end of sentence 1 |
| `notchg` | underline | s02, as Sir says what a charge is |
| `app` | underline | s02, as he says what an appropriation is |

No `circle` (the pieces are long). Nothing is ever ticked or coloured on option (A) of the card. The options are 109, 114, 58 and 52 characters, so the card is tall at 360 × 640: the screen reviewer should look at it first. Sir reads A and R; he does not read the four options aloud.

## 4. Scenes

Three short sections so that no screen is crowded: the card and the sort; the two long points; the Link and the answer. Turns: tell, ask (sort), tell, tell.

| section | scene | tell / ask | what Sir explains or demonstrates | what is written on the board | ask kind + prompt | options (✓ / mistake each one catches) | why this ask, here |
|---|---|---|---|---|---|---|---|
| question screen | intro | tell | Hook card (`surprise`): "Every salary you have met is an expense in the Profit and Loss Account. This question says one salary never goes there. Sounds wrong? Try it yourself first!" Two sentences: till now every salary went to the Profit and Loss Account; this question says one does not, chalo saath me check karte hain. He states what the question claims; he does **not** say the claim is right. | hook title "Class 12 · Accounting for Partnership: Basic Concepts · 1 mark" | | | |
| 1 · "The salary claim" (`claim`) | s01 Read A and R | tell | Reads A, then R, once each, in two sentences; ends "sahi option chunna hai". | `question` at 0 · underline `dr` 0.35 · underline `notpl` 0.8 · highlight `ask` 1.8 | | | |
| 1 | s02 Charge or appropriation | **ask** | Set-up, three sentences. (0) A charge is a payment that has to be made whether there is profit or loss. (1) An appropriation is a division of profit: it is there only when there is profit. (2) The question, with the twist: all four of these payments go to a partner; in a year of loss, which of them must still be paid? | underline `notchg` 0.15 · underline `app` 1.1 · nothing of the copy; the praise line writes nothing (section 1 holds only the card) | **sort**, device `why`. Prompt: "Must it be paid even in a year of loss?" Bins: "Yes: charge" · "No: appropriation" | Cards, in this order (bins 0, 1, 1, 0): **"Rent paid to a partner"** → Yes: charge. Wrong box = mistake 5, "anything paid to a partner is an appropriation"; nudge: here the partner is the landlord of the building; does a landlord give up his rent in a year of loss? phir socho. · **"Partners' salary"** → No: appropriation. Wrong box = mistakes 2 and 3, "salary is fixed, like an employee's, so it is an expense"; nudge: an employee can ask for his salary in a year of loss, but a partner is an owner; what is there to divide when there is no profit? phir socho. · **"Interest on partners' capital"** → No: appropriation. Wrong box = "interest is always a cost"; nudge: capital is the owner's own money in the firm; out of what does an owner get a return in a year of loss? phir socho. · **"Interest on a partner's loan"** → Yes: charge. Wrong box = mistake 5 again; nudge: with a loan the partner stands like a bank, a lender; does a lender give up interest because the firm made a loss? phir socho. | This is the concept of the question (analysis part 7: Check R is "the concept", mistakes 2 and 5 live here) and the place where it can be *used* and not recalled: three of the four items are not in the question, and all four are paid to a partner, so neither the name "salary" nor the words "paid to a partner" gives the box away. Items that belong in groups is what `sort` is for. The card "Partners' salary" is R itself, judged by the student. R printed on the question card is the claim under test, not an answer on the board. |
| 2 · "Check A and Check R" (`checks`) | s03 The two checks | tell | Bridge "To…" (bank and point ahead). (0) So A is correct: salary comes only out of profit, that is why it sits on the debit of the Appropriation Account. (1) R is correct too: it says what you have just sorted, salary is an appropriation, not a charge. | `point` Check A at 0.2 · `point` Check R at 1.2 | | | |
| 3 · "Link: (A) or (B)?" (`link`) | s04 The Link and the option | tell | Bridge "Ab…" (caution), the trap where it bites. (0) Both are correct, and this is where marks are lost: option (A) or (B)? (1) Put "because" after A and read R: salary goes to the Appropriation Account because it is an appropriation. (2) The sentence reads true, so the answer is option (A): R is the correct explanation of A. | `point` Link at 1.5 · `write` wrap, green, Answer with `"mark": "1"` at 2.4 | | | |
| end | end | tell | Ending `real-life-link`: any shop near you that partners run. (0) In a year of loss the rent and the staff's salary still go out: that is a charge. (1) The owners get something only when there is profit: that is an appropriation. (2) And before writing the letter, read "A because R". | end title "Partners' salary: out of profit" · end card "A bad year: who still gets paid?" (`card_at` 0.4) · the three remember points as he says them (`remember_at` 0.75, 1.6, 2.5) | | | |

**Praise line of the sort (`ok_say`, two sentences):** "Shabaash!" · rent and interest on the loan have to be paid anyway, but salary and interest on capital come only out of profit. It names all four cards with the reason and says nothing about A, the Link or the letter.

**Hint of the sort:** ask one thing of every card: the firm made a loss this year; does this payment still have to be made?

**Remember (3, in the order Sir says them):** "Charge: paid even in a year of loss" · "Appropriation: only out of profit" · "Both correct? Read 'A because R'".

**Word cards (none may say which box an item goes in):** Assertion · Reason · correct explanation ("A because R" reads true) · partners' salary (an amount a partner gets for working in the firm, only if the deed allows it) · charge against profits · appropriation of profit · Profit and Loss Appropriation Account · debited · partnership deed. Meanings as in analysis part 10. The third field never says "salary is an appropriation", never names rent or loan interest as a charge, and never says which option is right.

## 5. Explain-before-ask

- **s02 (sort).** Sir has read A and R and underlined the two halves of A. He then teaches the two words of R that a student may not know, one sentence each, underlining each in R as he says it: a charge must be paid profit ho ya loss; an appropriation is a division of profit and exists only when there is profit. Only then does he ask, and he puts the test into one picture: a year of loss. The prompt and the two boxes repeat the test in English, so it stays in view while the cards are sorted. What he does **not** say before the ask: which kind salary is, which account either kind goes to, or anything about rent, loans or capital.
- **The trap** ((A) against (B): both correct, is R the reason?) is told in context in s04, in one sentence, with the test "A because R". No wrong answer is written first.
- **Bridges.** After the sort: "To A correct…" banks the student's box and turns it into Check A. Into s04: "Ab dono correct hain, par…" is the caution. Into the end: the same test seen in a shop.
- **Not said anywhere** (analysis, note 4): "always" or "kabhi nahi" about partners' salary; a deed can make it a charge. The teachers' own words "allowed only out of profits" are the limit of what Sir claims. Also cut: the format of the account, the journal entries, the credit to the partner's capital account, the Act, the deed as the reason salary is allowed, any amount.

## 6. Variety

| Choice | Value | Why |
|---|---|---|
| hook | `surprise` (assigned) | A sounds wrong to a student: a salary that is not an expense. Ledger: used 0 times in the whole library |
| opening | `given-first` | fixed for exam-first. An Assertion–Reason copy has no Given block, so the first scene reads the card |
| skeleton | `exam-copy` | fixed |
| exam | `copy-on-board` | fixed |
| ending | `real-life-link` (assigned) | the test is visible in any shop: who is still paid in a bad year. Used twice in other subjects, never in Accountancy |
| s02 | `sort` · device `why` | the student decides the Reason of this Assertion–Reason: which kind of payment salary is, and so why it sits where A says |

- **Ask kinds and positions:** one ask, a `sort`, in scene 2 of 4 (tell, sort, tell, tell). The right boxes run 0, 1, 1, 0. No slider, no figure, no second ask.
- **Why `sort` and not `lightning`:** a lightning round gives no reason for a wrong card (its reactions are on screen only), and it belongs at the end. Here the judging of the items is the solving itself, and each wrong box has a real mistake and its own nudge.
- **The device warning.** `variety.py` lists `why` for mcq only, so it will warn that it "does not usually suit a sort" (the Physics lesson `c12-tir-three-liquids-01` carries the same pair). It is kept because it is true: the sort settles R, the reason. `given-or-asked`, the only device listed for a sort, would be false here. `what-if` would also be true (the profit turns into a loss) but `c12-acc-partnership-basics-02` already uses it on part (iv) of its case, and two lessons of one chapter should not share a special device. `why` has 2 uses in the library, none in Accountancy.
- **Budget.** The checks count per subject: `sort` will be in 1 of Accountancy's 3 lessons, inside 1 in 3. Across the whole library it is in 3 of 9; it is kept because it was assigned to this lesson, the guide names it for this pattern, and the other two sorts of that kind are in other subjects (Physics: given or to find; Business Studies: three headings).
- **Against the other lessons of the chapter.**
  - `c12-acc-partnership-basics-02` (the 4-mark case; its `plan.md` was read): hook `two-students`, ending `what-if-challenge`, asks examine · tiles · mcq · mcq at scenes 4, 5, 7, 8 of 8, devices `be-the-examiner`, `compute`, `choose-formula`, `what-if`, praise openers "Kya baat hai!", "Perfect!", "Ye hui na baat!", "Wah!". This lesson shares none of them: hook `surprise`, ending `real-life-link`, one sort at scene 2 of 4, device `why`, opener "Shabaash!". Its part (iv) and the card "Interest on partners' capital" here rest on the same rule (nothing out of a loss); there it is a worked amount, here one card among four, and neither lesson refers to the other.
  - `c12-acc-partnership-basics-03` (the 6-mark accounts) had no `plan.md` when this was written. It was given other first choices (two, tiles, and its own hook and ending) and has 4 to 6 asks, so the positions and the order of kinds cannot match.
  - This lesson has no number, no account and no working note; its board is three points and a line.
- **Round 1: a second ask, s03 `mcq` · device `why` (content fix 1).** The validator warns "2 asks for 1 marks (expected 1 to 1)". It is kept because `exam-first.md`, which wins over the other rules, says the final answer is always the student's: the (A)-or-(B) link is the trap of this pattern, and the sort alone settles only R. The mcq is a plain ask, not a special interaction; the sort stays the lesson's one special interaction. It sits in section 1, after the sort and before the checks are written, so neither the "so" of Check A nor the Link line gives it away. Its words are paid for by cuts in the last scene and the end (main path 228 words, under 230). Scenes are now tell, sort, mcq, tell, tell (s01 to s05).
- **Praise openers:** "Shabaash!" (sort), "Sahi pakda!" (mcq).
- The run of `python3 pipeline/steps/step05_validate/compare.py` after the first draft is the check.

## 7. Length

About 1.7 minutes. A draft of every main-path line was counted in Python: intro 26 words · s01 30 · s02 37 + praise 22 · s03 29 · s04 45 · end 40 = **229 words, about 100 s** (target 40 to 100 s; the validator fails above 112 s, which is 257 words). This is the top of the range, because 430 characters of the teachers' answer have to be written while Sir speaks. Keep the main path at or under 230 words: every added word must replace another. One ask. Sir does not read the points aloud; he says one short sentence while each is written.

## 8. Notes for the writer

- Top level: `"pattern": "misconception-check"`, `"format": "assertion-reason"`, `"topic": "Charge and appropriation"`, `"title": "Partners' salary: which account?"`, `style` as in the table.
- The sort must sit in section 1, with the question card: a `mark` works only on the card of its own section. Its praise line writes nothing; the copy starts fresh under the heading of section 2.
- Card texts are the checked wordings of analysis part 7 (22, 16, 29 and 28 characters). If a chip wraps badly inside a box at 360 × 640, shorten only to "Rent to a partner", "Interest on capital", "Interest on partner's loan"; "Partners' salary" stays as the question spells it. Box labels are 11 and 17 characters.
- Sir says "debit", "account", "P and L Appropriation account", "option A", "A because R". He never calls debit "minus", never says "format ratt lo".
- Board timing: 9 of the 10 timed items land mid-sentence. In s03 each long point starts early in its sentence so that it is written by the time Sir finishes.
- Facts used outside the copy, all from analysis parts 6, 7 and 9: rent paid to a partner is a charge (NCERT page 15); interest on a partner's loan is a charge, allowed even in a loss (past paper 2023, Set 67/3/1; NCERT Illustration 4); interest on capital and salary are not allowed in a year of loss (NCERT page 9). That an employee's salary is an expense in the Profit and Loss Account is Class 11 work; the analysis did not re-check it in a book. It is used in the intro, in one nudge and in the end line.
- Screen strings were run through the profile's `never_on_screen` list: no hit.

## Needs

- **Sort card at 360 × 640 (player, since the 17:59 restyle of `sort` in `pipeline/player/asks.js` and `blocks.css`).** With a wrong-answer bubble open, the second row of chips ("Interest on capital", "Interest on loan") is cut at the bottom of the sheet, and `test.js --wrong --size 360x640` reports it as hidden. The lesson cannot avoid it: any sort with 3 or more chips gives two chip rows at 360 px, and the bubble is already at its minimum height. The same failure shows in `c12-hist-kinship-caste-class-01`. Before the restyle this lesson passed all three sizes. The fix belongs in the player (a shorter box `min-height` or a scrolling chip pool in the small sheet).
- **Question card at the start of s01 (player).** With the card at `"at": 0`, the board did not scroll to show the bottom of this tall card at 360 × 640 and 1280 × 720 (`ensure` runs before the scene is live). The card is now written at `"at": 0.05`, a fraction of a second into "Assertion…", and the view then follows it.
- **Card wording.** The fourth card is "Interest on loan", not "Interest on partner's loan": the longer chip takes a third row at 360 px. Sir's set-up line says all four payments go to a partner, and the nudge calls the partner the lender.
- **Round 1 player issues (screen review fixes 1, 3, 4, 6; content fix 3).** These are in the shared player and are not fixed in this lesson; they should be logged in `pipeline/KNOWN-ISSUES.md` by whoever owns `pipeline/`:
  - the sort sheet at 360 × 640 hides the second chip row (above);
  - the question card re-wraps between screens (`.qcd p` font size follows the frame height; the `.hl` mark class collides with the link-button rule at `player.css:130`). This lesson now uses an underline, not a highlight, for the `ask` mark, which removes the `.hl` half;
  - the "Earlier boards · N" pill covers the first board line;
  - the chip sub says "1 marks" for a 1-mark question, and the wavy underline breaks into pieces at 360 px.


## Reshaped for rules version 2 (21 December 2026)

The teachers called the first lessons too long, too simple and full of questions (Accountancy Q1: "too lengthy", "over-simplifying", "too many questions"). This lesson was cut to the 1-mark budget and its asks were re-judged by the outsider test.

| | before | now | budget |
|---|---|---|---|
| Voice on the main path | about 108 s | 73 s by words (VOICE01) | 75 s |
| Asks | 3: examine, sort, mcq | 2: sort, the paper's MCQ | 1 or 2 |
| First ask | 28 s | 19 s by words | 20 s |

**What was cut and why**
- The "Rohan's copy" section and its examine ask: a warm-up that earned no mark.
- Praise lines cut to a word and the reason; each wrong answer gets one nudge ending "phir socho"; the end is two sentences.
- The office picture (wall, shelf, coin stacks, ledgers on clipboards, a bill, rupee notes, two people at a desk). `fig_flow.py` now draws a plain flow diagram: Income, P&L A/c, the net profit arrow, P&L Appropriation A/c, Partners, and Charges under the P&L A/c. Every shape is an account or a flow, no label is nearer than 6 px to another at 360 wide, and nothing is drawn over anything.
- The swap from "a year of loss" to "a year with profit". The picture stays a year of loss to the end: the cross on the net profit arrow, charges paid, the salary written in the Appropriation Account that the profit never reaches.

**The asks, by the outsider test (R7)**
1. s02, sort: rent to a partner, partners' salary, interest on a partner's loan into "Paid even in a loss" or "Only out of profit". Needs the chapter: a charge against profit or an appropriation of profit. The figure names no item before the answer. The trap is the salary (an employee's salary is an expense, a partner's is not).
2. s04, the paper's own MCQ with its four options. Before this change Sir said "A is correct, and so is R" and the board showed both checks, so only the link was left to judge. Now nothing is declared before the ask: the student judges A, R and the link. The three checks (the teachers' wording, unchanged) are written after the answer, in s05.

**Prompts now say what to do:** "Put each payment in its box: is it paid in a year of loss?" and "Choose the correct option for A and R".

**Warnings left (compare.py, advisory):** the device `predict-then-see` on a sort ask, and sort in 2 of the chapter's 3 lessons (lesson 03 sorts the sides of the Appropriation Account). Both sorts are the mark-winning step of their question, so they stay.

**Open, in the shared player:** at 360 x 640 the card of the paper's MCQ cannot show all four long assertion-reason options at once (option D is cut off at the card's bottom edge until the student scrolls). The options are the paper's own words, so the lesson cannot shorten them. The same happens in the other subjects' assertion-reason lessons.
