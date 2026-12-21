# Screen review, round 1: c12-eco-national-income-03

Economics, Class 12, "Higher GDP, more per head?" (teachers' bank Q6, 6 marks, format `points`).
Reviewer: screen-reviewer (fresh, not the writer). This is the first round: there is no `review.md` and no earlier file in `review/`.

## What I looked at
- `test/360x640-wrong/sheet0.png` to `sheet5.png` (67 screens, wrong answer first)
- `test/390x844/sheet1.png` to `sheet3.png` (52 screens)
- `test/1280x720/sheet1.png`, `sheet3.png`, `sheet4.png` (50 screens; the phone-width column, same layout as 390)
- Single screenshots: 360 `21_1-1-s03`, `42_3-0-s05`, `66_end`; 390 `27_2-0-s04`
- All three `report.json` files: each run finished, with no errors, no overflow, nothing hidden and no size changes. All 5 asks were found at all three sizes.

## Checklist (screen items)
| Item | Result |
|---|---|
| No answer visible before its ask | ✗ The s03 scene title "Money with nothing in return" is printed in the part label just before the s03 ask, whose right option is "No good or service is given in return" (fix 1). The s06 heading "Reason 2: who gets it" points straight at option B (fix 5). Every other result appears only after its ask: point 1 at `ok:` (s02), point 2 (s03), "(ii) Refuted" and the verdict (s04), the population point and its example (s05), and the distribution point (s06). |
| No Devanagari on screen | ✓ |
| Long question card at 360x640 | ✓ The two-part card is about 200 px tall. It fits with the part heading in s01, and in s04 with the two students' copies and the ask sheet (360 `35`, `36`). The deciding words (any two, Expenditure method, always, per capita availability, Defend or refute, index of welfare) are marked and readable. |
| Marks badge on the question card | ✗ The source chip fills the card width. "6 M" is clipped past the card's right edge at 390 and 1280 (390 `27_2-0-s04`), and at 360 the badge does not show at all (fix 2). |
| Points (heads, text, marks) | ✓ Heads wrap cleanly ("Expenditure on intermediate goods is / not included") and "✓ 1½" stays on the head's first line. The text wraps inside the margin at 360, and nothing is squeezed or overlapping. |
| Verdict and answer lines | ✓ The green verdict wraps to three lines at 360, with "✓ 1" level with its last line (360 `42`). The indented "so it is not a perfect index of welfare. ✓ 1" sits clear (360 `63`). |
| Tables, accounts, matrices | n/a: this lesson has none. |
| Options | ✓ No option wraps badly. Two-line options (A of s03, B of s02, B of s06) break at a word and stay inside their buttons. The tiles "Falls, +5%, +2%, Same" fit in one row at 360. |
| Empty board while Sir talks | ✗ s03 and s05 show only a heading through three or four sentences and the ask (fixes 3 and 4). s06 is shorter (two short sentences); see fix 5. |
| Crowding | ✓ Each part (Reason 1, Reason 2, Second precaution) starts on a fresh stretch of board, so no screen is crowded. |
| Nothing jumps or vanishes | ✓ The board glides down. The first precaution stays above "Second precaution" (360 `22`), and the population example stays above "Reason 2" (360 `53`). |
| Overlaps | ~ The "Earlier boards · N" pill covers the top line at 360: the part label in 360 `21`, the question card's "always means … availability" in 360 `42`, and "population grows … each person gets" in 360 `65`. This is already listed in `pipeline/KNOWN-ISSUES.md` as [player], so no lesson fix. |
| The lesson reaches the end card | ✓ in all three runs. The end board shows the title and the first remember line, written while the end card is open (360 `66`). Check in the video that lines 2 and 3 land above the card. |

## Problems and fixes

### 1. [lesson] The s03 scene title gives away the s03 answer (blocking)
- **Where:** `test/390x844/18_1-1-s03.png`, where it is clearly readable: "(I) WHAT THE METHOD LEAVES OUT · MONEY WITH NOTHING IN RETURN". Also `test/360x640-wrong/21_1-1-s03.png`, half under the Earlier-boards pill, and 1280 `18_1-1-s03`. Scene s03.
- **What:** The part label adds the scene title, "Money with nothing in return", just before Sir asks "Why is an old-age pension left out?". The correct option is "No good or service is given in return". The student can read the answer off the board.
- **Fix:** In `lesson.json`, rename scene s03's `title` so it names the topic without the reason, e.g. `"title": "Pensions and scholarships"` (or "The government's other payments"). Then re-run the three tests and check 390 `18`.

### 2. [lesson] The question card's marks badge is clipped or hidden
- **Where:** In s01 and s04: 390 `03`–`09` and `27`–`33` ("6 M" sticks out past the card's right border, e.g. `27_2-0-s04.png`), and 1280 the same. At 360 (`00`–`10`, `33`–`41`), the chip "COMPETENCY-BASED QUESTION · TEACHERS' BANK" fills the card width and there is no badge.
- **What:** The student never sees "6 marks" on the card. At 390 the clipped badge looks like a rendering fault. Earlier lessons fixed the same thing in the same way (c12-acc-partnership-basics-01, c12-bst-nature-of-mgmt-03).
- **Fix:** Give both `question` board items (s01 `at: 0` and s04 `at: 0.3`) a short chip label: `"label": "CBQ · Teachers' bank"`. Keep `source.label` as it is. Re-run the tests and check that "6 MARKS" sits inside the card at 360 and 390.

### 3. [lesson] s05: the board stays empty while Sir builds the formula and asks
- **Where:** 360 `43_3-0-s05` to `49_ask-s05`, and 390 `34`–`37`. Scene s05.
- **What:** Under "REASON 1: MORE PEOPLE" the board is blank for the whole scene. Sir says "upar GDP, neeche population, aur dono ka ratio hai per head GDP" (say 2) and then sets the tiles ask, but nothing he says is written. The formula only appears inside the point after the ask.
- **Fix:** At about `"at": 2.4`, add a `write` line of the formula Sir is saying, which does not give away "Falls": `GDP per head = {GDP/Population}`, as a fraction in braces per the guide. Optionally, at `3.5`, add the data line `GDP +5%, population +7%`. Keep the teachers' point and example at `ok:` as they are.

### 4. [lesson] s03: the board stays empty through the salary and pension explanation
- **Where:** 360 `22_1-1-s03` to `29_after-s03`, and 390 `19`–`23`. Scene s03.
- **What:** Under "SECOND PRECAUTION" nothing is written while Sir contrasts the teacher's salary (paid for a service) with the old-age pension, scholarship and unemployment allowance, and names them "transfer payments".
- **Fix:** Write what Sir says as he says it, with no reason that answers the ask:
  - at about `1.5`: `Teacher's salary: paid for a service`
  - at about `2.6`: `Old-age pension, scholarship, unemployment allowance: transfer payments`

  Keep point 2 at `ok:` unchanged.

### 5. [lesson] s06: the heading hints at the answer, then the board stays empty
- **Where:** 360 `53_3-1-s06` to `59_after-s06`, and 390 `41`–`44`. Scene s06.
- **What:** "REASON 2: WHO GETS IT" is the only thing on the board before the ask "Per head GDP rose; most got nothing more. Why?", and it points at option B ("The extra GDP went mainly to a few rich people"). Sir's say 1 also gives that clue aloud. Together the ask needs no thought.
- **Fix:** Rename the heading to something that does not name the reason, e.g. `"Reason 2: per head is an average"`. That is the idea Sir's praise uses ("Per head ek average hai…"). Then trim say 1 to the question Sir raises ("Tab bhi kya har family ko zyada milega?"). The content reviewer may prefer to keep say 1. If so, still rename the heading.

## Observations, no lesson fix
- 360 `30_1-1-s03-ok` and 390 `24_1-1-s03-ok`: while the answer sheet is still open, the last line of point 2 ("national income.") is sliced by the top of the sheet. On the next screen it shows in full. This is a [player] effect of the sheet closing, and it is cosmetic.
- The "Earlier boards" pill overlaps described above are a known [player] issue (`pipeline/KNOWN-ISSUES.md`, line 18).

Screen verdict: FIX

1. [lesson] Rename scene s03's title ("Money with nothing in return" gives away the answer to the s03 ask), e.g. "Pensions and scholarships".
2. [lesson] Add `"label": "CBQ · Teachers' bank"` to the s01 and s04 `question` items, so the 6-marks badge fits inside the card at 360, 390 and 1280.
3. [lesson] s05: write `GDP per head = {GDP/Population}` at about 2.4, while Sir says it, so the board is not blank through the scene.
4. [lesson] s03: write "Teacher's salary: paid for a service" (about 1.5) and "Old-age pension, scholarship, unemployment allowance: transfer payments" (about 2.6) before the ask.
5. [lesson] s06: rename the heading "Reason 2: who gets it" (it points at option B), e.g. "Reason 2: per head is an average"; consider trimming say 1's clue.
