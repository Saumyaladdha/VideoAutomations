# `lesson.json` format

A lesson is one JSON file: `lessons/<subject>/<id>/lesson.json`. It is the single source of truth. The voice clips, the page, the video and the readable script are all generated from it. Two complete, passing examples:
- `lessons/physics/c10-electricity-parallel-01/lesson.json` uses pick, tiles and mcq asks.
- `lessons/physics/c12-prism-min-deviation-01/lesson.json` uses slider, catch and mcq asks.

## Top level

```json
{
  "id": "c12-prism-min-deviation-01",          // = folder name; lowercase, digits, hyphens
  "class": 12, "subject": "Physics", "chapter": "Ray Optics",
  "title": "Equilateral prism, i = e",           // short, shown in the header (≤ 32 characters)
  "marks": 2,
  "source": {"board": "CBSE", "year": 2019, "paper": "Delhi Set 1", "qno": 14},   // or {"label": "Practice question"}: never invent
  "style": {"hook": "predict", "opening": "draw-first", "skeleton": "predict-test", "exam": "fill-the-gap", "ending": "what-if-challenge"},   // menus: variety.md
  "question": {"text": "… [[dev|the angle of deviation]] …", "figure": "optional figure name"},
  "hook":  {"title": "Class 12 · Ray Optics · 2 marks", "text": "One small word in this question decides the answer. Try it yourself first!"},
  "intro": [ <sentence>, … ],                    // Sir on the question screen
  "figures": { "<name>": "<svg …>" },            // see figure-guide.md
  "sections": [ <section>, … ],                  // 3 to 7
  "remember": ["i = e ⇒ minimum deviation", "δ = i + e − A"],   // 2 or 3 short points
  "words": [["word", "meaning", "use in this question"], …],     // word cards (English)
  "end": {"title": "Short, specific to this question", "card": "optional line on the end card (default: Keep these points in mind.)", "say": [ <sentence>, … ], "figure": "optional figure name", "remember_at": [1.1, 2.1, 2.6]}
}
```

**The end:** the board shows the end title and the `remember` points, written one by one while Sir says `end.say`. Sir's words show in the end card as he speaks.
- `end.remember_at[i]` is when point i is written: sentence index of `end.say` + fraction, as in `ok:N.F`. Time each point to the words where Sir says it.
- Without `remember_at`, the points are spread over the sentences after the first.
- Order `remember` the way Sir says the points, so they are written top-down: point 1 first.
- `end.card` (≤ 44 characters) is the line on the end card. With `end.card_at` (sentence + fraction) it is also written on the board as Sir says it (a challenge or tip), so it does not appear only in the last second.

**Question text markup:** `[[key|words]]` marks a piece of the question that Sir can circle, underline or highlight (`mark` items), or that the student taps in a `catch` ask. Keys are short (`r`, `par`, `dev`). Circle only short pieces (a value or two or three words): a circled phrase cannot wrap, so a long one jumps to the next line. Underline or highlight longer pieces.

**Maths markup** (board text, options, prompts, given/asked, subtitles):

| Write | Shows as |
|---|---|
| `{a/b}` | stacked fraction |
| `x_1`, `x_{12}` | subscript |
| `x^2`, `x^{-1}` | superscript |
| plain `2/3`, `3n/4` | also become fractions |

## A sentence

Every spoken thing is a list of sentences, and each sentence has all three languages:

```json
{"hi": "Teen resistors hain, 4 ohm, 6 ohm aur 12 ohm ke.",
 "dev": "तीन रेज़िस्टर्स हैं, फ़ोर ओम, सिक्स ओम और ट्वेल्व ओम के।",
 "en": "There are three resistors: 4 ohm, 6 ohm and 12 ohm."}
```

- Exactly one sentence per entry, in all three languages. Board timing counts sentences, so a "Sahi pakda! Voltage…" pair must be two entries.
- `hi` and `en` end with `.`, `!` or `?`. `dev` uses `।`, `!` or `?`.

## A section

```json
{"id": "solve", "title": "Solve (a)", "scenes": [ <scene>, … ]}
```

- The title is the section heading on the board ("1 · READ", "3 · SOLVE (A)").
- One section is one fresh part of the continuous board.

## A scene

```json
{"id": "s05", "title": "Add the reciprocals",     // ids s01, s02, … unique in the lesson; title = the step name in the header
 "say": [ <sentence>, … ],                         // what Sir says (it can be empty for an ask with a spoken prompt elsewhere)
 "board": [ <item>, … ],                           // what appears and when
 "ask": { … }                                      // optional: the student's turn, after Sir finishes speaking
}
```

## Board items

Each item has a `type` and an `at`:
- **a number:** sentence index, starting at 0, plus a fraction. `1.6` = 60% through sentence 1, so the item appears as Sir says that word. Must be less than the number of sentences.
- **`"ans"`:** when the student answers correctly.
- **`"ok:1.2"`:** during the praise line, at sentence 1 + 20%.
- **`"end"`:** after the scene.

Items written into the board (each takes no room until it appears):

| type | fields | what it is |
|---|---|---|
| `question` | `label`?, `sub`? | the question card (pieces can then be marked) |
| `given` | `given`: [..], `asked`: [..] | the Given / Asked block |
| `fig` | `fig`: name, `size`: "s"? | the section's figure, pinned at the top (one per section) |
| `write` | `text`, `color` (navy/blue/red/green), `size` "sm"?, `eq` true?, `id`? | one handwritten line (≤ 44 characters) |
| `row` | `label`, `text`, `tone` "alt"?, `id`? | a two-column row ("Beyond 2F · real, inverted, smaller") |
| `note` | `title`, `lines`: [..] | a sticky note (definitions, conditions) |
| `heading` | `text` | starts a new part of the section; the board moves on to it |
| `sheet` | `rows`: [[text, marks], …], `title`? | the exam-writing sheet (rows appear with `sheetrow`) |
| `stamp` | `text`, `tone` green/red | a stamp on the figure ("Last ray!", "Matches ✓") |

Items that change what is already there:

| type | fields | what it does |
|---|---|---|
| `mark` | `target`: question key, `style`: circle/underline/highlight | marks a piece of the question card |
| `show` / `hide` | `ids`: [figure parts] | shows or hides figure parts (`data-p` names) |
| `swap` | `hide`: [..], `show`: [..] | replaces one figure state with the next, the same instant |
| `pulse` | `ids` | makes a figure part pulse when Sir mentions it again |
| `status` | `text`, `tone` blue/green/red/amber | the live status line under the figure |
| `strike` | `ref`: item id | strikes through a written line (Sir's wrong answer) |
| `tick` | `ref` | marks a row as the chosen one |
| `sheetrow` | `n`, `ref`? | writes row n of the section's exam sheet (marks appear a moment later) |

## Asks

```json
"ask": {"kind": "mcq", "device": "choose-formula", "prompt": "Which relation gives δ for a prism?", "xp": 10,
        "options": [ {"v": "sum", "t": "δ = i + e", "say": [ <sentence>, … ]},
                     {"v": "ok",  "t": "δ = i + e − A", "ok": true, "say": [ … ]} ],
        "hint": [ <sentence> ]}
```

`focus` (optional, any ask): the key of a `[[key|…]]` piece of the question card the ask is about ("Is Assertion (A) true?" → the assertion). A long card shows as a window of a few lines, and `focus` brings that piece into the window above the answer card, so the student never answers about text they cannot see.

`device` (required): the teaching move behind the ask, from the device menu in `variety.md` (next-step, choose-formula, compute, spot-the-slip, trap-word, given-or-asked, where-on-figure, predict-then-see, explore-by-moving, estimate-first, what-if, why, units-or-sign, compare-answers). `style` (required, top level) declares the lesson's hook, opening, skeleton, exam form and ending from the same guide. `compare.py` checks both against every other lesson.

| kind | the student | needs |
|---|---|---|
| `mcq` | taps one of 2 to 4 options in the card | options; short options (≤ 16 characters) sit side by side |
| `tiles` | taps a big value tile | 2 to 4 options with short values (`"1/2"`, `"6/36"`) |
| `pick` | taps a part of the figure (the card shows no list: the figure is the answer) | options whose `v` matches `data-pick="v"` in the section's figure |
| `catch` | taps the missed words in the question card: each phrase becomes a button there, and the card repeats them as buttons when a phrase is on a crowded line or out of view | options whose `v` matches `[[v|…]]` in the question and whose `t` is the phrase itself (it is the text of the card's button); two to four phrases of about five words or fewer; a `question` item in the same section |
| `slider` | drags through figure states to a goal | `states`: [{`parts`: [..], `label`, `status`, `tone`?, `goal`?}], `start`, `ok_say`; exactly one goal |

- **Every option has its own `say`.** The right option's line is the praise and the reason. Each wrong option's line names that mistake and ends "phir socho." without giving the answer.
- **Voice clip ids are generated**, so do not name them: `<scene>`, `<scene>_ok`, `<scene>_w<option / line / card index>`, `<scene>_hint`, `<scene>_far`, `<scene>_sure`, `intro`, `end`.

## More ask kinds: the signature interactions

These make a lesson feel like its own game. Use one to three where they really teach (see `variety.md`). Each needs `ok_say` (Sir's line when the student gets it), and most need a board item placed earlier in the same section, written while Sir sets it up.

| kind | the student | ask fields | board item it works on |
|---|---|---|---|
| `examine` | is the examiner: marks each line of a student's answer ✓ or ✗, then "Done" | `lines`: [{`ok`: true/false, `say`?}] one per copy line (`say` = the nudge when that line is misjudged), `hint`? | `copy`: {`who`, `lines`: [..]} |
| `order` | writes the exam answer by tapping the lines in order | `lines`: [{`t`, `needs`?: [indices that must come first; default the line before], `say`? (why it cannot come yet)}] 3 to 5, `shuffle`? | `slots`: {`n` = number of lines, `title`?} |
| `sort` | puts each card into its box | `bins`: ["Given", "To find"], `cards`: [{`t`, `bin`, `say`?}] 3 to 6 | none |
| `estimate` | guesses on a number line before Sir calculates | `min`, `max`, `step`, `unit`, `answer`, `close`, `start`?, `far_say` (when the guess was far off) | none (write the working at `"ok:…"`) |
| `circuit` | moves resistors between "in a line", "side by side" and "not used" until the goal | `goal`: {`I`: amps} or {`R`: ohms}, `hint` | `circuit`: {`V`, `R`: [ohms…] (max 4), `start`: ["s"/"p"/"o"…]} |
| `aim` | drags the ray's tail both ways; the ray refracts live and a δ-against-i graph fills in. It finishes when the student lets go near the goal after exploring both sides of it (dots at goal − 3 and goal + 3), so the dip is seen, not told | `goal`: {`i`, `tol`}, `range`?: [28, 75], `hint` (tell them to turn it both ways) | `prism`: {`A`, `n`, `i` (start), `graph`?: true} |
| `two` | judges two students' worked answers (an mcq: Riya / Aman / Neither…) | `options` as mcq | `students`: {`students`: [{`name`, `lines`}, {`name`, `lines`}]} |
| `cell` | taps the right cell of an empty grid (where an entry goes in adj A or a product, a Punnett square cell, an account column) | `rows`, `cols` (1 to 5), `ok`: [row, col] from 1, `fill`?: {"1,1": "4"} cells already written, `value`?: what appears in the cell when found, `name`?: written before the grid ("adj A ="), `bracket`?: "mat" / "det" / "none", `rowh`?/`colh`?: heads, `wrong`?: [{`cell`, `say`}] nudges, `label`?: the small line on the card that says what to tap (default "Tap the empty cell where it goes", which fits a matrix; for a grid of choices write "Tap one of the 6 boxes"), `hint` | none |
| `lightning` | answers quick true/false cards at their own pace: no timer, never answered for them (2026-12-18: the user does not want timers) | `cards`: [{`t`, `true`}] 3 to 6 (`seconds` is ignored) | none |
| `mcq` + `"bet": true` | picks an answer, then "Sure / Think so / Guessing": sure and right = double XP | `sure_say`: ONE short sentence when sure and wrong ("You were so sure, but…"); the option's own nudge plays after it, so it must not name a mistake | none |

```json
{"type": "copy", "who": "Aman", "lines": ["1/R = 1/4 + 1/6 + 1/12", "1/R = 6/12", "R = ½ Ω", "I = 6 ÷ ½ = 12 A"], "at": 1.3}
"ask": {"kind": "examine", "device": "be-the-examiner", "prompt": "Mark each line of Aman’s answer",
        "lines": [{"ok": true}, {"ok": true}, {"ok": false, "say": [ … "phir socho." ]}, {"ok": false, "say": [ … ]}], "ok_say": [ … ], "hint": [ … ]}
```

The player carries these out in `pipeline/player/asks.js`. Each one publishes the taps and drags of a right and a wrong answer (`window.ASKPLAN`), so `test.js` and `record.js` answer them like a student. `pipeline/tests/all-asks/` is a silent lesson with every kind, for testing the player.

## Every subject: subject, pattern, format

```json
"subject": "Accountancy",                 // decides the folder lessons/<slug>/ and the subject profile (rules/subjects.md)
"pattern": "situation-application",       // one of the 16 question patterns (rules/formats.md)
"format": "table"                         // the layout of the exam copy (rules/formats.md); default "numerical"
```

**The question card** can hold more than a paragraph. All of these accept `[[key|words]]` pieces:

```json
"question": {
  "source": {"title": "A source or case title", "text": "The passage or case …", "from": "From the Delhi Urdu Akhbar, 14 June 1857"},
  "text": "The question itself. A new line is written as \n.",
  "table": {"title": "optional title above the table", "cols": ["Partner", "Drawings (₹)"], "rows": [["Mala", "40,000"]]},
  "parts": ["(a) Find …", "(b) Explain …"],
  "subs": [{"text": "(i) The interest on capital of Asha is:", "options": ["(A) ₹ 30,000", "(B) ₹ 60,000", "(C) ₹ 90,000", "(D) Nil"]}, …],   // a case with several MCQs: each sub-question has its own options
  "options": ["(A) ₹ 18,000", "(B) ₹ 4,500", "(C) ₹ 9,000", "(D) ₹ 30,000"],
  "figure": "optional figure name"
}
```

Keep a case to what the question printed; a long card is read in a scene of its own, and Sir marks the deciding phrases.

A card that is taller than the board starts at its top, and each `mark` moves the view to the phrase Sir marks. In a later section, `{"type": "question", "only": 2}` shows a small card with just sub-question 2 (counting from 0) of `subs`, so each part of a case is solved with its own question in view; `mark` and `catch` then work on that small card.

## Maths and text markup (all board text, options, prompts)

| Write | Shows as |
|---|---|
| `{a/b}`, nested `{1/{1/4} + {1/6}}` | stacked fraction |
| `x_1`, `x_{12}`, `H_2SO_4` | subscript |
| `x^2`, `x^{-1}`, `Fe^{3+}`, `Cl^-` | superscript |
| `√{x^2 + 1}` | root with the bar over all of it |
| `∫_{0}^{π/2} sin x dx`, `∑_{i=1}^{n}` | limits below and above the sign |
| `\\lim{x→0}` | "lim" with x→0 under it |
| `\\mat{2,−1;3,4}` · `\\det{2,−1;3,4}` | matrix in [ ] · determinant in | | (rows split by `;`, cells by `,`) |
| `\\vec{a}` · `\\hat{i}` · `\\bar{x}` | arrow, cap, bar over the letter |
| `\\to{conc. H_2SO_4}{443 K}` · `\\eq{}{}` | reaction arrow with what is written over and under it · equilibrium arrow |
| `**word**` · `__word__` · `*E. coli*` | bold · underlined · italic |
| `[x^2 + 4x]_{−2}^{0}` | an evaluated bracket with its limits stacked after it |
| `\\nuc{235}{92}{U}` | a nuclide: mass number over atomic number, before the symbol |
| `x^n`, `A^−1`, `(x^2 + R^2)^{3/2}` | a single letter or a signed number is raised without braces; a fraction inside a power stays on one line |

In JSON a backslash is doubled: `"A = \\\\mat{1,2;3,4}"` in the file is `\\mat{…}` in the text. Plain `2/3` becomes a fraction too, unless the subject's profile sets `"auto_fractions": false` (Accountancy: `A/c`).

## Blocks for every subject

| type | fields | what it is |
|---|---|---|
| `write` + `"wrap": true` | as `write` | a sentence that may run over two or three lines (a conclusion, a definition): up to 110 characters |
| `write` + `"indent": 1` | as `write` | a continuation line set in under the "=" of the line above |
| `point` | `n`? ("1.", "(a)", "(I)"), `head`? (the keyword, ≤ 48 characters), `text`? (a short paragraph, up to about 380 characters), `quote`? (words lifted from the case), `mark`? | one point of a written answer. A numbered one-sentence point (History's (I) to (XII)) has `n` and `text` only |
| `table` + `"kind": "compare", "stack": true` | `cols`: ["Basis", "X", "Y"], `rows`: [[basis, x sentence, y sentence], …] | a comparison whose cells are full sentences (up to about 180 characters): each basis is a band across the table, the two sides sit under it |
| `timeline` | `events`: [{`year`, `label`, `colour`? 1–8}], `title`?, `hold`?, `id`?, `mark`? | events on a vertical line of years, each with its gap from the one before ("68 years later"), coloured dots; with `hold` each event waits for `reveal` (`rows`: [0], [1] …). History, Political Science, Geography, the history of a science |
| `draw` | `fig`: a name in `figures`, `title`?, `caption`?, `mark`? | a drawing inside the copy (a reaction drawn as structures, a small graph, a cross): in the flow of the answer, with its own marks. Not pinned; a section may hold several; all its parts are visible |
| `fig` + `"mark"` | as `fig` | the pinned figure carries marks (a labelled diagram that is part of the answer) |
| `fig` + `"size": "l"` | as `fig` | a large pinned figure (up to about 60% of the board) for a diagram that is the answer itself: the heart, a flower, a cell. `"size": "s"` is the small one |
| `mark` + `"style": "strike"` | as `mark` | crosses out a piece of the question card (a data item the working does not need) |
| `table` | `cols`: [..], `rows`: [[..], …] (a row may be `{"cells": [..], "total": true}`), `title`?, `sub`?, `foot`?, `kind`: "compare"?, `size`: "sm"?, `hold`?, `mark`?, `id`? | a statement, a comparison table, data. With `"hold": true` the rows wait for `reveal` |
| `reveal` | `ref`: the block's id, `rows`: [row numbers or piece names], `mark`? | writes held rows of a table (or pieces of a subject block) as Sir says them |

A table has at most 5 columns and its cells are short (≤ 28 characters; a compare table's cells ≤ 60). Numbers are right-aligned by themselves.

```json
{"type": "table", "id": "t1", "title": "Statement showing the net effect", "cols": ["Particulars", "Mala (₹)", "Vaibhav (₹)", "Firm (₹)"], "hold": true, "at": 0.3,
 "rows": [["Interest on drawings", "1,500 Dr.", "300 Dr.", "1,800 Cr."], {"total": true, "cells": ["Net effect", "420 Dr.", "420 Cr.", "Nil"]}]},
{"type": "reveal", "ref": "t1", "rows": [0], "at": 1.4}, {"type": "reveal", "ref": "t1", "rows": [1], "mark": "1", "at": 2.4}
```

## Subject blocks

A subject's own blocks live in `subjects/<slug>/blocks.js` and work only in that subject's lessons.

| Subject | type | fields | pieces for `reveal` |
|---|---|---|---|
| Accountancy | `journal` | `entries`: [{`date`, `lines`: [{`t`, `dr`} or {`t`, `cr`}], `narration`}], `hold`?, `mark`?, `id`? | the entry number: 0, 1, … |
| Accountancy | `account` | `title`, `period`?, `dr`: [[particulars, amount]], `cr`: [[particulars, amount]], `total`: [dr total, cr total], `hold`?, `mark`?, `id`? (start a sub-line with `›`) | `"dr0"`, `"dr1"`, …, `"cr0"`, …, `"total"` |
| Accountancy | `account` with `partners` | `partners`: ["Riya", "Sana", "Tara"], `title`, `period`?, `dr`: [[particulars, amount, amount, amount]], `cr`: the same, `total`: [[dr totals], [cr totals]], `hold`?, `mark`?, `id`?: the Partners' Capital (or Current) Accounts, a column per partner. On a phone the debit side is written above the credit side | `"dr0"`, …, `"cr0"`, …, `"total"` |
| Chemistry | a figure made from SMILES | `python3 subjects/chemistry/tools/smiles.py "CCO" --label Ethanol` prints the `<svg>` for `figures` | figure parts, as for any figure |

## Rules version 2: `rules`, `paper`, `end.answer`

The teachers' review (`rules/teacher-review.md`) added three fields. `validate.py` reads them (`steps/step05_validate/rules2.py`).

```json
"rules": 2,                                        // top level: this lesson is written to rules version 2
"ask": {"kind": "mcq", "paper": true, "options": [ … ]},   // this card is the paper's own MCQ
"end": {"title": "…", "answer": true, "say": [ … ]}        // the end board shows the model answer
```

**`"rules": 2`** (top level; 1 or absent = the first rules).
- With it, every check of rules version 2 is an **error**: the length and ask count for the marks (C6), the engagement limits (C11), option letters (C3), spoken steps (C7), the exam answer (C8).
- Without it, the same checks are printed as **warnings** that start `rules 2:`, so an older lesson still passes and shows what a rewrite must change.
- A rules-2 lesson is recorded with the Class 12 teacher voice (voice 2) and accepts no recording made with the first voice (`steps/step06_voice/README.md`).
- Every new lesson declares it. Add it to an older lesson only when rewriting that lesson.

**`"paper": true`** on an `mcq` ask: this card is the MCQ printed in the paper.
- Its `options` are the paper's own options: all of them, the same words, the paper's order. The player letters options A, B, C, D by position and never shuffles an mcq, so the letters on the card are the paper's letters.
- The paper's options are read from `question.options` (a whole-question MCQ) or from a sub-part's `options` (`question.subs[i].options`, or a `question.parts[i]` that is an object with `options`). A sub-part belongs to the lesson part with the same label, or the same position.
- Where a part is an MCQ in the paper **and** the lesson answers it on an option card, one of those cards must carry `"paper": true`. A part answered another way (tiles, pick, examine) needs no such card.
- When Sir says "option C" (or "ऑप्शन सी" in `dev`), the letter must exist on the paper card, be the same in `hi`, `en` and `dev`, and come with the option's own words: "option C, no electrons are emitted". A scene with its own lettered card that is not the paper's must not use a letter of the paper.
- A paper card is not counted in "at most one ask in three is choose-one" (R7): there the exam itself asks the student to choose.
- An older `mcq` with distractors of the writer's own stays as it is; it only may not be called by the paper's letters.

**`end.answer: true`**: the end board shows the complete model answer (R10), so the student leaves with what to write.
- The answer is not typed again: it is the copy lines the lesson already wrote, that is, every board item with a `"mark"` (`rules/exam-first.md`), in order, grouped by part, each with its marks.
- So each part must end with its exam answer on the board: at least one marked line, the marks of a part adding up to the part's marks, and no ask after the last marked line of the part. A lesson with a separate exam sheet (`sheet` + `sheetrow`, or `slots` filled by an `order` ask) meets this with the sheet.
- `end.say` stays at most 10 s: the one trap to remember. Sir does not read the answer out.

### How the player draws it (implemented 21 December 2026)

`answerHTML` and `endHTML` in `pipeline/player/runtime.js` draw the model answer on the end board. `validate.py` now reports a rules-2 lesson without `"end": {"answer": true}` as an error (C8).

1. Between the end title and the remember points: a block headed "Model answer". Under it, every board item that has a `mark`, in lesson order, as it was written on the copy (lines, points, tables, journal entries, accounts, marked figures), each with its marks, under its part's heading. A table written row by row is shown once, whole. A board item with `"answer": true` and no mark is shown too, in its place and without a marks chip: use it for a line of the copy that earns no mark of its own but belongs to the answer (the opening and closing sentence of a long answer, the verdict line, the line that names which case is which).
2. A part (or a lesson without parts) that has a `sheet` shows the filled sheet instead of the marked lines. A part whose only answer is a `slots` sheet filled by an order ask shows that sheet.
3. A total line: "Marks: 4 of 4" (shown when the lines or the sheet rows carry marks).
4. Of an OR pair, only the part the student did is shown.
5. The block scrolls with the board; the end card is a small card so the answer keeps its room. `remember_at` still times the remember points, and the board follows them down under a long answer.
6. A `"paper": true` card keeps the letters A to D by position; options are never shuffled.

What a writer must do: put a `mark` on every exam-answer line (or use a `sheet` with marks in its rows), so the block has something to show and the total adds up to the lesson's marks.

### The copy check ("I solved it"): how each marked line is marked (rules/teacher-review.md R13)

The copy check walks through the marked lines of the main run (with the OR alternative the student says they wrote) and asks for each:

| The line | Choices | Data |
|---|---|---|
| An MCQ or assertion–reason answer | "Yes, I chose (X)" · "No, or left blank": 1 or 0; the letter alone earns it | `write` whose text starts `Answer: (X)`, `Ans. (X)`, `Correct option: (X)` (capital letter), or `"check": "mcq"`. `"check": "line"` turns the detection off |
| A headed point (`head` and `text`) of 1 or 2 marks | "Yes, all of it" · "Heading only" (half) · "No, or it is wrong" | automatic; `"half": false` turns it off |
| A line with a named part mark | "Yes, all of it" · *its label* (half) · "No, or it is wrong" | `"half": "<2 or 3 words: what earns half>"`; never on a formula, a working line (with "=") or an MCQ answer |
| Any other line | "Yes, I wrote it" · "No, or it is wrong": all or nothing | — |
| A mark that stands for more than its own line (the three equations, of which this is the last) | as above | `"check_text": "<what the check shows>"`, e.g. `"The three equations: 5x+3y+z = 160, 2x+y+3z = 190, x+2y+4z = 250"` |

Parts of a long question: `"parts": [{"key", "label", "title", "marks", "carry"?, "say"?, "alt"?}]`, and each section's `"part"`.
An OR alternative is a part with `"alt": "<key of the part it replaces>"`: a full run plays the first alternative, the parts menu offers
both (the second marked "OR"), and the copy check asks "(iii) had an OR. Which one did you solve?" before the lines. Each part's marked
lines add up to its marks; marks are spread over the working, at most 1 a written line (`validate.py`, C14). `copycheck.js` plays the
check and fails on any of this (C15).

## Files around `lesson.json` (all in `lessons/<subject>/<id>/`)

| File | Written by | What |
|---|---|---|
| `question.json` | step 1 intake | the raw question, source, official answer, figure notes |
| `analysis.md` | step 2 analyst | solution, concepts, the trap, real mistakes, checks |
| `plan.md` | step 3 planner | sections, scenes, asks with reasons, how it differs from chapter peers |
| `lesson.json` | step 4 writer | the lesson |
| `validate.json`, `compare.json` | steps 5, 5b | rule checks |
| `audio/<clip>.mp4`, `dur.json`, `voice-meta.json` | step 6 voice | the voice |
| `index.html` | step 7 build | the playable lesson |
| `test/<size>/report.json`, `sheet*.png` | step 8 test | automatic play-through, contact sheets of every screen |
| `review.md` | step 9 review | reviewer findings and the verdict |
| `video/<id>.mp4`, `<id>.record.json` | step 10 video | the video with voice |
| `script.md` | export | the readable script |
| `status.json` | every step | step → done / failed / needs-review, time, note |
