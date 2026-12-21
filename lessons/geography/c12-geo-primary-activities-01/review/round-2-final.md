# Final review, round 2: c12-geo-primary-activities-01

Reviewer: fresh final reviewer. I did not write or fix this lesson.
Read: step09 README, the examiner, content-reviewer and screen-reviewer specs, `subjects/geography/guide.md` §2, §3 and §7, `question.json`, `lesson.json`, `script.md` (exported 18:46, after lesson.json 18:40), `review/round-1-*.md` and `review.md` ("Changes made (round 1)").

## 1. Did the round-1 fixes land?

| Round-1 item | Status | Evidence |
|---|---|---|
| Examiner note 3: s02 "kuch becha nahi jaata" | Landed | s02 say[1]: "...yaani jaanwar family ki apni zaroorat ke liye hain." |
| Examiner note 3: s04 line-1 nudge "ghaas aur paani" | Landed | "Ranch par ghaas fenced parcels ke andar hi hai." |
| Content 1: s03 set-up gave the answer away | Landed | say[1] "Peter ke paas only cattle hain...", say[2] "Par type cattle se decide nahi hota..."; underlines `c2one` 1.35 and `c2perm` 1.75. The dairy warning is now in the dairy nudge. Dairy and mixed are no longer ruled out before the card opens. |
| Content 2: the trap in red | Landed | s06 `write` red at 3.45: "Sheep and cattle appear on both sides, so 'sheep against cattle' is not a difference." (85 characters). Seen under the table at 360 `41`–`44`, 390 `33`–`35`. |
| Content 3: s04 set-up, plus empty board | Landed | say[2] "...par kuch lines sirf ek jaana pehchaana word dekh kar daal di."; `copy` at 2.0. Kabir's lines appear as Sir names him (360 `27`, 390 `21`). |
| Content 4: language | Landed | "moving path", "crops ki farming hai, forest clear karke", "fields hain ya animals", "NCERT kehta hai". |
| Content 5: s01 repeat cut | Landed | s01 opens on "Question do kaam maangta hai..."; highlights `typ` 0.45 and `five` 0.8. |
| Content 6: end, transhumance twice | Landed | Sentence 1 carries the transhumance trap; sentence 3 is "sheep aur cattle dono sides par hain..."; `card_at` 1.35, `remember_at` [1.75, 2.45, 3.3]. |
| Content note C: "Most" → "Many" | Landed | Hook: "Many students write exactly that..." |
| Screen 1: s07 nomadic list said over an unchanged board | Landed | say[1] is now a short bridge with no list. The list is said in the `ok` reply, and row 4 is revealed at `ok:1.0` (360 `50`, 390 `38`). |
| Screen 2: header of the held stacked table jumps [player] | Refused, good reason | The fix belongs in shared `pipeline/player/blocks.css`, which a writer may not edit. It is still visible (360 `37`→`38`, 390 `27`→`28`): the header widths change once and do not cut anything off. It is recorded in `plan.md` → Needs. It is **not yet in `pipeline/KNOWN-ISSUES.md`** (see note A). |
| Screen 3: "5 MARKS" cut off | Landed (rebuild) | "5 MARKS" is fully visible at 360, 390 and 1280. The chip reads "COMPETENCY-BASED QUES…" with an ellipsis. `source.label` is kept equal to `source_text`, which is right. |
| Screen 4: s04 empty board | Landed | Same as content 3. |
| Screen 5: s06 heading under the pill | Landed | Title "Rows 2 to 4". The heading "FIVE BASES, ONE ROW EACH · ROWS 2 TO 4" is on one line, with no pill on it (360 `39`). |

## 2. Checks I ran

- `validate.py`: PASS, 0 errors, 0 warnings, about 6.8 min of speech (408 s, inside 290 to 440 s for 5 marks), 26 clips.
- `compare.py`: PASS, 0 errors, 0 warnings.
- Test runs: the sheets are newer than `index.html` (18:40:09): 390 at 18:42, 360-wrong at 18:44, 1280 at 18:46. `report.json`: all three finished, with 0 errors, overflow, hidden items or size changes (asks 4 / 8 wrong-first / 4; screens 43 / 55 / 41).
- I looked at every sheet: 360x640-wrong sheet0 to sheet4, 390x844 sheet0 to sheet3, 1280x720 sheet0 to sheet3. I also opened 360 `51_2-2-s07-ok` to count the ticks: there are five "✓ 1" after s07, and no sixth.
  - Nothing is cut off or overlapping. The stacked table cells (64 to 113 characters) wrap cleanly at 360. The s07 options run to 3 or 4 lines and fit.
  - No answer is visible before its ask: the naming lines are at `ok:1.55` and `ok:1.75`, the export and fence underlines come in the praise, row 4 is at `ok:1.0`, and the table never shows unrevealed rows.
  - There is no Devanagari on screen.

## 3. The copy, marked again

At the end, the board shows:
1. (s02, ok) "Case 1 shows **nomadic herding (pastoral nomadism)**" + (s03, ok) "and Case 2 shows **commercial livestock rearing (ranching)**." Joined with a space, the two lines equal `model_answer[0]` exactly. They carry no mark, as the bank's note says.
2. Table t1, `compare`, `stack`, `hold`, cols = `answer_tables.cols`, rows = `answer_tables.rows` (Python: True). There is one reveal a row, in the bank's order 0 to 4, each with `"mark": "1"`.

| Model answer line | On the copy? | Note |
|---|---|---|
| Naming line (no mark) | Yes | Character for character; both terms bold |
| Purpose (1) | Yes, s05 reveal [0] | Identical to the bank |
| Movement (1) | Yes, s06 reveal [1] | Identical |
| Capital and method (1) | Yes, s06 reveal [2] | Identical |
| Animals (1) | Yes, s06 reveal [3] | Identical |
| Main areas (1) | Yes, s07 reveal [4] after the ask | Identical |
| (Five points, 1 mark each) | Yes | Marks 1+1+1+1+1 = 5 = question marks |

Every number recomputed in Python:
- The marks sum to 5.
- Five rows; each `model_answer` line 2 to 6, split at " | ", equals its table row.
- The commercial Main areas list has 5 countries, which matches Sir's "yahi paanch countries".
- Kabir's six lines are each a word-for-word piece of exactly one side. The examine key ✓ ✗ ✗ ✓ ✓ ✗ matches the side each line comes from (nomadic: 1, 4, 5; commercial: 2, 3, 6).
- "Sheep and cattle appear on both sides": both cells of the Animals row name sheep and cattle (True).
- "Dono naam aur chaar rows tumne khud decide kiye": the student decided both names, plus Movement, Capital and method and Animals (through the examine) and Main areas (s07). That is 4 rows (True).
- The copy is 179 words. That is above the guide's 120 to 150, but all of it is the teachers' wording, which may not be shortened.

Format against the guide:
- `%` and "percent" appear nowhere.
- Names are as the bank writes them: South-west Africa, tundra region of Eurasia, United States of America.
- The scoring terms are bold in the opening line.
- Wrong options are real neighbour lists from NCERT Ch 4 (grain farming grasslands, dairy regions), and both are wrong.
- Reviewer's list §7: items 3, 5, 8, 9 and 14 are OK; the rest do not apply.

## 4. Remaining problems

None that needs a lesson fix. There is no wrong fact or number, no missing mark-earning line, no broken or cut-off screen and no answer given away.

Notes for the orchestrator (no lesson change):
- A. [player] The header of a held `stack` compare table changes from auto widths to 50/50 on the first reveal (360 `37`→`38`). Add it to `pipeline/KNOWN-ISSUES.md` with the CSS suggested in `plan.md` → Needs (`.tb.stkd table{table-layout:fixed;width:100%} .tb.stkd th{width:50%}`). It is only in plan.md now.
- B. [player] The row ticks of a `stack` compare table gather in one strip at the table's foot. The count is right. Same note as round 1.
- C. [player, known] The end card opens while the "traps" list is still being written (360 `53`/`54`, 390 `41`/`42`). This is already in KNOWN-ISSUES.md; check it in the video.
- D. [guide] `subjects/geography/guide.md` §3 still says a stacked layout "is not built yet". Refresh it.
- E. s07: when row 4 is inserted into the held table, the red trap line below it moves down one row height. That is the board growing, not a size change (`sizeChanges` 0). Watch it in the video.

Final verdict: PASS
