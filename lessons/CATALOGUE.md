# Catalogue of the lessons made so far

Made by `python3 pipeline/tools/build_catalogue.py` (run it again after a batch; do not edit by hand).

**32 lessons under rules version 2, 32 with an independent final check of PASS.** Each lesson folder holds the question (`question.json`), the analysis, the plan, the lesson (`lesson.json`), the voice (`audio/`), the page (`index.html`: open it in Chrome, or open `PLAY.html` at the top of the repository) and every review (`review/`). How they were made: `docs/FULL-PROCESS.md`. What is special to each subject: `docs/SUBJECTS.md`.

Columns: **voice** is the recorded voice on the all-right path against the budget for the marks (rules v2, R6); **1st ask** is when the first ask opens (seconds); **asks** are kind/device in order; **check** is the last verdict of `review/final-check.md`.

## Physics

| Lesson | Title | Chapter | Marks | Pattern | Question | Asks | Voice | 1st ask | Check |
|---|---|---|---|---|---|---|---|---|---|
| [c12-phy-dual-nature-01](physics/c12-phy-dual-nature-01/) | Street-light photocell | 11. Dual Nature of Radiation and Matter | 4 | situation-application | earlier bank Q5 | mcq/compute, tiles/next-step, mcq/predict-then-see, mcq/why | 2:12 of 3:30 | 17 | PASS |
| [c12-phy-electric-charges-01](physics/c12-phy-electric-charges-01/) | Lightning and a closed car | 1. Electric Charges and Fields | 1 | misconception-check | earlier bank Q2 | mcq/why, lightning/quick-recall | 1:02 of 1:15 | 16 | PASS |
| [c12-phy-moving-charges-01](physics/c12-phy-moving-charges-01/) | Field on the axis of a loop | 4. Moving Charges and Magnetism | 5 | standard-derivation-or-proof | earlier bank Q6 | pick/predict-then-see, tiles/next-step, mcq/compute, tiles/compute | 2:35 of 4:00 | 18 | PASS |

Style of each lesson (hook, opening, skeleton, exam write-up, ending):

- `c12-phy-dual-nature-01`: hook: real-life, opening: real-scene-first, skeleton: exam-copy, exam: copy-on-board, ending: recap-trap
- `c12-phy-electric-charges-01`: hook: predict, opening: predict-first, skeleton: exam-copy, exam: copy-on-board, ending: exam-tip
- `c12-phy-moving-charges-01`: hook: surprise, opening: draw-first, skeleton: exam-copy, exam: copy-on-board, ending: recap-trap

## Chemistry

| Lesson | Title | Chapter | Marks | Pattern | Question | Asks | Voice | 1st ask | Check |
|---|---|---|---|---|---|---|---|---|---|
| [c12-chem-carbonyl-01](chemistry/c12-chem-carbonyl-01/) | Four clues name A, B and C | 8. Aldehydes, Ketones and Carboxylic Acids | 3 | identify-from-case | earlier bank Q4 | sort/given-or-asked, tiles/next-step, tiles/compute | 2:17 of 2:30 | 17 | PASS |
| [c12-chem-d-block-01](chemistry/c12-chem-d-block-01/) | Yellow turned orange | 4. The d- and f-Block Elements | 1 | situation-application | earlier bank Q1 | mcq/why | 0:54 of 1:15 | 12 | PASS |
| [c12-chem-electrochemistry-01](chemistry/c12-chem-electrochemistry-01/) | Zn–Cu cell: will it run? | 2. Electrochemistry | 4 | source-analysis | chem-ch02-q016 | tiles/units-or-sign, pick/predict-then-see, cell/where-in-grid, mcq/compute, mcq/compute | 1:57 of 3:30 | 17 | PASS |
| [c12-chem-solutions-01](chemistry/c12-chem-solutions-01/) | Count the particles first | 1. Solutions | 5 | multi-step-numerical | earlier bank Q5 | mcq/why, tiles/compute, examine/be-the-examiner, sort/choose-formula | 2:35 of 4:00 | 19 | PASS |

Style of each lesson (hook, opening, skeleton, exam write-up, ending):

- `c12-chem-carbonyl-01`: hook: surprise, opening: recall-first, skeleton: exam-copy, exam: copy-on-board, ending: exam-tip
- `c12-chem-d-block-01`: hook: trap, opening: read-and-mark, skeleton: exam-copy, exam: copy-on-board, ending: recap-trap
- `c12-chem-electrochemistry-01`: hook: real-life, opening: draw-first, skeleton: exam-copy, exam: copy-on-board, ending: what-if-challenge
- `c12-chem-solutions-01`: hook: common-mistake, opening: recall-first, skeleton: exam-copy, exam: copy-on-board, ending: recap-trap

## Maths

| Lesson | Title | Chapter | Marks | Pattern | Question | Asks | Voice | 1st ask | Check |
|---|---|---|---|---|---|---|---|---|---|
| [c12-math-determinants-01](maths/c12-math-determinants-01/) | Three bills, one matrix | 4. Determinants | 4 | situation-application | earlier bank QChapter 4 · Case Based Q2 | cell/where-in-grid, mcq/compute, tiles/units-or-sign, mcq/next-step, tiles/compute | 2:21 of 3:30 | 19 | PASS |
| [c12-math-integrals-01](maths/c12-math-integrals-01/) | Is this integral really 3? | 7. Integrals | 1 | misconception-check | earlier bank QChapter 7 · Assertion–Reason Q1 | tiles/next-step, mcq/why | 1:13 of 1:15 | 19 | PASS |
| [c12-math-vectors-01](maths/c12-math-vectors-01/) | Drone route: PQ, M, R, S | 10. Vector Algebra | 4 | situation-application | earlier bank QChapter 10 · Case Based Q3 | tiles/compute, mcq/predict-then-see, examine/be-the-examiner, cell/where-in-grid | 1:48 of 3:30 | 17 | PASS |

Style of each lesson (hook, opening, skeleton, exam write-up, ending):

- `c12-math-determinants-01`: hook: real-life, opening: real-scene-first, skeleton: exam-copy, exam: copy-on-board, ending: exam-tip
- `c12-math-integrals-01`: hook: examiner, opening: predict-first, skeleton: exam-copy, exam: copy-on-board, ending: recap-trap
- `c12-math-vectors-01`: hook: common-mistake, opening: read-and-mark, skeleton: exam-copy, exam: copy-on-board, ending: what-if-challenge

## Biology

| Lesson | Title | Chapter | Marks | Pattern | Question | Asks | Voice | 1st ask | Check |
|---|---|---|---|---|---|---|---|---|---|
| [c12-bio-biotech-principles-01](biology/c12-bio-biotech-principles-01/) | Two strands: name them, find the cuts | 9. Biotechnology: Principles and Processes | 2 | identify-from-case | bio-ch09-q019 | tiles/compute, two/compare-answers | 1:30 of 2:00 | 14 | PASS |
| [c12-bio-health-disease-01](biology/c12-bio-health-disease-01/) | Antibody: name P, Q and R | 7. Human Health and Disease | 2 | standard-diagram | earlier bank Q4 | pick/where-on-figure, examine/be-the-examiner | 1:11 of 2:00 | 17 | PASS |
| [c12-bio-inheritance-01](biology/c12-bio-inheritance-01/) | Reading a thalassemia pedigree | 4. Principles of Inheritance and Variation | 4 | graph-or-data-interpretation | earlier bank Q5 | mcq/why, tiles/what-if, sort/next-step, mcq/compute | 2:03 of 3:30 | 13 | PASS |
| [c12-bio-molecular-basis-01](biology/c12-bio-molecular-basis-01/) | Replicating fork: A and R | 5. Molecular Basis of Inheritance | 1 | misconception-check | earlier bank Q2 | pick/where-on-figure, mcq/next-step | 1:01 of 1:15 | 16 | PASS |

Style of each lesson (hook, opening, skeleton, exam write-up, ending):

- `c12-bio-biotech-principles-01`: hook: predict, opening: predict-first, skeleton: exam-copy, exam: copy-on-board, ending: next-topic-link
- `c12-bio-health-disease-01`: hook: common-mistake, opening: read-and-mark, skeleton: exam-copy, exam: copy-on-board, ending: recap-trap
- `c12-bio-inheritance-01`: hook: surprise, opening: work-backwards, skeleton: exam-copy, exam: copy-on-board, ending: recap-trap
- `c12-bio-molecular-basis-01`: hook: trap, opening: read-and-mark, skeleton: exam-copy, exam: copy-on-board, ending: exam-tip

## Accountancy

| Lesson | Title | Chapter | Marks | Pattern | Question | Asks | Voice | 1st ask | Check |
|---|---|---|---|---|---|---|---|---|---|
| [c12-acc-partnership-basics-01](accountancy/c12-acc-partnership-basics-01/) | Partners' salary: which account? | 1. Accounting for Partnership: Basic Concepts | 1 | misconception-check | earlier bank Q2 | sort/choose-formula, mcq/why | 0:59 of 1:15 | 17 | PASS |
| [c12-acc-partnership-basics-02](accountancy/c12-acc-partnership-basics-02/) | Interest on capital vs profit | 1. Accounting for Partnership: Basic Concepts | 4 | situation-application | earlier bank Q5 | mcq/compute, mcq/next-step, mcq/what-if | 1:39 of 3:30 | 17 | PASS |
| [c12-acc-partnership-basics-03](accountancy/c12-acc-partnership-basics-03/) | Two accounts, one hidden charge | 1. Accounting for Partnership: Basic Concepts | 6 | procedure-or-format | earlier bank Q6 | mcq/compute, tiles/compute, tiles/compute, sort/given-or-asked, mcq/compute | 2:58 of 5:00 | 15 | PASS |

Style of each lesson (hook, opening, skeleton, exam write-up, ending):

- `c12-acc-partnership-basics-01`: hook: surprise, opening: recall-first, skeleton: exam-copy, exam: copy-on-board, ending: exam-tip
- `c12-acc-partnership-basics-02`: hook: predict, opening: given-first, skeleton: exam-copy, exam: copy-on-board, ending: what-if-challenge
- `c12-acc-partnership-basics-03`: hook: examiner, opening: read-and-mark, skeleton: exam-copy, exam: copy-on-board, ending: recap-trap

## Business Studies

| Lesson | Title | Chapter | Marks | Pattern | Question | Asks | Voice | 1st ask | Check |
|---|---|---|---|---|---|---|---|---|---|
| [c12-bst-nature-of-mgmt-01](business-studies/c12-bst-nature-of-mgmt-01/) | Effective or efficient? | 1. Nature and Significance of Management | 1 | situation-application | earlier bank Q1 | mcq/next-step | 0:48 of 1:15 | 11 | PASS |
| [c12-bst-nature-of-mgmt-02](business-studies/c12-bst-nature-of-mgmt-02/) | Objectives in a startup case | 1. Nature and Significance of Management | 3 | identify-from-case | earlier bank Q3 | tiles/next-step, two/compare-answers | 1:15 of 2:30 | 16 | PASS |
| [c12-bst-nature-of-mgmt-03](business-studies/c12-bst-nature-of-mgmt-03/) | Explain three characteristics | 1. Nature and Significance of Management | 6 | definition-or-statement | earlier bank Q6 | mcq/why, order/order-the-copy, tiles/next-step, mcq/spot-the-slip | 2:15 of 5:00 | 13 | PASS |

Style of each lesson (hook, opening, skeleton, exam write-up, ending):

- `c12-bst-nature-of-mgmt-01`: hook: speed, opening: predict-first, skeleton: exam-copy, exam: copy-on-board, ending: exam-tip
- `c12-bst-nature-of-mgmt-02`: hook: real-life, opening: draw-first, skeleton: exam-copy, exam: copy-on-board, ending: recap-trap
- `c12-bst-nature-of-mgmt-03`: hook: trap, opening: read-and-mark, skeleton: exam-copy, exam: copy-on-board, ending: real-life-link

## Economics

| Lesson | Title | Chapter | Marks | Pattern | Question | Asks | Voice | 1st ask | Check |
|---|---|---|---|---|---|---|---|---|---|
| [c12-eco-national-income-01](economics/c12-eco-national-income-01/) | Cars, fridges: durable or not? | 1. National Income and Related Aggregates | 1 | misconception-check | earlier bank Q2 | mcq/spot-the-slip | 0:48 of 1:15 | 17 | PASS |
| [c12-eco-national-income-02](economics/c12-eco-national-income-02/) | Two firms, equal GVA | 1. National Income and Related Aggregates | 4 | multi-step-numerical | earlier bank Q4 | examine/be-the-examiner, mcq/choose-formula, tiles/compute, mcq/next-step | 1:31 of 3:30 | 13 | PASS |
| [c12-eco-national-income-03](economics/c12-eco-national-income-03/) | Higher GDP, more per head? | 1. National Income and Related Aggregates | 6 | opinion-or-evaluation | earlier bank Q6 | sort/predict-then-see, tiles/why, mcq/next-step, mcq/what-if | 2:28 of 5:00 | 18 | PASS |

Style of each lesson (hook, opening, skeleton, exam write-up, ending):

- `c12-eco-national-income-01`: hook: trap, opening: read-and-mark, skeleton: exam-copy, exam: copy-on-board, ending: recap-trap
- `c12-eco-national-income-02`: hook: common-mistake, opening: wrong-answer-first, skeleton: exam-copy, exam: copy-on-board, ending: exam-tip
- `c12-eco-national-income-03`: hook: predict, opening: predict-first, skeleton: exam-copy, exam: copy-on-board, ending: what-if-challenge

## History

| Lesson | Title | Chapter | Marks | Pattern | Question | Asks | Voice | 1st ask | Check |
|---|---|---|---|---|---|---|---|---|---|
| [c12-hist-colonialism-countryside-01](history/c12-hist-colonialism-countryside-01/) | A deed of hire, 1873 | 9. Colonialism and the Countryside | 4 | source-analysis | earlier bank Q5 | mcq/why | 1:08 of 3:30 | 21 | PASS |
| [c12-hist-kinship-caste-class-01](history/c12-hist-kinship-caste-class-01/) | Two views on the Dharmashastras | 3. Kinship, Caste and Class | 8 | opinion-or-evaluation | earlier bank Q6 | sort/predict-then-see, mcq/why, pick/compare-answers, pick/where-on-figure, examine/be-the-examiner | 2:39 of 6:00 | 19 | PASS |
| [c12-hist-peasants-zamindars-01](history/c12-hist-peasants-zamindars-01/) | Peasants who left the village | 8. Peasants, Zamindars and the State | 1 | misconception-check | earlier bank Q1 | sort/given-or-asked | 0:45 of 1:15 | 17 | PASS |

Style of each lesson (hook, opening, skeleton, exam write-up, ending):

- `c12-hist-colonialism-countryside-01`: hook: examiner, opening: predict-first, skeleton: exam-copy, exam: copy-on-board, ending: exam-tip
- `c12-hist-kinship-caste-class-01`: hook: trap, opening: predict-first, skeleton: exam-copy, exam: copy-on-board, ending: recap-trap
- `c12-hist-peasants-zamindars-01`: hook: common-mistake, opening: read-and-mark, skeleton: exam-copy, exam: copy-on-board, ending: recap-trap

## Geography

| Lesson | Title | Chapter | Marks | Pattern | Question | Asks | Voice | 1st ask | Check |
|---|---|---|---|---|---|---|---|---|---|
| [c12-geo-human-settlements-01](geography/c12-geo-human-settlements-01/) | Twelve fewer towns in 1911 | 10. Human Settlements | 3 | graph-or-data-interpretation | earlier bank Q4 | tiles/compute, mcq/why | 1:16 of 2:30 | 10 | PASS |
| [c12-geo-primary-activities-01](geography/c12-geo-primary-activities-01/) | Tenzin's sheep, Peter's ranch | 4. Primary Activities | 5 | compare-or-differentiate | earlier bank Q4 | mcq/choose-formula, tiles/next-step, two/compare-answers, pick/where-on-figure | 1:45 of 4:00 | 16 | PASS |
| [c12-geo-world-population-01](geography/c12-geo-world-population-01/) | Country Z on the curve | 2. The World Population: Distribution, Density and Growth | 1 | identify-from-case | earlier bank Q1 | mcq/next-step | 0:57 of 1:15 | 16 | PASS |

Style of each lesson (hook, opening, skeleton, exam write-up, ending):

- `c12-geo-human-settlements-01`: hook: trap, opening: work-backwards, skeleton: exam-copy, exam: copy-on-board, ending: exam-tip
- `c12-geo-primary-activities-01`: hook: common-mistake, opening: recall-first, skeleton: exam-copy, exam: copy-on-board, ending: what-if-challenge
- `c12-geo-world-population-01`: hook: predict, opening: predict-first, skeleton: exam-copy, exam: copy-on-board, ending: recap-trap

## Political Science

| Lesson | Title | Chapter | Marks | Pattern | Question | Asks | Voice | 1st ask | Check |
|---|---|---|---|---|---|---|---|---|---|
| [c12-pol-bipolarity-01](political-science/c12-pol-bipolarity-01/) | Four events, oldest first | 1. The End of Bipolarity | 1 | direct-fact | earlier bank Q1 | order/order-the-copy | 0:52 of 1:15 | 19 | PASS |
| [c12-pol-bipolarity-02](political-science/c12-pol-bipolarity-02/) | Shock Therapy: the best way? | 1. The End of Bipolarity | 2 | opinion-or-evaluation | earlier bank Q3 | mcq/next-step, examine/be-the-examiner | 1:21 of 2:00 | 17 | PASS |
| [c12-pol-bipolarity-03](political-science/c12-pol-bipolarity-03/) | India and Russia: three reasons | 1. The End of Bipolarity | 6 | conceptual-reasoning | earlier bank Q6 | mcq/predict-then-see, tiles/choose-formula, sort/given-or-asked | 2:02 of 5:00 | 17 | PASS |

Style of each lesson (hook, opening, skeleton, exam write-up, ending):

- `c12-pol-bipolarity-01`: hook: predict, opening: given-first, skeleton: exam-copy, exam: copy-on-board, ending: recap-trap
- `c12-pol-bipolarity-02`: hook: surprise, opening: real-scene-first, skeleton: exam-copy, exam: copy-on-board, ending: what-if-challenge
- `c12-pol-bipolarity-03`: hook: trap, opening: wrong-answer-first, skeleton: exam-copy, exam: copy-on-board, ending: exam-tip
