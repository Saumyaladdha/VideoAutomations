# Content review: round 1

Lesson: `c12-geo-human-settlements-01` (Geography, Class 12, Ch 10 Human Settlements, teachers' bank Q4, source-based, 3 marks, format `case`, pattern `graph-or-data-interpretation`).

Read: `pipeline/rules/review-checklist.md`, `lesson-rules.md`, `exam-first.md`; `subjects/geography/guide.md` (sections 1 to 7); `question.json`; `lesson.json`; `script.md`; `analysis.md`; `plan.md`; `validate.json`; `compare.json`; the three `test/*/report.json` and the 390x844 and 360x640 contact sheets; the other two Geography lessons' `lesson.json`. This is round 1, so there are no earlier fixes to check.

## 1. Re-solving the question (Python)

| Check | Value | On the lesson |
|---|---|---|
| 4.1 level of urbanisation, 1951 minus 1901 | 17.29 − 10.84 = **6.45** percentage points | ✓ board line, option B, praise |
| Distractor: growth column | 41.42 − 0.35 = 41.07 | ✓ option A |
| Distractor: starts at 1911 dip | 17.29 − 10.29 = 7.00 | ✓ option C |
| Distractor: count of people | 62,443.7 − 25,851.9 = 36,591.8 | ✓ option D |
| Towns 1901 to 1911 | 1,827 − 1,815 = 12 fewer | ✓ hook ("twelve fewer towns"), s03 voice |
| Urban population 1901 to 1911 | 25,851.9 → 25,941.6 thousand, growth (25,941.6 / 25,851.9 − 1) × 100 = **0.35 per cent** | ✓ board, praise |
| Decennial growth from the population column | 0.35, 8.27, 19.12, 31.97, 41.42: equals the printed column; strictly rising every decade | ✓ "increased continuously" |
| Towns 1911 to 1951 | 1,815 → 2,843 | ✓ s04 praise |
| Level dips in 1911 | 10.84 → 10.29 | ✓ s02 option C nudge, s03 option 10.29 nudge |

All 30 table cells, the title and the three sub-parts match `question.json`. The six copy lines are the teachers' model answer word for word, marks 1 + 1 + 1 on the last line of each sub-part, as in guide section 2 (Ch 10 Q4). NCERT's definition used in s02 ("percentage of urban population to total population") and the reason in 4.3 are NCERT's own; no fact added.

## 2. Checklist

### Blocking: correctness (the "physics" block, read for Geography)

- ✓ Final answers correct and identical to the model answer (6.45 percentage points; No, 25,851.9 → 25,941.6 thousand, 0.35 per cent; increased continuously 0.35 → 41.42 per cent + enlargement of urban centres and emergence of new towns).
- ✓ Every number and unit on the board and in the voice is right; "per cent" in words, "percentage points" for the difference, "thousand" after the figures, Indian commas kept (guide 7.6, 7.7). No `%` on the copy, no "percent".
- ✗ **Each wrong option is a real mistake and its feedback names that mistake.** s04 option B ("It first fell, then rose, as new towns came up") is a real mistake (plan: the 1901 dash or the 10.29 dip in the level column read as a fall), but its nudge only restates what the option says and tells the student to look again ("Ye answer kehta hai ki growth pehle giri. Column ko 1911 se neeche decade by decade padho..."). It never names where the "fall" came from. All other wrong options (s02 A, C, D; s03 1,815 and 10.29; s04 A and D) name their mistake correctly and none gives the answer. → Fix 1.
- n/a Figures (no figure; the table is the question's own).
- ✓ Every part (4.1, 4.2, 4.3) is covered and on the copy with its label.

### Blocking: the student's experience

- ✓ No ask has its answer on the board before it is asked (4.1 line written at `ok`; `p11` underlined at `ans`; the 4.3 lines at `ok`). The `g11` / `g51` underlines before ask 3 show the end points, not the trend.
- ✓ Sir explains before each ask (s02: NCERT definition, share not count; s03: split of the claim at "so"; s04: decennial pre-empt). Asks are in separate scenes with bridges.
- ✓ The student does all three mark lines: the column and years (4.1), the cell that tests the claim (4.2), trend + reason (4.3). (See Fix 2: in s04 Sir says the reason himself before the ask, which weakens, but does not remove, the student's step.)
- ✓ No Devanagari on screen (`dev` is voice only; contact sheets checked).
- ✓ Text readable at 390x844 and 360x640: nothing cut off or overlapping. (Note for the screen reviewer, Fix 4: at the s04 ask the card hides the column the ask is about.)
- ✓ Nothing jumps or vanishes; the question card returns per part with its label ("The table, again", "The table, for 4.3").
- ✓ All three test runs finished with no errors (`1280x720`, `390x844`, `360x640-wrong`).
- ✓ No invented year or source: "Competency-based question · teachers' bank".

### Important: quality

- ✓ What Sir says is written as he says it: each copy line is written during the praise sentence that says it; s01 is a reading scene with marks on the card only, which is right for the first scene.
- ✗ **Hinglish sounds like a teacher; everyday English words used.** "farq" is used where a Hinglish teacher says "difference", exactly at the lesson's key idea (difference of two percentages): s02 praise sentences 2 and 3, and the End's exam tip. s02 option D nudge says "kul population" while every other line says "total population". → Fix 3. ("ginti" and s03's "isi farq par atakta hai" are natural and can stay.)
- ✓ Each ask ends its scene; card prompts are one short line; s02 and s03 options are short. s04 options are long (see Fix 4).
- ✓ Praise is a word plus the reason ("Zabardast!", "Ye hui na baat!", "Bahut khoob!", each with the column and figures); wrong nudges end "phir socho" / "phir dekho".
- ✓ Ask kinds vary (mcq, catch, mcq; never the same kind twice in a row); correct positions 2nd, 3rd, 3rd of different-length lists; 3 asks for 3 marks (exam-first: 2 to 3).
- ✗ **Sir does not do the student's step.** s04 sentence 3: "aur NCERT ka reason yaad karo: purane urban centres bade hue, aur naye towns bane", spoken just before "kaunsa answer 4.3 ka poora mark le jayega?". Having told the student that a trend and a reason are needed and then said the reason, the ask between A and C becomes "pick the longer one". The reason is half of the 4.3 mark and the student should reach it. → Fix 2.
- ✓ Bridges after every answer: s02 → s03 (recall: the level is a share, not a count), s03 → s04 (next step: one column again, but two demands), s04 → End (exam tips).
- ✓ The trap is told in context, once: "so" in the hook and s03, and "per cent" for a difference in the s02 praise. The case format has no red trap line in guide section 2; acceptable.
- ✓ The copy is the exam sheet, labels 4.1 to 4.3, marks beside the lines, total 3.
- ✓ Length: `validate.py` passes the 3-mark main-path limit (plan estimate about 213 s, inside 165 to 255 s); no warnings.

### Important: variety

- ✓ `compare.json`: 0 errors, 0 warnings.
- ✓ `style` and devices are honest: hook `trap` (the word "so"), `compute` for the subtraction choice, `trap-word` catch on the cell, `compare-answers` for the 4.3 mark.
- ✓ The catch is there because it teaches: the answer to 4.2 is a cell, and the student must tell the share (10.29, which also fell) from the count (25,941.6). Part titles are named for this question ("Rohan's 'so'", "Trend and a reason").
- ✓ Hook, opening, ending differ from the other Geography lessons (primary-activities: `common-mistake` / `recap-trap`, sort; world-population: `real-life` / `next-topic-link`, pick). No other Ch 10 lesson yet.
- ✓ The explanation device (split the claim at "so", check each half in its own column) is chosen for this question.

### Guide section 7 (reviewer's list)

1 ✓ not a map · 2 n/a no headed points · 3 ✓ 1 a sub-part · 4 n/a · 5 n/a · 6 ✓ · 7 ✓ every figure matches, commas and "thousand" kept · 8 ✓ no names · 9 ✓ NCERT facts only, no newer census figures · 10 n/a · 11 ✓ answers from the cells; labels present · 12 n/a · 13 n/a · 14 ✓ no recall-of-a-figure ask, no opinion; s01 reads the table column by column, not cell by cell.

## 3. Script read as a student

- Intro and s01 are calm and short; "column by column, not cell by cell" is a good habit to teach. 
- s03 is the best scene: splitting Rohan's sentence at "so" and testing each half in its own column is exactly the skill the mark rewards.
- s04 tells too much before the ask (Fix 2), and its option B nudge does not say what went wrong (Fix 1).
- The End's "teeno marks tumne ... khud nikale" is only true once Fix 2 is done.

Content verdict: FIX

1. **[Blocking] s04, option B nudge names the mistake.** Replace the two `hi` lines (and their `dev` / `en`) with:
   - hi: "Jo fall dikha wo level ke column ka hai, 1911 me 10.84 se 10.29, aur 1901 ka dash to koi figure hi nahi hai." / en: "The fall you saw is in the level column, 10.84 to 10.29 in 1911, and the 1901 dash is not a figure at all."
   - hi: "Decennial growth ka column 1911 se neeche padho, phir socho." / en: "Read the decennial growth column down from 1911; think again."
2. **[Important] s04, do not say the reason before the ask.** Replace sentence 3 ("Ab is column ko 1911 se 1951 tak khud padho, aur NCERT ka reason yaad karo: purane urban centres bade hue, aur naye towns bane.") with a pointer the student must use: hi "Ab is column ko 1911 se 1951 tak khud padho, aur reason ke liye socho, ye growth kahan se aayi: purane towns se, naye towns se, ya dono se?" / en "Now read this column yourself from 1911 to 1951, and for the reason, think where this growth came from: old towns, new towns, or both?" Keep NCERT's reason in the right-answer praise (it is already there: "urban centres bade hue, naye towns bane").
3. **[Important] Hinglish: "difference", not "farq", for the key idea; one name for total population.**
   - s02 right praise, sentence 2: "...wo 10.84 se 17.29 hua, farq 6.45." → "...wo 10.84 se 17.29 hua, difference 6.45."
   - s02 right praise, sentence 3: "Do percentages ka farq percentage points hota hai..." → "Do percentages ka difference percentage points me hota hai..."
   - End, sentence 2: "Exam tip: do percentages ka farq hamesha percentage points me likho." → "Exam tip: do percentages ka difference hamesha percentage points me likho."
   - s02 option D nudge, sentence 2: "Level kul population me unka share hai" → "Level total population me unka share hai".
   Update `dev` to match each changed `hi`.
4. **[Important, also for the screen reviewer] s04 ask hides the column it asks about.** At 390x844 (`test/390x844/19_2-0-ask.png`) the card covers the decennial growth rows 1921 to 1951; at 360x640 (`test/360x640-wrong/31_ask-s04.png`) it covers the whole table body. Shorten the four options so the card is lower, e.g. A "Increased continuously, 0.35 to 41.42 per cent." · B "First fell, then rose, as new towns came up." · C "Increased continuously; towns grew and new ones came up." · D "Towns rose from 1,815 to 2,843, so growth rose." (C must still carry both trend and reason; then rerun the three tests). If the column is still hidden at 360x640, record it in `pipeline/KNOWN-ISSUES.md` as a `[player]` issue: an ask card should leave the cells underlined in its scene in view.
