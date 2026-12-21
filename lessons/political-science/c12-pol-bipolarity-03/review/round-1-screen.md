# Screen review, round 1: c12-pol-bipolarity-03 (India and Russia: three reasons)

Reviewer: screen-reviewer (fresh agent, not the writer). This is round 1, so there are no earlier fixes to check.

Runs (`test/*/report.json`): 1280x720 (44 screens), 390x844 (41), 360x640-wrong (57). All three finished with no errors, overflow, hidden items or size changes. Every ask was found, and the wrong-first run took each wrong path. I looked at every sheet and opened single screens where the sheet was unclear.

## Checklist (experience items)

| Item | Result |
|---|---|
| No answer visible before its ask | ✓ The s03 highlight and tick come at `ans`, the s05 point 1 at `ans`, the s08 India-benefits lines at `ok:`, and the s09 point 3 at `ans` |
| No Devanagari on screen | ✓ |
| Readable at 390x844 and 1280x720 | ✗ The s02 rows are cut off (fix 1). The marks badge sticks out past the card (fix 2) |
| Readable at 360x640 | ✗ Fixes 1 and 2. The fourth sort card is below the fold (fix 4). Option B wraps with "it" alone on its own line (fix 5) |
| Nothing jumps or vanishes | ✓ The points and wrapped lines grow downward, and the cards keep their size |
| Board shows what Sir says; no long empty board | ✗ s09: four sentences with an empty board (fix 3) |
| Points / headings / marks layout | ✓ "1." "2." "3." headings and bodies are clean. The ✓2 marks sit on the last line of each point, level and inside the board at all sizes. The opening line is indented correctly. No mark on the opening or closing line |

## Fixes

### 1. [lesson] s02: the Riya and Aman rows are cut off at every size, and the s03 ask depends on them
- **Where:** `test/360x640-wrong/08_0-1-s02.png` to `16_0-2-s03-ok.png` ("Soviet aid for the Bhilai ste", "More than 80 bilateral agr"). Also `test/390x844/08`–`13` ("…Bhilai steel p", "…bilateral agreem") and `test/1280x720/07`–`12` ("…Bhilai ste", "…bilateral agr"). The rows stay cut off on every later screen that still shows them (360 `17_1-0-s04`).
- **What:** `row` text is `white-space:nowrap` in the hand font, and it starts at the middle of the row. About 24 characters fit; these texts are 37 and 33 characters. The student must compare the two facts to answer "Whose point earns marks?", but cannot read either one in full.
- **Fix:** in `lesson.json` s02, keep each row text to 24 characters or fewer. Keep the meaning and "More than" (guide §3, never sharpen a number):
  - Riya: `"text": "Soviet aid: Bhilai plant"` (24)
  - Aman: `"text": "More than 80 agreements"` (23)

  Sir's voice still says the full sentences. Re-run all three sizes and check that both rows end inside the dashed box.

### 2. [lesson] The source chip pushes "6 marks" off the question card
- **Where:** s01–s03, and every later screen where the question card shows. `test/390x844/00`–`13`: a stray "6 M" sticks out past the card's right border. `test/360x640-wrong/00`–`17`: the navy chip "COMPETENCY-BASED QUESTION · TEACHERS' BANK" fills the whole card and the marks are not visible at all. `test/1280x720/10_ask-s03.png`: the chip itself runs past the card border.
- **What:** The student never sees that this is a 6-mark question, and that is what "any three, two marks each" rests on. On 390 the clipped badge looks like a rendering error. The Accountancy lessons fixed this the same way in their round 1.
- **Fix:** give the s01 `question` board item a short chip label, and keep `source.label` as it is:
  ```json
  { "type": "question", "label": "CBQ · Teachers' bank", "at": 0 }
  ```
  Re-run the tests and check that "6 marks" sits inside the card on the chip's line at 360x640.

### 3. [lesson] s09: the board stays empty for four sentences
- **Where:** `test/360x640-wrong/42_3-0-s09.png` to `45_3-0-ask.png` and `test/390x844/30_3-0-s09.png` to `32_3-0-ask.png`. Only the part heading "REASON 3: WHO GAINS WHAT?" is on the board while Sir gives the caution, names the third reason and gives the two-question test. Then the sort card opens over the same empty board.
- **What:** This breaks "what Sir says is written as he says it". The point 3 block cannot come earlier, because its first sentence gives away the sort answer.
- **Fix:** add two small working lines. They do not give the answer:
  ```json
  { "type": "write", "size": "sm", "text": "A friendship lasts when both sides gain", "at": 0.6 },
  { "type": "write", "size": "sm", "text": "For each fact: who gave it, who needed it?", "at": 2.3 }
  ```
  Optionally, if the writer prefers, put point 3 as a `point` with `n` and `head` only at `1.4`, and move its first sentence to a `write wrap` at `ans`. Either way, the board must change during say 0 to 2.

### 4. [lesson] s09 sort at 360x640: the fourth card is hidden below the fold
- **Where:** `test/360x640-wrong/45_3-0-ask.png` to `48_ask-s09.png`. "Nuclear energy help" is not visible, "A cryogenic rocket" is cut off by the fade, and there is no sign that the list scrolls. At 390x844 all four cards fit (`32_3-0-ask.png`).
- **What:** A student at 360 sees three cards and may think the sort is done. Cause: the two-line prompt, the tall empty boxes and four long chips that do not pair up two per row. The player side is already logged from Accountancy (`ASKX.sort` opens with `sz:"l"`).
- **Fix (lesson side):**
  - Shorten the prompt to one line: `"prompt": "Where does each fact go?"`.
  - Shorten the cards so they pair up in two rows: `"Oil needs"`, `"Arms market"`, `"Cryogenic rocket"`, `"Nuclear energy"`.

  Check `48_ask-s09` again: all four cards must be fully visible.

### 5. [lesson] s08: option B wraps badly once it is marked wrong
- **Where:** `test/360x640-wrong/36_ask-s08.png` to `41_2-1-s08-ok.png`. "Nothing: a heading and a fact do" / "it": the lone "it" drops to a second line when the ✗ icon appears.
- **Fix:** `"t": "Nothing: the fact is enough"` (27 characters). It keeps the trap, a heading plus one fact, and fits on one line next to the icon.

### 6. [lesson] s10: the closing line is covered by the end card almost as soon as it is written (360x640)
- **Where:** `test/360x640-wrong/54_3-1-s10.png`: the third wrapped line "cooperative." is still being written. In `55_3-1-end.png` the "Lesson complete" card already covers everything below "Thus, mutual benefit, trust and a history of". At 390 the line is shown in full (`39_3-1-s10.png`).
- **Fix:** start the closing-line `write` earlier, at `5.1` instead of `5.35`, so it is fully written while Sir is still reading it. Alternatively, add a short closing say after it (for example "Ye closing line bhi copy ka hissa hai.") so the finished line stays on screen for about 2 s before the end card.

## Shared player (no lesson change; already in KNOWN-ISSUES.md)
- The "Earlier boards · N" pill covers the top line of the board. Examples: `test/360x640-wrong/17_1-0-s04.png` hides "and cooperat…ive relations between" on the question card, and `test/390x844/13_1-0-s04.png` and `30_3-0-s09.png` cover the part heading.
- The end card opens before the `remember` tips are written. At 360 and 390 only tip 1 ("After December 1991: Russia, not the USSR") is ever seen (`56_end.png`, `40_end.png`), and tips 2 and 3 are not. Confirm in the video check.

Screen verdict: FIX
1. s02: shorten the two row texts to 24 characters or fewer ("Soviet aid: Bhilai plant", "More than 80 agreements"). Today they are cut off at all three sizes and the s03 ask depends on them.
2. s01: give the `question` item `"label": "CBQ · Teachers' bank"` so "6 marks" shows inside the card.
3. s09: add two `sm` working lines at 0.6 and 2.3 (or the heading-only point at 1.4) so the board is not empty for four sentences.
4. s09 sort: use a one-line prompt and the short cards "Oil needs", "Arms market", "Cryogenic rocket", "Nuclear energy" so all four cards show at 360x640.
5. s08: change option B to "Nothing: the fact is enough" so it does not wrap with "it" alone.
6. s10: write the closing line earlier (5.1), or add a short say after it, so it is seen in full before the end card at 360x640.
