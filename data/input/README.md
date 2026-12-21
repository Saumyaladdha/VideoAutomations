# Input format

Put one batch per file here, e.g. `data/input/2026-12-14-ray-optics.md`, then run `/make-lessons data/input/<file>`.

Separate questions with a line containing only `---`. Each question has optional `key: value` lines first, then the question text:

```
class: 12
chapter: Ray Optics
source: CBSE 2019 · Delhi Set 1 · Q14
marks: 3
answer: 30°
figure: an equilateral prism with a ray passing through it
A ray of light passes through an equilateral glass prism …
```

| Key | Needed | Notes |
|---|---|---|
| `class` | yes | 9, 10, 11 or 12 |
| `chapter` | yes | NCERT chapter name; lessons of the same chapter are compared with each other |
| `source` | no | exam and year, exactly as known; if unknown, write `Practice`. Never guessed. |
| `marks` | no | helps plan the length and what the examiner wants |
| `answer` | no | the official answer, if known (it is checked, not trusted) |
| `figure` | no | describe the exam figure in words, or give an image path |

A `.json` list of objects with the same keys plus `"text"` also works.

Each question becomes `lessons/c<class>-<chapter-slug>-NN/`. Existing folders are never overwritten. Use `--dry-run` to see the ids first.
