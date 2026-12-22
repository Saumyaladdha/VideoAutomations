# Plan: c12-bst-nature-of-mgmt-02

Business Studies, Class 12, Chapter 1 (Nature and Significance of Management). Teachers' bank Q3, 3 marks.
Pattern `identify-from-case`, format `case`, topic "Objectives of management". Source label exactly as `question.json` gives it: "Competency-based question · teachers' bank" (no year is added).

The answer of record is the teachers' model answer, unchanged: the opening line, then Survival, Profit, Growth, each with its quote and one sentence, 1 mark each.

## 1. The copy on the board (planned first)

Four blocks, in the teachers' order. Nothing else is written on the board: no note, no red line, no sheet.

| # | Block | Content (word for word from `question.json`) | Mark | Written in |
|---|---|---|---|---|
| 1 | `write wrap` | The case shows the three **organisational objectives** of management: survival, profit and growth. | none | s03, sentence 0 |
| 2 | `point` n `1)` | head: Survival · quote: Since its inception, 'Quick Solutions' was earning enough revenue to cover the costs. · text: Management must earn enough revenue to cover costs so that the business continues to exist. | 1 | s03, sentence 1 |
| 3 | `point` n `2)` | head: Profit · quote: ... the company started making profits. It was a big incentive for Sana and Mihir for the continued successful operation of the enterprise. · text: Profit covers costs and risks and gives an incentive to carry on the business. | 1 | s04, with the right answer (`ok:1.3`) |
| 4 | `point` n `3)` | head: Growth · quote: ... decided to make additional capital investment and hired more employees ... expanded their product line ... · text: Growth (more capital, employees, products, customers) shows the long-term success of the business. | 1 | s06, sentence 0 |

Marks 1 + 1 + 1 = 3. A `point` is one block (heading, quote, sentence appear together), so each point is placed on the sentence in which Sir dictates it. The board adds the double quotation marks; the single quotes of 'Quick Solutions' stay.

## 2. Marks table

| Mark step | Marks | Who | How |
|---|---|---|---|
| Opening line: the group (organisational objectives) | 0 | Sir | told, right after the student has named the first objective |
| 1) Survival: which objective the line "was earning enough revenue to cover the costs" shows | 1 | **student** | ask A, `mcq` with the bet. Sir then dictates the sentence |
| 2) Profit: the line "the company started making profits" | (part of 1) | Sir | told: the word "profits" is printed in the line, asking it would be a reading check |
| 2) Profit: where the next line, "It was a big incentive for Sana and Mihir ...", belongs (it completes the quote and is the reason behind the sentence "gives an incentive to carry on the business") | 1 | **student** | ask B, `tiles` |
| 3) Growth: which line of the case proves it | 1 | **student** | ask C, `mcq`. Sir adds the second piece ("expanded their product line") and the "..." |
| The three one-sentence statements | (inside each mark) | Sir | dictated in NCERT's words, as the bank writes them |

The student decides something in every one of the three points (3 of 3 marks), and the last point of the copy is found by the student.

## 3. The question card

- `question.source.text`: the whole case, exactly as printed (159 words). `question.text`: the ask. Nothing shortened or renamed.
- Marked pieces (each found once; verified in Python against `question.json`):

| Key | Words | Where | Style | When |
|---|---|---|---|---|
| `obj` | the objectives of management | the ask | `highlight` | s01, sentence 2 |
| `ql` | Quoting lines | the ask | `highlight` | s01, sentence 3 |
| `surv` | was earning enough revenue to cover the costs | case, sentence 3 | `underline` | s02, sentence 0 |

- No other clue line is marked on the card. Reason: the card is in section 1 and has scrolled away when points 2 and 3 are written; a mark made then may not come into view (the view moves up only as far as the newest block stays on screen). So asks B and C carry the case's words in the prompt or in the options, and every point repeats its line in `quote`.
- Never `circle`. No underline on a Profit or Growth line at any time (ask C finds the Growth line).

## 4. Scenes

Three sections, six scenes, three asks (scenes 2, 4 and 5).

| Section | Scene | Tell / ask | What Sir explains or demonstrates | Written on the board | Ask kind + prompt | Options (✓ / the mistake each catches) | Why this ask, here |
|---|---|---|---|---|---|---|---|
| 1 · The case | s01 Read the case | tell | The case as a four-line story, not read in full: Sana and Mihir open a tech startup, 'Quick Solutions'; big companies compete with them; the software slowly does well. Then what is asked: identify and state the objectives of management. Then the two words "Quoting lines": the line of the case, as printed, in quotation marks. 3 marks, so three objectives, each with its line. (5 sentences) | `question` card at 0; `highlight` on `obj` at 2.4; `highlight` on `ql` at 3.3 | none | | |
| 1 · The case | s02 Stop at the first clue | **ask A** | Sir stops at the third sentence of the story and underlines it: from the start, the company earned enough revenue to cover the costs. He recalls that NCERT gives an organisation three objectives: survival, profit and growth (said, not written). Last sentence is the question: which of them does this line show? | `underline` on `surv` at 0.5. Nothing of the copy yet | `mcq` + `"bet": true`, device `confidence-bet`. Prompt: "Which objective does this line show?" | Profit: mistake 4, "revenue" and "costs" read as profit; nudge: does the line say anything is left over after the costs? · **Survival ✓** (position 2) · Growth: nothing has become bigger yet; nudge: this is the very start of the business. `sure_say`, one sentence, names no mistake: "Itne sure the, aur yahi line sabse zyada bachchon ko phasati hai." Hint: revenue equal to costs, or more than costs? | This is the trap of the question (analysis, section 5): the line reads like profit and students are sure of it. A half-remembered rule, held with confidence, is exactly what the bet is for. Naming this objective is the first mark |
| 2 · Start the copy | s03 Opening line and point 1 | tell | Bridge (bank and point ahead): "Survival mil gaya, to ab copy shuru karo." Sentence 0: the first line of the copy names the group: three organisational objectives, survival, profit and growth. Sentence 1 dictates point 1: heading Survival, the same line word for word in quotation marks, then one sentence: management must earn enough revenue to cover costs so that the business continues to exist. Sentence 2: one full mark, half for the objective with its line, half for the sentence. (3 sentences) | `write wrap` opening line at 0.3; `point` 1) Survival, mark 1, at 1.15 | none | | |
| 3 · After survival | s04 The line after "profits" | **ask B** | Bridge (next step): the story moves on; the software gained recognition and the company started making profits, so the second objective is plain: Profit (Sir says it, the word is in the line). Then he reads the very next line aloud: "It was a big incentive for Sana and Mihir for the continued successful operation of the enterprise", and points out that it begins with "It". Last sentence is the question: under which objective will you write this line? | Nothing before the answer. With the right answer: `point` 2) Profit, mark 1, at `ok:1.3` | `tiles`, device `next-step`. Prompt: "\"It was a big incentive for Sana and Mihir ...\" Which objective?" (64 characters) | Personal: mistake 3, the names of two people read as a personal objective; nudge: a personal objective is about the needs of employees; what does "It" stand for here? · Survival: "continued operation" read as staying alive; nudge: the survival line was about covering costs; what is called an incentive here? · **Profit ✓** (position 3) | Mistake 3 bites exactly here: students open a fourth point, "Personal objective", with this line. It is the second half of the teachers' Profit quote and the reason behind their sentence "gives an incentive to carry on the business". The right-answer line (4 sentences) carries the point: praise; "It" means making profits, so the line goes inside the Profit quote (point 2 is written here); the sentence in NCERT's words: profit covers costs and risks and gives an incentive to carry on the business; and the trap, in context: do not hunt for a social or a personal objective in this case, all three are organisational |
| 3 · After survival | s05 Proof of growth | **ask C** | Bridge (next step): two objectives done; the third is growth: the business becomes bigger than before. Caution: the last part of the story says many good things, and not every good thing is growth. Last sentence is the question: which of these lines will you quote for Growth? (3 sentences; Sir does not list the measures of growth before the ask, that would give the answer) | Nothing before the answer | `mcq`, device `next-step`. Prompt: "Which line will you quote for Growth?" Options are the case's own words, each in quotation marks, about the same length (70, 67, 67 characters) | **"decided to make additional capital investment and hired more employees" ✓** (position 1) · "learned from their mistakes and continuously improved their product": a better product is not a bigger business; nudge: what became more here that can be counted? · "developed in such a way that it caters to the needs of all sections": mistake 2's line; it describes how the software was designed from the start; nudge: has anything increased in this line? | The last mark, and the real skill of "identify from the case": lifting the right line among lines that only sound positive. Right-answer line: praise; capital increased and employees increased, both can be counted, that is growth |
| 3 · After survival | s06 Point 3, with "..." | tell | Bridge (bank): the next sentence of the case gives one more proof, "expanded their product line". Sentence 0: join both pieces in one quote and put three dots where words are skipped; heading Growth. Sentence 1: the sentence: growth, that is more capital, employees, products and customers, shows the long-term success of the business. Sentence 2: three points, three marks, the copy is complete. (3 sentences) | `point` 3) Growth, mark 1, at 0.5 | none | | |
| End | recap-trap | | "Dekha, teeno objectives tumne case ki lines se khud pakde." Then the two traps in the order of `remember`: revenue that only covers costs is survival, profit begins above costs; and when the question says "Quoting lines", never reword the line: the case's exact words in quotation marks, "yahin par marks kat-te hain". (3 sentences) | End title: "Three objectives, each with its line". `remember`: (1) "Covers costs only = Survival, not Profit" · (2) "Quoting lines: the case's exact words" · (3) "Each point: heading, quote, one sentence". `remember_at` on the words of sentences 1 and 2; point 3 on the last clause. `end.card`: "Cover costs = Survival, not Profit." | | | |

Intro (two sentences, on the question screen, hook `real-life`): a new cafe opens near your school: what is its target in the first year, and what later? Every new business goes through the same three stages, and they are hidden in this startup's story: "chalo, line by line pakadte hain." Hook card text (English): "Any new business, a cafe near your school or an app startup, chases three targets one after another. Spot each one in this case, with its line." The cafe is outside the case: nothing is added to the story of 'Quick Solutions'.

## 5. Explain before ask

- **Ask A (s02):** Sir has told the story (s01), then stops at one line, underlines it on the card and says it in his own words; he recalls the three objectives by name. The student matches the line to one of them. The names are spoken, not written: the opening line of the copy, which lists them, is written only after this ask (s03), so the answer is not on the board.
- **Ask B (s04):** Sir names Profit himself from the printed word "profits", reads the next line aloud and points at its first word, "It". The student decides what "It" refers to. The trap (social or personal objective) is told only after the answer, inside the right-answer line; it must not be said in s03, or it gives ask B away.
- **Ask C (s05):** Sir says what growth means (the business becomes bigger) and warns that not every good line is growth. He does not name capital, employees or products before the ask. The student picks the line; Sir then adds the second piece and shows how "..." joins two pieces of a quote.

Bridges: s03 banks the answer and starts the copy; s04 moves the story on; s05 counts what is done and names the next objective; s06 banks the line and adds the second piece.

## 6. Variety

| Choice | Value | Reason |
|---|---|---|
| `style.hook` | `real-life` | Assigned to this lesson. It fits: survival, profit and growth are the three stages any new business a student knows goes through. Ledger: 1 of 5, in a Physics lesson of another chapter |
| `style.opening` | `given-first` | The fixed exam-first value. This subject has no Given block (`profile.json`, format `case`: given "never"); the first scene reads the case and marks what is asked |
| `style.skeleton` | `exam-copy` | Fixed. Part titles are named for this question: "The case", "Start the copy", "After survival" |
| `style.exam` | `copy-on-board` | Fixed: the marks appear on the three points as they are written |
| `style.ending` | `recap-trap` | Assigned. It fits: the question has two traps worth carrying away (cover costs is survival; "Quoting lines"). Ledger: 1 of 5 |
| Ask A device | `confidence-bet` (`mcq` + bet) | Ledger: 0 uses of this device |
| Ask B device | `next-step` (`tiles`) | staple: the heading under which the next line of the copy goes |
| Ask C device | `next-step` (`mcq`) | staple: the line to quote next |

- **Special interaction: the bet** (first choice given to this lesson). It truly fits: "earning enough revenue to cover the costs" is the line students are sure is profit, and the bet makes that confidence part of the answer. `order`, the second choice, was not used: the only order here is survival, profit, growth, which is also the order of the story, so putting it in order would be a reading check, not a decision. `catch`, `sort`, `lightning` and `pick` are left to the other two lessons of the chapter. No slider.
- **Budget note:** the bet is in 2 of the 5 finished lessons (two Physics lessons), so `compare.py` may warn that it is over 1 in 3. The reason to keep it is the fit above; the share falls as the other lessons planned today are written, none of which was given the bet.
- **Kinds and positions:** `mcq` (bet), `tiles`, `mcq` at scenes 2, 4 and 5 of 6. Never the same kind twice in a row. Right option at positions 2, 3, 1.
- **Against the chapter's other lessons** (planned at the same moment, no `plan.md` yet): `c12-bst-nature-of-mgmt-01` is a 1-mark MCQ on effective and efficient with one or two asks; `c12-bst-nature-of-mgmt-03` is a 6-mark recall of three characteristics. They were assigned other hooks and endings and the special interactions lightning, catch, pick and sort. This lesson alone has the bet, the real-life hook and the recap-trap ending, enters "clue first" (Sir stops at a line of the case), and its topic is "Objectives of management". The writer runs `python3 pipeline/steps/step05_validate/compare.py` after the first draft; if the ask positions match lesson 03 exactly, move the bridge sentence of s05 into a scene of its own.
- **Praise openers:** three different ones, none of "Bilkul!", "Bahut badhiya!", "Ekdum sahi!" (each already used twice in the library). For example "Sahi socha!", "Wah!", "Shabaash!".

## 7. Length

About 520 words on the main path: intro 35, s01 70, s02 40 + 22, s03 60, s04 50 + 45, s05 40 + 15, s06 50, end 55. At 2.3 words per second that is about 225 s (3.8 minutes), inside 165 to 255 s for 3 marks. Three asks (allowed: 2 to 3). No scene is over 85 words; each ask scene has 3 sentences and ends on the question. If the draft passes 255 s, cut the last sentence of s03 (the half-and-half split) first.

## 8. Figures and tables

None. No figure, no table, no number to work on ("within two years" is a detail of the story).

## 9. Notes for the writer

1. **Expected validator warning:** ask B's answer "Profit" also occurs in the opening line written in s03 ("... survival, profit and growth"). This is a list of the three names, not the answer: the ask is which of them a new line belongs to, and the tempting answer (Personal) is not on the board. Leave it; do not move the opening line.
2. **Do not write the three names on the board in s02** (a `write` or a `note` there makes the validator fail ask A, and gives it away).
3. **Two lines that are never wrong options:** "the customer base increased manifold" (the teachers' own Growth sentence lists customers) and "ultimately became the industry leader". The analysis offers the second as a tempting wrong line, but the teachers' sentence says growth "shows the long-term success of the business", and a student can fairly read "industry leader" as that; a wrong option must not be arguable. Sir does not discuss either line.
4. **Word cards** (analysis, section 10: inception, revenue, incentive, manifold, capital investment, product line): the meaning and the "use in this question" must not contain the words survival, profit or growth, or the validator reports the answer as visible.
5. Sir never says "efficiency" or "effectiveness" in this lesson (the wrong list, and the sibling lesson's topic), never asks about a story detail, and says the company's name as printed, 'Quick Solutions'.
6. Speech: "last hisse me" (not "aakhri"), "equal" (not "barabar"), "yahin par marks kat-te hain". Every wrong-answer line ends "phir socho." and does not give the answer; "Wah!"-type praise is its own sentence entry.
7. Check at 360×640 that the three 67 to 70 character options of ask C fit the card without covering the prompt; if they do not, cut each from the left to a still word-for-word piece of similar length ("... additional capital investment and hired more employees", "... continuously improved their product", "... caters to the needs of all sections", with the leading dots).

## 10. Writer's notes (validator warnings)

- **"the right answer "Profit" may already be visible (s03)"**: kept, as note 1 of section 9 says. The opening line lists the three names; ask B asks under which of them a new line goes, and the tempting answer (Personal) is not on the board.
- **"a "quoting lines" question should ... add a "catch" ask on the question card"**: tried on 2026-12-16 (ask C as a `catch` on `[[grow|decided to make additional capital investment and hired more employees]]`, with the card shown again in section 3). `compare.py` then fails with an error: the chapter's previous lesson, `c12-bst-nature-of-mgmt-01`, already has a catch, and a catch may be in every other lesson of a chapter at most. So ask C stays an `mcq` whose options are the case's own lines, word for word: the student still finds the Growth line among lines of the case, and every point repeats its line in `quote`. Ask A also starts from a line of the case, underlined on the card.

## Needs

- **[player] `peek()` does not scroll inside a question card taller than the board** (screen review round 1, problem 1). In s01 the case card (159 words) is taller than the board at 360x640 and 1280x720, so the ask line and its two `mark` highlights (`obj`, `ql`) stayed under Sir's caption strip. Worked around in the lesson with a short `write` under the card at s01 3.4 ("Quoting lines = case's exact words in \" \""), which makes `ensure()` scroll the ask line into view. The player fix (let `peek()` reach a marked piece inside a tall card, count the caption strip as covering the board, add a tall-case-plus-mark case to `pipeline/tests/all-blocks/`) belongs in `pipeline/KNOWN-ISSUES.md`, next to the existing "Ask card hides the marked cells of a tall question card" item; the writer does not edit `pipeline/`.


## Reshaped for rules version 2 (21 December 2026)

What the teachers said (docs/teacher-review-2026-12.md): the question and its three-point answer were judged good; the lesson was too long for 3 marks (188 s, the first ask after 61 s) and the praise lines were speeches. What the ask review said (review/ask-review-1.md): in two asks Sir or the figure gave the answer away.

The lesson now, and why:

- **Asks 4 → 3**: name the objective of the first line (tiles), whose copy gets the mark (two), where the "It was a big incentive" line belongs (tiles). Cut: the last MCQ (which line to quote for Growth; Sir now dictates point 3 with its "...") and the "how sure are you" bet.
- **Voice 188 s → about 100 s** (limit 150 s). First ask within 20 s (was 61 s).
- **Ask 1** (s02): Sir does not name the set of three objectives before it. The prompt quotes the key words: "'… earning enough revenue to cover the costs.' Which objective?" Tiles: Profit / Survival / Efficiency. Profit and Efficiency are the real pulls of "cover the costs". The review asked for a fourth tile, Growth; four word tiles break in the middle of a word on a 360 px phone, and the review itself calls Growth "not a real mistake", so it was left out. The Revenue and Costs bars appear only after the answer.
- **Ask 2** (s03): Riya's and Aman's copies are equally long and both state the objective ("So the business continues to exist."); only the quoted line differs. The note on "quoting lines" is not on the board before the ask.
- **Ask 3** (s04): Sir no longer says that the company started making profits, and the second picture's bars are not shown. The case card is on the board with the "It was a big incentive…" line underlined; the student reads what "It" stands for in the case and rejects "Personal". Bars and the name "Profit" appear after the answer.
- **s05** says growth the book's way: measured by the increase in sales, employees, products and capital investment.
- **The copy is the teachers' model answer, word for word:** the opening line and three points (heading, the case's line in quotation marks, one sentence), 1 mark each. `end.answer` is on.
- **Figure redrawn** (`fig_story.py`): no cartoon rooms or faces. Three plain boxes headed with the case's time words (Since inception, Slowly, Within two years). A box appears only together with its content, and the space under each box is kept for the objective's name, which appears after the student has given it. The first section (the two scenes before any answer) has no figure.

Validator warnings that stay, on purpose:

- "tile text is long" (Efficiency, 10 letters): the 360×640 screenshot shows the three tiles in full.
- "the right answer Profit may already be visible": the opening line of the model answer names all three objectives; it does not say which line belongs to which.
- "a quoting-lines question should have a catch": the user found the tap-a-phrase ask confusing in lesson 01, and the case is 159 words. The quote is practised by the two-copies ask instead.
