# Step 1 · Intake

**Who:** a script, then Claude checks the result.
**Out:** one folder per question, `lessons/<subject>/<lesson id>/question.json`.

There are two ways in.

## A. Questions picked from the teachers' bank (the usual way)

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
