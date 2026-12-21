# CBQ marking of the past-year question bank

Source: the Google Sheet "CBSE PYQ with Answers", tab "PYQ with solutions verified by SMEs": 129 chapter PDFs, 10 subjects, 19,468 questions of 2020–2026, each with the subject teacher's step-marked solution.

What this folder does: marks every question as competency-based (`yes`), partly, or not, with a one-line reason and a type, and builds a browsable page and JSON files.

| Folder / file | What it holds |
|---|---|
| `index.json` | the 129 chapters: subject, chapter, Drive file id, pages, stated total |
| `raw/` | the chapter PDFs as downloaded |
| `text/*.sorted.txt` | laid-out text of every page (slow to make, cached) |
| `parsed/` | one JSON per chapter: every question with its solution text, page, section, marks, year, set |
| `chunks/` | the questions cut into pieces one agent can read (about 55 questions each) |
| `RUBRIC.md` | the rule book the marking agents follow: what a CBQ is, the labels |
| `marked/*.jsonl` | the agents' marking, one line per question |
| `out/` | results: `<subject>.json` (all questions), `<subject>-cbq.json` (only CBQ), `summary.json`, `data/` and `index.html` (the page) |
| `tools/` | `parse.py`, `chunk.py`, `check_chunk.py`, `merge.py`, `page.html` |

Run order: `parse.py` (needs PyMuPDF) → `chunk.py` → marking agents (one per chunk, each runs `check_chunk.py`) → `merge.py` → publish `out/`.

Known limits:
- Text comes from the PDF layout: fractions are stacked, powers are not raised, figures are missing. The page links to the teachers' file and gives the page number.
- Repeats across sets and years are already merged in the teachers' files ("Also: 2025, 2024").
