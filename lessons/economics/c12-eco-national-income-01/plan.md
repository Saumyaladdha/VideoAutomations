# Plan · c12-eco-national-income-01

Economics, Class 12 · Chapter 1 National Income and Related Aggregates · Assertion–Reason · 1 mark
Pattern `misconception-check` · format `assertion-reason` · topic "Consumer durables and capital goods" · title "Cars, fridges: durable or not?" (30 characters)
Source: `{"label": "Competency-based question"}` as `question.json` says. No exam year, no paper name on screen (analysis, note 3).

## Before writing: what is carried over from the analysis

1. **The teachers' answer is right and stays in their words.** Only two things move, as the guide (section 2, Q2) says: the answer line is written **last** (the bank prints it first), and the heads read "Check Assertion (A)" and "Check Reason (R)". The text under each head is the bank's, complete (with "(used by households)" and "(used by firms)": the guide's "…" is not for the board).
2. **No Link step**: A is false (guide section 7, item 9).
3. **Once A is false only (D) is left**, so "which option?" is never asked. The two asks are the two verdicts.
4. **Sir never says "car to car hi hai, same good"** (analysis, note 5): by use the car is a consumer good at home and a capital good in a firm; by life it is durable in both places.

## Marks table

The examiner gives the 1 mark for the option only.

| Mark step | Marks | Who |
|---|---|---|
| Answer line: (D) with the option's full words | 1 | **student's verdicts** (Ask 1 + the last card of Ask 2); Sir writes the line in the praise of Ask 2 |

The decisions behind that line:

| Decision | Who | How |
|---|---|---|
| A is false (cars and fridges are durable; "non-durable" is the flipped word) | **student** | `mcq` with reasons, s02 |
| R is true (both kinds of goods last for years; only the end user differs) | **student** | `lightning`, s03, its cards build up to "So Reason (R) is true" |
| No Link (A false) | Sir | says it in one clause; nothing to decide |
| A false → (A), (B), (C) out → (D) | Sir, in the praise of s03 | it follows from the two verdicts already given; asking it would ask what is on the board (`exam-first.md`) |

2 of the 2 real decisions are the student's, and the final answer is made of them.

## The copy on the board (the exam answer)

| # | Block | Head / text | Mark | Written |
|---|---|---|---|---|
| 1 | `point` | head "Check Assertion (A)" · text "Cars and refrigerators are not non-durable goods. They last for many years, so they are durable goods, whether households or firms use them. So A is **false**." | | s02, praise line (`ok:1.4`) |
| 2 | `point` | head "Check Reason (R)" · text "Consumer durable goods (used by households) and capital goods (used by firms) both last for many years. Only their end users are different. So R is **true**." | | s03, ok_say (`ok:0.5`) |
| 3 | `write`, green, `"wrap": true` | Answer: (D) Assertion (A) is false, but Reason (R) is true. | **1** | s03, ok_say (`ok:2.3`) |

- 3 blocks (1 mark: 3 to 6 lines). Marks 0 + 0 + 1 = 1.
- Lengths (checked by the analyst in Python): heads 19 and 16 (limit 48); texts 155 and 153 without the bold marks (limit 200); answer line 59 (so `wrap`, limit 110).
- The only bold is the teachers' own: **false**, **true**. The answer line is plain green, the option's full words, never the letter alone.
- No Given block, no formula, no figure, no table, no `note` (a "two ways to sort goods" note was considered and dropped: the teachers' copy does not have it, `exam-first.md`).

## The question card

```
"text": "Read the following statements: Assertion (A) and Reason (R). [[ask|Choose the correct option]] from those given below:\nAssertion (A) : Goods such as cars, refrigerators etc. are [[nd|non-durable]] in nature, [[hf|regardless of whether they are used by households or firms]].\nReason (R) : Consumer durable goods and capital goods have [[dur|a common feature of durability]], even though they may have [[eu|different end users]].",
"options": the four options of question.json, word for word
```

| Piece | Marked | When | Why |
|---|---|---|---|
| `ask` "Choose the correct option" | highlight | s01, sentence 2 | what is asked |
| `hf` "regardless of whether they are used by households or firms" | underline | s02, sentence 0 (as Sir says "kaun use karta hai") | Sir names A's claim about the users, honestly: it is the bait, and he does not say it is wrong |
| `nd` "non-durable" | highlight | **s02 praise only** (`ok:2.3`, on the word "non-durable") | the flipped word, shown only after the student has judged A. **Never marked, circled or said with stress before Ask 1.** |
| `dur` "a common feature of durability" | underline | s03, sentence 1 | R's first claim |
| `eu` "different end users" | underline | s03, sentence 1, later | R's second claim |

- The card is tall on a phone (two statements of 141 and 137 characters and four options up to 111). It is read in its own scene (s01).
- No tick or colour on option (D) of the card until the answer line is written.
- Writer: check that the markup leaves the text word for word (strip `[[k|…]]` and compare with `question.json` in Python).

## Figures

None. `figure_needs` and `answer_tables` are empty; the guide says most Economics lessons need none, and the copy has no picture. The planner's two-way table (by use / by life) stays in Sir's words only.

## Scenes

Two sections. Turns: tell, ask (mcq), ask (lightning).

| section | scene | tell / ask | what Sir explains or demonstrates | what is written on the board | ask kind + prompt | options (✓ / mistake each one catches) | why this ask, here |
|---|---|---|---|---|---|---|---|
| question screen | intro | tell | Hook `examiner`, two sentences: the examiner's one mark sits only on the option; the option is built from two verdicts, one on A and one on R; "chalo saath me dekhte hain". | hook title "Class 12 · National Income and Related Aggregates · 1 mark" · hook text "The examiner gives this 1 mark to one option only. Two verdicts decide it: one on A, one on R." | | | |
| 1 · "Durable or not?" | s01 Read A and R | tell | Reads A, then R, once each, in his words (he says "non-durable" plainly, as it is printed, without stress), then "sahi option choose karna hai". | `question` at 0 · highlight `ask` at 2.4 | | | |
| 1 | s02 Judge A | **ask** | Set-up, 2 sentences: goods are looked at in two ways: who uses them (household or firm), and how long they last; "jo kai saal chale wo durable, jo jaldi khatam ho jaye, jaise doodh ya bread, wo non-durable". No car, no fridge in this sentence. Then the question: "To A true hai ya false?" | underline `hf` at 0.5 · praise: highlight `nd` `ok:2.3`, `point` Check Assertion (A) `ok:1.4` (order of `at` values: point first, then the highlight as he says the word) | **mcq**, device `why`. Prompt: "Is Assertion (A) true or false?" | (1) "True: a car lasts for years with a household or a firm" (54): misreads "non-durable" as "durable" (mistake 1, the commonest, leads to (A)); nudge: read A again word by word, which word is written about the goods? phir socho. · (2) **"False: they last for many years, so they are durable"** (52) ✓ · (3) "True: goods that households consume get used up" (47): a consumption good taken as used up (mistake 3, leads to (C)); nudge: think of the milk and the fridge in the same house, do both get used up as fast? phir socho. · (4) "False: at home it is a consumer good, in a firm a capital good" (62): right verdict, wrong reason, use mixed with life (mistake 4); nudge: the user tells consumer or capital; A talks of how long the goods last; phir socho. | The mark is lost here (mistakes 1 to 3). The verdict alone would be a coin toss, so each option carries a reason, and option 4 catches the student who gets "false" for the wrong reason (who then doubts R). Right option 2nd of 4. |
| 2 · "R on its own" | s03 Judge R | **ask** | Bridge "Ab R ko alag se check karte hain" (next step; it also pre-empts mistake 5 without naming it). Names R's two claims while underlining them: durability is common, the end users differ. Then: "Har card true hai ya false?" He does not say R is true, and does not yet point out that only (D) is left (that would give R away: "both false" has no option). | underline `dur` at 1.3 · underline `eu` at 1.75 · ok_say: `point` Check Reason (R) `ok:0.5` · green `write` wrap Answer line, mark "1", `ok:2.3` | **lightning**, device `quick-recall`. Prompt: "Judge each card about R". `seconds: 25`. Cards, in this order: 1 "Both kinds of goods in R last for many years." **true** · 2 "Only capital goods are durable." **false** (mistake 3) · 3 "Both kinds of goods have the same end users." **false** (misreads R's second half) · 4 "A is false, so R must be false." **false** (mistake 5) · 5 "So Reason (R) is true." **true** (the verdict itself, the student's) | R is two statements to judge plus one false inference (mistake 5), which is what a true/false round is for. Each false card is a real mistake from the analysis; the last card is the verdict, so the student, not Sir, decides R. True/false pattern T F F F T. |
| end | end | tell | Bridge "To yaad rakho…". Three short sentences, one per remember point, in order. Ending `recap-trap`: the flipped word, R judged on its own, and the options that fall with A. | end title "One flipped word: option (D)" · the three remember points (`remember_at` 0.5, 1.4, 2.4) · end card "Read every word before you judge." | | | |

**Praise and ok lines (they write the copy, so their content is fixed):**
- s02 praise: "Sahi pakda!" (sentence 0) · cars and fridges last for many years, whoever uses them, so they are durable (sentence 1, Check A point at `ok:1.4`) · one word is written the other way, non-durable; yahin marks kat-te hain; so A is false (sentence 2, highlight `nd` at `ok:2.3`).
- s03 ok_say: the lightning ask moves on whatever the score (the player calls it answered when the cards or the 25 s run out), so the line **opens without praise**: "Dekho," · a family's car or a firm's machine, both last for years; only the end user differs; so R is true (sentence 0, Check R point at `ok:0.5`) · A is false, so (A), (B), (C) all go, because all three take A as true (sentence 1; this is the analysis's closing caution, and where the "no Link" is said) · "Answer option D, poore words ke saath" (sentence 2, the answer line at `ok:2.3`).
- No praise opener repeats ("Sahi pakda!" once; s03 has none).

**Hint:** s02: "A ka har word dhyan se padho, aur socho, fridge kitne saal chalta hai." (Lightning has no hint and no per-card nudge: the player says "It was true / false" after each card.)

**Remember (3):** "Read A word by word: non-durable ≠ durable" (42) · "Judge R on its own, even if A is false" (38) · "A false: (A), (B), (C) are out" (30).

## Explain-before-ask

- **s02 (mcq on A):** Sir has read both statements. He then gives the two ways to sort goods, by user and by life, and defines durable and non-durable with examples that are not in the question (milk, bread). He underlines A's user clause as he says "kaun use karta hai", so the student meets the bait honestly. He never says "durable" of a car or a fridge before the answer, Check A is written only in the praise, and "non-durable" is highlighted only then.
- **s03 (lightning on R):** Check A is on the board. Sir says R is judged on its own and names R's two claims as he underlines them. He does not give the verdict, does not write Check R, and does not mention the options yet. The verdict is the last card.
- **The trap** (one flipped word) is named where it bites: in the praise of s02, with the highlight on "non-durable", and again in the end (`recap-trap`). No wrong answer is written first. No side topics: no final and intermediate goods, no depreciation, no circular flow.

## Variety

| Choice | Value | Why |
|---|---|---|
| hook | `examiner` (assigned) | the question is all-or-nothing on one option, built from two verdicts; that is how the examiner marks it. Ledger: 3 of 25 (c12-lens-real-double-01, c12-math-integrals-01, c12-acc-partnership-basics-03), inside the 1-in-3 budget |
| opening | `given-first` | fixed for exam-first; an Assertion–Reason copy has no Given block, so the first scene reads the card |
| skeleton | `exam-copy` | fixed |
| exam | `copy-on-board` | fixed |
| ending | `recap-trap` (assigned) | the whole lesson turns on one flipped word; remembering it is the point. Ledger: 5 of 25, inside the 1-in-2 budget |
| s02 | `mcq` · `why` | plain mcq; the verdict alone is a coin toss, so the options are verdict + reason and the student picks the reason. `why` is the most used device (7), but it is the honest description: the alternatives (`trap-word` needs a catch, `confidence-bet` would be a second special) do not fit with one special per lesson |
| s03 | `lightning` · `quick-recall` (assigned first choice) | used 0 times in the library, device 0 times. It fits: R is a set of true/false judgements. `variety.md` places lightning at the end of a lesson; here it is the last decision before the answer line, which Sir writes in its ok line, so it is in effect the closing round, and it sits on a line of the copy (Check R) as `exam-first.md` wants for the one special interaction |

- **Why not `sort`:** sorting the same statements into "True" and "False" boxes says the same as lightning, and lightning is the least used kind in the library; sort is at 6 of 25.
- **Why not `bet` on R** (the guide's own suggestion): it would be a second special interaction; one is the limit (`exam-first.md`).
- **Ask kinds and positions:** tell, mcq, lightning (asks in scenes 2 and 3 of 3). One special. Right option 2nd of 4 in the mcq; T F F F T in the round.
- **Against the other lessons of Chapter 1** (planned at the same time, no plan on disk yet): c12-eco-national-income-02 is a 4-mark numerical (value added, two firms) and c12-eco-national-income-03 a 6-mark "precautions / refute" points answer; they were given examine, tiles, two and order, and other hooks and endings. This lesson takes none of those. Its two sections ("Durable or not?", "R on its own") share no title with them.
- **Against the library:** c12-math-integrals-01 has the same hook and ending ids (examiner, recap-trap) but is Mathematics, with tiles and a bet; its hook is the integral's working, ours is the all-or-nothing option. The other 1-mark A–R lessons: c12-phy-electric-charges-01 (real-life, exam-tip, catch + mcq), c12-bio-molecular-basis-01 (trap, next-topic-link, tiles + mcq), c12-acc-partnership-basics-01 (surprise, real-life-link, sort). None uses lightning.
- The run of `python3 pipeline/steps/step05_validate/compare.py` after the first draft is the check.

## Length

About 1 minute 40 s. Main path drafted and counted in Python: intro 28 words · s01 33 · s02 39 + praise 29 · s03 23 + ok 44 · end 31 = **227 words, about 99 s** (target 40 to 100 s; the validator fails above 112 s, about 257 words). Keep the main path at or under **225 words**: every added word must replace another. The 25 s of the lightning round is the student's time, not speech. 2 asks (the profile allows 1 to 2 at 1 mark).

Draft lines, for the writer to polish (Roman Hinglish):
- intro: "Is question me examiner ka ek mark sirf option par hai." · "Wo option do verdicts se banta hai, A ka aur R ka, chalo saath me dekhte hain."
- s01: "Assertion kehta hai, cars aur refrigerators non-durable hain, households use karein ya firms." · "Reason kehta hai, consumer durables aur capital goods me durability common hai, users alag hain." · "Sahi option choose karna hai."
- s02: "Goods ko do tarah se dekhte hain: kaun use karta hai, aur kitne din chalte hain." · "Jo kai saal chale wo durable, jo jaldi khatam ho jaye, jaise doodh ya bread, wo non-durable." · "To A true hai ya false?"
- s03: "Ab R ko alag se check karte hain." · "Iske do claims hain, durability common, aur users alag." · "Har card true hai ya false?"
- end: "To yaad rakho, A ka har word padho, non-durable aur durable alag hain." · "R ko alag se judge karo, A false ho tab bhi." · "A false, to sirf D bachta hai."

## Notes for the writer

- `"pattern": "misconception-check"`, `"format": "assertion-reason"`, `"topic": "Consumer durables and capital goods"`, `"source": {"label": "Competency-based question"}`, `"style": {"hook": "examiner", "opening": "given-first", "skeleton": "exam-copy", "exam": "copy-on-board", "ending": "recap-trap"}`.
- **Word cards must not give Ask 1 away:** no card may name a car or a refrigerator as durable (the analysis's card for "Consumer durable goods" lists them: drop those examples, use "a television set" or none). Safe cards: Durable, Non-durable (milk, bread), Capital goods (machines, tools), End user, Regardless of, Assertion and Reason.
- Sir says "A", "R", "option D"; "consumer durables", "capital goods", "end user" in English. No number of years ("kai saal" is enough; NCERT gives no cut-off).
- Lightning: check that each card fits the card at 360 × 640 (longest 45 characters). If 25 s is tight in the test, keep 25 and shorten a card; do not drop card 5 (it is the student's verdict on R).
- Check A must not appear before the mcq is answered, Check R and the answer line not before the round ends (all at `ok:` times).

## Writer's notes

- Source label is `question.json` → `source_text` exactly ("Competency-based question · teachers' bank"); the question cards carry the shorter label "Competency-based question" with "1 mark", because the long label pushed the marks tag off the card on a phone.
- Section 2 shows the question card again ("The statements, again") so that R is in view while the student judges the cards; the underlines on R's two claims sit there, as planned for s03.
- `compare.py` warns that the device `why` is shared with c12-eco-national-income-03 (2 of 3 lessons in the chapter). Kept: the ask on A asks the student to choose the reason behind the verdict, which is what `why` names; `trap-word` is for a catch, and a second special interaction is not allowed (see Variety).
- Main path trimmed to 227 words (about 99 s) to stay inside the 1-mark target.

## Needs

- [player] Lightning round: the reaction to card k ("It was true · Nahi, ye sach hai.") is drawn above card k+1, so at 360x640 "It was true" sits over the false card "Only capital goods are durable." (screen review round 1, problem 2). Fix in `pipeline/player/asks.js` (`ASKX.lightning`): name the judged card in the reaction, or hold the judged card with its verdict for about 0.8 s before drawing the next one; until then, log it in `pipeline/KNOWN-ISSUES.md` beside the existing lightning entry. Not changed here: the writer does not edit `pipeline/` for one lesson.

## Reshaped for rules version 2 (21 December 2026)

The teachers' review (`pipeline/rules/teacher-review.md`) set 75 s of voice and 1 or 2 asks for a 1-mark question. An independent ask review (`review/ask-review-1.md`) then asked for one ask only, put before any proof is on the board. What changed, and why:

- **Voice:** about 98 s on the main path before (the old recording), 48 s now as recorded (limit 75 s). The one ask comes at 17 s.
- **Asks: 3 → 1.** Cut: the opening true-or-false round (`lightning`, five cards), the separate "Is Assertion (A) true or false?" `mcq`, the verdict grid (`cell`), and the warm-up `sort` of an earlier reshaped version. One mark, one ask: the paper's own four options with the paper's letters (`"paper": true`, R3).
- **Ask before the proof (R7).** Sir reads the Assertion and the Reason; two phrases of the question are underlined as he reads ("regardless of whether they are used by households or firms" and "different end users"); the student chooses the option. Nothing on the board says which statement is false: no figure, no "Consumer durable" or "Capital good" label, no check line. The ask needs the chapter: what "durable" means, and that consumer durables and capital goods are both durable and differ only in the end user.
- **The proof comes after the answer.** A plain two-column chart (a household's car, a firm's car; each "lasts many years"; "Consumer durable" and "Capital good"; "both durable, different end users"), the two checks in the teachers' words, and the answer line with its 1 mark. Sir says one sentence for each check.
- **Figure redrawn.** No pictures of a house, a car, a factory or a milk carton. Every label has its own space; the labels that come later have their space empty before.
- **Feedback (R8):** the right-answer line is one word and the reason ("Bilkul! Cars kai saal chalti hain: Assertion false, par Reason true."; the review's longer line took 7.3 s when recorded, over the 6 s limit, and the validator does not let Sir say "option D" without its words). Each nudge is one sentence that points to the Assertion's own word "non-durable" and ends "phir socho". The end is two short sentences on the one trap (a flipped word).
- **End card:** `end.answer` shows the model answer (the answer line with its 1 mark).
- **Style:** hook `trap`, opening `read-and-mark`, ending `recap-trap`. `compare.py` warns that the lesson has no signature interaction: a 1-mark Assertion-Reason question has one ask, and it has to be the paper's own MCQ.
- **Open (shared player):** the paper's four options (up to 111 characters each) are taller than the answer card. At 360×640 the card is about 402 px high and the four options with the prompt and the "Tap to answer" line need about 470 px, so option (D) starts below the card's fold and the student must scroll the card. 390×844 and 1280×720 pass. The prompt is already one short line ("Choose your option"); the options are the paper's own words and may not be shortened (R3). The card needs a taller limit or a tighter layout for long paper options in the player (`pipeline/player/`), which a lesson may not edit. The Accountancy lesson `c12-acc-partnership-basics-01` has the same fault.
