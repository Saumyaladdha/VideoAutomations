# Step 1 · Intake

**Who:** a script, then Claude checks the result.
**Out:** one folder per question, `lessons/<subject>/<lesson id>/question.json`.

There are two ways in.

## A. Questions picked from the teachers' chapter-wise bank (the usual way)

The bank is `data/sme-cbq/chapters/`: 8,273 competency-based questions, 129 chapters, 10 subjects, one folder per subject. Read its `README.md` first (what each subject's data holds and lacks) and `INDEX.md` (every chapter with its counts). What a question must carry before it can become a lesson: `data/DATA-REQUIREMENTS.md`.

1. List: `python3 pipeline/steps/step01_intake/pick.py --bank biology --chapter 9 --marks 2 --answered` (also `--type case`, `--no-pictures`, `--n 10`). Each line starts with the question's id, such as `bio-ch09-q019`.
2. Read one in full: `pick.py --show bio-ch09-q019` (text, options, the teachers' answer, pictures).
3. Copy it into a pick: `pick.py --draft bio-ch09-q019 [--lesson-id c12-bio-biotech-principles-01]`. This writes the question word for word into `data/picks/chapters/<subject>.json`. The entry has a `todo` list (pattern, format, marks for each answer line…); the subject's analyst fills it.
4. Create the lesson folder: `pick.py --make data/picks/chapters/<subject>.json`.

Things to know:
- Physics and Maths questions have no teachers' answer yet; the analyst works the answer and a teacher must confirm it before the lesson goes out.
- Accountancy, Business Studies and Economics entries are summaries with a paper reference (`question_is_summary: true`); the full question must be supplied before a lesson is made from one.
- 13 questions carry `"parse": "check"` (options printed as a table or with unusual letters): read the question in the subject's `source/` file before picking one.
- Never change a question's or an answer's wording. An error found is reported with its correction.

## A2. The earlier bank (what the first 30 lessons came from)

The teachers' competency-based questions with model answers are in `data/sme-cbq/` (one document per subject: page images in `pages/<subject>/`, text in `raw/`).

1. A picks file `data/picks/<subject>.json` names the questions, copied exactly from the bank: the question, the teachers' model answer line by line with marks, the pattern and the format (`pipeline/rules/formats.md`). The subject's analyst writes it; `python3 pipeline/tools/check_subject.py <subject>` checks its shape.
2. `python3 pipeline/steps/step01_intake/pick.py --make data/picks/<subject>.json` creates the lesson folders.

To see what kinds of question exist before picking:
- `python3 pipeline/steps/step01_intake/pick.py --patterns <subject>`: how often each of the 16 patterns comes in the subject's past-year questions (`data/pyq-bank`), and at which marks;
- `python3 pipeline/steps/step01_intake/pick.py --subject <subject> --pattern situation-application --marks 3 --n 5`: past-year questions of one pattern.

## B. A batch file of questions

1. Put the questions in `data/input/<batch-name>.md`: one block per question, separated by `---`, with `class`, `chapter`, `source`, `marks`, and optional `answer` and `figure` lines (format: `data/input/README.md`).
2. Run `python3 pipeline/steps/step01_intake/intake.py data/input/<batch-name>.md --dry-run`, check the ids, then run it without `--dry-run`.

## Check every `question.json`

- the text is complete, with symbols intact (Ω, μ, θ, ², ₹) and tables in their columns;
- the class, subject and chapter are right;
- the source is real. A bank question says "Competency-based question · teachers' bank"; with no source it stays `Practice`. Never invent a year;
- a figure that is only an image is described in words in `figure_needs` (what is drawn, every label and value).

Lesson ids: `c<class>-<subject code>-<chapter slug>-<NN>`, for example `c12-chem-haloalkanes-01` (older Physics lessons: `c12-prism-min-deviation-01`).

**Done when:** every question has a folder with a correct `question.json`.
