# Rules 2 gaps: what each lesson must change

Written by `python3 pipeline/steps/step05_validate/rules2.py --gaps`. Do not edit by hand: fix the lesson and run it again.
The rules: `pipeline/rules/teacher-review.md`. Each finding names its check (C6, C11, C3, C7, C8) and where it is.
Clip names: `s04` is the scene, `s04_ok` the line after a right answer, `s04_w1` the nudge of option, line or card 1, `s04[2]` sentence 2 (counted from 0).

Time is the speech of a recorded clip when its words are unchanged, otherwise an estimate at 2.6 words a second.

| Subject | Lesson | Marks | Voice now (s) | Limit (s) | Asks now | Asks allowed | First ask (s) | Longest talk (s) | Findings |
|---|---|---|---|---|---|---|---|---|---|
| accountancy | c12-acc-partnership-basics-01 | 1 | 67 | 75 | 2 | 1–2 | 19 | 29 | 0 |
| accountancy | c12-acc-partnership-basics-02 | 4 | 235 | 210 | 6 | 3–4 | 40 | 47 | 13 + 2 advice |
| accountancy | c12-acc-partnership-basics-03 | 6 | 466 | 300 | 8 | 4–5 | 32 | 84 | 13 + 2 advice |
| biology | c12-bio-health-disease-01 | 2 | 159 | 120 | 4 | 2–2 | 30 | 42 | 7 + 2 advice |
| biology | c12-bio-inheritance-01 | 4 | 298 | 210 | 6 | 3–4 | 31 | 66 | 10 + 1 advice |
| biology | c12-bio-molecular-basis-01 | 1 | 115 | 75 | 3 | 1–2 | 26 | 45 | 8 + 1 advice |
| business-studies | c12-bst-nature-of-mgmt-01 | 1 | 58 | 75 | 2 | 1–2 | 20 | 24 | 0 |
| business-studies | c12-bst-nature-of-mgmt-02 | 3 | 188 | 150 | 4 | 2–3 | 61 | 61 | 9 + 1 advice |
| business-studies | c12-bst-nature-of-mgmt-03 | 6 | 314 | 300 | 7 | 4–5 | 32 | 61 | 10 + 1 advice |
| chemistry | c12-chem-carbonyl-01 | 3 | 268 | 150 | 4 | 2–3 | 78 | 78 | 10 + 2 advice |
| chemistry | c12-chem-d-block-01 | 1 | 115 | 75 | 3 | 1–2 | 28 | 42 | 8 + 1 advice |
| chemistry | c12-chem-solutions-01 | 5 | 349 | 240 | 6 | 4–4 | 37 | 75 | 14 + 1 advice |
| economics | c12-eco-national-income-01 | 1 | 48 | 75 | 2 | 1–2 | 19 | 19 | 0 |
| economics | c12-eco-national-income-02 | 4 | 249 | 210 | 5 | 3–4 | 36 | 71 | 8 + 1 advice |
| economics | c12-eco-national-income-03 | 6 | 333 | 300 | 7 | 4–5 | 83 | 83 | 10 + 1 advice |
| geography | c12-geo-human-settlements-01 | 3 | 223 | 150 | 5 | 2–3 | 40 | 46 | 7 + 1 advice |
| geography | c12-geo-primary-activities-01 | 5 | 319 | 240 | 7 | 4–4 | 43 | 75 | 9 + 1 advice |
| geography | c12-geo-world-population-01 | 1 | 63 | 75 | 2 | 1–2 | 13 | 32 | 0 |
| history | c12-hist-colonialism-countryside-01 | 4 | 217 | 210 | 6 | 3–4 | 40 | 48 | 8 + 1 advice |
| history | c12-hist-kinship-caste-class-01 | 8 | 448 | 360 | 7 | 5–5 | 38 | 89 | 13 + 1 advice |
| history | c12-hist-peasants-zamindars-01 | 1 | 48 | 75 | 2 | 1–2 | 18 | 19 | 0 |
| maths | c12-math-determinants-01 | 4 | 304 | 210 | 5 | 3–4 | 31 | 116 | 10 + 2 advice |
| maths | c12-math-integrals-01 | 1 | 73 | 75 | 2 | 1–2 | 17 | 30 | 0 + 1 advice |
| maths | c12-math-vectors-01 | 2 | 160 | 120 | 3 | 2–2 | 34 | 46 | 9 + 1 advice |
| physics | c10-electricity-parallel-01 | 3 | 299 | 150 | 6 | 2–3 | 62 | 62 | 10 + 2 advice |
| physics | c12-phy-dual-nature-01 | 4 | 263 | 210 | 6 | 3–4 | 30 | 49 | 12 + 2 advice |
| physics | c12-phy-electric-charges-01 | 1 | 63 | 75 | 2 | 1–2 | 14 | 25 | 0 |
| physics | c12-phy-moving-charges-01 | 5 | 375 | 240 | 6 | 4–4 | 40 | 90 | 12 + 2 advice |
| physics | c12-prism-min-deviation-01 | 2 | 252 | 120 | 4 | 2–2 | 92 | 92 | 9 + 2 advice |
| political-science | c12-pol-bipolarity-01 | 1 | 51 | 75 | 2 | 1–2 | 18 | 22 | 0 + 1 advice |
| political-science | c12-pol-bipolarity-02 | 2 | 178 | 120 | 4 | 2–2 | 48 | 48 | 8 + 1 advice |
| political-science | c12-pol-bipolarity-03 | 6 | 361 | 300 | 8 | 4–5 | 34 | 62 | 10 + 1 advice |

## c12-acc-partnership-basics-01

accountancy · 1 marks · declares rules 2 · voice 67 s now, limit 75 s · 2 asks, allowed 1 to 2 · first ask at 19 s, limit 20 s · longest talk 29 s, limit 45 s · 0 of 17 clips timed from the recording, the rest from their words

No findings.

## c12-acc-partnership-basics-02

accountancy · 4 marks · voice 235 s now, limit 210 s · 6 asks, allowed 3 to 4 · first ask at 40 s, limit 20 s · longest talk 47 s, limit 45 s · 33 of 33 clips timed from the recording, the rest from their words

### C6 · length budget

- **lesson**: the main path is 235 s (241 s by its words) of voice for 4 marks; the limit is 210 s (R6). Cut about 31 s
- **lesson**: 6 asks for 4 marks; the table allows 3 or 4 (R6): s02 mcq, s04 pick, s05 mcq, s07 tiles, s09 mcq, s10 lightning
- **scene s02**: the first ask comes after 40 s (45 s by its words) of Sir talking; the limit is 20 s (R7). Shorten the intro and the scenes before it, or move an ask forward

### C11 · engagement gate

- **intro → s02**: Sir talks for 40 s (45 s by its words) without an ask; the limit is 45 s (R7)
- **praise**: the line after a right answer is one word of praise and the reason, at most 15 words / 6 s (R8). Too long (6): s02_ok 18 words, 7.2 s; s04_ok 36 words, 11.8 s; s05_ok 39 words, 15.1 s; s07_ok 34 words, 14.0 s; s09_ok 46 words, 18.4 s; s10_ok 37 words, 20.8 s. Move the working it writes into the next scene
- **nudges**: a wrong-answer nudge is at most 18 words / 7 s (R8). Too long (6): s02_w0 21 words, 7.1 s; s04_w0 20 words, 6.1 s; s05_w0 34 words, 11.1 s; s07_w0 23 words, 8.7 s; s07_w2 26 words, 9.5 s; s09_w1 26 words, 10.4 s
- **sentences**: a spoken sentence has at most 16 words (R8). Too long (14), as clip[sentence] words: intro[0] 17, s01[0] 22, s01[1] 19, s04_ok[1] 21, s05[0] 23, s05_w0[1] 19, s05_ok[1] 20, s06[1] 27, s09_w1[1] 19, s09_ok[2] 23, s10_ok[1] 20, p_ii[0] 18, end[1] 30, end[3] 22
- **end**: the end is 26 s (27 s by its words) (70 words); the limit is 10 s, about 26 words: the one trap to remember (R8)
- **asks**: 4 of 6 asks are choose-one (s02 mcq, s05 mcq, s09 mcq, s10 lightning); at most 2 may be (one in three, R7; an ask marked "paper": true, the MCQ printed in the paper, is not counted). Make the student build, order, mark, tap or fill instead

### C3 · option letters

- **s05_ok[2]**: Sir says option D (the paper's letter: "₹ 30,000"), but the card in this scene letters its own options: it has no option D. Show the paper's own options on the card ("paper": true) (R3)
- **s09_ok[3]**: Sir says option B (the paper's letter: "₹ 30,000"), but the card in this scene letters its own options: its option B is "(₹ 2,40,000 − ₹ 1,50,000) × {2/3}". Show the paper's own options on the card ("paper": true) (R3)
- **(i)**: (i) is an MCQ in the paper (4 options, A to D), and it is answered on an option card (s05): one of those cards must show the paper's own options, same letters, same order, marked "paper": true (R3)
- **(iii)**: (iii) is an MCQ in the paper (4 options, A to D), and it is answered on an option card (s09): one of those cards must show the paper's own options, same letters, same order, marked "paper": true (R3)

### C8 · exam answer

- **part (i)**: 7 lines on the copy for 1 mark: an exam answer is about two lines a mark (R10) *(advice, not a gate)*
- **end**: the end card must show the complete model answer in points: set "end": {"answer": true} (R10; schema.md). Note: the player does not draw it yet (schema.md, "Proposed for the player") *(advice, not a gate)*

## c12-acc-partnership-basics-03

accountancy · 6 marks · voice 466 s now, limit 300 s · 8 asks, allowed 4 to 5 · first ask at 32 s, limit 20 s · longest talk 84 s, limit 45 s · 52 of 52 clips timed from the recording, the rest from their words

### C6 · length budget

- **lesson**: the main path is 466 s (460 s by its words) of voice for 6 marks; the limit is 300 s (R6). Cut about 166 s
- **lesson**: 8 asks for 6 marks; the table allows 4 or 5 (R6): s02 mcq, s03 two, s04 mcq, s06 tiles, s08 mcq, s10 sort, s12 cell, s13 tiles
- **scene s02**: the first ask comes after 32 s (34 s by its words) of Sir talking; the limit is 20 s (R7). Shorten the intro and the scenes before it, or move an ask forward

### C11 · engagement gate

- **s04_ok → s06**: Sir talks for 64 s (59 s by its words) without an ask; the limit is 45 s (R7)
- **s06_ok → s08**: Sir talks for 61 s without an ask; the limit is 45 s (R7)
- **s08_ok → s10**: Sir talks for 63 s (67 s by its words) without an ask; the limit is 45 s (R7)
- **s10_ok → s12**: Sir talks for 64 s (62 s by its words) without an ask; the limit is 45 s (R7)
- **s13_ok → end**: Sir talks for 84 s (78 s by its words) without an ask; the limit is 45 s (R7)
- **praise**: the line after a right answer is one word of praise and the reason, at most 15 words / 6 s (R8). Too long (8): s02_ok 53 words, 20.0 s; s03_ok 49 words, 18.6 s; s04_ok 49 words, 21.9 s; s06_ok 41 words, 16.5 s; s08_ok 27 words, 12.7 s; s10_ok 53 words, 25.1 s; s12_ok 30 words, 11.2 s; s13_ok 42 words, 16.1 s. Move the working it writes into the next scene
- **nudges**: a wrong-answer nudge is at most 18 words / 7 s (R8). Too long (15): s02_w0 25 words, 7.8 s; s02_w2 22 words, 8.1 s; s03_w0 32 words, 11.0 s; s03_w1 31 words, 12.0 s; s04_w0 22 words, 8.6 s; s04_w2 29 words, 11.9 s; s06_w1 22 words, 8.9 s; s06_w2 29 words, 10.8 s; s06_w3 25 words, 9.7 s; s08_w0 23 words, 7.3 s; s08_w1 25 words, 11.0 s; s10_w0 18 words, 8.1 s; s10_w3 21 words, 8.6 s; s13_w0 22 words, 8.2 s; s13_w1 25 words, 8.6 s
- **sentences**: a spoken sentence has at most 16 words (R8). Too long (49), as clip[sentence] words: intro[0] 18, intro[1] 19, s01[0] 17, s01[1] 21, s02_w0[1] 17, s02_ok[2] 22, s02_ok[3] 17, s02_hint[0] 18, s03[0] 21, s03[1] 17, s03_w0[0] 17, s03_ok[1] 21, s03_ok[2] 22, s04[1] 19, s04[2] 17, s04_ok[1] 20, s04_ok[2] 17, s04_w2[1] 17, s04_hint[0] 18, s06[2] 19, s06_w2[1] 17, s07[1] 17, s07[2] 17, s08[0] 21, s08[1] 18, s08[2] 17, s08_ok[1] 21, s09[1] 17, s09[2] 19, s09[4] 23, s10[1] 18, s10[2] 17, s10[3] 19, s10_ok[1] 18, s10_ok[3] 19, s10_hint[0] 22, s10_w0[0] 18, s10_w3[0] 21, s10_w4[0] 17, s11[0] 24, s12[1] 21, s13[0] 17, s13_ok[1] 21, s13_ok[2] 19, s13_hint[0] 17, s14[0] 18, s14[2] 17, s14[3] 18, end[4] 23
- **end**: the end is 33 s (30 s by its words) (77 words); the limit is 10 s, about 26 words: the one trap to remember (R8)
- **asks**: 4 of 8 asks are choose-one (s02 mcq, s03 two, s04 mcq, s08 mcq); at most 3 may be (one in three, R7; an ask marked "paper": true, the MCQ printed in the paper, is not counted). Make the student build, order, mark, tap or fill instead

### C8 · exam answer

- **the lesson**: 50 lines on the copy for 6 marks: an exam answer is about two lines a mark (R10) *(advice, not a gate)*
- **end**: the end card must show the complete model answer in points: set "end": {"answer": true} (R10; schema.md). Note: the player does not draw it yet (schema.md, "Proposed for the player") *(advice, not a gate)*

## c12-bio-health-disease-01

biology · 2 marks · voice 159 s now, limit 120 s · 4 asks, allowed 2 to 2 · first ask at 30 s, limit 20 s · longest talk 42 s, limit 45 s · 21 of 21 clips timed from the recording, the rest from their words

### C6 · length budget

- **lesson**: the main path is 159 s (141 s by its words) of voice for 2 marks; the limit is 120 s (R6). Cut about 39 s
- **lesson**: 4 asks for 2 marks; the table allows 2 (R6): s02 estimate, s04 pick, s05 lightning, s07 mcq
- **scene s02**: the first ask comes after 30 s (29 s by its words) of Sir talking; the limit is 20 s (R7). Shorten the intro and the scenes before it, or move an ask forward

### C11 · engagement gate

- **praise**: the line after a right answer is one word of praise and the reason, at most 15 words / 6 s (R8). Too long (4): s02_ok 18 words, 6.3 s; s04_ok 22 words, 10.0 s; s05_ok 18 words, 9.0 s; s07_ok 30 words, 14.3 s. Move the working it writes into the next scene
- **nudges**: a wrong-answer nudge is at most 18 words / 7 s (R8). Too long (6): s02_far 28 words, 10.0 s; s04_w0 27 words, 10.7 s; s04_w2 21 words, 7.7 s; s07_w0 20 words, 8.9 s; s07_w1 19 words, 9.3 s; s07_w3 19 words, 9.0 s
- **sentences**: a spoken sentence has at most 16 words (R8). Too long (8), as clip[sentence] words: intro[1] 19, s01[0] 31, s04[0] 17, s04[1] 18, s04_w0[0] 17, s06[2] 19, s07_ok[2] 18, end[2] 17
- **end**: the end is 24 s (16 s by its words) (42 words); the limit is 10 s, about 26 words: the one trap to remember (R8)
- **scene s02**: an estimate that must be exactly right ("close": 0) is a guess at a plain fact: a fact cannot be reasoned out by guessing (R7). Use the figure or the question's words *(advice, not a gate)*

### C8 · exam answer

- **end**: the end card must show the complete model answer in points: set "end": {"answer": true} (R10; schema.md). Note: the player does not draw it yet (schema.md, "Proposed for the player") *(advice, not a gate)*

## c12-bio-inheritance-01

biology · 4 marks · voice 298 s now, limit 210 s · 6 asks, allowed 3 to 4 · first ask at 31 s, limit 20 s · longest talk 66 s, limit 45 s · 39 of 39 clips timed from the recording, the rest from their words

### C6 · length budget

- **lesson**: the main path is 298 s (226 s by its words) of voice for 4 marks; the limit is 210 s (R6). Cut about 88 s
- **lesson**: 6 asks for 4 marks; the table allows 3 or 4 (R6): s02 lightning, s04 mcq, s05 pick, s06 sort, s07 tiles, s08 mcq
- **scene s02**: the first ask comes after 31 s (26 s by its words) of Sir talking; the limit is 20 s (R7). Shorten the intro and the scenes before it, or move an ask forward

### C11 · engagement gate

- **s08_ok → end**: Sir talks for 66 s (44 s by its words) without an ask; the limit is 45 s (R7)
- **praise**: the line after a right answer is one word of praise and the reason, at most 15 words / 6 s (R8). Too long (6): s02_ok 20 words, 10.1 s; s04_ok 34 words, 15.2 s; s05_ok 29 words, 13.7 s; s06_ok 29 words, 16.4 s; s07_ok 33 words, 20.1 s; s08_ok 32 words, 18.5 s. Move the working it writes into the next scene
- **nudges**: a wrong-answer nudge is at most 18 words / 7 s (R8). Too long (8): s04_w0 20 words, 9.5 s; s04_w2 22 words, 10.7 s; s05_w0 29 words, 10.9 s; s05_w2 24 words, 10.4 s; s05_w3 27 words, 12.0 s; s06_w3 17 words, 9.9 s; s08_w1 19 words, 7.6 s; s08_w3 22 words, 7.6 s
- **sentences**: a spoken sentence has at most 16 words (R8). Too long (13), as clip[sentence] words: s01[0] 27, s02_ok[1] 19, s04_ok[1] 18, s05[1] 18, s05_w0[0] 17, s05_ok[1] 19, s05_w2[0] 18, s05_w3[0] 19, s06_w3[0] 17, s08[0] 18, s08b[0] 20, p_c[0] 18, end[2] 22
- **end**: the end is 28 s (19 s by its words) (50 words); the limit is 10 s, about 26 words: the one trap to remember (R8)
- **asks**: 3 of 6 asks are choose-one (s02 lightning, s04 mcq, s08 mcq); at most 2 may be (one in three, R7; an ask marked "paper": true, the MCQ printed in the paper, is not counted). Make the student build, order, mark, tap or fill instead

### C8 · exam answer

- **part (a)**: part (a) does not end with its exam answer: the ask in s04 comes after the last marked line (scene s03). The marked answer line is the last thing written (R10)
- **end**: the end card must show the complete model answer in points: set "end": {"answer": true} (R10; schema.md). Note: the player does not draw it yet (schema.md, "Proposed for the player") *(advice, not a gate)*

## c12-bio-molecular-basis-01

biology · 1 marks · voice 115 s now, limit 75 s · 3 asks, allowed 1 to 2 · first ask at 26 s, limit 20 s · longest talk 45 s, limit 45 s · 24 of 24 clips timed from the recording, the rest from their words

### C6 · length budget

- **lesson**: the main path is 115 s (93 s by its words) of voice for 1 mark; the limit is 75 s (R6). Cut about 40 s
- **lesson**: 3 asks for 1 mark; the table allows 1 or 2 (R6): s02 catch, s04 tiles, s05 mcq
- **scene s02**: the first ask comes after 26 s (22 s by its words) of Sir talking; the limit is 20 s (R7). Shorten the intro and the scenes before it, or move an ask forward

### C11 · engagement gate

- **praise**: the line after a right answer is one word of praise and the reason, at most 15 words / 6 s (R8). Too long (2): s04_ok 20 words, 8.3 s; s05_ok 18 words, 8.2 s. Move the working it writes into the next scene
- **nudges**: a wrong-answer nudge is at most 18 words / 7 s (R8). Too long (2): s04_w0 22 words, 9.9 s; s04_w2 26 words, 10.2 s
- **sentences**: a spoken sentence has at most 16 words (R8). Too long (2), as clip[sentence] words: s01[0] 23, s04_ok[1] 18
- **end**: the end is 13 s (10 s by its words) (25 words); the limit is 10 s, about 26 words: the one trap to remember (R8)

### C3 · option letters

- **the question**: the question is an MCQ in the paper (4 options, A to D), and it is answered on an option card (s05): one of those cards must show the paper's own options, same letters, same order, marked "paper": true (R3)

### C8 · exam answer

- **end**: the end card must show the complete model answer in points: set "end": {"answer": true} (R10; schema.md). Note: the player does not draw it yet (schema.md, "Proposed for the player") *(advice, not a gate)*

## c12-bst-nature-of-mgmt-01

business-studies · 1 marks · declares rules 2 · voice 58 s now, limit 75 s · 2 asks, allowed 1 to 2 · first ask at 20 s, limit 20 s · longest talk 24 s, limit 45 s · 0 of 16 clips timed from the recording, the rest from their words

No findings.

## c12-bst-nature-of-mgmt-02

business-studies · 3 marks · voice 188 s now, limit 150 s · 4 asks, allowed 2 to 3 · first ask at 61 s, limit 20 s · longest talk 61 s, limit 45 s · 24 of 24 clips timed from the recording, the rest from their words

### C6 · length budget

- **lesson**: the main path is 188 s (186 s by its words) of voice for 3 marks; the limit is 150 s (R6). Cut about 39 s
- **lesson**: 4 asks for 3 marks; the table allows 2 or 3 (R6): s03 mcq, s04 two, s05 tiles, s06 mcq
- **scene s03**: the first ask comes after 61 s (54 s by its words) of Sir talking; the limit is 20 s (R7). Shorten the intro and the scenes before it, or move an ask forward

### C11 · engagement gate

- **intro → s03**: Sir talks for 61 s (54 s by its words) without an ask; the limit is 45 s (R7)
- **praise**: the line after a right answer is one word of praise and the reason, at most 15 words / 6 s (R8). Too long (4): s03_ok 25 words, 9.0 s; s04_ok 48 words, 18.4 s; s05_ok 39 words, 14.2 s; s06_ok 19 words, 7.0 s. Move the working it writes into the next scene
- **nudges**: a wrong-answer nudge is at most 18 words / 7 s (R8). Too long (7): s03_w0 28 words, 8.8 s; s03_w2 25 words, 8.5 s; s04_w0 22 words, 7.5 s; s05_w0 32 words, 11.0 s; s05_w1 25 words, 11.0 s; s06_w1 31 words, 10.8 s; s06_w2 23 words, 8.9 s
- **sentences**: a spoken sentence has at most 16 words (R8). Too long (13), as clip[sentence] words: s01[3] 20, s02[1] 22, s03_ok[1] 23, s04[0] 25, s04_w0[0] 22, s04_ok[0] 17, s04_ok[1] 31, s04_w2[0] 17, s05_w0[0] 21, s05_ok[2] 19, s07[1] 19, s07[2] 21, end[1] 19
- **end**: the end is 13 s (12 s by its words) (32 words); the limit is 10 s, about 26 words: the one trap to remember (R8)
- **asks**: 3 of 4 asks are choose-one (s03 mcq, s04 two, s06 mcq); at most 2 may be (one in three, R7; an ask marked "paper": true, the MCQ printed in the paper, is not counted). Make the student build, order, mark, tap or fill instead

### C8 · exam answer

- **end**: the end card must show the complete model answer in points: set "end": {"answer": true} (R10; schema.md). Note: the player does not draw it yet (schema.md, "Proposed for the player") *(advice, not a gate)*

## c12-bst-nature-of-mgmt-03

business-studies · 6 marks · voice 314 s now, limit 300 s · 7 asks, allowed 4 to 5 · first ask at 32 s, limit 20 s · longest talk 61 s, limit 45 s · 35 of 35 clips timed from the recording, the rest from their words

### C6 · length budget

- **lesson**: the main path is 314 s (303 s by its words) of voice for 6 marks; the limit is 300 s (R6). Cut about 14 s
- **lesson**: 7 asks for 6 marks; the table allows 4 or 5 (R6): s02 lightning, s04 mcq, s06 order, s07 mcq, s08 pick, s09 mcq, s11 mcq
- **scene s02**: the first ask comes after 32 s (35 s by its words) of Sir talking; the limit is 20 s (R7). Shorten the intro and the scenes before it, or move an ask forward

### C11 · engagement gate

- **s09_ok → s11**: Sir talks for 61 s (55 s by its words) without an ask; the limit is 45 s (R7)
- **s11_ok → end**: Sir talks for 49 s (51 s by its words) without an ask; the limit is 45 s (R7)
- **praise**: the line after a right answer is one word of praise and the reason, at most 15 words / 6 s (R8). Too long (7): s02_ok 18 words, 6.4 s; s04_ok 27 words, 11.3 s; s06_ok 38 words, 21.8 s; s07_ok 38 words, 13.9 s; s08_ok 34 words, 17.4 s; s09_ok 37 words, 17.9 s; s11_ok 46 words, 17.8 s. Move the working it writes into the next scene
- **nudges**: a wrong-answer nudge is at most 18 words / 7 s (R8). Too long (9): s04_w0 30 words, 10.6 s; s04_w2 27 words, 10.1 s; s07_w0 22 words, 7.3 s; s07_w1 22 words, 8.8 s; s08_w0 25 words, 7.2 s; s08_w1 24 words, 8.5 s; s09_w1 30 words, 9.6 s; s09_w2 25 words, 7.5 s; s11_w2 24 words, 8.2 s
- **sentences**: a spoken sentence has at most 16 words (R8). Too long (12), as clip[sentence] words: intro[1] 18, s01[1] 25, s02_ok[0] 18, s06_ok[2] 21, s08[2] 18, s09_ok[3] 17, s09_w1[0] 20, s11[0] 17, s11_ok[2] 20, end[1] 17, end[2] 30, end[3] 18
- **end**: the end is 31 s (33 s by its words) (87 words); the limit is 10 s, about 26 words: the one trap to remember (R8)
- **asks**: 5 of 7 asks are choose-one (s02 lightning, s04 mcq, s07 mcq, s09 mcq, s11 mcq); at most 3 may be (one in three, R7; an ask marked "paper": true, the MCQ printed in the paper, is not counted). Make the student build, order, mark, tap or fill instead

### C8 · exam answer

- **end**: the end card must show the complete model answer in points: set "end": {"answer": true} (R10; schema.md). Note: the player does not draw it yet (schema.md, "Proposed for the player") *(advice, not a gate)*

## c12-chem-carbonyl-01

chemistry · 3 marks · voice 268 s now, limit 150 s · 4 asks, allowed 2 to 3 · first ask at 78 s, limit 20 s · longest talk 78 s, limit 45 s · 27 of 27 clips timed from the recording, the rest from their words

### C6 · length budget

- **lesson**: the main path is 268 s (210 s by its words) of voice for 3 marks; the limit is 150 s (R6). Cut about 119 s
- **lesson**: 4 asks for 3 marks; the table allows 2 or 3 (R6): s02a two, s03 mcq, s05 order, s06 tiles
- **scene s02a**: the first ask comes after 78 s (63 s by its words) of Sir talking; the limit is 20 s (R7). Shorten the intro and the scenes before it, or move an ask forward

### C11 · engagement gate

- **intro → s02a**: Sir talks for 78 s (63 s by its words) without an ask; the limit is 45 s (R7)
- **s03_ok → s05**: Sir talks for 57 s (42 s by its words) without an ask; the limit is 45 s (R7)
- **s06_ok → end**: Sir talks for 57 s (43 s by its words) without an ask; the limit is 45 s (R7)
- **praise**: the line after a right answer is one word of praise and the reason, at most 15 words / 6 s (R8). Too long (4): s02a_ok 41 words, 17.2 s; s03_ok 29 words, 13.9 s; s05_ok 30 words, 15.1 s; s06_ok 27 words, 14.5 s. Move the working it writes into the next scene
- **nudges**: a wrong-answer nudge is at most 18 words / 7 s (R8). Too long (8): s02a_w1 27 words, 10.4 s; s02a_w2 21 words, 8.1 s; s03_w0 19 words, 10.3 s; s03_w1 34 words, 15.4 s; s05_w1 19 words, 8.2 s; s05_w2 20 words, 6.8 s; s06_w0 22 words, 8.9 s; s06_w2 20 words, 8.0 s
- **sentences**: a spoken sentence has at most 16 words (R8). Too long (14), as clip[sentence] words: s01[0] 17, s01a[1] 20, s02[0] 18, s02[2] 17, s02a_ok[1] 22, s02a_w1[0] 18, s03[1] 23, s03_w1[0] 18, s03_ok[1] 25, s04[1] 18, s05_w1[0] 19, s05_w2[0] 20, s06[0] 18, s07[1] 18
- **end**: the end is 21 s (16 s by its words) (42 words); the limit is 10 s, about 26 words: the one trap to remember (R8)

### C8 · exam answer

- **the lesson**: 16 lines on the copy for 3 marks: an exam answer is about two lines a mark (R10) *(advice, not a gate)*
- **end**: the end card must show the complete model answer in points: set "end": {"answer": true} (R10; schema.md). Note: the player does not draw it yet (schema.md, "Proposed for the player") *(advice, not a gate)*

## c12-chem-d-block-01

chemistry · 1 marks · voice 115 s now, limit 75 s · 3 asks, allowed 1 to 2 · first ask at 28 s, limit 20 s · longest talk 42 s, limit 45 s · 22 of 22 clips timed from the recording, the rest from their words

### C6 · length budget

- **lesson**: the main path is 115 s (92 s by its words) of voice for 1 mark; the limit is 75 s (R6). Cut about 40 s
- **lesson**: 3 asks for 1 mark; the table allows 1 or 2 (R6): s02 mcq, s03 tiles, s04 sort
- **scene s02**: the first ask comes after 28 s (23 s by its words) of Sir talking; the limit is 20 s (R7). Shorten the intro and the scenes before it, or move an ask forward

### C11 · engagement gate

- **praise**: the line after a right answer is one word of praise and the reason, at most 15 words / 6 s (R8). Too long (2): s03_ok 18 words, 7.9 s; s04_ok 17 words, 7.7 s. Move the working it writes into the next scene
- **nudges**: a wrong-answer nudge is at most 18 words / 7 s (R8). Too long (3): s02_w2 21 words, 9.1 s; s04_w1 22 words, 10.2 s; s04_w3 20 words, 6.9 s
- **sentences**: a spoken sentence has at most 16 words (R8). Too long (7), as clip[sentence] words: s02_w2[0] 21, s02_hint[0] 17, s03_w1[0] 18, s04[3] 20, s04_ok[0] 17, s04_w1[0] 22, s04_w3[0] 20
- **end**: the end is 17 s (12 s by its words) (30 words); the limit is 10 s, about 26 words: the one trap to remember (R8)

### C3 · option letters

- **the question**: the question is an MCQ in the paper (4 options, A to D), and it is answered on an option card (s02): one of those cards must show the paper's own options, same letters, same order, marked "paper": true (R3)

### C8 · exam answer

- **end**: the end card must show the complete model answer in points: set "end": {"answer": true} (R10; schema.md). Note: the player does not draw it yet (schema.md, "Proposed for the player") *(advice, not a gate)*

## c12-chem-solutions-01

chemistry · 5 marks · voice 349 s now, limit 240 s · 6 asks, allowed 4 to 4 · first ask at 37 s, limit 20 s · longest talk 75 s, limit 45 s · 38 of 38 clips timed from the recording, the rest from their words

### C6 · length budget

- **lesson**: the main path is 349 s (292 s by its words) of voice for 5 marks; the limit is 240 s (R6). Cut about 110 s
- **lesson**: 6 asks for 5 marks; the table allows 4 (R6): s01b examine, s03 mcq, s05 tiles, s07 estimate, s08 catch, s10 mcq
- **scene s01b**: the first ask comes after 37 s (33 s by its words) of Sir talking; the limit is 20 s (R7). Shorten the intro and the scenes before it, or move an ask forward

### C11 · engagement gate

- **s03_ok → s05**: Sir talks for 58 s (52 s by its words) without an ask; the limit is 45 s (R7)
- **s05_ok → s07**: Sir talks for 75 s (54 s by its words) without an ask; the limit is 45 s (R7)
- **s08_ok → s10**: Sir talks for 51 s (42 s by its words) without an ask; the limit is 45 s (R7)
- **s10_ok → end**: Sir talks for 50 s (41 s by its words) without an ask; the limit is 45 s (R7)
- **praise**: the line after a right answer is one word of praise and the reason, at most 15 words / 6 s (R8). Too long (6): s01b_ok 16 words, 6.0 s; s03_ok 36 words, 16.1 s; s05_ok 18 words, 9.3 s; s07_ok 39 words, 14.9 s; s08_ok 14 words, 8.1 s; s10_ok 31 words, 14.2 s. Move the working it writes into the next scene
- **nudges**: a wrong-answer nudge is at most 18 words / 7 s (R8). Too long (9): s01b_w2 11 words, 7.8 s; s03_w0 32 words, 14.1 s; s03_w2 40 words, 14.3 s; s03_w3 19 words, 7.7 s; s05_w1 16 words, 12.5 s; s05_w3 21 words, 9.9 s; s07_far 65 words, 28.0 s; s10_w1 19 words, 7.1 s; s10_w2 20 words, 7.1 s
- **sentences**: a spoken sentence has at most 16 words (R8). Too long (21), as clip[sentence] words: intro[0] 17, s02[1] 20, s03[1] 17, s03_w0[0] 22, s03_w2[0] 20, s03_w2[1] 20, s03b[0] 23, s04[0] 21, s05[0] 21, s06[0] 18, s06[2] 18, s06[3] 19, s06[4] 20, s07[0] 18, s07_ok[0] 17, s07_ok[1] 22, s07_far[1] 38, s07_far[2] 20, s08[1] 18, end[1] 18, end[2] 34
- **end**: the end is 35 s (29 s by its words) (76 words); the limit is 10 s, about 26 words: the one trap to remember (R8)

### C7 · spoken steps

- **scene s04**: Sir works with 273 aloud, but it is not written on the board in this scene ("In the Given, always write T in kelvin: 25 plus 273, that is 298 K."). Write each calculation as a line or a side working (R9)
- **scene s07**: Sir works with 4.8 aloud, but it is not written on the board in this scene ("Very good, the guess is in the right range: 2 × 10^{−4} × 24 is about 4.8."). Write each calculation as a line or a side working (R9)
- **scene s08**: Sir works with 273 aloud, but it is not written on the board in this scene ("K_f is given as 5.12, and 0.512 is a difference, so we do not add 273 to it; this is where"). Write each calculation as a line or a side working (R9)

### C8 · exam answer

- **end**: the end card must show the complete model answer in points: set "end": {"answer": true} (R10; schema.md). Note: the player does not draw it yet (schema.md, "Proposed for the player") *(advice, not a gate)*

## c12-eco-national-income-01

economics · 1 marks · declares rules 2 · voice 48 s now, limit 75 s · 2 asks, allowed 1 to 2 · first ask at 19 s, limit 20 s · longest talk 19 s, limit 45 s · 0 of 15 clips timed from the recording, the rest from their words

No findings.

## c12-eco-national-income-02

economics · 4 marks · voice 249 s now, limit 210 s · 5 asks, allowed 3 to 4 · first ask at 36 s, limit 20 s · longest talk 71 s, limit 45 s · 35 of 35 clips timed from the recording, the rest from their words

### C6 · length budget

- **lesson**: the main path is 249 s (236 s by its words) of voice for 4 marks; the limit is 210 s (R6). Cut about 40 s
- **lesson**: 5 asks for 4 marks; the table allows 3 or 4 (R6): s02 examine, s03 sort, s06 mcq, s07 tiles, s08 mcq
- **scene s02**: the first ask comes after 36 s (35 s by its words) of Sir talking; the limit is 20 s (R7). Shorten the intro and the scenes before it, or move an ask forward

### C11 · engagement gate

- **s03_ok → s06**: Sir talks for 71 s (64 s by its words) without an ask; the limit is 45 s (R7)
- **praise**: the line after a right answer is one word of praise and the reason, at most 15 words / 6 s (R8). Too long (5): s02_ok 41 words, 14.0 s; s03_ok 28 words, 10.1 s; s06_ok 54 words, 21.6 s; s07_ok 45 words, 22.6 s; s08_ok 31 words, 11.8 s. Move the working it writes into the next scene
- **nudges**: a wrong-answer nudge is at most 18 words / 7 s (R8). Too long (3): s06_w0 23 words, 8.5 s; s07_w0 20 words, 7.8 s; s08_w2 22 words, 8.1 s
- **sentences**: a spoken sentence has at most 16 words (R8). Too long (13), as clip[sentence] words: intro[0] 23, s01[0] 23, s03[2] 18, s04[1] 17, s05[2] 20, s06_ok[1] 22, s06_ok[2] 19, s07_ok[1] 21, s07_ok[2] 19, s08[1] 18, s08_ok[1] 17, s08_hint[0] 18, end[3] 21
- **end**: the end is 28 s (24 s by its words) (62 words); the limit is 10 s, about 26 words: the one trap to remember (R8)

### C8 · exam answer

- **end**: the end card must show the complete model answer in points: set "end": {"answer": true} (R10; schema.md). Note: the player does not draw it yet (schema.md, "Proposed for the player") *(advice, not a gate)*

## c12-eco-national-income-03

economics · 6 marks · voice 333 s now, limit 300 s · 7 asks, allowed 4 to 5 · first ask at 83 s, limit 20 s · longest talk 83 s, limit 45 s · 38 of 38 clips timed from the recording, the rest from their words

### C6 · length budget

- **lesson**: the main path is 333 s (322 s by its words) of voice for 6 marks; the limit is 300 s (R6). Cut about 34 s
- **lesson**: 7 asks for 6 marks; the table allows 4 or 5 (R6): s03 mcq, s04 tiles, s05 catch, s06 two, s07 tiles, s08 mcq, s09 lightning
- **scene s03**: the first ask comes after 83 s (76 s by its words) of Sir talking; the limit is 20 s (R7). Shorten the intro and the scenes before it, or move an ask forward

### C11 · engagement gate

- **intro → s03**: Sir talks for 83 s (76 s by its words) without an ask; the limit is 45 s (R7)
- **s09_ok → end**: Sir talks for 66 s (60 s by its words) without an ask; the limit is 45 s (R7)
- **praise**: the line after a right answer is one word of praise and the reason, at most 15 words / 6 s (R8). Too long (7): s03_ok 40 words, 14.8 s; s04_ok 47 words, 16.5 s; s05_ok 24 words, 9.7 s; s06_ok 40 words, 16.3 s; s07_ok 40 words, 14.4 s; s08_ok 30 words, 12.5 s; s09_ok 42 words, 19.0 s. Move the working it writes into the next scene
- **nudges**: a wrong-answer nudge is at most 18 words / 7 s (R8). Too long (12): s03_w0 32 words, 9.8 s; s03_w2 32 words, 11.9 s; s04_w0 25 words, 9.4 s; s04_w1 35 words, 10.0 s; s05_w1 25 words, 7.8 s; s05_w2 25 words, 10.1 s; s06_w0 29 words, 9.9 s; s06_w1 30 words, 11.4 s; s07_w1 21 words, 7.8 s; s07_w2 20 words, 9.1 s; s08_w0 26 words, 9.4 s; s08_w2 23 words, 7.6 s
- **sentences**: a spoken sentence has at most 16 words (R8). Too long (33), as clip[sentence] words: intro[0] 18, s01[0] 21, s01[1] 20, s01[3] 25, s03[1] 20, s03[2] 19, s03_w0[1] 19, s03_ok[1] 23, s03_w2[0] 20, s04[0] 20, s04_w1[1] 21, s04_ok[3] 21, s05[2] 18, s05_ok[1] 21, s06[0] 18, s06_w1[1] 17, s06_ok[1] 18, s06_ok[2] 17, s06_hint[0] 20, s07_ok[1] 20, s07_ok[2] 17, s07_hint[0] 19, s08[0] 17, s08[1] 17, s08[2] 17, s08_w0[1] 17, s09[0] 17, s09_ok[1] 17, s09_ok[2] 24, end[0] 19, end[1] 19, end[2] 18, end[4] 20
- **end**: the end is 47 s (43 s by its words) (113 words); the limit is 10 s, about 26 words: the one trap to remember (R8)
- **asks**: 4 of 7 asks are choose-one (s03 mcq, s06 two, s08 mcq, s09 lightning); at most 3 may be (one in three, R7; an ask marked "paper": true, the MCQ printed in the paper, is not counted). Make the student build, order, mark, tap or fill instead

### C8 · exam answer

- **end**: the end card must show the complete model answer in points: set "end": {"answer": true} (R10; schema.md). Note: the player does not draw it yet (schema.md, "Proposed for the player") *(advice, not a gate)*

## c12-geo-human-settlements-01

geography · 3 marks · voice 223 s now, limit 150 s · 5 asks, allowed 2 to 3 · first ask at 40 s, limit 20 s · longest talk 46 s, limit 45 s · 31 of 31 clips timed from the recording, the rest from their words

### C6 · length budget

- **lesson**: the main path is 223 s (195 s by its words) of voice for 3 marks; the limit is 150 s (R6). Cut about 74 s
- **lesson**: 5 asks for 3 marks; the table allows 2 or 3 (R6): s02 lightning, s03 pick, s04 tiles, s05 catch, s07 mcq
- **scene s02**: the first ask comes after 40 s (39 s by its words) of Sir talking; the limit is 20 s (R7). Shorten the intro and the scenes before it, or move an ask forward

### C11 · engagement gate

- **praise**: the line after a right answer is one word of praise and the reason, at most 15 words / 6 s (R8). Too long (5): s02_ok 23 words, 9.2 s; s03_ok 19 words, 10.7 s; s04_ok 39 words, 20.7 s; s05_ok 28 words, 17.9 s; s07_ok 43 words, 21.7 s. Move the working it writes into the next scene
- **nudges**: a wrong-answer nudge is at most 18 words / 7 s (R8). Too long (11): s03_w0 24 words, 8.6 s; s03_w1 27 words, 9.4 s; s03_w3 20 words, 8.0 s; s04_w0 22 words, 10.6 s; s04_w2 20 words, 8.3 s; s04_w3 23 words, 10.7 s; s05_w0 25 words, 7.1 s; s05_w1 18 words, 8.2 s; s07_w0 22 words, 7.4 s; s07_w1 29 words, 13.7 s; s07_w3 20 words, 7.2 s
- **sentences**: a spoken sentence has at most 16 words (R8). Too long (20), as clip[sentence] words: intro[0] 17, s01[0] 18, s01[1] 19, s01[2] 20, s02_ok[1] 21, s03[0] 24, s03[1] 17, s03_w1[1] 19, s03_ok[1] 17, s04_ok[2] 20, s05[1] 22, s05[2] 17, s05_ok[1] 19, s06[0] 21, s07[0] 20, s07_w1[0] 20, s07_ok[2] 19, end[1] 17, end[2] 20, end[3] 22
- **end**: the end is 24 s (27 s by its words) (69 words); the limit is 10 s, about 26 words: the one trap to remember (R8)

### C8 · exam answer

- **end**: the end card must show the complete model answer in points: set "end": {"answer": true} (R10; schema.md). Note: the player does not draw it yet (schema.md, "Proposed for the player") *(advice, not a gate)*

## c12-geo-primary-activities-01

geography · 5 marks · voice 319 s now, limit 240 s · 7 asks, allowed 4 to 4 · first ask at 43 s, limit 20 s · longest talk 75 s, limit 45 s · 40 of 40 clips timed from the recording, the rest from their words

### C6 · length budget

- **lesson**: the main path is 319 s (312 s by its words) of voice for 5 marks; the limit is 240 s (R6). Cut about 79 s
- **lesson**: 7 asks for 5 marks; the table allows 4 (R6): s02 examine, s03 mcq, s04 mcq, s06 sort, s07 cell, s08 mcq, s09 tiles
- **scene s02**: the first ask comes after 43 s (42 s by its words) of Sir talking; the limit is 20 s (R7). Shorten the intro and the scenes before it, or move an ask forward

### C11 · engagement gate

- **s04_ok → s06**: Sir talks for 75 s without an ask; the limit is 45 s (R7)
- **praise**: the line after a right answer is one word of praise and the reason, at most 15 words / 6 s (R8). Too long (6): s02_ok 49 words, 19.3 s; s03_ok 39 words, 16.8 s; s04_ok 46 words, 16.1 s; s06_ok 54 words, 23.3 s; s07_ok 32 words, 11.3 s; s09_ok 35 words, 13.9 s. Move the working it writes into the next scene
- **nudges**: a wrong-answer nudge is at most 18 words / 7 s (R8). Too long (9): s02_w0 23 words, 7.6 s; s02_w1 23 words, 8.4 s; s03_w0 23 words, 9.9 s; s04_w0 22 words, 8.0 s; s06_w1 21 words, 7.4 s; s07_w0 20 words, 6.9 s; s08_w1 19 words, 8.4 s; s09_w0 22 words, 7.4 s; s09_w2 20 words, 8.4 s
- **sentences**: a spoken sentence has at most 16 words (R8). Too long (16), as clip[sentence] words: s01[0] 28, s02_ok[1] 21, s02_ok[2] 20, s03_ok[2] 17, s04[1] 17, s04_ok[2] 17, s05[2] 18, s05b[1] 21, s05b[2] 21, s06[0] 17, s06[1] 19, s06_ok[1] 27, s06_ok[2] 19, s08[2] 19, s08b[0] 19, s09_ok[2] 17
- **end**: the end is 20 s (19 s by its words) (49 words); the limit is 10 s, about 26 words: the one trap to remember (R8)

### C8 · exam answer

- **the lesson**: the lesson does not end with its exam answer: the ask in s09 comes after the last marked line (scene s08b). The marked answer line is the last thing written (R10)
- **end**: the end card must show the complete model answer in points: set "end": {"answer": true} (R10; schema.md). Note: the player does not draw it yet (schema.md, "Proposed for the player") *(advice, not a gate)*

## c12-geo-world-population-01

geography · 1 marks · declares rules 2 · voice 63 s now, limit 75 s · 2 asks, allowed 1 to 2 · first ask at 13 s, limit 20 s · longest talk 32 s, limit 45 s · 0 of 16 clips timed from the recording, the rest from their words

No findings.

## c12-hist-colonialism-countryside-01

history · 4 marks · voice 217 s now, limit 210 s · 6 asks, allowed 3 to 4 · first ask at 40 s, limit 20 s · longest talk 48 s, limit 45 s · 40 of 40 clips timed from the recording, the rest from their words

### C6 · length budget

- **lesson**: the main path is 217 s (215 s by its words) of voice for 4 marks; the limit is 210 s (R6). Cut about 7 s
- **lesson**: 6 asks for 4 marks; the table allows 3 or 4 (R6): s01b pick, s02 mcq, s03 catch, s04 mcq, s05 examine, s06 mcq
- **scene s01b**: the first ask comes after 40 s (38 s by its words) of Sir talking; the limit is 20 s (R7). Shorten the intro and the scenes before it, or move an ask forward

### C11 · engagement gate

- **praise**: the line after a right answer is one word of praise and the reason, at most 15 words / 6 s (R8). Too long (6): s01b_ok 20 words, 7.8 s; s02_ok 30 words, 11.4 s; s03_ok 18 words, 7.7 s; s04_ok 44 words, 19.1 s; s05_ok 25 words, 10.4 s; s06_ok 35 words, 12.9 s. Move the working it writes into the next scene
- **nudges**: a wrong-answer nudge is at most 18 words / 7 s (R8). Too long (10): s01b_w0 21 words, 7.7 s; s02_w0 28 words, 10.9 s; s02_w2 19 words, 7.3 s; s03_w0 24 words, 8.1 s; s03_w3 27 words, 8.5 s; s04_w0 20 words, 6.2 s; s04_w2 21 words, 8.4 s; s04_w3 32 words, 12.3 s; s06_w2 19 words, 8.3 s; s06_w3 23 words, 9.9 s
- **sentences**: a spoken sentence has at most 16 words (R8). Too long (17), as clip[sentence] words: s01[0] 22, s01[1] 21, s01b_ok[1] 17, s02_w0[1] 17, s02_ok[1] 22, s03[1] 21, s04[1] 17, s04_w3[1] 19, s05[1] 20, s05_ok[1] 23, s05b[1] 23, s06[0] 18, s06[1] 20, s06_ok[1] 19, s06_hint[0] 21, p_5.3[0] 17, end[0] 18
- **end**: the end is 17 s (21 s by its words) (54 words); the limit is 10 s, about 26 words: the one trap to remember (R8)
- **asks**: 3 of 6 asks are choose-one (s02 mcq, s04 mcq, s06 mcq); at most 2 may be (one in three, R7; an ask marked "paper": true, the MCQ printed in the paper, is not counted). Make the student build, order, mark, tap or fill instead

### C8 · exam answer

- **end**: the end card must show the complete model answer in points: set "end": {"answer": true} (R10; schema.md). Note: the player does not draw it yet (schema.md, "Proposed for the player") *(advice, not a gate)*

## c12-hist-kinship-caste-class-01

history · 8 marks · voice 448 s now, limit 360 s · 7 asks, allowed 5 to 5 · first ask at 38 s, limit 20 s · longest talk 89 s, limit 45 s · 41 of 41 clips timed from the recording, the rest from their words

### C6 · length budget

- **lesson**: the main path is 448 s (421 s by its words) of voice for 8 marks; the limit is 360 s (R6). Cut about 89 s
- **lesson**: 7 asks for 8 marks; the table allows 5 (R6): s01a two, s01b catch, s03 sort, s05 mcq, s06 pick, s09 mcq, s11 mcq
- **scene s01a**: the first ask comes after 38 s (34 s by its words) of Sir talking; the limit is 20 s (R7). Shorten the intro and the scenes before it, or move an ask forward

### C11 · engagement gate

- **s01b_ok → s03**: Sir talks for 84 s (80 s by its words) without an ask; the limit is 45 s (R7)
- **s03_ok → s05**: Sir talks for 76 s (75 s by its words) without an ask; the limit is 45 s (R7)
- **s06_ok → s09**: Sir talks for 89 s (83 s by its words) without an ask; the limit is 45 s (R7)
- **s09_ok → s11**: Sir talks for 56 s (50 s by its words) without an ask; the limit is 45 s (R7)
- **s11_ok → end**: Sir talks for 48 s (47 s by its words) without an ask; the limit is 45 s (R7)
- **praise**: the line after a right answer is one word of praise and the reason, at most 15 words / 6 s (R8). Too long (7): s01a_ok 21 words, 9.0 s; s01b_ok 29 words, 11.7 s; s03_ok 28 words, 9.9 s; s05_ok 57 words, 29.9 s; s06_ok 21 words, 7.4 s; s09_ok 42 words, 16.6 s; s11_ok 48 words, 20.9 s. Move the working it writes into the next scene
- **nudges**: a wrong-answer nudge is at most 18 words / 7 s (R8). Too long (12): s01a_w0 26 words, 11.9 s; s01a_w1 21 words, 8.3 s; s01b_w0 22 words, 7.3 s; s01b_w2 21 words, 7.0 s; s03_w3 20 words, 7.6 s; s05_w0 27 words, 9.6 s; s05_w2 31 words, 11.6 s; s06_w0 25 words, 7.5 s; s09_w1 26 words, 10.2 s; s09_w2 24 words, 8.0 s; s11_w0 24 words, 9.9 s; s11_w2 22 words, 8.0 s
- **sentences**: a spoken sentence has at most 16 words (R8). Too long (28), as clip[sentence] words: s01[0] 18, s01[1] 17, s01[2] 20, s01b[1] 19, s02[2] 24, s02b[0] 22, s02b[1] 20, s03[0] 26, s04[2] 20, s04b[2] 18, s04b[3] 19, s04b[4] 18, s05_w0[0] 20, s05_ok[1] 22, s05_ok[2] 21, s05_w2[0] 21, s06[0] 17, s07[0] 17, s07[1] 20, s07[2] 17, s08[0] 20, s09_ok[1] 21, s09_w1[0] 17, s10[0] 19, s11[1] 17, s11_ok[1] 20, end[2] 23, end[3] 26
- **end**: the end is 27 s (28 s by its words) (74 words); the limit is 10 s, about 26 words: the one trap to remember (R8)
- **asks**: 4 of 7 asks are choose-one (s01a two, s05 mcq, s09 mcq, s11 mcq); at most 3 may be (one in three, R7; an ask marked "paper": true, the MCQ printed in the paper, is not counted). Make the student build, order, mark, tap or fill instead

### C8 · exam answer

- **end**: the end card must show the complete model answer in points: set "end": {"answer": true} (R10; schema.md). Note: the player does not draw it yet (schema.md, "Proposed for the player") *(advice, not a gate)*

## c12-hist-peasants-zamindars-01

history · 1 marks · declares rules 2 · voice 48 s now, limit 75 s · 2 asks, allowed 1 to 2 · first ask at 18 s, limit 20 s · longest talk 19 s, limit 45 s · 0 of 15 clips timed from the recording, the rest from their words

No findings.

## c12-math-determinants-01

maths · 4 marks · voice 304 s now, limit 210 s · 5 asks, allowed 3 to 4 · first ask at 31 s, limit 20 s · longest talk 116 s, limit 45 s · 32 of 32 clips timed from the recording, the rest from their words

### C6 · length budget

- **lesson**: the main path is 304 s (272 s by its words) of voice for 4 marks; the limit is 210 s (R6). Cut about 94 s
- **lesson**: 5 asks for 4 marks; the table allows 3 or 4 (R6): s02 estimate, s03 mcq, s07 mcq, s09 pick, s10 mcq
- **scene s02**: the first ask comes after 31 s (32 s by its words) of Sir talking; the limit is 20 s (R7). Shorten the intro and the scenes before it, or move an ask forward

### C11 · engagement gate

- **s03_ok → s07**: Sir talks for 116 s (97 s by its words) without an ask; the limit is 45 s (R7)
- **s07_ok → s09**: Sir talks for 55 s (46 s by its words) without an ask; the limit is 45 s (R7)
- **praise**: the line after a right answer is one word of praise and the reason, at most 15 words / 6 s (R8). Too long (5): s02_ok 35 words, 12.9 s; s03_ok 25 words, 10.7 s; s07_ok 25 words, 8.8 s; s09_ok 43 words, 19.4 s; s10_ok 26 words, 13.4 s. Move the working it writes into the next scene
- **nudges**: a wrong-answer nudge is at most 18 words / 7 s (R8). Too long (9): s02_far 41 words, 13.4 s; s03_w0 31 words, 11.6 s; s03_w2 29 words, 9.8 s; s07_w1 19 words, 8.7 s; s07_w2 20 words, 7.0 s; s09_w0 27 words, 11.0 s; s09_w1 22 words, 8.7 s; s10_w1 28 words, 10.4 s; s10_w2 25 words, 9.9 s
- **sentences**: a spoken sentence has at most 16 words (R8). Too long (22), as clip[sentence] words: s01[2] 23, s02[0] 17, s02_ok[1] 20, s02_far[0] 21, s02_far[1] 20, s03[0] 17, s03[1] 22, s03_w0[1] 18, s03_ok[1] 22, s04[0] 25, s04[2] 18, s05[1] 18, s06[2] 23, s07_ok[1] 20, s09[2] 20, s09_ok[1] 17, s10[0] 18, s10_hint[0] 24, p_iiia[0] 17, end[0] 17, end[1] 17, end[3] 21
- **end**: the end is 25 s (65 words); the limit is 10 s, about 26 words: the one trap to remember (R8)
- **asks**: 3 of 5 asks are choose-one (s03 mcq, s07 mcq, s10 mcq); at most 2 may be (one in three, R7; an ask marked "paper": true, the MCQ printed in the paper, is not counted). Make the student build, order, mark, tap or fill instead

### C8 · exam answer

- **part (i)**: 8 lines on the copy for 1 mark: an exam answer is about two lines a mark (R10) *(advice, not a gate)*
- **end**: the end card must show the complete model answer in points: set "end": {"answer": true} (R10; schema.md). Note: the player does not draw it yet (schema.md, "Proposed for the player") *(advice, not a gate)*

## c12-math-integrals-01

maths · 1 marks · declares rules 2 · voice 73 s now, limit 75 s · 2 asks, allowed 1 to 2 · first ask at 17 s, limit 20 s · longest talk 30 s, limit 45 s · 0 of 17 clips timed from the recording, the rest from their words

### C8 · exam answer

- **the lesson**: 22 lines on the copy for 1 mark: an exam answer is about two lines a mark (R10) *(advice, not a gate)*

## c12-math-vectors-01

maths · 2 marks · voice 160 s now, limit 120 s · 3 asks, allowed 2 to 2 · first ask at 34 s, limit 20 s · longest talk 46 s, limit 45 s · 24 of 24 clips timed from the recording, the rest from their words

### C6 · length budget

- **lesson**: the main path is 160 s (136 s by its words) of voice for 2 marks; the limit is 120 s (R6). Cut about 40 s
- **lesson**: 3 asks for 2 marks; the table allows 2 (R6): s02 mcq, s04 examine, s07 mcq
- **scene s02**: the first ask comes after 34 s (28 s by its words) of Sir talking; the limit is 20 s (R7). Shorten the intro and the scenes before it, or move an ask forward

### C11 · engagement gate

- **praise**: the line after a right answer is one word of praise and the reason, at most 15 words / 6 s (R8). Too long (3): s02_ok 38 words, 16.4 s; s04_ok 20 words, 10.7 s; s07_ok 20 words, 10.0 s. Move the working it writes into the next scene
- **nudges**: a wrong-answer nudge is at most 18 words / 7 s (R8). Too long (2): s04_w0 22 words, 8.6 s; s04_w2 19 words, 6.5 s
- **sentences**: a spoken sentence has at most 16 words (R8). Too long (9), as clip[sentence] words: intro[1] 17, s02[0] 18, s02_ok[1] 18, s02_ok[2] 17, s04_ok[1] 17, s04_w0[0] 22, s04_w2[0] 19, s05[1] 22, s06[1] 18
- **end**: the end is 23 s (20 s by its words) (53 words); the limit is 10 s, about 26 words: the one trap to remember (R8)
- **asks**: 2 of 3 asks are choose-one (s02 mcq, s07 mcq); at most 1 may be (one in three, R7; an ask marked "paper": true, the MCQ printed in the paper, is not counted). Make the student build, order, mark, tap or fill instead

### C7 · spoken steps

- **scene s06**: Sir works with 8, 10 aloud, but they are not written on the board in this scene ("Add column by column: in i cap, 8 plus 1 is 9."). Write each calculation as a line or a side working (R9)

### C8 · exam answer

- **end**: the end card must show the complete model answer in points: set "end": {"answer": true} (R10; schema.md). Note: the player does not draw it yet (schema.md, "Proposed for the player") *(advice, not a gate)*

## c10-electricity-parallel-01

physics · 3 marks · voice 299 s now, limit 150 s · 6 asks, allowed 2 to 3 · first ask at 62 s, limit 20 s · longest talk 62 s, limit 45 s · 20 of 30 clips timed from the recording, the rest from their words

### C6 · length budget

- **lesson**: the main path is 299 s (278 s by its words) of voice for 3 marks; the limit is 150 s (R6). Cut about 149 s
- **lesson**: 6 asks for 3 marks; the table allows 2 or 3 (R6): s04 pick, s06 tiles, s07 two, s08 mcq, s09 circuit, s10 order
- **scene s04**: the first ask comes after 62 s (56 s by its words) of Sir talking; the limit is 20 s (R7). Shorten the intro and the scenes before it, or move an ask forward

### C11 · engagement gate

- **intro → s04**: Sir talks for 62 s (56 s by its words) without an ask; the limit is 45 s (R7)
- **s09_ok → s10**: Sir talks for 46 s (47 s by its words) without an ask; the limit is 45 s (R7)
- **s10_ok → end**: Sir talks for 47 s by its words without an ask; the limit is 45 s (R7)
- **praise**: the line after a right answer is one word of praise and the reason, at most 15 words / 6 s (R8). Too long (6): s04_ok 27 words; s06_ok 25 words, 12.7 s; s07_ok 62 words; s08_ok 25 words, 12.4 s; s09_ok 65 words; s10_ok 52 words. Move the working it writes into the next scene
- **nudges**: a wrong-answer nudge is at most 18 words / 7 s (R8). Too long (9): s04_w1 23 words, 10.0 s; s04_w2 18 words, 8.7 s; s06_w1 21 words, 11.2 s; s06_w2 19 words, 10.4 s; s07_w0 26 words, 12.8 s; s07_w1 34 words; s08_w0 24 words; s08_w1 22 words; s10_w2 27 words
- **sentences**: a spoken sentence has at most 16 words (R8). Too long (16), as clip[sentence] words: intro[1] 19, s03[1] 20, s06_ok[1] 24, s07_w1[0] 18, s07_ok[1] 19, s07_ok[3] 21, s08[1] 19, s08_ok[2] 17, s09[1] 19, s09_ok[1] 21, s09_ok[2] 20, s10[2] 17, s10_ok[1] 19, s10_ok[2] 21, s10_w1[0] 17, s10_w3[0] 17
- **end**: the end is 27 s by its words (70 words); the limit is 10 s, about 26 words: the one trap to remember (R8)

### C8 · exam answer

- **the lesson**: 24 lines on the copy for 3 marks: an exam answer is about two lines a mark (R10) *(advice, not a gate)*
- **end**: the end card must show the complete model answer in points: set "end": {"answer": true} (R10; schema.md). Note: the player does not draw it yet (schema.md, "Proposed for the player") *(advice, not a gate)*

## c12-phy-dual-nature-01

physics · 4 marks · voice 263 s now, limit 210 s · 6 asks, allowed 3 to 4 · first ask at 30 s, limit 20 s · longest talk 49 s, limit 45 s · 35 of 35 clips timed from the recording, the rest from their words

### C6 · length budget

- **lesson**: the main path is 263 s (239 s by its words) of voice for 4 marks; the limit is 210 s (R6). Cut about 54 s
- **lesson**: 6 asks for 4 marks; the table allows 3 or 4 (R6): s02 pick, s04 examine, s05 mcq, s06 pick, s07 tiles, s08 mcq
- **scene s02**: the first ask comes after 30 s (27 s by its words) of Sir talking; the limit is 20 s (R7). Shorten the intro and the scenes before it, or move an ask forward

### C11 · engagement gate

- **praise**: the line after a right answer is one word of praise and the reason, at most 15 words / 6 s (R8). Too long (6): s02_ok 21 words, 8.1 s; s04_ok 64 words, 27.2 s; s05_ok 29 words, 11.1 s; s06_ok 34 words, 13.1 s; s07_ok 47 words, 21.3 s; s08_ok 47 words, 20.1 s. Move the working it writes into the next scene
- **nudges**: a wrong-answer nudge is at most 18 words / 7 s (R8). Too long (10): s02_w1 23 words, 8.5 s; s04_w0 19 words, 7.6 s; s05_w0 25 words, 10.6 s; s05_w1 26 words, 10.1 s; s06_w1 26 words, 12.1 s; s06_w2 25 words, 10.7 s; s07_w0 20 words, 8.7 s; s07_w2 25 words, 9.7 s; s08_w1 26 words, 14.2 s; s08_w2 29 words, 13.3 s
- **sentences**: a spoken sentence has at most 16 words (R8). Too long (19), as clip[sentence] words: s01[0] 19, s04_ok[0] 17, s04_ok[1] 27, s04_ok[2] 20, s04_hint[0] 19, s04_w0[0] 19, s04_w2[0] 17, s05[0] 17, s05[1] 17, s06[0] 23, s06[1] 17, s06_ok[1] 19, s07[1] 25, s07_ok[0] 18, s08_ok[0] 19, s08_ok[1] 19, s08_w1[1] 18, end[1] 18, end[2] 18
- **end**: the end is 26 s (22 s by its words) (58 words); the limit is 10 s, about 26 words: the one trap to remember (R8)

### C3 · option letters

- **s08_ok[1]**: Sir says option D (the paper's letter: "electrons are emitted only if the light "), but the card in this scene letters its own options: it has no option D. Show the paper's own options on the card ("paper": true) (R3)
- **s08_ok[2]**: Sir says option C (the paper's letter: "no electrons are emitted"), but the card in this scene letters its own options: its option C is "Electrons come out if it is bright". Show the paper's own options on the card ("paper": true) (R3)
- **(ii)**: (ii) is an MCQ in the paper (4 options, A to D), and it is answered on an option card (s05): one of those cards must show the paper's own options, same letters, same order, marked "paper": true (R3)
- **(iv)**: (iv) is an MCQ in the paper (4 options, A to D), and it is answered on an option card (s08): one of those cards must show the paper's own options, same letters, same order, marked "paper": true (R3)

### C7 · spoken steps

- **scene s04**: Sir works with 15 aloud, but it is not written on the board in this scene ("The power comes to plus 15, so nu naught is about 5.2 × 10^14 hertz: option B."). Write each calculation as a line or a side working (R9)

### C8 · exam answer

- **part (i)**: 7 lines on the copy for 1 mark: an exam answer is about two lines a mark (R10) *(advice, not a gate)*
- **end**: the end card must show the complete model answer in points: set "end": {"answer": true} (R10; schema.md). Note: the player does not draw it yet (schema.md, "Proposed for the player") *(advice, not a gate)*

## c12-phy-electric-charges-01

physics · 1 marks · declares rules 2 · voice 63 s now, limit 75 s · 2 asks, allowed 1 to 2 · first ask at 14 s, limit 20 s · longest talk 25 s, limit 45 s · 0 of 17 clips timed from the recording, the rest from their words

No findings.

## c12-phy-moving-charges-01

physics · 5 marks · voice 375 s now, limit 240 s · 6 asks, allowed 4 to 4 · first ask at 40 s, limit 20 s · longest talk 90 s, limit 45 s · 32 of 32 clips timed from the recording, the rest from their words

### C6 · length budget

- **lesson**: the main path is 375 s (337 s by its words) of voice for 5 marks; the limit is 240 s (R6). Cut about 135 s
- **lesson**: 6 asks for 5 marks; the table allows 4 (R6): s02 two, s05 pick, s06 mcq, s07 lightning, s09 tiles, s12 tiles
- **scene s02**: the first ask comes after 40 s (34 s by its words) of Sir talking; the limit is 20 s (R7). Shorten the intro and the scenes before it, or move an ask forward

### C11 · engagement gate

- **s02_ok → s05**: Sir talks for 90 s (80 s by its words) without an ask; the limit is 45 s (R7)
- **s09_ok → s12**: Sir talks for 83 s (74 s by its words) without an ask; the limit is 45 s (R7)
- **s12_ok → end**: Sir talks for 58 s (43 s by its words) without an ask; the limit is 45 s (R7)
- **praise**: the line after a right answer is one word of praise and the reason, at most 15 words / 6 s (R8). Too long (6): s02_ok 20 words, 9.4 s; s05_ok 39 words, 17.8 s; s06_ok 38 words, 14.7 s; s07_ok 27 words, 10.9 s; s09_ok 34 words, 13.2 s; s12_ok 35 words, 18.5 s. Move the working it writes into the next scene
- **nudges**: a wrong-answer nudge is at most 18 words / 7 s (R8). Too long (9): s02_w0 24 words, 8.2 s; s02_w2 19 words, 6.2 s; s05_w0 27 words, 11.3 s; s05_w2 23 words, 8.9 s; s06_w1 36 words, 11.1 s; s06_w2 23 words, 7.8 s; s09_w1 24 words, 10.3 s; s12_w0 24 words, 10.2 s; s12_w2 21 words, 9.5 s
- **sentences**: a spoken sentence has at most 16 words (R8). Too long (27), as clip[sentence] words: s01[0] 20, s02[0] 24, s03[0] 17, s03[2] 23, s04[0] 30, s04[1] 26, s04[2] 19, s05[1] 19, s05[2] 20, s05_ok[2] 21, s05_hint[0] 19, s06[0] 20, s06[2] 20, s06_ok[1] 26, s06_w1[0] 20, s07_ok[1] 26, s08[0] 17, s08[1] 24, s09[1] 17, s09[2] 17, s09_ok[1] 17, s10[0] 19, s11[1] 21, s11[2] 32, s12_ok[1] 20, end[0] 17, end[3] 24
- **end**: the end is 31 s (26 s by its words) (68 words); the limit is 10 s, about 26 words: the one trap to remember (R8)
- **asks**: 3 of 6 asks are choose-one (s02 two, s06 mcq, s07 lightning); at most 2 may be (one in three, R7; an ask marked "paper": true, the MCQ printed in the paper, is not counted). Make the student build, order, mark, tap or fill instead

### C7 · spoken steps

- **scene s10**: Sir works with 200, 0.2, 1000, 12.56 aloud, but they are not written on the board in this scene ("200 over 0.2 is 1000, so B₀ = 4π × 10⁻⁴ tesla."). Write each calculation as a line or a side working (R9)

### C8 · exam answer

- **the lesson**: 30 lines on the copy for 5 marks: an exam answer is about two lines a mark (R10) *(advice, not a gate)*
- **end**: the end card must show the complete model answer in points: set "end": {"answer": true} (R10; schema.md). Note: the player does not draw it yet (schema.md, "Proposed for the player") *(advice, not a gate)*

## c12-prism-min-deviation-01

physics · 2 marks · voice 252 s now, limit 120 s · 4 asks, allowed 2 to 2 · first ask at 92 s, limit 20 s · longest talk 92 s, limit 45 s · 23 of 23 clips timed from the recording, the rest from their words

### C6 · length budget

- **lesson**: the main path is 252 s (214 s by its words) of voice for 2 marks; the limit is 120 s (R6). Cut about 132 s
- **lesson**: 4 asks for 2 marks; the table allows 2 (R6): s04 sort, s05 mcq, s06 tiles, s07 aim
- **scene s04**: the first ask comes after 92 s (84 s by its words) of Sir talking; the limit is 20 s (R7). Shorten the intro and the scenes before it, or move an ask forward

### C11 · engagement gate

- **intro → s04**: Sir talks for 92 s (84 s by its words) without an ask; the limit is 45 s (R7)
- **s07_ok → end**: Sir talks for 60 s (48 s by its words) without an ask; the limit is 45 s (R7)
- **praise**: the line after a right answer is one word of praise and the reason, at most 15 words / 6 s (R8). Too long (4): s04_ok 26 words, 12.4 s; s05_ok 18 words, 11.2 s; s06_ok 16 words, 8.4 s; s07_ok 38 words, 19.0 s. Move the working it writes into the next scene
- **nudges**: a wrong-answer nudge is at most 18 words / 7 s (R8). Too long (3): s04_w3 24 words, 9.8 s; s05_w0 19 words, 9.3 s; s05_w2 25 words, 10.8 s
- **sentences**: a spoken sentence has at most 16 words (R8). Too long (15), as clip[sentence] words: s01[2] 18, s03[1] 20, s03[3] 23, s04[2] 19, s04_hint[0] 17, s04_w3[0] 17, s05[0] 20, s05[1] 19, s05[2] 25, s05_ok[1] 17, s07[2] 18, s07[3] 18, s07_ok[1] 26, s07_hint[0] 17, end[2] 20
- **end**: the end is 22 s (19 s by its words) (49 words); the limit is 10 s, about 26 words: the one trap to remember (R8)

### C8 · exam answer

- **the lesson**: 21 lines on the copy for 2 marks: an exam answer is about two lines a mark (R10) *(advice, not a gate)*
- **end**: the end card must show the complete model answer in points: set "end": {"answer": true} (R10; schema.md). Note: the player does not draw it yet (schema.md, "Proposed for the player") *(advice, not a gate)*

## c12-pol-bipolarity-01

political-science · 1 marks · declares rules 2 · voice 51 s now, limit 75 s · 2 asks, allowed 1 to 2 · first ask at 18 s, limit 20 s · longest talk 22 s, limit 45 s · 0 of 15 clips timed from the recording, the rest from their words

### C8 · exam answer

- **the lesson**: 11 lines on the copy for 1 mark: an exam answer is about two lines a mark (R10) *(advice, not a gate)*

## c12-pol-bipolarity-02

political-science · 2 marks · voice 178 s now, limit 120 s · 4 asks, allowed 2 to 2 · first ask at 48 s, limit 20 s · longest talk 48 s, limit 45 s · 22 of 22 clips timed from the recording, the rest from their words

### C6 · length budget

- **lesson**: the main path is 178 s (157 s by its words) of voice for 2 marks; the limit is 120 s (R6). Cut about 59 s
- **lesson**: 4 asks for 2 marks; the table allows 2 (R6): s02 two, s04 mcq, s05 tiles, s06 lightning
- **scene s02**: the first ask comes after 48 s (44 s by its words) of Sir talking; the limit is 20 s (R7). Shorten the intro and the scenes before it, or move an ask forward

### C11 · engagement gate

- **praise**: the line after a right answer is one word of praise and the reason, at most 15 words / 6 s (R8). Too long (3): s02_ok 26 words, 11.6 s; s04_ok 21 words, 9.1 s; s05_ok 26 words, 10.6 s. Move the working it writes into the next scene
- **nudges**: a wrong-answer nudge is at most 18 words / 7 s (R8). Too long (6): s02_w0 26 words, 10.4 s; s02_w2 21 words, 8.7 s; s04_w0 30 words, 10.7 s; s04_w1 23 words, 10.9 s; s05_w0 28 words, 9.1 s; s05_w2 25 words, 10.9 s
- **sentences**: a spoken sentence has at most 16 words (R8). Too long (6), as clip[sentence] words: s01[0] 19, s01[1] 21, s04_w0[0] 18, s05[0] 18, s05_hint[0] 20, end[3] 20
- **end**: the end is 22 s (20 s by its words) (53 words); the limit is 10 s, about 26 words: the one trap to remember (R8)
- **asks**: 3 of 4 asks are choose-one (s02 two, s04 mcq, s06 lightning); at most 2 may be (one in three, R7; an ask marked "paper": true, the MCQ printed in the paper, is not counted). Make the student build, order, mark, tap or fill instead

### C8 · exam answer

- **end**: the end card must show the complete model answer in points: set "end": {"answer": true} (R10; schema.md). Note: the player does not draw it yet (schema.md, "Proposed for the player") *(advice, not a gate)*

## c12-pol-bipolarity-03

political-science · 6 marks · voice 361 s now, limit 300 s · 8 asks, allowed 4 to 5 · first ask at 34 s, limit 20 s · longest talk 62 s, limit 45 s · 42 of 42 clips timed from the recording, the rest from their words

### C6 · length budget

- **lesson**: the main path is 361 s (331 s by its words) of voice for 6 marks; the limit is 300 s (R6). Cut about 62 s
- **lesson**: 8 asks for 6 marks; the table allows 4 or 5 (R6): s02 mcq, s03 catch, s05 pick, s06 examine, s07 tiles, s08 mcq, s09 sort, s10 tiles
- **scene s02**: the first ask comes after 34 s (33 s by its words) of Sir talking; the limit is 20 s (R7). Shorten the intro and the scenes before it, or move an ask forward

### C11 · engagement gate

- **s03_ok → s05**: Sir talks for 62 s (57 s by its words) without an ask; the limit is 45 s (R7)
- **s06_ok → s07**: Sir talks for 47 s (49 s by its words) without an ask; the limit is 45 s (R7)
- **s10_ok → end**: Sir talks for 62 s (49 s by its words) without an ask; the limit is 45 s (R7)
- **praise**: the line after a right answer is one word of praise and the reason, at most 15 words / 6 s (R8). Too long (8): s02_ok 17 words, 5.1 s; s03_ok 62 words, 24.3 s; s05_ok 29 words, 11.8 s; s06_ok 77 words, 30.6 s; s07_ok 26 words, 11.5 s; s08_ok 46 words, 22.9 s; s09_ok 48 words, 21.8 s; s10_ok 50 words, 23.8 s. Move the working it writes into the next scene
- **nudges**: a wrong-answer nudge is at most 18 words / 7 s (R8). Too long (12): s02_w0 22 words, 7.2 s; s03_w1 24 words, 9.2 s; s03_w2 19 words, 8.2 s; s03_w3 22 words, 7.5 s; s05_w0 22 words, 7.7 s; s05_w1 24 words, 9.3 s; s06_w2 19 words, 6.4 s; s07_w1 23 words, 7.8 s; s07_w2 26 words, 9.5 s; s08_w0 22 words, 8.6 s; s08_w2 20 words, 7.0 s; s10_w2 19 words, 7.7 s
- **sentences**: a spoken sentence has at most 16 words (R8). Too long (22), as clip[sentence] words: intro[1] 19, s01[2] 21, s03_ok[1] 18, s03_ok[2] 20, s03_ok[3] 21, s04[1] 20, s05[0] 17, s06[1] 17, s06_ok[1] 18, s06_ok[2] 19, s06_ok[3] 20, s06_ok[4] 17, s07[1] 21, s07_w2[0] 17, s09[0] 18, s09[1] 17, s09_ok[1] 17, s09_ok[2] 30, s10_ok[1] 19, s10_ok[2] 18, end[2] 20, end[4] 19
- **end**: the end is 38 s (30 s by its words) (77 words); the limit is 10 s, about 26 words: the one trap to remember (R8)

### C8 · exam answer

- **end**: the end card must show the complete model answer in points: set "end": {"answer": true} (R10; schema.md). Note: the player does not draw it yet (schema.md, "Proposed for the player") *(advice, not a gate)*
