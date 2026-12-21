# Final review, round 2: c12-pol-bipolarity-01

Reviewer: fresh final reviewer (did not write or fix the lesson). Read: step09 README, examiner / content-reviewer / screen-reviewer specs, subjects/political-science/guide.md sections 2, 3, 7, question.json, lesson.json, script.md, review/round-1-*.md, review.md, pipeline/KNOWN-ISSUES.md.

## 1. Round-1 fixes: did they land?

| Round-1 fix | Status | Where checked |
|---|---|---|
| Examiner 1 / Content 3: USSR word card wrong fact and order leak | Landed: `words[1][2]` = "Event (iv) is its disintegration." True, names no order, no year | lesson.json `words` |
| Examiner 2: "Gen. Secretary" -> "General Secretary" | Refused, good reason: at 1280x720 the row already runs to the slot edge with "Gen." (test/1280x720/08_after-s02.png); "General" was cut at "Secretar" in the writer's retest, and `slots` rows cannot wrap. Logged in pipeline/KNOWN-ISSUES.md line 14 (content fix 4). Not a wrong fact; the event is identified and the year chain and answer line are complete | lesson.json, KNOWN-ISSUES.md, 1280 screenshot |
| Content 1: s02 nudge for (iii) gave away Gorbachev-before-Wall | Landed with the reviewer's exact wording | lesson.json s02 lines[2].say; 360 `09_after-s02` |
| Content 2: s03 nudge for (C) said "middle pair swapped" | Landed with the reviewer's exact wording | lesson.json s03 option c |
| Content 5: pay off the predict hook | Landed: "Zabardast!" / "Guess C tha?" / "Wahi trap tha: ..." (split into three entries for validate) | lesson.json s03 option b; 360 `20_after-s03` |
| Content 6 (optional): vary s01 opening | Landed: "Command do hisson me hai: ..."; marks retimed to 0.32 / 0.78 | lesson.json s01 |
| Screen 1: "December" torn from "1991" at 360 | Landed: two blue writes `1917 → 1985 → November 1989 →` (ok:2.2) and `December 1991` (ok:2.76); same clean break at 360, 390 and 1280 | all three sheets |
| Screen 2: heading "... pick the option · The option" | Landed: scene title "Match"; heading "ARRANGE, THEN PICK THE OPTION · MATCH" on one line at 360 and 390 | 360 `14_1-1-s03`, 390 `10_1-1-s03` |

## 2. Checks run

- `validate.py`: PASS, 0 errors, 0 warnings, 15 clips.
- `compare.py`: PASS, 2 peers in the chapter, 0 errors, 0 warnings.
- Tests: index.html 18:23; sheets 18:24 (390x844), 18:25 (360x640-wrong), 18:26 (1280x720), all newer, so no rebuild was needed. All three report.json: finished, 0 errors, 0 overflow, 0 hidden, 0 size changes, every ask found (360 run: one wrong order plan, then right; A wrong, then B).
- Contact sheets, all looked at (390 sheet0/1, 360 sheet0/1, 1280 sheet0/1 plus 1280 `08_after-s02.png`, `13_after-s03.png` at full size):
  - question card fits;
  - marks sit on their words;
  - no years before Ask 1;
  - slot rows one line each at every size;
  - year chain breaks cleanly;
  - answer line written only at `ans`, one line, tick 1 at the right;
  - the end title and two remember lines fit;
  - no Devanagari;
  - no jumps.
  - Nothing broken, cut off or given away.

## 3. The copy, marked again

| Model answer line | On the copy | Note |
|---|---|---|
| Ans. (B) (ii), (i), (iii), (iv) [1] | `Answer: (B) (ii), (i), (iii), (iv)` green, mark 1, at `ans` | Full string (guide 7.7); "Ans." dropped as guide 2 says; mark on the answer line only |
| Socialist Revolution in Russia (1917) | slot 1 + `1917` in the chain | ✓ |
| Gorbachev became General Secretary (1985) | slot 2 "(i) Gorbachev became Gen. Secretary" + `1985` | "Gen." is the logged slot-width limit (see above) |
| fall of the Berlin Wall (November 1989) | slot 3 + `November 1989` | ✓ bank words, NCERT month-year |
| disintegration of the USSR (December 1991) | slot 4 + `December 1991` | ✓ "USSR", no dots |

Order is the same as the model answer. The total is 1 mark, as the question gives. Nothing is on the copy that the question did not ask for.

Numbers recomputed in Python:
- Sorted by date: (ii) 1917, (i) 1985, (iii) 1989, (iv) 1991, so the order is (ii), (i), (iii), (iv). Only (B) matches.
- (B) and (C) are the only options with the same first and last event, so the s03 sentence "two options have the same first and last number" is true.
- The gaps are 68, 4 and 2 years.
- The answer line is 34 characters, under the 40 at which it would have to wrap.

Facts:
- The years match guide 7.1.
- "USSR" or "Soviet Union" is used before December 1991, and "Russia" only for the 1917 revolution (the bank's wording) and for the UN seat after December 1991.
- The wrong-option nudges are true, and none of them states the answer.

## 4. Remaining problems

None that blocks.
- Nit, no action now: s02 slot (i) keeps "Gen." for "General" until `slots` rows can wrap (KNOWN-ISSUES.md). Restore "General Secretary" when the player is fixed.
- The end card "Russia took over the USSR seat in the UN" (`card_at` 2.55) is not caught in any test shot. The video reviewer should check that it fits.

Final verdict: PASS
