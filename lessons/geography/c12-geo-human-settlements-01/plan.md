# Plan: c12-geo-human-settlements-01

Geography, CBSE Class 12 · Chapter 10 Human Settlements (NCERT *India: People and Economy*, Ch 2) · 3 marks (1 + 1 + 1) · teachers' bank Q4, page 2 · pattern `graph-or-data-interpretation` · format `case` · topic "Trends of urbanisation: reading the table"

**Answer of record:** the teachers' model answer, word for word (the analysis found no error; all seven figures recomputed).

**In one line:** Sir reads the table by its columns. The student picks the working for 4.1 (`mcq`), taps the one 1911 cell that tests Rohan's "so" (`catch` on the table: the special interaction), and chooses the full-mark answer for 4.3 (`mcq`). The copy is the guide's six lines for this question, one mark per sub-part.

## 1. Marks table

| Sub-part | Mark | The decision behind the mark | Who |
|---|---|---|---|
| 4.1 | 1 (on L1) | "Level of urbanisation" is the "% of Total Population" column; the two cells are 1901 and 1951 (not the 1911 dip); the difference is in percentage points | **student**: ask 1, `mcq` (the working) · Sir names the unit in the praise line |
| 4.2 | 1 (on L4) | Rohan's second half is about the number of urban people, so it is tested in "Urban Population (in Thousands)"; that column rose, so "No" | **student**: ask 2, `catch` (the 1911 cell) · Sir writes the verdict and the cells at `ok` |
| 4.3 | 1 (on L6) | The trend is "increased continuously", and the part has two demands: trend **and** one reason | **student**: ask 3, `mcq` (the full-mark answer) |

All three mark-carrying decisions, and the final answer, are the student's. Marks on the copy: 1 + 1 + 1 = 3.

## 2. The copy on the board (fixed: do not reword)

The guide's own layout for this very question (guide section 2, "Source-based, 3 marks (Ch 10 Q4)"). **No working line**: the guide says "the subtraction is the student's ask; the bank writes no working line", so the analysis's line 1 (`17.29 − 10.84 = 6.45`) is not on the copy; the sum lives in the options of ask 1 only. No Given block (`profile.json`: `case.given = never`), no sheet, no figure.

| # | Block | Text | Mark | Chars | Written |
|---|---|---|---|---|---|
| L1 | `write`, `wrap` | `4.1 The level of urbanisation increased by 6.45 percentage points (from 10.84 per cent to 17.29 per cent).` | `"1"` | 106 | s02 `"ok:1.4"` |
| L2 | `write`, `wrap` | `4.2 No, he is not correct.` | | 26 | s03 `"ok:1.3"` |
| L3 | `write`, `wrap`, `indent: 1` | `The urban population increased slightly from 25,851.9 thousand in 1901` | | 70 | s03 `"ok:1.7"` |
| L4 | `write`, `wrap`, `indent: 1` | `to 25,941.6 thousand in 1911, a growth of 0.35 per cent.` | `"1"` | 56 | s03 `"ok:2.5"` |
| L5 | `write`, `wrap` | `4.3 The decennial growth increased continuously from 0.35 per cent in 1911 to 41.42 per cent in 1951.` | | 101 | s04 `"ok:1.3"` |
| L6 | `write`, `wrap`, `indent: 1` | `Enlargement of urban centres and emergence of new towns played a significant role in this growth.` | `"1"` | 97 | s04 `"ok:2.4"` |

- Joined, L1 to L6 equal the three `model_answer` lines exactly (checked in Python). 79 words.
- Pen: as the guide's example (no colour set; the writer may use blue for the copy). No green answer line: a `case` has no "Ans." line.
- In 4.3 one mark covers both sentences; it sits on L6, so the part is complete only when the reason is written. Never ½ + ½.

## 3. The question card

```json
"question": {
  "text": "Study the given table carefully and answer the questions that follow:\nIndia - Trends of Urbanisation 1901-1951",
  "table": {
    "cols": ["Year", "Number of Towns/UAs", "Urban Population (in Thousands)", "% of Total Population", "Decennial Growth (%)"],
    "rows": [
      ["1901", "[[t01|1,827]]", "[[p01|25,851.9]]", "[[l01|10.84]]", "-"],
      ["1911", "[[t11|1,815]]", "[[p11|25,941.6]]", "[[l11|10.29]]", "[[g11|0.35]]"],
      ["1921", "1,949", "28,086.2", "11.18", "8.27"],
      ["1931", "2,072", "33,456.0", "11.99", "19.12"],
      ["1941", "2,250", "44,153.3", "13.86", "31.97"],
      ["1951", "[[t51|2,843]]", "62,443.7", "[[l51|17.29]]", "[[g51|41.42]]"]
    ]
  },
  "parts": [
    "4.1 By how many [[pp|percentage points]] did the [[lvl|level of urbanisation]] increase from 1901 to 1951? (1)",
    "4.2 Rohan says, \"[[ro|The number of towns decreased in 1911, so the urban population also decreased.]]\" Is he correct? Give a reason from the table. (1)",
    "4.3 What [[trd|trend]] is seen in the decennial growth of urban population after 1911? [[rsn|Give one reason]] for the growth of urban population. (1)"
  ]
}
```

- Every cell and heading as printed: `%` stays in the two headings, years without commas, `33,456.0` keeps `.0`, the 1901 growth cell is `-`.
- The title has no field yet (guide section 3): it is the **last line of `question.text`**, and Sir says it.
- `source` of the lesson: `{"label": "Competency-based question · teachers' bank"}`. No year, no board.
- **The card is placed three times**, once at the top of each section (labels: none, `"The table, again"`, `"The table, for 4.3"`). Reason: the catch works only on the card of the live section (`lastCard()`), and a mark on a card that has scrolled away may not come back into view (`peek` moves up only while the newest block stays on screen). Each section's cells must be on screen when Sir marks them and when the student answers. Cards 2 and 3 start clean: nothing marked on them gives an answer away.

| Piece | Marked by | Style | When |
|---|---|---|---|
| `lvl` level of urbanisation | Sir | highlight | s01, card 1, as he reads 4.1 |
| `pp` percentage points | Sir | underline | s01, card 1, same sentence, later |
| `rsn` Give one reason | Sir | underline | s01, card 1, as he says "do cheezein" for 4.3 |
| `l01`, `l51` 10.84, 17.29 | Sir | underline | s02, `"ok:0.6"` and `"ok:0.9"` (after ask 1, never before) |
| `ro` Rohan's claim | Sir | highlight | s03, card 2, sentence 1 |
| `t01`, `t11` 1,827, 1,815 | Sir | underline | s03, sentence 2, as he says "barah towns kam" (the true half) |
| `p11` 25,941.6 | the student taps it | underline at `"ans"` | s03 |
| `p01` 25,851.9 | Sir | underline | s03 `"ok:1.5"` |
| `l11` 10.29 | nobody: a wrong tap | | |
| `trd`, `rsn` | Sir | highlight `trd`, underline `rsn` | s04, card 3, sentences 0 and 1 |
| `g11`, `g51` 0.35, 41.42 | Sir | underline | s04, sentence 2, as he says "1911 se 1951 tak" (no cell is read aloud) |
| `t51` 2,843 | Sir | underline | s04 `"ok:2.2"` (with the reason) |

Never `circle` (`exam-first.md`). Never mark `p11` or `p01` before ask 2, nor `l01`/`l51` before ask 1.

## 4. Scenes

Three sections, one per sub-part; four scenes; three asks (one a sub-part, `formats.md`).

| section | scene | tell / ask | what Sir explains or demonstrates | what is written on the board | ask kind + prompt | options (✓ / mistake each one catches) | why this ask, here |
|---|---|---|---|---|---|---|---|
| 1 · `level` "Level of urbanisation" | s01 Read the table | tell (5 sentences) | The title (India, trends of urbanisation, 1901 to 1951). The table is read by its **columns**, not cell by cell: towns counted, urban people in thousands, their share of the total population, and growth in ten years. Each column measures a different thing. Then the three parts in one breath: 4.1 a rise in the level; 4.2 Rohan's claim; 4.3 "do cheezein": a trend and one reason. | `question` at 0 · highlight `lvl` at 3.3 · underline `pp` at 3.8 · underline `rsn` at 4.6 | none | | The givens of a table question are its columns; naming them is the method for all three parts. No cell is read, no trend is said. |
| | s02 Which two figures? | **ask 1** (4 sentences) | Concept 1. NCERT: the level of urbanisation is measured as the percentage of urban population to total population, so it is a share, not a count of people and not a growth. "From 1901 to 1951": the question fixes the two years. "Kaunsi do figures, aur kaunsa minus?" | nothing before the answer · underline `l01` at `"ok:0.6"`, `l51` at `"ok:0.9"` · **L1** (mark 1) at `"ok:1.4"` | `mcq`, device `compute`. Prompt: "Which working gives the rise in the level of urbanisation?" | (A) `41.42 − 0.35 = 41.07`: the growth column taken for the level (mistake 3) · (B) `17.29 − 10.84 = 6.45` ✓ · (C) `17.29 − 10.29 = 7.00`: started at the 1911 dip, not 1901 (mistake 4) · (D) `62,443.7 − 25,851.9 = 36,591.8`: the number of urban people, not their share | The mark of 4.1 is won or lost on the column and the start year; the subtraction itself is trivial. Every wrong option is a real column or row error. |
| 2 · `rohan` "Rohan's 'so'" | s03 Find the cell | **ask 2** (5 sentences) | Bridge (bank and point ahead): the level is a share; Rohan's claim hangs on exactly this difference. Card 2. Sir reads the claim and splits it at "so". First half: towns 1,827 to 1,815, twelve fewer: true. "Par 'so' ke baad wala half kisi aur column ki baat hai: ek column ka claim usi column me check hota hai." "1911 ki kaunsi figure is second half ko test karegi?" | `question` at 0 (card 2, `label` "The table, again") · highlight `ro` at 0.5 · underline `t01` at 1.5, `t11` at 1.8 · underline `p11` at `"ans"` · underline `p01` at `"ok:1.5"` · **L2** at `"ok:1.3"` · **L3** at `"ok:1.7"` · **L4** (mark 1) at `"ok:2.5"` | **`catch`**, device `trap-word`. Prompt: "Which 1911 figure tests Rohan's second half?" (44 characters) | listed in this order: `t11` 1,815: the towns again, the half already checked (mistake 5) · `l11` 10.29: the share, which did fall, taken for the number of people (mistake 6) · `p11` 25,941.6 ✓ | The named trap of the pattern and the chapter ("towns fell, people rose"). The answer is a cell, so the student taps it where it sits. 10.29 makes it a real hunt: it fell too, and the student must tell a share from a count, which is what 4.1 just taught. The verdict "No" then follows from the cell the student found. |
| 3 · `trend` "Trend and a reason" | s04 Two demands | **ask 3** (5 sentences) | Bridge (caution): 4.3 is one mark, but it asks two things. Card 3; Sir highlights "trend" and underlines "Give one reason". Pre-empt a doubt: decennial means ten years, so 0.35 against 1911 is the growth from 1901 to 1911, and the 1901 cell is a dash because there is no earlier census in the table. Sir points at the column from 1911 to 1951 without reading the cells (the trend is the student's). Recall: NCERT gives one reason with this table, that old urban centres grew bigger and new towns came up. "Kaunsa answer 4.3 ka poora mark le jayega?" | `question` at 0 (card 3, `label` "The table, for 4.3") · highlight `trd` at 0.6 · underline `rsn` at 1.4 · underline `g11` at 2.4, `g51` at 2.7 · underline `t51` at `"ok:2.2"` · **L5** at `"ok:1.3"` · **L6** (mark 1) at `"ok:2.4"` | `mcq`, device `compare-answers`. Prompt: "Which answer earns the mark for 4.3?" | (A) `It increased continuously, from 0.35 to 41.42 per cent.`: the trend alone, no reason (mistake 9) · (B) `It first fell, then rose, as new towns came up.`: the dash or the 10.29 dip read as a fall (mistake 11) · (C) `It increased continuously; urban centres grew and new towns emerged.` ✓ · (D) `Towns rose from 1,815 to 2,843, so urban growth rose.`: another column described as the trend (mistake 10) | The final answer is the student's. Two ways to lose this mark are both here: stopping at the trend, and describing the wrong column or a false dip. The student has to read the column himself to rule out (B). |

**Right-answer lines** (praise word, then the reason; one sentence per entry; each praise opener used once):
- s02 "Zabardast!" · level of urbanisation is the "% of Total Population" column, 1901 se 1951: 6.45 (L1 written here) · caution: two percentages ka difference percentage points hota hai, "6.45 per cent" likha to yahin par marks kat-te hain.
- s03 "Ye hui na baat!" · 1911 me urban log 25,851.9 thousand se 25,941.6 thousand ho gaye, thode badhe: Rohan sahi nahi (L2, L3) · aur heading me "in Thousands" hai, isliye har figure ke saath "thousand" likho, aur table ka 0.35 per cent growth bhi yahi kehta hai (L4).
- s04 "Bahut khoob!" · growth 0.35 se 41.42 tak har decade badhi, kahin giri nahi: "increased continuously" (L5) · aur reason bhi chahiye tha: urban centres bade hue aur naye towns bane, towns 1,815 se 2,843 ho gaye (L6).

**Nudges** (name the mistake, end "phir socho." / "phir dekho.", never give the answer):
- s02 (A): ye growth ka column hai, das saal me kitna badha; level ek share hai, phir socho.
- s02 (C): 10.29 to 1911 ki figure hai; question kis saal se poochta hai? phir dekho.
- s02 (D): ye urban logon ki ginti hai, thousands me; level kul population me unka share hai, phir socho.
- s03 `t11`: ye towns ki ginti hai, wo half to hum check kar chuke; doosra half logon ki baat karta hai, phir dekho.
- s03 `l11`: ye share hai, 4.1 wala level; Rohan kitne log the uski baat kar raha hai, phir socho.
- s03 hint: "Rohan ke second half ka word dekho: kis cheez ka column hai wo?"
- s04 (A): trend sahi hai, par question aur kya maangta hai? underline wala hissa phir dekho.
- s04 (B): column ko 1911 se neeche tak ek ek decade dekho: kahin koi figure kam hui? phir dekho.
- s04 (D): ye towns ka column hai; trend decennial growth ka poocha hai, phir socho.
- s04 hint: "Do cheezein maangi hain: trend aur ek reason; dono kis answer me hain?"
- On (D) of s04, no option says migration or industries is wrong: the nudge says only that the trend asked is of a different column.

**Bridges** (after each answer, the next scene opens with "Ab…" or "To…"):
- s02 → s03: "Ab ye yaad rakhna: level ek share hai, logon ki ginti nahi. Rohan ka claim isi farq par atakta hai." (bank and point ahead)
- s03 → s04: "To 4.2 me claim uske apne column me check kiya. 4.3 bhi ek hi column ka hai, par mark do cheezon par milta hai." (caution)
- s04 → end: "Dekha, teeno marks tumne table ki figures se khud nikale." then the tip (below).

## 5. Hook, intro and end

- **Title** (header, ≤ 32): `Twelve fewer towns in 1911` (26; was `Towns fell, people rose`, which named the answer).
- **Hook** (`trap`): card title "Class 12 · Human Settlements · 3 marks"; text: "Twelve towns vanished in 1911. Did the urban population fall too? One little word, 'so', decides a mark here. Try it yourself first!"
- **Intro** (2 sentences, reassuring, no "Aaj hum padhenge"): "Ghabrao mat, table wala question lagta bada hai, par har part ek column ka hai." "Ek chhota sa word, 'so', ek mark le jaata hai: chalo, saath me pakadte hain."
- **End** (`exam-tip`), title "Quote the cells, with their units". Sir says three sentences, the points written as he says them (`remember_at`, one per sentence):
  1. `Two percentages differ by percentage points` (43)
  2. `Test a claim in its own column` (30)
  3. `Quote the cells: 25,851.9 thousand` (34)
  - The tip in his words: every sub-answer quotes the table's figures with their units, "thousand" and "per cent"; a part that asks two things gets both in the same answer.
  - `end.card` (with `card_at` in the last sentence): `Trend + one reason = one mark` (29).
- **Word cards** (from the analysis, section 10): level of urbanisation (NCERT's measure, the percentage of urban population to total population; "use in this question" says only "the measure asked in 4.1", never the column name or a figure), percentage points, decennial growth, in Thousands, UAs (full form only), trend. **No cards** for "enlargement of urban centres" or "emergence of new towns": they would put the answer of ask 3 on screen.

## 6. Explain-before-ask

- **Ask 1 (mcq, 4.1):** Sir has named all four columns (s01) and has just given NCERT's meaning of the level of urbanisation and the two years the question fixes. Not visible: any mark on 10.84 or 17.29, any working, L1. The student still has to turn "a share" into the right column and keep to 1901, not the 1911 dip.
- **Ask 2 (catch, 4.2):** Sir has read the claim, split it at "so", and proved the first half on the board (1,827 and 1,815 underlined). He has stated the rule, "a claim about a column is tested in that column", without naming the column. Not visible: "No", any mark on 25,851.9 or 25,941.6, L2 to L4. The 0.35 cell is visible but unmarked and is not a catch option (it also shows the rise, so it cannot be a wrong tap).
- **Ask 3 (mcq, 4.3):** Sir has said what decennial means, why 1901 shows a dash, pointed at the growth column from 1911 to 1951 (two end cells underlined, the middle ones not read), and recalled NCERT's reason in Hinglish. Not visible: L5, L6, the word "continuously", the towns 2,843 mark.
- **Never asked:** a plain reading of a cell, the arithmetic as arithmetic, an opinion on why towns fell in 1911 (NCERT gives none; Sir gives none), any figure after 1951.

## 7. Variety

| Choice | This lesson | Why |
|---|---|---|
| hook | `trap` | assigned; 4 of 25 in the refreshed ledger (`lessons/VARIETY.md`, 2026-12-16), among the less used hooks. It truly fits: one word, Rohan's "so", decides the 4.2 mark, the guide's named trap for this chapter |
| opening | `given-first` | fixed for exam-first lessons (no Given block in Geography; the first scene reads the table) |
| skeleton | `exam-copy` | fixed |
| exam | `copy-on-board` | fixed |
| ending | `exam-tip` | assigned; 4 of 25, tied least used ending. A table answer is lost on presentation (units, "thousand", percentage points, both demands), so the tip is the right close |
| ask 1 | `mcq` · `compute` | plain; a staple device |
| ask 2 | **`catch`** · `trap-word` | the special interaction; catch 2 of 25 (budget 1 in 2), one of the least used signature kinds |
| ask 3 | `mcq` · `compare-answers` | plain kind; compare-answers well inside its budget |

- **Special interaction: `catch`, as assigned.** The guide names it for this pattern ("`catch` the cells on the table"), and here the answer to 4.2 is literally one cell that the student must find among three tempting ones. `estimate` (the fallback) does not fit: the only number to compute is 6.45, a one-step subtraction whose loss is the choice of cells, not the size of the result. No slider, pick, bet, sort or examine: left to the other two Geography lessons.
- **Kinds and positions:** tell, mcq, catch, mcq (scenes s01 to s04). No kind twice in a row. Correct position: ask 1 second (B), ask 2 third in the list, ask 3 third (C).
- **Against the subject's other lessons:** `c12-geo-world-population-01` and `c12-geo-primary-activities-01` had no `plan.md` or `lesson.json` when this was written (planned at the same moment). They were given pick, bet, sort and examine as first choices; this lesson uses none of them, and its hook (`trap`) and ending (`exam-tip`) were assigned to differ from theirs. All three are different chapters, so no chapter rule applies.
- **Praise openers:** "Zabardast!", "Ye hui na baat!" (2 in the ledger), "Bahut khoob!"; none twice in the lesson. Avoid "Sahi pakda!" (3 in the ledger, and used in the catch lesson bst-01).
- **Check:** `python3 pipeline/steps/step05_validate/compare.py` after the first draft.

## 8. Length

3 marks: 165 to 255 s on the main path (`formats.md`; the profile changes only the 1-mark row), 2 to 3 asks; the playbook's source-based row is 150 to 210 s with 3 asks. Aim near 205 s.

| Part | Sentences | Words (Hinglish), at most |
|---|---|---|
| intro | 2 | 30 |
| s01 | 5 | 75 |
| s02 + right-answer line | 4 + 3 | 55 + 40 |
| s03 + right-answer line | 5 + 4 | 70 + 55 |
| s04 + right-answer line | 5 + 3 | 75 + 45 |
| end | 3 | 45 |
| **Total** | 34 | **490 words: about 213 s** at 2.3 words a second |

About 3.5 minutes of voice; with three asks, near 4.5 minutes of video. If a draft runs over, cut from s01 (the column tour) first, never a line of the copy.

## 9. Notes for the writer

- Numbers spoken the Indian way and with "thousand" where the heading says so: "pachchees hazaar aath sau ikyavan point nau thousand" is too long for Sir; say "25,851.9 thousand" as "pachchees hazaar aath sau baavan thousand, lagbhag" only if it fits, otherwise "twenty-five thousand eight hundred fifty-one point nine thousand" in `dev` as Sir would read it. Keep "per cent" and "percentage points" as English words.
- On screen: the real minus `−` in ask 1's options; Indian commas; "per cent" in words; British spelling (urbanisation, centres). No `%` outside the two printed headings. No arrows.
- Ask 1 options are full-width (each over 16 characters). Ask 3 options are 47 to 70 characters: check they fit at 360×640 without covering the prompt.
- Catch options: `t` is the cell's own figure (`1,815`, `10.29`, `25,941.6`).
- **Screen check:** on the 360×640 screenshot of the s03 ask, the 1901 and 1911 rows of card 2 must be visible above the answer card. The card is taller than the board, so the view starts at its top, where those rows are. Nothing is written between card 2 and the ask.
- The 5-column table at 360 px is the question's `challenge`: no heading is shortened and no column dropped; the screen-reviewer checks it.
- Figures: none (the analysis recommends none: a graph would hide the cells the answers quote).

## Writer's notes (step 4)

- The table title now sits in `question.table.title` (the player shows it above the table); it is no longer the last line of `question.text`.
- Lesson `parts` 4.1, 4.2, 4.3 (one section each), so a student can solve one sub-part alone; 4.2 and 4.3 have a one-sentence `say` for that case. The reading scene s01 sits in the 4.1 section, because a `mark` needs the question card in its own section.
- Every number cell of the question table is a marked piece (keys `t`, `p`, `l`, `g` + year), so all cells align the same way; only the catch options are tappable.
- The long headings carry invisible soft hyphens (`Popu­lation`, `Thou­sands`, `Decen­nial`): the words are unchanged, but at 360 px they may break with a hyphen, and the last column is no longer cut off.
- First card label "Source-based question": the default source chip was so long that "3 MARKS" was cut off at 390 px.

## Needs

- The question table in the card overflows at 360 and 390 px when its headings are long: the player gives it no way to shrink or wrap (here the lesson uses soft hyphens). The player could allow hyphenation or a smaller font in `table.qtb`.
- A question-table cell that holds `[[key|…]]` markup is not right-aligned as a number (`isNum` sees the markup). Worked round by marking every number cell.
- At 360×640 the four-option answer card of asks 1 and 3 covers the table rows; the student has to scroll the board up to see the cells. At 390×844 the rows show above the card.
- (Round 1, screen review) When an ask card opens after a question card that is taller than the board, the view jumps to the card's top and hides the cells Sir has just marked: in s04 the decennial growth rows 1921 to 1951 at 390×844 and the whole table body at 360×640; in s02 the table body at 360×640. `ensure()` should keep the last marked piece in view (as `peek()` does). The `question` block has no "table only" option (`only` works on `subs`, not `parts` + `table`). Lesson fallback used: the s04 prompt names the column ("Decennial growth, 1911 to 1951: …") and the options are shorter. Logged in `pipeline/KNOWN-ISSUES.md`.
- (Round 1, screen review) The "Earlier boards · N" pill overlaps the top line of text at 360×640, and the end card opens before the `remember` tips are written. Logged in `pipeline/KNOWN-ISSUES.md`.

## Reshaped for rules version 2 (21 December 2026)

The teachers' review (`pipeline/rules/teacher-review.md`) sets 3 marks = at most 150 s of voice and 2 or 3 asks, the first within 20 s.

- **Before:** 223 s of recorded voice, 5 asks (lightning, pick, tiles, catch, mcq), the first after 40 s.
- **Now:** 93 s of recorded voice on the main path, 2 asks (tiles, mcq), the first at 13 s. One section a part; each ends with its exam line and its mark.
- **Cut:** the lightning warm-up; the pick of four column pictures (`fig_cols`, decorative icons); the catch on the question's
  table (19 px cells); every ask that only reads a figure off the table (the outsider test): "which cell tests Rohan's claim",
  "which answer has both the trend and a reason". 4.3 has no ask: its trend is read off the bars and its reason is a plain
  NCERT fact, and "migration" as a wrong option would have been marked wrong although it is true.
- **Ask 1 (4.1, tiles):** 6.45, 41.42 or 59.5. The definition of the level of urbanisation is *not* on the board before the ask:
  the student must know it is the percentage of urban population to total population (not the growth column), and that the
  rise is a difference in percentage points (not the 59.5 per cent rise). The definition and the working are written after.
- **Ask 2 (4.2, mcq, the decision the part is marked for; changed after the ask review, `review/ask-review-1.md`):**
  "Is Rohan correct? Tap the reason from the table." It is asked before Sir reads the 1911 rows. The two wrong options are the two
  columns that really fell in 1911: the towns (Rohan's own reason; towns are not people) and the level of urbanisation
  (10.84 to 10.29: a share, not the population). The student must know that the level is a share. The proof (−12, +0.35%, −0.55)
  and Sir's lines come after the answer. The first version of this ask ("the urban population rose, yet its level fell: why?")
  failed the review: the prompt and the definition on the board left one option. That idea is now one blue line under point 4.2,
  with no ask; `make_lesson.py` checks it from the table's own figures (total population +5.7 per cent against +0.35).
- **Figures:** `fig_ba` lost its two clip-art icons (houses, people) and gained the third row (level of urbanisation 10.84% to 10.29%);
  each change (−12, +0.35%, −0.55) has its own column on the right, free from the start. `fig_gr` lost its houses icon.
- **Taps:** "By how many percentage points did the level rise? Tap a value." and "Is Rohan correct? Tap the reason from the table."
  The excerpt of the table (ask 1) and the three rows of 1911 (ask 2) stay in view above the card at 360 x 640.
- compare.py warns that the lesson has no signature interaction (pick, catch, two…): the ones the old lesson had were the asks that failed the outsider test.

### After the final check (21 Dec 2026)

Applied the four fixes of `review/final-check.md` and its two polish points.

1. s04 (4.2): before the ask the board holds only Rohan's claim as one written line and the question's own two rows ("From the table: 1901 and 1911", all five columns). Prompt: "Is Rohan correct? Tap your verdict and the column that decides it." Options: "Yes, by the Towns/UAs column" · "No, by the Urban population column" (right) · "Yes, by the % of total population column". No option carries a figure. The two nudges and the hint are the checker's. Figure `ba` and its three rows come only after the right answer; the change marks stay in s05.
2. Title: "Twelve fewer towns in 1911" (the old title named the answer).
3. s04 praise: the English of "Wah!" is "Right!".
4. End lines: "Level of urbanisation: a share, not a count"; the end card line is "The level is a share of the total population."

Polish: `fig_ba` writes the level's change as "−0.55 points" (two lines); the s02 hint is now a question ("Level kis cheez ka percentage hai? Us column ki do figures lo.").
