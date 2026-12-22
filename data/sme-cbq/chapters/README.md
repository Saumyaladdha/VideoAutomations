# The teachers' CBQ data: what it is and how lessons are made from it

This folder is **the question bank the lessons are made from.** The subject teachers wrote it: competency-based
questions (CBQs) for CBSE Class 12, chapter by chapter, with the answer the examiner expects. It was received on
21 December 2026 as a folder named "CBQ DATA" (107 Word files and 4 PDFs) and is kept here exactly as given, plus a
readable and a machine-readable copy of every chapter.

If you are new: **every lesson starts from one question in this folder.** You do not write questions. You pick one,
and the pipeline turns it into a guided lesson (`docs/HOW-TO-MAKE-A-CHAPTER.md`).

## What is here

8,273 questions · 129 chapters · 10 subjects. The full table, chapter by chapter, is `INDEX.md`.

```
data/sme-cbq/chapters/
  README.md            this file
  INDEX.md             every subject and chapter: questions, by marks, by type, how many have an answer or a picture
  index.json           the same table as data, for code
  <subject>/           accountancy, biology, business-studies, chemistry, economics, geography, history, maths, physics, political-science
    source/            the teachers' own files, untouched (Word, PDF). The truth when anything looks odd.
    chNN-<chapter>.md    the chapter to READ: every question, its options, its answer, its marks
    chNN-<chapter>.json  the same questions as data: id, chapter, type, marks, text, options, parts, answer, pictures
    images/chNN-<chapter>/   the pictures taken out of the Word file, linked from the .md
    subject.json       the subject's chapters and counts
```

A question's id says where it lives: `bio-ch07-q104` is Biology, chapter 7, question 104.

## What each subject's data holds, and what it does not

Read this before picking: it decides which questions can become a lesson today.

| Subject | Questions | Answers | What to know |
|---|---|---|---|
| Biology | 1,247 | all | Complete. 276 questions have a picture. |
| Political Science | 984 | all | Complete. 102 questions have a picture or map. |
| Geography | 1,032 | all | Complete. 260 questions have a picture or map. |
| History | 761 | 738 | 23 answers were left blank by the teachers (no marking scheme). |
| Chemistry | 1,408 | 1,333 | 75 answers blank. Formulas are typed without subscripts (ZnSO4, Cu2+): write them properly on screen. 170 questions only name a figure that is in the reference PDF. |
| Accountancy | 506 | all | The question is a **summary** with the paper reference (for example "PYQ 2026: 67/2/1, Q9"); the answer is the marking scheme's. The full wording must be taken from that paper before a lesson is made. |
| Business Studies | 359 | all | Same as Accountancy: summary plus paper reference. |
| Economics | 537 | all | Same as Accountancy: summary plus paper reference. |
| Maths | 297 | none | Questions only. A model answer must be written and checked by a Maths teacher before a lesson is made. |
| Physics | 1,142 | none | Questions only. Same as Maths. |

13 questions are marked `"parse": "check"`: their options are printed as a table or with unusual letters. Their text is
complete; look at the Word file before using one.

The earlier, smaller bank (one file per subject, used for the first 30 lessons) is in `data/sme-cbq/raw/` and
`data/sme-cbq/pages/`. It stays, because those lessons point to it.

## How a question becomes a lesson

1. **Look.** Open `INDEX.md`, then the chapter's `.md`. Or list by need:
   ```
   python3 pipeline/steps/step01_intake/pick.py --bank biology --chapter 7 --marks 2 --answered
   python3 pipeline/steps/step01_intake/pick.py --show bio-ch07-q104
   ```
2. **Pick.** Three questions a chapter, of different marks and types, each with a complete answer and (for now) no
   missing picture. This copies one word for word and lists what the analyst still has to fill:
   ```
   python3 pipeline/steps/step01_intake/pick.py --draft bio-ch07-q104 --lesson-id c12-bio-<chapter-slug>-01
   ```
   The pick is saved in `data/picks/chapters/<subject>.json`.
3. **Make the lesson folder.**
   ```
   python3 pipeline/steps/step01_intake/pick.py --make data/picks/chapters/<subject>.json
   ```
4. **Run the pipeline** on that lesson id: analyse, plan, write, validate, review, voice, build, test
   (`CLAUDE.md`, "Running a batch"; with Claude Code, the prompts in `docs/HOW-TO-MAKE-A-CHAPTER.md`).

## Rules for this data

- **Never change a teacher's question or answer silently.** If the analyst finds an error, the lesson stops and the
  error and the correction are reported to the teacher.
- **Nothing here is edited by hand.** A new or corrected file from the teachers goes into the source folder and the
  importer is run again: `python3 pipeline/tools/import_cbq.py "<folder with the teachers' files>"`.
- **Never invent an exam year or source.** Use the `source` the question carries, or "Practice".
- This data belongs to the company. The owner made the repository public on 22 December 2026 so it can be shared; the bank stays exactly as the teachers gave it.

## Where the pipeline will use it next

- Lessons for every chapter are picked from here, chapter by chapter, one approved lesson per subject first
  (`pipeline/rules/teacher-review.md`, standing rule 2).
- Subjects marked "summary" or "no answers" above need one more step before they can be automated: the full wording
  from the paper (the past-year bank in `data/pyq-bank/out/` has many of these papers), or a teacher's model answer.
- The review page (`pipeline/tools/build_hub.py`) reads `data/picks/<subject>.json` today; lessons picked into
  `data/picks/chapters/` must be added to it when they are ready to be shown.
