# Analysis · c12-geo-human-settlements-01

Geography, CBSE Class 12 · Chapter 10 Human Settlements (the bank's numbering; Chapter 2 of NCERT's *India: People and Economy*) · Source-Based Question, 3 marks (1 + 1 + 1) · teachers' bank, Q4, page 2.

**Status: clear to plan. No error found in the teachers' answer.** The question is not ambiguous and is inside the syllabus. All seven figures of the model answer were recomputed from the table, the table was matched cell by cell with NCERT's Table 2.1, and the reason in 4.3 is NCERT's own sentence. The model answer is used as it stands, word for word. Three small notes, none of them an error:

1. The question prints the first six rows of NCERT's Table 2.1 and shortens the title from "1901-2011" to "1901-1951". The figures are unchanged.
2. In 4.3 the teachers write NCERT's sentence in the past tense and tie it to the table: "played a significant role in this growth" (NCERT: "have played a significant role in the growth of urban population and urbanisation in the country"). The keywords are the same; keep the teachers' wording.
3. "0.35 per cent in 1911" is the table's own way of labelling the growth of the decade 1901 to 1911. Keep it as printed.

## 1. Pattern and format

- **Pattern:** `graph-or-data-interpretation` (Interpretation group). The student reads a data table and answers three parts from its cells. This is the pattern already named in `question.json` and it is right.
- **Format:** `case`. The copy is three labelled sub-answers, 4.1, 4.2, 4.3, each one or two sentences, 1 mark a sub-part (guide section 2, row "Source-based: table, case or passage"; this very question is the guide's worked example).
- **Inside it:** 4.1 holds a one-line sum (the bank's `formula-numerical` in a source part: numbers = answer, no Given block). 4.2 is a small misconception check: a student's claim to be judged against the table.
- **Why it is competency-based:** nothing here can be answered from memory except half of 4.3. The student must use three ideas on figures he has not learnt by heart:
  - the *level of urbanisation* is the percentage of urban population to total population, so 4.1 is read from the "% of Total Population" column and nowhere else;
  - the difference of two percentages is in *percentage points*;
  - the number of towns and the urban population are two separate columns, so a fall in one does not prove a fall in the other. The unfamiliar situation is Rohan's wrong "so".

## 2. Answer

- **4.1** The level of urbanisation increased by **6.45 percentage points** (from 10.84 per cent to 17.29 per cent).
- **4.2** **No, he is not correct.** The urban population increased slightly from 25,851.9 thousand in 1901 to 25,941.6 thousand in 1911, a growth of 0.35 per cent.
- **4.3** The decennial growth **increased continuously** from 0.35 per cent in 1911 to 41.42 per cent in 1951. **Enlargement of urban centres and emergence of new towns** played a significant role in this growth.

## 3. The copy, line by line

The teachers' model answer, in their order and their words, laid out as the guide lays out this question (section 2, "Source-based, 3 marks (Ch 10 Q4)"). No Given block (`profile.json`: `case` → `given: never`). A sub-answer is the bank's sentence, not a headed point. The label opens the line. The working is a line of its own before the sentence.

| # | Block | Text on the board | Mark | Chars |
|---|---|---|---|---|
| 1 | `write` | `17.29 − 10.84 = 6.45` | | 20 |
| 2 | `write wrap` | `4.1 The level of urbanisation increased by 6.45 percentage points (from 10.84 per cent to 17.29 per cent).` | 1 | 106 |
| 3 | `write wrap` | `4.2 No, he is not correct.` | | 26 |
| 4 | `write wrap indent` | `The urban population increased slightly from 25,851.9 thousand in 1901` | | 70 |
| 5 | `write wrap indent` | `to 25,941.6 thousand in 1911, a growth of 0.35 per cent.` | 1 | 56 |
| 6 | `write wrap` | `4.3 The decennial growth increased continuously from 0.35 per cent in 1911 to 41.42 per cent in 1951.` | | 101 |
| 7 | `write wrap indent` | `Enlargement of urban centres and emergence of new towns played a significant role in this growth.` | 1 | 97 |

Marks: 1 + 1 + 1 = 3. Every line is within the 110 characters a `write wrap` holds. The three sub-answers together are 76 words (79 with the labels), close to CBSE's 80 to 100 words for 3 marks; nothing is added to pad it.

Notes for the planner and the writer:
- Line 1 uses the real minus sign and carries no unit: the unit is decided in line 2 ("percentage points").
- In 4.3 one mark covers two things, the trend and one reason. The mark sits on the second sentence (line 7), so the part is complete only when both are written. Do not split it into two halves on the board (guide, reviewer's list 3).
- `exam-first.md` asks for 10 to 14 lines for 3 marks and for marked lines of 40 characters; in Geography the guide's own layout for this question is these 7 lines with `write wrap` up to 110 characters. The guide is followed. If the planner wants part headings ("Part 4.1" and so on) to keep each screen light, they are not copy lines and carry no mark.
- Nothing else goes on the copy: no introduction, no conclusion, no definition line, no second reason.

## 4. Concepts

1. **Level of urbanisation.** NCERT: "The level of urbanisation is measured in terms of percentage of urban population to total population." In this table it is the column "% of Total Population". It is not the number of towns, not the urban population in thousands and not the decennial growth.
2. **Reading a table column by column.** Each column measures a different thing. A claim about one column is checked in that column:
   - number of towns: "Number of Towns/UAs";
   - how many urban people: "Urban Population (in Thousands)";
   - their share: "% of Total Population";
   - how fast the urban population grew over ten years: "Decennial Growth (%)".

What the student must already know:
- percentage points: 17.29 per cent minus 10.84 per cent is 6.45 percentage points, never "6.45 per cent";
- "in Thousands" in a heading: 25,851.9 means 25,851.9 thousand persons;
- decennial = of ten years; the figure against 1911 is the growth from 1901 to 1911;
- NCERT's one-sentence cause of urban growth: enlargement of urban centres and emergence of new towns.

## 5. The trap

The trap is Rohan's "so" in 4.2:

> "The number of towns decreased in 1911, **so the urban population also decreased**."

The first half is true (1,827 towns in 1901, 1,815 in 1911: twelve fewer). The second half is checked in a different column, and there the figure rose (25,851.9 thousand to 25,941.6 thousand). A student who reads one column only agrees with Rohan. This is the guide's named trap for the pattern and the chapter: "Reading one column only: towns fell, people rose" and "Fewer towns, so fewer urban people".

A second column makes the trap deeper: the "% of Total Population" also fell in 1911, from 10.84 to 10.29. So two of the four columns fall in 1911 and a student can feel twice sure that Rohan is right. Only the column that the claim is about, "Urban Population (in Thousands)", decides it, and the question says "Give a reason from the table", so the two cells must be quoted.

Two smaller traps, in the question's words:
- 4.1: "By how many **percentage points**": the unit is given in the question, yet students write "6.45 per cent". And "**level of urbanisation**" does not appear as a column heading; the student must know it is "% of Total Population".
- 4.3: "What trend ... ? **Give one reason** ...": two demands for one mark. Students write the trend and stop.

## 6. Real mistakes

Each gives a wrong answer that can be used as a wrong option. The figures are computed in Checks.

| # | Part | What the student does | The wrong answer it produces |
|---|---|---|---|
| 1 | 4.1 | Subtracts correctly but writes the unit of a percentage | "The level of urbanisation increased by 6.45 per cent." |
| 2 | 4.1 | Works out the percentage change of the level: 6.45 ÷ 10.84 × 100 | "It increased by 59.50 per cent." |
| 3 | 4.1 | Takes "level of urbanisation" to be the growth column and reads its last cell | "41.42 per cent" (or "41.42 percentage points") |
| 4 | 4.1 | Starts from the 1911 row, the lowest figure, in place of 1901 | 17.29 − 10.29 = "7.00 percentage points" |
| 5 | 4.2 | Reads the towns column only and agrees with Rohan | "Yes, he is correct. The towns decreased from 1,827 to 1,815." |
| 6 | 4.2 | Takes the share for the population | "Yes, he is correct. The urban population fell from 10.84 per cent to 10.29 per cent." |
| 7 | 4.2 | Says No but quotes no cell, or gives a reason from memory | "No, he is not correct, because the population always increases." No mark: the reason is not from the table |
| 8 | 4.2 | Drops "thousand" (and often the decimal) | "It increased from 25,851 to 25,941." This reads as about 26 thousand people in place of about 2.59 crore (25,851.9 thousand = 2,58,51,900 persons) |
| 9 | 4.3 | Writes the trend and stops | "The decennial growth increased continuously from 0.35 per cent to 41.42 per cent." Half an answer; the reason is missing |
| 10 | 4.3 | Describes another column as the trend | "The number of towns increased from 1,815 to 2,843." True, but it is not the decennial growth |
| 11 | 4.3 | Calls the trend uneven, because the 1901 cell is "-" or because the share dipped to 10.29 in 1911 | "The growth first fell and then rose." Wrong: 0.35, 8.27, 19.12, 31.97, 41.42 rise every decade |

Most useful as options: 1, 2 and 3 for 4.1; 5, 6 and 7 for 4.2; 9 and 10 for 4.3.

A caution on reasons for 4.3: migration to towns or industries are reasons students offer. The answer of record, and NCERT's sentence beside this table, is "enlargement of urban centres and emergence of new towns", and the table itself supports it (towns rose from 1,815 to 2,843). The lesson writes only that reason. Do not present the other reasons as wrong facts; if one is used as an option, the nudge should say that it is not what the textbook gives with this table.

## 7. Where marks are won or lost

Three marked lines, so the student should do at least two of them and the last one. For 3 marks: 2 to 3 asks, 165 to 255 s, and in a `case` at most one ask a sub-part.

| Part | The decision that wins the mark | Suggested ask (the planner chooses the kind) | Sir writes |
|---|---|---|---|
| 4.1 | Which column is the "level of urbanisation", and which two cells | A `catch` on the question table: tap the two cells (10.84 and 17.29). Tempting wrong cells: 41.42 and 0.35 (growth), 10.29 (the 1911 row), 25,851.9. In place of the catch, the value with its unit on `tiles` or an `mcq`: 6.45 percentage points against mistakes 1, 2 and 3 | The sum `17.29 − 10.84 = 6.45`, then the sentence. If the ask was the cells, Sir names the unit as a caution: the question itself says "percentage points" |
| 4.2 | Is Rohan correct, and which column proves it | The heart of the lesson and the natural place for the signature interaction. Fits: an `mcq` with the bet on Rohan's claim, with options 5, 6, 7 and the right one; or `two` (two students' answers, one with cells quoted and one without); or `examine` of a copy that says "Yes" from the towns column | The verdict line and the two cells with "thousand", then "a growth of 0.35 per cent", which is already in the table's last column |
| 4.3 | The trend word ("increased continuously") and that a reason must follow | An ask on what is missing or what the reason is: a copy that stops at the trend (mistake 9), or the reason chosen against mistake 10. Do not ask the student to recall a figure | The two sentences |

Do not ask:
- anything the table already shows as a plain reading (for example "how many towns in 1901?");
- the subtraction itself as arithmetic: it is one step and the decision is the column and the unit;
- an opinion on why towns fell in 1911: NCERT gives no cause, so Sir gives none either.

What to cut: the 1921, 1931 and 1941 cells of the towns and population columns are not used by any part, so Sir does not read them. No reading of the table cell by cell (reviewer's list 15). No history of the 1911 decade, no census definition of a town, no figures after 1951.

## 8. Figures and tables

**The question's table (`question.table`), exactly as printed, 5 columns and 6 rows:**

| Year | Number of Towns/UAs | Urban Population (in Thousands) | % of Total Population | Decennial Growth (%) |
|---|---|---|---|---|
| 1901 | 1,827 | 25,851.9 | 10.84 | - |
| 1911 | 1,815 | 25,941.6 | 10.29 | 0.35 |
| 1921 | 1,949 | 28,086.2 | 11.18 | 8.27 |
| 1931 | 2,072 | 33,456.0 | 11.99 | 19.12 |
| 1941 | 2,250 | 44,153.3 | 13.86 | 31.97 |
| 1951 | 2,843 | 62,443.7 | 17.29 | 41.42 |

- Source: the question itself; the same as NCERT Table 2.1, rows 1901 to 1951.
- Headings and figures stay word for word: the `%` signs stay in the two headings because the question printed them; years have no comma; 1,827 and 25,851.9 keep theirs; 33,456.0 keeps its ".0"; the 1901 growth cell is "-".
- **Title:** "India - Trends of Urbanisation 1901-1951". A question table has no title field yet (guide section 3), so the title goes as the first line of `question.text` and Sir says it.
- **Cells Sir or the student uses, to be marked as pieces** (`[[key|value]]`):
  - 4.1: 10.84 (1901) and 17.29 (1951);
  - 4.2: 1,827 and 1,815; 25,851.9 and 25,941.6; 0.35;
  - 4.3: 0.35, 8.27, 19.12, 31.97, 41.42 (the whole growth column from 1911 down);
  - tempting cells that a `catch` needs as wrong taps: 10.29 and 41.42.
- **Hard on a phone (the `challenge` in `question.json`):** five columns with long headings must stay readable at 360 px without changing a word of the headings. This is for the writer and the screen-reviewer to solve with the table's own sizes; the analysis only fixes that no heading is shortened and no column dropped.

**What must not be visible before which ask:**
- Before the 4.1 ask: no mark on 10.84 or 17.29 if the ask is the catch; the sum and the sentence (lines 1 and 2) are not on the board.
- Before the 4.2 ask: "No, he is not correct." is not on the board and the cells 25,851.9 and 25,941.6 are not marked. The towns cells 1,827 and 1,815 may be underlined while Sir reads Rohan's claim, since they are the true half of it. The 0.35 cell is part of the question and stays visible, but unmarked.
- Before the 4.3 ask: lines 6 and 7 are not on the board; the reason must not have been said earlier in the lesson.

**Figures:** none needed (`figure_needs` is empty). The guide allows a graph computed from a table, but the question asks for a table reading and the three answers quote cells; a graph would be a side item and would hide the cells. Recommended: no figure. No map.

**Answer tables:** none. The copy is sentences.

## 9. Checks

**Numbers.** Script: `/private/tmp/claude-501/s/360924955875/scratchpad/geo_hs01_check.py`, run from the project root. It reads the table from `question.json` and recomputes every figure of the model answer and of the wrong options.

```python
import json
from decimal import Decimal as D, ROUND_HALF_UP
q = json.load(open("lessons/geography/c12-geo-human-settlements-01/question.json"))
rows = q["question"]["table"]["rows"]
yr   = [r[0] for r in rows]
town = [int(r[1].replace(",", "")) for r in rows]
pop  = [D(r[2].replace(",", "")) for r in rows]
pct  = [D(r[3]) for r in rows]
gr   = [None if r[4] == "-" else D(r[4]) for r in rows]
r2 = lambda x: x.quantize(D("0.01"), rounding=ROUND_HALF_UP)

print("4.1  level 1951 - level 1901 =", pct[-1], "-", pct[0], "=", pct[-1] - pct[0], "percentage points")
print("     wrong: relative change =", r2((pct[-1] - pct[0]) / pct[0] * 100), "per cent")
print("     wrong: 1951 - 1911     =", pct[-1] - pct[1])
print("     wrong: last growth col =", gr[-1])
print("     level by year:", [str(p) for p in pct], " dip in 1911:", pct[1] - pct[0])

print("4.2  towns 1901 -> 1911:", town[0], "->", town[1], " change", town[1] - town[0])
print("     urban pop 1901 -> 1911:", pop[0], "->", pop[1], " change", pop[1] - pop[0], "thousand")
print("     growth =", (pop[1] - pop[0]) / pop[0] * 100, "-> rounded", r2((pop[1] - pop[0]) / pop[0] * 100), " table says", gr[1])
print("     share 1901 -> 1911:", pct[0], "->", pct[1], " change", pct[1] - pct[0], "percentage points")

print("4.3  decennial growth recomputed from the population column against the printed column:")
ok = True
for i in range(1, len(rows)):
    g = r2((pop[i] - pop[i-1]) / pop[i-1] * 100)
    ok &= (g == gr[i])
    print("     ", yr[i-1], "->", yr[i], ":", g, " printed", gr[i], " match", g == gr[i])
print("     every printed growth figure matches:", ok)
after = gr[1:]
print("     strictly increasing 1911..1951:", all(a < b for a, b in zip(after, after[1:])), [str(x) for x in after])
print("     towns by year:", town, " rose every decade after 1911:", all(a < b for a, b in zip(town[1:], town[2:])))
print("     towns added 1911 -> 1951:", town[-1] - town[1], "  1901 -> 1951:", town[-1] - town[0])
print("     urban pop 1951 / 1901 =", r2(pop[-1] / pop[0]), "times")

ma = " ".join(m["line"] for m in q["model_answer"])
for s in ["6.45", "10.84", "17.29", "25,851.9", "25,941.6", "0.35", "41.42"]:
    print("     model answer has", s, ":", s in ma)
print("marks:", sum(int(m["mark"]) for m in q["model_answer"]), "of", q["marks"])
```

Output:

```
4.1  level 1951 - level 1901 = 17.29 - 10.84 = 6.45 percentage points
     wrong: relative change = 59.50 per cent
     wrong: 1951 - 1911     = 7.00
     wrong: last growth col = 41.42
     level by year: ['10.84', '10.29', '11.18', '11.99', '13.86', '17.29']  dip in 1911: -0.55
4.2  towns 1901 -> 1911: 1827 -> 1815  change -12
     urban pop 1901 -> 1911: 25851.9 -> 25941.6  change 89.7 thousand
     growth = 0.3469764311327213860489944646 -> rounded 0.35  table says 0.35
     share 1901 -> 1911: 10.84 -> 10.29  change -0.55 percentage points
4.3  decennial growth recomputed from the population column against the printed column:
      1901 -> 1911 : 0.35  printed 0.35  match True
      1911 -> 1921 : 8.27  printed 8.27  match True
      1921 -> 1931 : 19.12  printed 19.12  match True
      1931 -> 1941 : 31.97  printed 31.97  match True
      1941 -> 1951 : 41.42  printed 41.42  match True
     every printed growth figure matches: True
     strictly increasing 1911..1951: True ['0.35', '8.27', '19.12', '31.97', '41.42']
     towns by year: [1827, 1815, 1949, 2072, 2250, 2843]  rose every decade after 1911: True
     towns added 1911 -> 1951: 1028   1901 -> 1951: 1016
     urban pop 1951 / 1901 = 2.42 times
     model answer has 6.45 : True
     model answer has 10.84 : True
     model answer has 17.29 : True
     model answer has 25,851.9 : True
     model answer has 25,941.6 : True
     model answer has 0.35 : True
     model answer has 41.42 : True
marks: 3 of 3
```

What the numbers confirm:
- 4.1: 17.29 − 10.84 = 6.45. Correct.
- 4.2: the urban population rose by 89.7 thousand, which is 0.347 per cent, printed as 0.35. "Increased slightly" and "a growth of 0.35 per cent" are both correct. The towns did fall, by 12.
- 4.3: the growth column rises in every decade from 1911 to 1951, so "increased continuously" is correct, and both end figures are quoted correctly. All five printed growth figures agree with the population column, so the table is consistent with itself.

**Facts and sources.**

| What was checked | Against | Result |
|---|---|---|
| The question, the table and the model answer in `question.json` | The bank: `data/sme-cbq/pages/geography/ch10-p002.png` (page image, read) and `ch10-text.txt` lines 52 to 85 | Copied exactly: every cell, the title, the three parts, the three answer sentences |
| The table's 24 figures | NCERT, *India: People and Economy*, Chapter 2 Human Settlements, Table 2.1 "India – Trends of Urbanisation 1901-2011" (chapter PDF `legy202.pdf` from ncert.nic.in, Reprint 2026-27, text read with PyMuPDF) | Rows 1901 to 1951 are identical. NCERT prints the empty 1901 growth cell as a dash too |
| The same table | CBSE 2023 paper, Set 64/1/1, Q44, as held in `data/pyq-bank/text/geography-ch10.txt` | Identical for 1901 to 1951 |
| "level of urbanisation" = the "% of Total Population" column | NCERT, same chapter: "The level of urbanisation is measured in terms of percentage of urban population to total population." | Confirmed |
| The reason in 4.3 | NCERT, same paragraph: "Enlargement of urban centres and emergence of new towns have played a significant role in the growth of urban population and urbanisation in the country. (Table 2.1)." | The teachers' keywords are NCERT's, word for word; only the tense and the ending differ |
| Screen conventions of the answer | Guide section 3: "per cent" in words, "percentage points" for a difference, Indian commas with the decimal, British spelling "urbanisation" | The model answer follows all of them |

Geography has no `ncert.py` book, so the NCERT chapter was read from the publisher's own PDF, downloaded to the scratchpad only. Nothing was written to the project except this file.

## 10. Words a student may not know

| Word | Meaning | Use in this question |
|---|---|---|
| level of urbanisation | The percentage of urban population to total population (NCERT) | The column "% of Total Population": 10.84 in 1901, 17.29 in 1951 |
| percentage points | The unit for the difference between two percentages | 17.29 per cent − 10.84 per cent = 6.45 percentage points |
| decennial growth | Growth over a period of ten years, as a percentage of the earlier figure | The last column; the figure against 1911 is the growth from 1901 to 1911 |
| in Thousands | Each figure in the column is to be read with "thousand" after it | 25,851.9 means 25,851.9 thousand persons |
| UAs | Urban agglomerations. NCERT's current chapter uses the term but does not define it, so the card gives the full form only | "Number of Towns/UAs" is the count of towns and urban agglomerations |
| trend | The direction in which the figures move over the years | Decennial growth: rising in every decade after 1911 |
| enlargement of urban centres | Existing towns and cities growing bigger | The first half of the reason in 4.3 |
| emergence of new towns | New towns coming up | The second half of the reason; the towns column shows it: 1,815 in 1911, 2,843 in 1951 |
