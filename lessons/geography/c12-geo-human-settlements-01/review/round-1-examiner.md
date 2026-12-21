# Examiner review: round 1

Lesson: `c12-geo-human-settlements-01` (Geography, Class 12, Ch 10 Human Settlements, bank Q4, source-based, 3 marks, format `case`).
Read: question.json, lesson.json, script.md, subjects/geography/guide.md sections 2, 3 and 7, pipeline/rules/formats.md, the bank page text `data/sme-cbq/pages/geography/ch10-text.txt` lines 53 to 85.

## The question against the bank

Question text, table title, all 30 cells and the three sub-parts in `question.json` and `lesson.json` match the bank word for word and digit for digit. The only difference in `lesson.json` is soft hyphens in three column headings (`Popu­lation`, `Thou­sands`, `Decen­nial`), which are invisible line-break hints for the 360 px screen and do not change the words. The table title shows on the card (the runtime now renders `question.table.title`) and Sir also says it in s01.

## The copy as the board shows it at the end

| # | Scene | Block | Line | Mark |
|---|---|---|---|---|
| 1 | s02 | write wrap | 4.1 The level of urbanisation increased by 6.45 percentage points (from 10.84 per cent to 17.29 per cent). | 1 |
| 2 | s03 | write wrap | 4.2 No, he is not correct. | |
| 3 | s03 | write wrap indent | The urban population increased slightly from 25,851.9 thousand in 1901 | |
| 4 | s03 | write wrap indent | to 25,941.6 thousand in 1911, a growth of 0.35 per cent. | 1 |
| 5 | s04 | write wrap | 4.3 The decennial growth increased continuously from 0.35 per cent in 1911 to 41.42 per cent in 1951. | |
| 6 | s04 | write wrap indent | Enlargement of urban centres and emergence of new towns played a significant role in this growth. | 1 |

Total on the copy: 3 marks. Lesson parts 4.1, 4.2, 4.3 carry 1 mark each. Paper value: 3. They add up.

## Model answer line → on the copy? → note

| Model answer line (mark) | On the copy? | Note |
|---|---|---|
| 4.1 The level of urbanisation increased by 6.45 percentage points (from 10.84 per cent to 17.29 per cent). (1) | Yes, row 1 | Word for word; mark on the line |
| 4.2 No, he is not correct. | Yes, row 2 | Word for word; the verdict opens the sub-part as the guide's Ch 10 Q4 pattern shows |
| The urban population increased slightly from 25,851.9 thousand in 1901 to 25,941.6 thousand in 1911, a growth of 0.35 per cent. (1) | Yes, rows 3 and 4 | Word for word, split at the same place as guide section 2; mark on the last line |
| 4.3 The decennial growth increased continuously from 0.35 per cent in 1911 to 41.42 per cent in 1951. | Yes, row 5 | Word for word |
| Enlargement of urban centres and emergence of new towns played a significant role in this growth. (1) | Yes, row 6 | Word for word; mark on the reason line, so trend + reason earn the one mark together |

Order: same as the bank. Nothing on the copy that the question did not ask (Sir's spoken towns figure 1,815 to 2,843 in s04 stays off the copy). No working line for 4.1, as the guide says the bank writes none.

## Format against the guide

- Sub-part labels 4.1, 4.2, 4.3 open their lines (guide 7.11): yes.
- "per cent" in words, never `%` on the copy; `%` only in the printed table headings: yes. No "percent" as one word anywhere in lesson.json or script.md.
- Difference of two percentages written as "percentage points" (guide 7.6): yes.
- Indian commas with the decimal kept, unit "thousand" after the figures (guide 7.7): `25,851.9 thousand`, `25,941.6 thousand`: yes.
- Years without commas: yes. British spelling "urbanisation": yes. No "etc.": yes.
- One or two sentences per sub-part, 1 mark each, no introduction or conclusion: yes.

## Numbers recomputed (Python)

- 17.29 − 10.84 = 6.45 (copy and correct option of s02).
- Wrong options of s02: 41.42 − 0.35 = 41.07; 17.29 − 10.29 = 7.00; 62,443.7 − 25,851.9 = 36,591.8. All three sums are correctly worked, so each option is wrong only for the reason Sir gives (wrong column or wrong year), not by bad arithmetic.
- (25,941.6 / 25,851.9 − 1) × 100 = 0.35; the table's growth column also checks: 8.27, 19.12, 31.97, 41.42 recompute from the population column exactly.
- Decennial growth 0.35 < 8.27 < 19.12 < 31.97 < 41.42: "increased continuously" is true.
- Towns 1,827 → 1,815 = 12 fewer (hook and s03 say "twelve fewer"): correct. Towns 1,815 → 2,843 in s04's praise: cells as printed.

Facts: "level of urbanisation = percentage of urban population to total population" (s02) and "enlargement of urban centres and emergence of new towns" (s04) are NCERT's own words (India: People and Economy, Human Settlements, Table 2.1 paragraph). No fact beyond NCERT or the table.

## The asks

- s02 (mcq, compute): right option 17.29 − 10.84 = 6.45 is right. Each wrong option is a real mistake (growth column; the 1911 dip figure; the count column). Before the ask the board holds only the question and marks on "level of urbanisation" and "percentage points"; the answer line appears at `ok:1.9`. Nothing given away.
- s03 (catch, trap-word): right cell 25,941.6 (p11) is right. 1,815 (towns column, the half already checked) and 10.29 (the share, which did dip in 1911 and is the real trap for a student who agrees with Rohan) are real mistakes. The verdict line and p11's underline come only after the answer (`ok:1.1`, `ans`).
- s04 (mcq, compare-answers): right option has trend + reason. Trend-only (loses the mark: two things asked), "fell then rose" (false: the column never falls) and the towns-column answer (trend of the wrong column) are real mistakes. The reason is taught by Sir in say[2] before the ask but is not on the board; that is teaching, not giving away the board.

## Problems

None that cost a mark, break the marks or carry a wrong number or fact.

Advisory, not required (for the content reviewer's judgement):
- s03 say[0]: "the level is a share, not a count of people, and Rohan's claim trips on exactly this difference." Rohan's claim actually trips on towns against people; the share is only the tempting cell (10.29). If the writer touches s03, a closer line would be: "Yaad rakho, level ek share hai, count nahi: 1911 me share gira tha, par Rohan logon ki ginti ki baat kar raha hai." Optional.

Examiner verdict: PASS

Fixes: none.
