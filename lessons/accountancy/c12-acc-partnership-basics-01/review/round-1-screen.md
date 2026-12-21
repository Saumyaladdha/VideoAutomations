# Screen review, round 1: c12-acc-partnership-basics-01

Reviewer: screen-reviewer (fresh, not the writer). There were no earlier rounds: no `review.md` and no `review/` before this one.

## What I looked at
- `test/360x640-wrong/sheet0.png`, `sheet1.png` (19 screens, wrong answer first)
- `test/390x844/sheet0.png`, `sheet1.png` (15 screens)
- `test/1280x720/sheet0.png`, `sheet1.png` (15 screens)
- Single screenshots: 360 `03`, `04`, `06`, `09_hidden`, `13`, `17`, `18`; 390 `03`, `12`, `13`, `14`; 1280 `11`, `13`.
- All three `report.json` files: every run finished with no errors, no overflow and no size changes. **But the 360x640 run reports `hidden: ["card: Interest on capital"]`.**

## Checklist (screen items)
| Item | Result |
|---|---|
| No answer visible before its ask | ✓ The only ask is the s02 sort. The rent, loan and capital cards are not on the board before it. The salary card's bin comes from R itself, which is the question and cannot be hidden. Check A, Check R, the Link and "(A)" only appear after the ask. |
| No Devanagari on screen | ✓ |
| Readable at 390x844 and 1280x720 | ✓ except fix 2 (the marks badge sticks out past the card edge at 390) |
| Readable at 360x640 | ✗ The sort sheet hides the second row of cards (fix 1). The marks badge is not shown at all (fix 2). |
| Long question card | ✓ The A–R card plus four options fits above Sir's bar at all three sizes, with nothing cut. During the ask the sheet covers options (A) to (D), but the ask is about the four payments, not the options, so that is acceptable. |
| Points (Check A, Check R, Link) | ✓ Wrapped well, and the heads stand clear of the text at all sizes. Part 3 starts a fresh board, so no screen is crowded. |
| Answer line with ✓1 | ✓ Green, wraps on two lines, and the tick stays level with the second line (360 `17`, 1280 `13`). |
| Nothing jumps or vanishes | ✗ The question card re-wraps between consecutive screens (fix 3). |
| Overlaps | ✗ The "Earlier boards · N" pill covers the top line of the board (fix 4). |
| Empty board while Sir talks | ~ 00–02 at all sizes show only the part heading while the subtitle "Assertion: partners' salary P and L…" runs. The card is timed at 0.05, so this is probably load time in the silent test. Re-check it in the video. |
| Lesson reaches the end card | ✓ all three runs |

## Problems and fixes

### 1. [player] 360x640: the sort sheet cuts off the second row of cards (blocking)
- **Where:** `test/360x640-wrong/06_0-1-ask.png`, `07_ask-s02.png`, `08_after-s02.png`, `09_hidden.png`, `10_0-1-ask.png`, `11_ask-s02.png`. Scene s02, sort ask.
- **What:** Only the top half of "Interest on capital" and "Interest on loan" shows. The pause bar of the sheet slices through them, and `report.json` lists `hidden: card: Interest on capital`. At 390x844 (`06`–`09`) all four cards and both boxes fit.
- **Cause:** `ASKX.sort` in `pipeline/player/asks.js` always opens the sheet with `sz:"l"`. On a 640-high frame, the prompt bubble, the label, two empty boxes about 60 px tall and two rows of chips do not fit.
- **Fix:** in the shared player (not in this lesson), choose one:
  - (a) on short frames, open the sort sheet at `sz:"xl"`;
  - (b) on short frames, cut the empty box height (`.bxi` with "Empty") to about one chip row;
  - (c) put the card pool above the boxes' empty space so it scrolls into view.

  Then re-run the three tests for every sort lesson in the batch: BST, Accountancy, History and Political Science each have one.
- **Lesson workaround if the player cannot change now:** none is clean. Four cards (two per bin) are what this ask teaches, and the labels are already short.

### 2. [lesson] The source chip is so long that it pushes the marks badge off the question card
- **Where:**
  - `test/390x844/03_0-0-s01.png` to `09_0-1-ask.png`: a stray "1 M" sticks out past the card's right border, next to the navy chip;
  - `test/360x640-wrong/03`–`13`: the chip "COMPETENCY-BASED QUESTION · TEACHERS' BANK" fills the whole card width and the marks badge is not visible at all;
  - 1280x720: same as 390.
- **What:** The student cannot see "1 mark" on the question card. On 390 the clipped badge looks like a rendering error.
- **Fix:** in `lesson.json`, give the s01 `question` board item a short chip label. It should still name the real source, for example:

  ```json
  { "at": 0.05, "type": "question", "label": "CBQ · Teachers' bank" }
  ```

  Keep `source.label` as it is. Re-run the 360 and 390 tests and check that "1 marks" (fix 6) sits inside the card on the chip's line.

### 3. [player] The question card re-wraps and grows between consecutive screens
- **Where:**
  - `test/360x640-wrong/03_0-0-s01.png` → `04_0-0-s01.png` (s01): the card text grows from about 13.5 px to 14.5 px. Line 1 ("Assertion (A) : Partners' salary is debited to") widens from 517 to 553 device px. The Assertion and Reason lines re-wrap ("and not to" drops a line, "appropriation" drops a line), the card grows by about 3 lines, and the part heading "THE SALARY CLAIM" is pushed off the top.
  - `test/390x844/04_0-0-s01.png` → `05_0-1-s02.png`: "Choose the correct option from the / following :" becomes "…from the following" with a lone ":" on its own line.
  - 360 `04` also shows "Choose the correct option" in semibold with an underline under "option".
- **Likely causes (both shared):**
  - (a) the `.qcd p` font size depends on `@container frame` height rules (13.5 / 14.5 / 15.5 px). When Sir's subtitle goes from two lines to one, or the sheet opens, the frame crosses a threshold and the whole card re-flows;
  - (b) the highlight mark uses the class `.hl`, which collides with the link-button rule at `player.css:130` (`.hl{font-weight:600;text-decoration:underline;font-size:13.5px…}`). So the highlighted words turn semibold and underlined, and the line widens.
- **Fix:**
  - (a) fix the question-card font size for the whole lesson (measure once when the card is first shown), or base the container rule on the board's width only;
  - (b) rename the highlight mark class, for example `.qhl`, or scope the link-button rule to `button.hl`.

  `test.js` `sizeChanges` did not catch this font flip. Consider also comparing the question card's height between screens.
- **Lesson workaround (optional):** use `"style": "underline"` instead of `"highlight"` for the `ask` mark. That removes (b) but not (a).

### 4. [player] The "Earlier boards · N" pill covers the top line of the board
- **Where:**
  - `test/360x640-wrong/13_0-1-ask.png`: covers "COMPETENCY-BASED QUESTION" on the card chip;
  - `17_2-0-end.png`: covers "the Appropriation Acc…" in the Link line;
  - `test/1280x720/11_2-0-s04.png`: covers "Check A: correct" ("Check A: corr" visible);
  - `13_2-0-end.png`: covers "…is an appropriation".
- **Fix:** in the shared player, either:
  - reserve the pill's height as top padding of the board scroll area; or
  - fade the board text under the pill (a white gradient band, as at the bottom edge).

### 5. [lesson, optional] The final answer has left the screen when the lesson ends
- **Where:** `test/390x844/13_2-0-end.png`, `14_end.png`; `test/360x640-wrong/18_end.png`. Scene: end.
- **What:**
  - The closing summary ("Partners' salary: out of profit") starts a new board page, so the green "Answer: (A) … ✓1" line sits in "Earlier boards".
  - At 390 the board shows only "Partne…" and a large empty area while "Lesson complete" is up.
  - The last screen the student sees has the takeaways but not the option to write.
- **Fix (optional):** make the third `remember` point carry the exam answer, for example "Both correct? 'A because R' reads true: option (A)". Do not add a new board line, so the count stays 3.

### 6. [player, nit]
- The chip sub says "1 marks". `srcSub` in `runtime.js` should say "1 mark" when the question is worth 1 mark.
- On 360 `13_0-1-ask.png` the wavy underline under "an appropriation of profit" and "not a charge against profits" is broken into uneven pieces: a short stub under "an", and gaps.
- Neither blocks this lesson.

## Fixes (numbered, most important first)
1. [player] The sort sheet at 360x640 hides the second row of cards ("Interest on capital", "Interest on loan"; test `hidden`). Give the sort sheet `xl` on short frames, or shrink the empty boxes, then re-test every sort lesson.
2. [lesson] Shorten the s01 question chip: `"label": "CBQ · Teachers' bank"` on the `question` board item, so the 1-mark badge fits inside the card. It is clipped at 390 and 1280 and hidden at 360.
3. [player] Stop the question card re-wrapping between screens (360 03→04, 390 04→05): fix `.qcd p` size per lesson, and end the `.hl` class collision (`player.css:130`). Optional lesson workaround: an underline instead of a highlight for the `ask` mark.
4. [player] Stop the "Earlier boards · N" pill from covering the first board line (360 13, 17; 1280 11, 13).

Optional: 5 (put option (A) in the last remember point so it is on the final screen), 6 ("1 mark" singular, broken wavy underline).

Screen verdict: FIX
