# What data the pipeline needs

For the person who collects data from the teachers, and for the person who runs the pipeline.
Where the data is: `data/README.md`. The teachers' question bank itself: `data/sme-cbq/chapters/README.md`.

## To make one lesson, a question needs all of this

| # | Needed | Why | If it is missing |
|---|---|---|---|
| 1 | **The full question, word for word** as in the paper: the case or passage, every part, every option with its letter | The lesson shows the question on screen and uses the paper's own options and letters (teachers' rule R3) | The lesson cannot be made. A summary of the question is not enough |
| 2 | **Marks**, and the split between parts (for example 1 + 1½ + 1 + 1½) | Length and the number of asks follow the marks (R6); marks are written beside the lines | Ask the teacher; never guess a split |
| 3 | **The model answer the examiner expects**, step by step or point by point, with the marks per step | It is the answer of record. The board becomes this answer (R9, R10) | A teacher writes and checks one first. The pipeline does not invent model answers |
| 4 | **Every figure, table, graph or map** the question refers to, as a picture or a clear description | The figure is redrawn for the board | The question waits, or the figure is taken from the paper |
| 5 | **Subject, chapter, type** (MCQ, Assertion and Reason, case-based, short, long, numerical…) | Picks the answer format and the subject's rules | The analyst can set the type; chapter must be known |
| 6 | **Source**: board year and paper code, sample paper, or "Practice" | Shown on screen. The pipeline never invents a year | Use "Practice" |

Good to have: the common mistakes students make on this question, and the textbook page (NCERT chapter and section)
the answer comes from.

## What we have today, subject by subject

From the teachers' chapter-wise bank (`data/sme-cbq/chapters/`, received 21 December 2026).

| Subject | Ready to make lessons from | What is still needed from the teachers |
|---|---|---|
| Biology | Yes | Nothing. For 276 questions with pictures, the picture is in the file |
| Political Science | Yes | Nothing |
| Geography | Yes | Nothing |
| History | Yes, 738 of 761 | Model answers for 23 questions with no marking scheme |
| Chemistry | Yes, most | Answers for 75 questions; the figures of 170 questions (named, but only in the reference PDF) |
| Accountancy | After one more step | The bank has a summary of each question plus the paper reference. The full wording must come from that paper |
| Business Studies | After one more step | Same as Accountancy |
| Economics | After one more step | Same as Accountancy |
| Maths | No | Model answers: the files hold questions only |
| Physics | No | Model answers: the files hold questions only |

For Accountancy, Business Studies and Economics the papers named in the bank can often be found in the past-year
bank (`data/pyq-bank/out/<subject>.json`): match the paper code and question number, then check the wording with the teacher.

## How new data should arrive

- One Word file per chapter, named `Ch NN - <chapter name> - CBQ.docx`, in a folder per subject. This is the format the
  importer already reads (`pipeline/tools/import_cbq.py`).
- One question per table row or numbered block, with: number, type, marks, question (full), options, answer, explanation.
- Pictures placed inside the Word file next to their question, not in a separate PDF.
- Formulas typed with real subscripts and superscripts, or as an equation, so that H2O is not confused with H₂O.
- When a file is corrected, send the whole file again. Put it in the source folder and run the importer; nothing in
  `data/sme-cbq/chapters/` is edited by hand.

## Other data the pipeline uses

| Data | Where | Needed for | Who provides it |
|---|---|---|---|
| Past-year questions, 19,468, marked by pattern | `data/pyq-bank/out/`, `patterns.json` | Knowing which kinds of question exist; finding full wording by paper code | Already in the repository |
| NCERT text and figures | read through `pipeline/tools/ncert.py` (needs the company's AWS sign-in, read only) | Checking every fact and term against the book | Company account |
| Maps: country outlines, rivers, India's official boundary | `data/maps/` | History, Geography, Political Science maps | Already in the repository |
| A Gemini API key | `~/.config/physics-pipeline/gemini.key` on your own computer, never in the repository | Sir's voice | Each person brings their own |
| Teachers' reviews | `docs/teacher-review/` | The rules and checks (`pipeline/rules/teacher-review.md`) | Subject teachers, on `docs/teacher-review/review-form.md` |
