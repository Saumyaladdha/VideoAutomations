# Round 2: final review, c12-pol-bipolarity-03

Reviewer: a fresh final reviewer (did not write or fix this lesson). This round does the examiner, content and screen checks together.

Read: step09_review/README.md, the agents examiner / content-reviewer / screen-reviewer, subjects/political-science/guide.md sections 2, 3, 7, question.json, lesson.json, script.md (exported 18:46, after the lesson.json of 18:39), review/round-1-*.md, review.md.

## 1. Round-1 fixes: did they land?

| Round-1 item | In lesson.json now | Seen on screen | Landed? |
|---|---|---|---|
| Examiner observation: s03 "After December 1991" note not green | `"color": "navy"` | 390 `14_0-2-s03-ok`, 360 `16_0-2-s03-ok`: dark ink, red "Before" line below | ✓ |
| Content 1: end.say[2] + remember[1] true for all three points | "Har reason me heading, fact, phir use kholo, jaise kisko kya benefit mila…"; remember[1] "Each reason: heading, fact, then open it up" (43); s08 praise 1 "Examine ka matlab hai reason ko kholna…" | 390 `46_end`, 360 `56_end` | ✓ |
| Content 2: s05 option `one` nudge, no "abhi" | "Vision us duniya ka hai jo dono banana chahte hain, phir socho." | 360 `24_1-1-ask` | ✓ |
| Content 3: s09 ok_say[1] "NCERT me" → "Is answer me" | "Is answer me Russia ka ek benefit hai…" | 360 `49_after-s09` | ✓ |
| Screen 1: s02 rows ≤ 24 chars | "Soviet aid: Bhilai plant" (24), "More than 80 agreements" (23, hedge kept) | Whole inside the box at 360, 390, 1280 (`1280/11_ask-s03`) | ✓ |
| Screen 2: question chip label | `"label": "CBQ · Teachers' bank"` | "6 MARKS" on the chip line inside the card at all three sizes | ✓ |
| Screen 3: s09 empty board | two `sm` working lines at 0.6 and 2.3, default ink (not the copy's blue) | 390 `35`/`36`, 360 `43`/`44`: board changes during say 0–2; point 3 still at `ans` | ✓ |
| Screen 4: s09 sort fits at 360 | prompt "Where does each fact go?"; cards Oil needs / Arms market / Cryogenic rocket / Nuclear energy | 360 `46_ask-s09`: both bins and all four cards in two rows | ✓ |
| Screen 5: s08 option B one line | "Nothing: the fact is enough"; option A shortened to "Who gains, on which issues" | 360 `37`–`41`: all three options one line, ✗ icon fits | ✓ |
| Screen 6: s10 closing line earlier | `at` 5.1 | 360 `54_3-1-s10`: closing line fully written while Sir reads it | ✓ |

All ten items landed; none was refused.

## 2. Checks run

- `validate.py c12-pol-bipolarity-03`: PASS, 0 errors, 0 warnings, pattern `T T A:mcq T A:mcq T T A:mcq A:sort T`, 6.8 min, 27 clips.
- `compare.py c12-pol-bipolarity-03`: PASS, 0 errors, 3 variety warnings (predict-then-see on a sort; compare-answers shared with -02; compare-answers in 2 of 3). The same three as round 1, justified in plan.md s6. Not a blocking item.
- Test runs: index.html 18:39:54; first screen of the oldest run 18:39:55, sheets 18:42 (360), 18:44 (390), 18:46 (1280). All newer than the build, so no rebuild was needed. report.json: 360x640 wrong-first 57 screens, 390x844 47, 1280x720 43; every run finished, 0 errors, 0 overflow, 0 hidden, 0 size changes; every ask found, and the wrong-first run took each wrong path.
- Contact sheets: I looked at all 13 (390 sheet0–3, 360 sheet0–4, 1280 sheet0–3) and opened `1280x720/11_ask-s03.png` and `41_3-1-s10.png` at full size.
  - Nothing is cut off, overlapping or wrapping badly. The ✓2 marks sit level on the last line of each point at all sizes.
  - No answer shows before its ask: the s03 highlight and tick come at `ans`, point 1 at `ans`, the India-benefits lines at `ok:`, point 3 at `ans`.
  - No Devanagari on screen (also checked in Python over every non-voice field).
  - Two shared-player issues remain, both already in KNOWN-ISSUES and not lesson faults: the "Earlier boards" pill over the top line, and the end card opening before remember tips 2 and 3.

## 3. The copy marked against the teachers' model answer

| Model answer line | On the copy | Note |
|---|---|---|
| Opening ("India has maintained … The main reasons are:") | s04, 2 lines, word for word | no mark; "Ans." left out |
| 1. Shared vision of a multipolar world | s05 point + s06 wrap line, word for word | mark 2 on the last line |
| 2. Strategic and political cooperation | s07 point + s08 two wrap lines, word for word | "More than 80" kept, 2001; mark 2 on the last line |
| 3. Cooperation in defence, energy and science | s09 point + s10 two wrap lines, word for word | the bank's "one of the largest markets" kept (guide 7.12); mark 2 on the last line |
| Closing ("Thus, mutual benefit, …") | s10, word for word | no mark |

Recomputed in Python:
- Each joined point body is identical to the bank text, and each head is the bank head plus ":".
- Opening and closing are identical.
- Marks: 2 + 2 + 2 = 6 = the question's marks, on lines 3, 6 and 9 of the copy only.
- Heads are 6, 4 and 6 words (36, 36, 43 characters; limit 48). Point bodies are 134, 132, 136 (limit 200). Wrap lines are 62 to 106 (limit 110).
- The copy has 180 words.
- Numbers on the copy are only 80 (with "More than") and 2001.
- Spoken numbers: 1991 → "उन्नीस सौ इक्यानवे", 80 → "एटी", 2001 spelled out; no digit in any `dev`.

Guide section 7: years ✓, headings ✓, count of three ✓, marks ✓, not reworded ✓, the turn "after the disintegration" caught in s03 ✓, USSR before / Russia after December 1991 ✓, number not sharpened ✓, no side taken ✓.

Asks:
- s03: the key is Aman, which is right.
- s05: the key is "Several powers that co-exist", NCERT's multipolar.
- s08: the key is "Who gains, on which issues".
- s09: Oil needs, Cryogenic rocket and Nuclear energy go under India benefits, and Arms market under Russia benefits, as the bank's point 3 places them.
- Every wrong option is a real mistake, and every nudge ends "phir socho" without giving the answer.

## Remaining problems

None that is a wrong fact or number, a missing mark-earning line, a broken or cut-off screen, or an answer given away.

Note (no fix): the two s09 working lines sit in the Reason 3 part, above point 3. They are in the default ink, not the copy's blue, so they read as Sir's working, not as copy lines.

Final verdict: PASS (0 fixes)
