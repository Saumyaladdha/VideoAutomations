# Round 2, final review: c12-math-vectors-01

Reviewer: a fresh final reviewer. I did not write or fix this lesson.

Read:
- step09_review/README.md;
- the examiner, content-reviewer and screen-reviewer briefs;
- subjects/maths/guide.md, sections 2, 3 and 7;
- question.json, lesson.json, script.md;
- review/round-1-examiner.md, round-1-content.md, round-1-screen.md and review.md.

## 1. Round-1 fixes: did each one land?

| # | Round-1 fix | Status | Evidence |
|---|---|---|---|
| C1 | s02 nudge for line 2 → "PQ ko 2:1 me divide karna matlab pehle PR, phir RQ, phir dekho." | Landed | lesson.json `s02.ask.lines[1].say[0]`, in hi, dev and en; script.md |
| C2 | intro[0] → "Drone ke route par ek checkpoint mark karna hai, aur control station ko uski exact position chahiye." | Landed | lesson.json `intro[0]`, in hi, dev and en |
| S1 | Hence line out of the s04 praise and into its own scene s05, with no card open | Landed | s05 "The last line": write at 0.3 with mark 1, `show ans` at 0.85. The s04 `ok_say` is down to 3 sentences, and the s04 board ends at `= 3î+3k̂` |
| S2 | Hence line on one row, no `wrap` | Landed, with different wording, and the reason holds | "Hence, R's position vector is 3î+3k̂." The reviewer's 41-character line was over the 40-character limit for a marked line. The new wording keeps "Hence" and the full value. In my slow-rate run (below), the caps sit on their own row at 360 and 390, and nothing touches the row above |
| S3 | s01 "Let" line without `wrap` | Landed | 360 `06_0-0-ask.png`: one row, both arrows and all six caps whole, clear of the card |
| S4 | Shorter question label so "2 MARKS" fits | Landed, with a different label, and the reason holds | Block label "Case-based · teachers' bank". "2 MARKS" sits inside the card at 360 (`06`) and 390 (`00`–`06`). The top-level `source.label` stays as question.json gives it |
| S5, S6 | [player] the inline vector breaks at 390; "(III) (A)" in capitals | Correctly refused for the lesson (shared player) | Logged under "Needs" in plan.md. **Not yet in pipeline/KNOWN-ISSUES.md**: the orchestrator should copy the four items there (see the notes below) |
| minor | Dotless ı under the cap in the figure's `ans` label | Landed | The SVG `ans` group uses U+0131 |

## 2. Checks run

- `validate.py c12-math-vectors-01`: PASS, 0 errors, 0 warnings. Pattern T A:examine T A:mcq T, 16 clips.
- `compare.py c12-math-vectors-01`: PASS, 0 errors, 0 warnings. Compared with 2 lessons.
- **The three test runs are fresh.**
  - index.html was built at 18:26:34.
  - The sheets were made at 18:27:35 (390x844), 18:28:42 (360x640-wrong) and 18:29:44 (1280x720), all newer.
  - All three `report.json` files say finished, 0 errors, 0 overflow, 0 hidden and 0 size changes. The 360 run marks Aman's line 3 wrong first and taps `nodiv` first, then recovers.
- **Every sheet was opened:** 390 sheet0–1, 360 sheet0–2 and 1280 sheet0–1. Single screens were opened at 390 `18_1-3-end` and 1280 `18_1-3-end`.
- **What the standard 3x runs cannot show.** They capture s05 only at its first instant (390 `17`, 360 `24`, 1280 `17`), before the Hence line is written at 0.3. So no contact sheet shows the Hence line. To check fix S1 I ran a slow-rate test (`--rate 1 --from 1`, at 360x640 and 390x844) on a **copy** of the lesson in the scratchpad, so the lesson's own `test/` folder was not touched.
  - 360 `29_1-3-s05` and 390 `29_1-3-s05` show the figure pinned, then `= 3î+3k̂`, then "Hence, R's position vector is 3î+3k̂." in green with ✓1.
  - That screen has no card open, and Sir's second sentence ("Doosra mark isi line par hai.") holds it on screen.
  - The only "too wide" items in the slow run are Aman's three lines. That is the known false alarm: in `09_after-s02` the three lines and their ✓/✗ boxes fit at 360.
- **Screens.** Nothing is cut off, overlapping or in Devanagari.
  - No answer shows before its ask. `w2`, `w1` and the status line come after the examine. The `9î+0ĵ+9k̂` line, `3î+3k̂`, the Hence line and the figure's `ans` label come after the mcq.
  - The mcq options fit their tiles at 360, including the small 4/3.

## 3. The copy against the teachers' model answer

| Model answer line | On the copy | Note |
|---|---|---|
| Let p⃗ = î+2ĵ−k̂ and q⃗ = 4î−ĵ+5k̂. | s01, blue write | Same words, signs and order |
| (iii) (a) | s03 heading | On its own line. No OR |
| Position vector of R, dividing PQ internally in the ratio 2:1, | s03 write (wrap) | Word for word |
| = {2q⃗+1⋅p⃗ / 2+1} | s03, indent, **[1]** | The 2 is on q⃗. This is the set-up mark (guide §2) |
| = {(8î−2ĵ+10k̂)+(î+2ĵ−k̂) / 3} | s03, indent | Same brackets and signs. Every cap is drawn |
| = {9î+0ĵ+9k̂ / 3} | s04, after the right answer | Keeps 0ĵ |
| = 3î+3k̂ [2] | s04, after the right answer, green | Same value |
| (guide §7.14: the part ends "Hence, …") | s05, green, **[1]** | "Hence, R's position vector is 3î+3k̂." No unit is needed |

- Marks: 1 + 1 = 2, which matches question.json. No mark-earning line is missing, and nothing is on the copy that the question did not ask for.
- The order is the same as the model answer.
- The format follows the guide: arrows and caps everywhere (§7.8), stacked fractions, a real "−", exact values, one operation per line, and marked lines of 40 characters or fewer.
- The question card is word for word as question.json once the `[[id|…]]` marks are removed (checked in Python).

## 4. Numbers recomputed (Python, exact fractions)

- 2q⃗ = (8, −2, 10) ✓
- 2q⃗+p⃗ = (9, 0, 9) ✓
- ÷3 gives (3, 0, 3), so 3î+3k̂ ✓
- PR = (2, −2, 4) = 2·RQ = 2·(1, −1, 2), so the ratio really is 2:1 internal ✓
- **Wrong options are real mistakes:**
  - `9î+9k̂` is the sum without dividing by 3 ✓
  - `3î−{4/3}ĵ+3k̂`: the ĵ terms taken as (−2−2)/3 = −4/3, a sign slip ✓
- **Aman's line 3**, (2p⃗+q⃗)/3, gives (2, 1, 1), which puts R nearer P. It is a real mistake and is correctly marked ✗.
- **End challenge** (ratio 1:2): (q⃗+2p⃗)/3 = (2, 1, 1), which equals Aman's line 3. The clue is true.
- **Figure:** R is at x = 760/3 = 253.33, and the cuts are at 146.67 and 253.33, which matches the SVG ✓
- **Praise arithmetic** "8 plus 1, 9; minus 2 plus 2, zero; 10 minus 1, 9" ✓

## 5. Remaining problems

None that needs a lesson fix: no wrong fact or number, no missing mark-earning line, no broken or cut-off screen, and no answer given away.

## Notes for the orchestrator (not lesson fixes)

- **[player] End card covers the Hence line.** On the "Lesson complete" screen (390 `18_1-3-end`, 1280 `18_1-3-end`), the board glides back so that the card covers the lower copy lines, including the Hence line. The finished copy is now seen at rest in s05, so this does not block the lesson. It is shared end-card behaviour, close to KNOWN-ISSUES line 19.
- **[player] Items for KNOWN-ISSUES.md.** Copy the four player items from plan.md "Needs" into pipeline/KNOWN-ISSUES.md:
  - wrapped-write accent height;
  - the card head wrapping the marks;
  - nowrap for inline maths in the question card (390 still shows "4" / "î−ĵ+5k̂");
  - "(III) (A)" in capitals.
- **[test] The 3x runs never show s05's Hence line.** test.js takes its s05 shot before the 0.3 write. The video round should confirm the line on screen with the voice.

Final verdict: PASS
Fixes: none.
