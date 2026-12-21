# data/: everything that comes in

| Folder | What it holds | Made by |
|---|---|---|
| `sme-cbq/chapters/` | **The teachers' chapter-wise CBQ bank (the final data, received 21 December 2026).** 8,273 competency-based questions in 129 chapters of 10 subjects. One folder per subject; start at `sme-cbq/chapters/INDEX.md`. Details below. | `pipeline/tools/import_cbq.py` from the teachers' Word files |
| `sme-cbq/raw/`, `sme-cbq/pages/`, `sme-cbq/earlier-bank/` | The first bank (the sheet "Competency based Questions"), from which the first 30 lessons were made: one document per subject in `raw/` (`<subject>.docx`, `.pdf`, `.md`) and every page as a picture in `pages/<subject>/pNNN.png` (the truth for formulas and tables). | downloaded from the teachers' links |
| `picks/` | `<subject>.json`: the questions chosen for lessons, copied exactly from the bank: question, model answer line by line with marks, pattern, format, why it was picked. `picks/chapters/<subject>.json`: picks drafted from the chapter-wise bank with `pick.py --draft`. | the subject's analyst; checked by `pipeline/tools/check_subject.py` |
| `pyq-bank/` | **19,468 past-year questions** from the sheet "PYQ with solutions verified by SMEs", 10 subjects, 129 chapters. `out/<subject>.json` has every question with its solution, marks, CBQ yes/no and pattern; `patterns.json` counts the patterns per subject. Used to know what kinds of question exist, not to choose lesson questions. | `pyq-bank/tools/` (see its README) |
| `input/` | Question batches pasted by hand, in the format of `input/README.md`. | people |
| `maps/` | Country boundaries (India's official boundary) and rivers for `pipeline/tools/map.py`, from Natural Earth (public domain). Source, licence, date and the India boundary check: `maps/README.md`. | `maps/tools/build.py` |

## sme-cbq/chapters in detail

```
sme-cbq/chapters/
  INDEX.md  index.json            what is there: per subject, per chapter (questions, marks, types, what needs a look)
  <subject>/                      accountancy, biology, business-studies, chemistry, economics, geography, history, maths, physics, political-science
    source/                       the teachers' own files, copied byte for byte (Word files, and the CBSE reference PDFs)
    chNN-<chapter>.md             the chapter to read and review: every question, options, marks, source and answer, in the teachers' words
    chNN-<chapter>.json           the same questions as data
    images/chNN-<chapter>/        the pictures of that chapter
    subject.json                  the subject's counts
```

- **To review a subject:** open `INDEX.md`, then the chapter's `.md`. Each question has an id such as `bio-ch07-q104` (subject code, chapter, number).
- **To bring in new or corrected files:** `python3 pipeline/tools/import_cbq.py "<folder with the subject folders>"` (add `--only biology,maths` for some subjects). It rewrites the chapter files and the index; it never changes the teachers' wording. Do not edit the `.md` / `.json` by hand: correct the Word file and import again.
- **To find a question:** `python3 pipeline/steps/step01_intake/pick.py --bank biology --chapter 7 --marks 2 --answered` (also `--type case`, `--no-pictures`, `--n 20`), and `--show bio-ch07-q104` for one question in full.
- **To make a lesson from one:** `python3 pipeline/steps/step01_intake/pick.py --draft bio-ch07-q104` copies it word for word into `picks/chapters/<subject>.json` and lists what the analyst must still fill ("todo"); then `pick.py --make data/picks/chapters/<subject>.json` creates the lesson folder.

What the files hold, and what they do not (December 2026):

| Subject | Questions | What to know |
|---|---|---|
| Biology, Geography, Political Science | 1,247 · 1,032 · 984 | full questions with answers and pictures |
| History | 761 | full questions; 23 answers are blank where CBSE has no marking scheme |
| Chemistry | 1,408 | full questions; 75 answers blank; formulas are typed without subscripts (ZnSO4, Cu2+); 170 questions only name their figure ("see PDF page …") |
| Accountancy, Business Studies, Economics | 506 · 359 · 537 | the question column is a **summary** with the paper, set and question number; the answer is the marking scheme's. The full wording must be taken from that paper (see `pyq-bank/`) |
| Maths, Physics | 297 · 1,142 | questions only, **no answers**. A lesson from these needs its answer written and verified, and the user told |

A question the reader could not split with confidence keeps its full text and is marked `"parse": "check"` (13 in all: options printed as a table or with unusual letters).

Nothing in `data/` is edited by a lesson. To add or update a subject's bank: run `pipeline/tools/import_cbq.py` on the teachers' folder, then refresh the subject folder (`pipeline/rules/subjects.md`).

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
