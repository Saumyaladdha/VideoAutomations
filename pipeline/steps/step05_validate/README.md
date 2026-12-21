# Step 5 · Validate (and 5b · Compare)

**Who:** scripts.

- `python3 pipeline/steps/step05_validate/validate.py <id>` checks:
  - the schema;
  - the three languages, sentence by sentence;
  - banned phrases and Hindi words that have an English replacement;
  - board line length, and the share of items timed mid-sentence;
  - figure parts and picks;
  - ask rules: options, feedback lines, the correct position varying, kinds not repeating;
  - the answer not visible before its ask:
    - error if it is on the board in the same section;
    - warning if it shows earlier in the lesson (an earlier board line, a slider label or status, a word card);
  - the source label: it must come from `question.json`. With no exam source given, it must be "Practice question" (never "CBSE pattern", "Sample" or a year);
  - length;
  - that no other lesson asks at the same points.
- `python3 pipeline/steps/step05_validate/compare.py <id>` checks overlap with the other lessons of the same chapter (strict: errors block; `--all` makes every lesson strict). Lessons of other chapters are always checked for copied wording, as warnings:
  - the same tell/ask pattern or ask positions;
  - the same opening, closing or hook;
  - repeated sentences;
  - the same remember points;
  - copied figures.

Both write a JSON report beside the lesson and mark `status.json`. **Errors block** the pipeline. **Warnings** must be fixed or justified in `plan.md`; the reviewer reads them.

## Rules version 2 (the teachers' review)

`validate.py` also runs the checks of `pipeline/rules/teacher-review.md`. The code is `rules2.py` in this folder.

- A lesson with `"rules": 2` gets them as **errors**.
- A lesson without it gets them as **warnings** that start `rules 2:`. It still passes; the warnings are the list of what a rewrite must change.

```
python3 pipeline/steps/step05_validate/validate.py <id>        # every check
python3 pipeline/steps/step05_validate/rules2.py <id>          # only the rules-2 checks, with the lesson's numbers
python3 pipeline/steps/step05_validate/rules2.py --gaps        # every lesson with voice -> lessons/RULES2-GAPS.md (--all: also lessons without voice)
```

**How time is counted.** The main path is what a student who answers right hears: the intro, every scene, the line after each right answer, and the end. An OR part is not counted. A clip whose recording is current counts its recorded speech; any other clip counts its words at 2.6 words a second. A recorded clip may be 10% over a limit, because a recording is never exact.

| Check | What it looks for | How to fix |
|---|---|---|
| **C6 length** | The main path is over the limit for the marks: 1 mark 75 s, 2 marks 120 s, 3 marks 150 s, 4 marks 210 s, 5 marks 240 s, 6 marks 300 s, 8 marks 360 s. Marks between two rows use the next row up. | Cut what earns no mark: the story, the recap, a second example. The message says how many seconds to cut. |
| **C6 asks** | More or fewer asks than the table allows: 1 mark 1 or 2; 2 marks 2; 3 marks 2 or 3; 4 marks 3 or 4; 5 marks 4; 6 marks 4 or 5; 8 marks 5. | Keep the asks that earn a mark or show the trap. Turn the others into a line Sir says and writes. |
| **C6 first ask** | Sir talks for more than 20 s before the first ask. | Shorten the intro, or move an ask forward. |
| **C11 stretch** | More than 45 s of Sir talking between two asks (or before the end). | Split the scene, or put an ask in the middle. |
| **C11 praise** | The line after a right answer is over 15 words or 6 s. | One word of praise and the reason. Move the working it writes into the next scene. |
| **C11 nudge** | A wrong-answer nudge (also "far" and "sure" lines) is over 18 words or 7 s. | One nudge: what to look at again. |
| **C11 sentences** | A spoken sentence (`hi`) is over 16 words. Listed as `clip[sentence] words`. | Break it in two. |
| **C11 end** | `end.say` is over 10 s (about 26 words). | Say the one trap to remember. The end board shows the answer. |
| **C11 choose-one** | More than one ask in three (rounded up) is `mcq`, `two` or `lightning`. A card marked `"paper": true` is not counted. | Change one to an ask where the student does the step: tiles, pick, order, examine, sort. |
| **C11 estimate** | An `estimate` ask with `close: 0` (only a warning). | Give a range that counts as close, or use another kind. |
| **C3 option letters** | The paper's question (or a sub-part) is an MCQ and the lesson answers it on an option card, but no card is marked `"paper": true`; or the paper card's options differ from the paper's in number, words or order; or Sir says "option C" and the letter does not exist, differs between `hi`, `en` and `dev`, belongs to a card that is not the paper's, or comes without the option's words. | Put the paper's own options on one `mcq` card, in the paper's order, with `"paper": true`. Say "option C, no electrons are emitted". Fields: `pipeline/rules/schema.md`. |
| **C7 spoken steps** | Sir works with a number aloud (it stands beside plus, minus, into, by, equal to…) that is not on the board of that scene, not on the ask card and not a label of the figure. | Write the step as a board line, or as a side working, at the moment he says it. A number he only mentions (a year, a line number, the marks) is not checked. |
| **C8 exam answer** | A part has no line with a `mark`; the marks of a part do not add up to the part's marks; an ask comes after the last marked line of a part; `end.answer` is missing. As advice: far more or fewer copy lines than the marks need. | End each part with its answer in points with marks (the existing board items with `"mark"`). Set `"end": {"answer": true}`. |

`end.answer` is advice until the player draws it (`schema.md`, "Proposed for the player"); after that it is an error for rules-2 lessons.

The numbers of each lesson (voice seconds, asks, the longest stretch) are saved in `validate.json` under `rules2`.
