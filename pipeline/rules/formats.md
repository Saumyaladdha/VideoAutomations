# Answer formats and question patterns

Every lesson names two things in `lesson.json`:

- `"pattern"`: what kind of question it is: one of the 16 patterns found in the 19,468 past-year questions (`data/pyq-bank`).
- `"format"`: how the exam copy on the board is laid out: one of the formats below.

The subject's `guide.md` says which format each pattern takes in that subject and how to teach it. `data/pyq-bank/patterns.json` says how often each pattern comes in each subject and at which marks. To pick questions of one pattern: `python3 pipeline/steps/step01_intake/pick.py --subject chemistry --pattern situation-application --marks 3`.

## The 16 patterns, in 6 groups

| Group | Pattern | What the question does | Usual format |
|---|---|---|---|
| Recall | `direct-fact` | asks one fact (often an MCQ) | mcq |
| Recall | `definition-or-statement` | "define", "state", "list", "explain any two features" | points |
| Recall | `standard-derivation-or-proof` | a textbook derivation or proof | derivation |
| Recall | `standard-diagram` | a textbook labelled diagram | diagram |
| Routine working | `formula-numerical` | one formula, substitute, answer | numerical |
| Routine working | `procedure-or-format` | a fixed procedure: a journal entry, an account, an IUPAC name, a matrix operation | table / numerical |
| Reasoning | `conceptual-reasoning` | "why", "give reason", "explain how" | points |
| Reasoning | `compare-or-differentiate` | "differentiate between", "compare" | table (kind compare) |
| Reasoning | `misconception-check` | assertion–reason, true/false statements, "is it correct to say" | assertion-reason |
| Application | `multi-step-numerical` | several linked steps, each with its own decision | numerical |
| Application | `situation-application` | a real-life story; the student must see which idea applies | case |
| Application | `what-if-prediction` | "what happens if…": change one thing and predict | points |
| Application | `identify-from-case` | a case; "identify the concept / function / principle" and quote the line | case |
| Interpretation | `graph-or-data-interpretation` | read a graph, table or data | case |
| Interpretation | `source-analysis` | a passage or source with sub-parts | case |
| Evaluation | `opinion-or-evaluation` | "do you agree", "examine", "assess", "justify" | points |

A competency-based question (CBQ) makes the student **use** a concept in a situation that is not the textbook's; it is not a format. Any pattern in the Application, Interpretation and Evaluation groups is one; a Reasoning question is one when it is not a memorised reason. (CBSE Circular Acad-30/2024 and CBSE's "Competency Focused Practice Questions"; see `pipeline/research/cbq-definition.md`.)

## The formats: what the copy on the board contains

In every format the board is the student's exam copy (`exam-first.md`): each line or block that earns marks carries its `mark`, and the marks add up to the question's marks.

| Format | The copy, in order | Marks sit on |
|---|---|---|
| `numerical` | Given and To find · Formula · one operation per line · Answer with unit and a conclusion sentence | `write` lines |
| `derivation` | what is to be proved · the figure or the starting relation · one step per line with the reason beside it · the result boxed | `write` lines |
| `mcq` | the deciding idea in one or two lines · why the tempting option fails · "Answer: (B) full text of the option" | the answer line |
| `assertion-reason` | Check A · Check R · Link (does R explain A?) · Answer with the option's full text | the answer line (or ½ each) |
| `points` | a first line that answers the question · one `point` per mark-earning idea: heading (the keyword), then one or two sentences · a closing line when the question says "examine / justify" | `point` blocks |
| `case` | for each sub-part: its label "(a)", then its lines or points; the words lifted from the case are quoted | per sub-part |
| `table` | working notes as lines · the table, journal or account in the exam format, filled row by row · a check line | `table` / `reveal`, and working lines |
| `diagram` | the figure, drawn part by part and labelled as Sir names each part · the points the question asks for | the figure and the points |
| `reaction` | the reaction or conversion, reagents on the arrow, one step per line · the name of the reaction or the reason | each step |

## Length follows the marks

| Marks | Main path (speech) | Asks |
|---|---|---|
| 1 | 40 to 100 s | 1 |
| 2 | 80 to 165 s | 1 to 2 |
| 3 | 165 to 255 s | 2 to 3 |
| 4 | 200 to 320 s | 3 to 4 |
| 5 | 290 to 440 s | 3 to 5 |
| 6 | 330 to 500 s | 4 to 6 |
| 8 | 400 to 600 s | 4 to 7 |

A subject may change a row in its `profile.json` → `length`.

## Where the student answers, by format

- `numerical`, `derivation`: the formula choice, the sign or unit decision, the final value (`exam-first.md`).
- `mcq`: the deciding idea first (never the options themselves as the first ask), then the option.
- `assertion-reason`: three asks at most: is A true, is R true, does R explain A.
- `points`: the student supplies the keyword of a point, sorts statements, puts points in order, or catches the phrase in the question that decides the answer. Sir writes the sentences.
- `case`: the student finds the line in the case (a `catch` ask on the question card) and names the concept; one ask per sub-part at most.
- `table`: the student decides the side (debit or credit), the ratio, the amount, the heading; Sir draws the format and writes the routine rows.
- `diagram`: the student picks a part on the figure, names a label, predicts what a part does.
