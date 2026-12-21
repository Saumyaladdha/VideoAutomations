# data/: everything that comes in

| Folder | What it holds | Made by |
|---|---|---|
| `sme-cbq/` | **The teachers' question bank.** Competency-based questions with full model answers, written by the subject teachers (the sheet "Competency based Questions"). One folder per subject: the source file as downloaded (`source.pdf`, `source.docx`, `source.md`), `pages/pNNN.png` (every page as a picture: the truth for formulas and tables) and `pages/text.txt`. Lessons are made from these questions. | downloaded from the teachers' links |
| `picks/` | `<subject>.json`: the questions chosen for lessons, copied exactly from the bank: question, model answer line by line with marks, pattern, format, why it was picked. | the subject's analyst; checked by `pipeline/tools/check_subject.py` |
| `pyq-bank/` | **19,468 past-year questions** from the sheet "PYQ with solutions verified by SMEs", 10 subjects, 129 chapters. `out/<subject>.json` has every question with its solution, marks, CBQ yes/no and pattern; `patterns.json` counts the patterns per subject. Used to know what kinds of question exist, not to choose lesson questions. | `pyq-bank/tools/` (see its README) |
| `input/` | Question batches pasted by hand, in the format of `input/README.md`. | people |
| `maps/` | Country boundaries (India's official boundary) and rivers for `pipeline/tools/map.py`, from Natural Earth (public domain). Source, licence, date and the India boundary check: `maps/README.md`. | `maps/tools/build.py` |

Nothing in `data/` is edited by a lesson. To add a subject's bank: put its files in `sme-cbq/<subject>/`, render the pages (`pipeline/.venv/bin/python` with PyMuPDF), then refresh the subject folder (`pipeline/rules/subjects.md`).

## pyq-bank in detail

| Inside `pyq-bank/` | What |
|---|---|
| `raw/` | the 129 chapter PDFs as downloaded |
| `text/` | page text of each PDF |
| `parsed/` | one JSON per chapter: every question with its solution |
| `chunks/`, `marked/` | first pass of the marking: questions in batches, and the labels given |
| `second/`, `final/` | second look: the final CBQ yes / no for every doubtful question |
| `out/` | the merged result: `out/<subject>.json`, `out/data/<subject>.json` (by chapter), `out/index.html` (the published page) |
| `patterns.json` | per subject: how often each of the 16 patterns comes, and at which marks |
| `RUBRIC.md`, `RUBRIC-FINAL.md` | the marking rules |
| `tools/` | the scripts that made all of the above |
| `_archive/` | earlier marking attempts, kept for reference |
