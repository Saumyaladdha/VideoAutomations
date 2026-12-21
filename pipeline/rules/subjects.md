# Subjects: what is shared and what belongs to one subject

The pipeline is one shared core plus one folder per subject.

| Where | What | Who reads it |
|---|---|---|
| `pipeline/scripts/`, `pipeline/player/`, `pipeline/rules/`, `pipeline/steps/` | the steps, the lesson player and the rules **every** subject uses | everything |
| `subjects/<slug>/profile.json` | the subject's settings, as data | `validate.py`, `voice.py`, `build.py`, `pick.py` |
| `subjects/<slug>/guide.md` | the subject's prompt: how its answers are written, pattern by pattern and chapter by chapter | every agent that works on a lesson of the subject |
| `subjects/<slug>/playbook.md` | the research behind the guide (the teachers' model answers, read in full) | planners, reviewers, people |
| `subjects/<slug>/checks.py` | rules only this subject has, as code | `validate.py` |
| `subjects/<slug>/blocks.js`, `blocks.css` | board blocks only this subject has | `build.py` adds them to the page |
| `subjects/<slug>/tools/` | helper scripts only this subject needs (Chemistry: SMILES to a structure drawing) | the figure artist |

Slugs: `physics`, `chemistry`, `maths`, `biology`, `accountancy`, `business-studies`, `economics`, `history`, `geography`, `political-science`.
A lesson says which subject it belongs to in `lesson.json` → `"subject"`; its folder is `lessons/<slug>/<lesson id>/`.

## profile.json

Every key is optional; what is missing comes from the defaults in `pipeline/shared/subjects.py`.

```json
{
  "name": "Accountancy", "code": "acc", "class": 12,
  "teacher": {"role": "Accountancy teacher",                       // voice persona: who Sir is in this subject
              "terms": "accounting terms such as debit, credit, capital account, said as Indian teachers say them",
              "scene": "writing an account on the board"},
  "screen": {"auto_fractions": false},                             // false: "A/c", "c/d", "km/h" stay as typed; only {a/b} is stacked
  "formats": {"table": {"given": "optional"}},                     // changes to the answer formats (rules/formats.md) for this subject
  "length": {"6": [330, 520, 4, 6]},                               // marks → [least s, most s, least asks, most asks] of the main path
  "asks": {"avoid": ["circuit", "aim"], "fit": ["sort", "order", "examine", "two"]},
  "never_on_screen": [["\\bBC\\b", "write BCE"], ["200,000", "Indian commas: 2,00,000"]],   // [regex, what to do instead] for every text on screen
  "patterns": {"procedure-or-format": {"format": "table", "note": "journal or account in the exam format"}},   // pattern → the format this subject uses
  "chapters": [{"n": 1, "name": "Accounting for Partnership: Basic Concepts"}]
}
```

## guide.md

The guide is what makes an agent write like this subject's teachers. Sections, in this order:

1. **Who Sir is here**: three lines on how a teacher of this subject talks and what he never does.
2. **How a full-marks answer looks**: by question type and marks: the layout of the copy, with one real model answer per type.
3. **Screen rules**: how numbers, units, names, symbols, quotes and headings are written; which board block shows what (table, point, journal, structure, figure…).
4. **Pattern by pattern**: for each of the question patterns of `rules/formats.md` that occurs in the subject: how often it comes (from `data/pyq-bank/patterns.json`), which format to use, what the student should do (asks), the usual trap, what to cut.
5. **Chapter by chapter**: for every chapter of the syllabus: the ideas that are asked, the trap, what the board needs (a figure? a table? a formula?), a hook that fits.
6. **Figures**: what kinds of diagrams the subject needs and how each is made (see `rules/figure-guide.md`).
7. **Reviewer's list**: the subject mistakes a reviewer must look for.

## checks.py

```python
def check(L, err, warn):
    """L is the lesson (dict). Call err(where, message) for a rule that must hold, warn(where, message) for a doubt."""
```

Standard library only. Keep each rule small and say in the message what to do. `validate.py` runs it after the shared checks.

## blocks.js

```js
BOARDX.myblock = (L, it, k) => `<div class="… hc" data-w="${k}">…</div>`;   // the HTML of the block, hidden until its "at"
```

Helpers from `pipeline/player/blocks.js`: `TBL` (a table whose rows can wait for `reveal`), `MKR` (the marks tick), `marksStrip`, `MX` (markup). Class names must not clash with `player.css`: prefix them with the subject. A new block must be added to `pipeline/tests/all-blocks/lesson.json` and pass `test.js` at 360×640, 390×844 and 1280×720.
