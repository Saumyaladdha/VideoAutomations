# Final review: round 2

Lesson: `c12-geo-human-settlements-01` (Geography, Class 12, Ch 10 Human Settlements, bank Q4, source-based, 3 marks, format `case`). I did not write or fix this lesson.

Read: `pipeline/steps/step09_review/README.md`, the `examiner`, `content-reviewer` and `screen-reviewer` agent files, `subjects/geography/guide.md` (sections 2, 3, 7), `question.json`, `lesson.json`, `script.md`, `review/round-1-*.md`, `review.md`, `pipeline/KNOWN-ISSUES.md`.

## 1. Round-1 fixes: did they land?

| Round-1 item | Landed? | Evidence |
|---|---|---|
| Examiner advisory, s03 say[0] (towns against people, not share against count) | Yes | "Ab yaad rakho: level ek share hai, count nahi; 1911 me share gira tha, par Rohan logon ki ginti ki baat kar raha hai." |
| Content 1: s04 option B nudge names the mistake | Yes | hi/dev/en: "Jo fall dikha wo level ke column ka hai, 1911 me 10.84 se 10.29, aur 1901 ka dash to koi figure hi nahi hai." + "Decennial growth ka column 1911 se neeche padho, phir socho." |
| Content 2 / Screen 2: s04 say[2] no longer says option C's reason | Yes | "...aur reason ke liye socho, ye growth kahan se aayi: purane towns se, naye towns se, ya dono se?"; the reason now comes only in the right-answer praise and the `ok:2.35` board line. The built `index.html` has the new line and no "NCERT ka reason yaad karo". |
| Content 3: "difference" for "farq", "total" for "kul" | Yes | No "farq"/"kul" left in `hi`; `dev` updated (डिफ़रेंस, टोटल). s02 praise, End tip and s02 option D nudge checked. |
| Content 4: s04 options shortened | Yes | A/B/C/D as suggested; each wraps to two lines at 360 and 390. C still carries trend + reason. |
| Screen 1: ask card hides the marked rows (s04 at 390/360, s02 at 360) | Refused for the lesson, good reason | It is `ensure()` in the shared player, which a lesson may not edit; the `question` block has no table-only option. Lesson fallback applied: the s04 prompt names the column ("Decennial growth, 1911 to 1951: which answer earns the mark?"). Logged in `pipeline/KNOWN-ISSUES.md` line 17 [player]. |
| Screen 3: "Earlier boards" pill over text at 360 | Logged [player] | KNOWN-ISSUES line 18. |
| Screen 4: end card before the `remember` tips | Logged [player], check in video | KNOWN-ISSUES line 19; still seen in 390 `29_2-0-end`/`30_end`, 360 `39`/`40`, 1280 `26_end`. |

## 2. Checks rerun by me

- `validate.py`: PASS, 0 errors, 0 warnings, pattern T A:mcq A:catch A:mcq, about 5.1 min of speech, 22 clips.
- `compare.py`: PASS, 2 peers, 0 errors, 0 warnings.
- Test runs: `index.html` 18:17; sheets 390x844 18:18, 360x640-wrong 18:20, 1280x720 18:22, all newer, so no rebuild needed. All three `report.json`: finished, no errors, no overflow, no hidden items, no size changes, every ask found (the 360 run taps a wrong option first in each ask).
- Contact sheets looked at: 390x844 sheet0 to 2, 360x640-wrong sheet0 to 3, 1280x720 sheet0 to 2.
  - The 5-column table is readable at 360 and 390. Headings hyphenate, no figure wraps, the title shows.
  - The written copy (4.1; 4.2 in three lines; 4.3 in two) wraps cleanly, with ticks and marks at the right. Nothing is cut off and there is no Devanagari on screen.
  - No answer is on the board before its ask. The 4.1 line, the 4.2 verdict and the 4.3 lines appear only after the right tap; `p11` is underlined only on the answer.
  - The new s04 options wrap to two lines and their letters line up.
  - Wrong-tap states (360) show red cross plus nudge, and the right option is not marked.
  - Still present, [player] only (logged): at the s04 ask the card covers rows 1921 to 1951 at 390 (`25_2-0-ask`) and the whole table body at 360 (`32_2-0-ask`, `33`–`36`). The same happens at the s02 ask at 360 (`12_0-1-ask`). The student sees the column with 0.35 and 41.42 underlined on the screen just before (390 `24`, 360 `30`/`31`), the prompt names the column, and the s02 options carry their own figures. This is not a broken lesson screen, and the lesson cannot fix it.
  - 1280x720 shows the usual centred phone column, the same as in every lesson.

## 3. The copy against the teachers' model answer

| Model answer line (mark) | On the copy | Note |
|---|---|---|
| 4.1 The level of urbanisation increased by 6.45 percentage points (from 10.84 per cent to 17.29 per cent). (1) | s02 `ok:1.9`, mark 1 | word for word |
| 4.2 No, he is not correct. | s03 `ok:1.1` | word for word |
| The urban population increased slightly from 25,851.9 thousand in 1901 to 25,941.6 thousand in 1911, a growth of 0.35 per cent. (1) | s03 `ok:1.7` + `ok:2.75`, mark on the last line | word for word, split after "1901" |
| 4.3 The decennial growth increased continuously from 0.35 per cent in 1911 to 41.42 per cent in 1951. | s04 `ok:1.6` | word for word |
| Enlargement of urban centres and emergence of new towns played a significant role in this growth. (1) | s04 `ok:2.35`, mark 1 | word for word |

- Order is as in the bank, and the marks add to 1 + 1 + 1 = 3.
- Nothing on the copy goes beyond the question.
- Format follows guide 7.6, 7.7 and 7.11: "per cent" in words, "percentage points" for the difference, Indian commas with the decimal and "thousand" after the figures, sub-part labels.

Numbers recomputed (Python):
- 17.29 − 10.84 = 6.45.
- The distractors are worked correctly: 41.42 − 0.35 = 41.07, 17.29 − 10.29 = 7.00, 62,443.7 − 25,851.9 = 36,591.8.
- 1,827 − 1,815 = 12 ("barah kam").
- Growth recomputed from the population column = 0.35, 8.27, 19.12, 31.97, 41.42. This matches the printed column and rises every decade, so "increased continuously" is true.
- 10.84 → 10.29 (the level dips in 1911, as the s04 option B nudge and the s02 option C nudge say).
- Towns 1,815 → 2,843 (s04 praise and option D).

Asks:
- s02: the right option (B, 6.45) is right, and each wrong option is a real column or year mistake.
- s03: the right answer is the 25,941.6 cell. The distractors are 1,815 (the towns half, already checked) and 10.29 (the share).
- s04: the right answer is C, trend plus reason. A has the trend only. B ("first fell") is false. D gives the towns column's trend.
- Nothing asked is already on the board.

## Remaining problems

None that needs a fix.

Advisory only (no change required): in s03 say[0], "par Rohan logon ki ginti ki baat kar raha hai" already names the people column before the catch, which makes the ask easier. Rohan's own words ("urban population") say the same, and the student still has to find the 1911 cell, so this gives nothing away. The writer may soften it to "...par Rohan ka second half kis cheez ki baat karta hai, dekho" if s03 is ever touched.

Final verdict: PASS (0 fixes). The three [player] items stay in `pipeline/KNOWN-ISSUES.md`. Check the end-card timing in the video review.
