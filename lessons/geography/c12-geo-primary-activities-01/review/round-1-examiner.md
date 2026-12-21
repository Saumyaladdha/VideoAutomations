# Examiner review, round 1: c12-geo-primary-activities-01

Question: Geography, Class 12, Ch 4 Primary Activities, teachers' bank Q4, 5 marks, `compare-or-differentiate`, format `table`.
Read: question.json (question, model_answer, answer_tables), lesson.json, script.md, subjects/geography/guide.md sections 2, 3, 7, pipeline/rules/exam-first.md, formats.md, test screenshots at 1280x720 (end of s04, s06, end).

## 1. The copy as the board shows it at the end

| # | Scene | Block | Text | Mark |
|---|---|---|---|---|
| 1 | s02 (after the right answer, `ok:1.55`) | write wrap, blue | Case 1 shows **nomadic herding (pastoral nomadism)** | none |
| 2 | s03 (after the right answer, `ok:1.75`) | write wrap indent, blue | and Case 2 shows **commercial livestock rearing (ranching)**. | none |
| - | s04 | copy (ask prop, labelled "Kabir's answer") | in search of pastures and water / only moved from one fenced parcel / run on a scientific basis / carried on by tradition / A wide variety of animals / only one type of animal is reared | (not part of the answer) |
| 3 | s05 | table compare, stack, hold, id t1 | cols: Basis · Nomadic herding · Commercial livestock rearing | |
| 4 | s05 reveal [0] | row | Purpose · It is a primitive subsistence activity. Herders rely on animals for food, clothing, shelter, tools and transport. · It is a commercial activity. Meat, wool, hides and skin are exported to different world markets. | 1 |
| 5 | s06 reveal [1] | row | Movement · Herders move from one place to another with their livestock in search of pastures and water. · It is practised on permanent ranches. Animals are only moved from one fenced parcel to another. | 1 |
| 6 | s06 reveal [2] | row | Capital and method · It is carried on by tradition with the help of natural pastures. · It is more organised and capital intensive, and is run on a scientific basis. | 1 |
| 7 | s06 reveal [3] | row | Animals · A wide variety of animals is kept in different regions, such as cattle, sheep, goats, camel, yak and reindeer. · It is a specialised activity in which only one type of animal is reared, such as sheep, cattle, goats or horses. | 1 |
| 8 | s07 reveal [4] (after the right answer, `ok:1.45`) | row | Main areas · North Africa to Mongolia and Central China, tundra region of Eurasia, South-west Africa and Madagascar. · New Zealand, Australia, Argentina, Uruguay and United States of America. | 1 |

Marks on the copy: 1 + 1 + 1 + 1 + 1 = 5 (checked in Python) = question marks 5.

## 2. Model answer line → on the copy? → note

| Model answer line | On the copy? | Note |
|---|---|---|
| Case 1 shows **nomadic herding (pastoral nomadism)** and Case 2 shows **commercial livestock rearing (ranching)**. (no mark) | Yes, items 1 + 2 | The two write lines joined with a space equal the bank's line character for character (Python). No mark, as the bank's note says ("the opening line that names the two types carries no separate mark"). Both terms bold, as the bank bolds them. |
| Purpose row (1) | Yes, item 4 | Basis and both cells identical to answer_tables row 0. |
| Movement row (1) | Yes, item 5 | Identical. |
| Capital and method row (1) | Yes, item 6 | Identical. |
| Animals row (1) | Yes, item 7 | Identical. |
| Main areas row (1) | Yes, item 8 | Identical. |
| (Five points of comparison, 1 mark each) | Yes | One `reveal` per row, each `"mark": "1"`, rows revealed in the bank's order 0 to 4. |

- Order: naming line first, then table rows in the teachers' order. Same.
- Keywords, names, places: `cols == answer_tables.cols` and `rows == answer_tables.rows` are both True; each model_answer line 2 to 6 split at " | " equals its table row. Nothing shortened, nothing reworded.
- Nothing on the copy the question did not ask for. The only extra block on the board is Kabir's answer card (s04), which is the prop of the examine ask, labelled as Kabir's, under its own part heading "Which side?"; it is not presented as the student's answer.
- Copy length: 177 words, above the guide's 120 to 150 for 5 marks, but every word is the teachers' model answer, which is the answer of record. No change.

## 3. Format against the geography guide

- Guide section 2, "Long: compare (5)": one line naming both, then table Basis · X · Y, 1 a row; "a five-row table (Ch 4 Q4) is 1 a row and the naming line has none". The copy follows this exactly.
- Section 3: comparison is `table` with `"kind": "compare"`, columns Basis, X, Y, `hold` and one `reveal` per row. Yes. Scoring terms in NCERT's words, bold, in the opening line. Yes.
- Cells run 64 to 113 characters; the guide says never shorten them. Not shortened. The lesson uses `"stack": true`, which schema.md now documents (basis as a band, two sides under it). Guide line 143 still says "A stacked layout for long cells is not built yet" and asks for a new part heading after every two rows; that rule predates the stack layout. Not a lesson fix: the guide line should be refreshed (see notes).
- Place names as NCERT and the bank write them: "South-west Africa", "tundra region of Eurasia", "United States of America". No "etc.", no `%`, no numbers to format.
- Reviewer's list (section 7): item 3 (marks follow the note, 1 a row) OK; item 5 (table, Basis column, no repeated basis, cells not shortened) OK; item 9 (facts are NCERT's) OK; item 14 (ask tests recall of a figure) not hit: the s07 ask is a choice between three NCERT region lists from the same chapter, a real confusion, not a number.

## 4. Numbers and facts

- No figures in the answer. Python checks: marks sum 5, reveal order [0],[1],[2],[3],[4], copy text identical to the bank.
- Facts in Sir's lines checked against the model answer and NCERT Ch 4:
  - "animal rearing is practised either at the subsistence or at the commercial level": NCERT. OK.
  - Transhumance = plains to mountain pastures in summer and back in winter, a movement: NCERT. OK.
  - Dairy farming = rearing of milch animals for milk; mixed farming = crops and animals together: NCERT. OK.
  - Ranch divided into fenced parcels, animals moved from one parcel to another; exported meat, wool, hides and skin: NCERT / model answer. OK.
  - Grain farming grasslands (Prairies, Pampas, Velds, Downs) and dairy regions (North Western Europe, Canada, South Eastern Australia, New Zealand, Tasmania) used as wrong options: both NCERT lists of the same chapter. OK.
  - s06: "sheep and cattle are in the cells of both sides": true, both cells of the Animals row name sheep and cattle. OK.

## 5. The asks

| Scene | Kind | Right answer | Wrong options are real mistakes and wrong? | Already on the board? |
|---|---|---|---|---|
| s02 | mcq "Case 1 shows which type?" | Nomadic herding: right | Transhumance (the movement, not the type: the trap of this question) and Shifting cultivation (crops, not animals): both wrong and real | No: the naming line is written only after the right answer (`ok:1.55`). |
| s03 | mcq "Case 2 shows which type?" | Commercial livestock rearing: right | Dairy farming ("only cattle", "permanent farm") and Mixed farming: both wrong and real | No: line 2 and the "fenced parcels" / "sent to other countries" underlines come only in the praise. |
| s04 | examine, 6 lines for the nomadic column | ✓ lines 1, 4, 5; ✗ lines 2, 3, 6 | Line 2 "only moved from one fenced parcel" is the real "moved = nomadic" slip; 3 and 6 are the commercial side. Every key is correct against the table rows | No: the table rows are revealed only in s05 to s07. |
| s07 | mcq "Which list completes the commercial side?" | NZ, Australia, Argentina, Uruguay, USA: right | Grain-farming grasslands, dairy regions: wrong, and the mix-up Sir names | No: row 4 is revealed only after the right answer (`ok:1.45`). |

Student decisions cover 4 of the 5 mark-earning rows (rows 2 to 5) and both names; Sir writes the Purpose row. At least half the marked lines are the student's, as exam-first.md asks. 4 asks for 5 marks: within 3 to 5. Speech 7.0 min (420 s): within 290 to 440 s.

## 6. Problems

No mark-earning line is missing or wrong, the marks add up to 5, and no fact or number is wrong. No lesson fix is required.

Notes (no change needed in lesson.json for this verdict):

1. [player] Marks strip, all scenes s05 to s07: the five "✓ 1" ticks gather in one strip at the foot of table t1 (see test/1280x720/35_2-1-s06.png, 43_2-2-end.png), not beside each row as exam-first.md describes ("the mark appears beside the line with a tick"). The total is right and this is how `marksStrip` in pipeline/player/blocks.js draws table marks for every lesson, so it is not a fix for this lesson. Suggest for KNOWN-ISSUES.md: in a `stack` compare table, draw a row's tick at the right end of its basis band.
2. [guide] subjects/geography/guide.md section 3, "Limits of the board": the line "A stacked layout for long cells is not built yet ... start a new part (`heading`) after every two rows" is out of date now that schema.md documents `"stack": true`. Refresh the guide line so later reviewers do not flag lessons that use stack.
3. [content, minor, optional] s02 sentence 2: "yaani kuch becha nahi jaata" ("so nothing is sold") goes a little beyond the case and NCERT, which say only that herders rely on the animals for their needs. Optional wording: "yaani jaanwar family ki apni zaroorat ke liye hain". s04 line-1 nudge "Ranch par ghaas aur paani fence ke andar hi hai": NCERT speaks of grass in the fenced parcels, not water; optional: "Ranch par ghaas fenced parcels ke andar hi hai". Neither touches the copy.

Examiner verdict: PASS

Fixes: none.
