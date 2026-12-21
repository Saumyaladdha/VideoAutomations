# Screen review, round 1: c12-pol-bipolarity-02 (Shock Therapy: the best way?)

Runs looked at: `test/360x640-wrong` (sheet0 to sheet2, 30 screens), `test/390x844` (sheet0, sheet1, 24 screens), `test/1280x720` (sheet0, sheet1, 20 screens). All three `report.json`: finished, no errors, no overflow, no hidden items, no size changes. Single screens opened: 360 `28_2-1-end.png`, 1280 `14_2-0-s05.png`. Earlier rounds: none (no `review.md`, no `review/` before this round).

## What is fine

- **Question card (s01):** five lines at 360, six at 390. The `when` and `cmd` underlines and the `ask` highlight sit cleanly on the words, and nothing is pushed off screen. No circle.
- **Students block (s02):** Meera 5 lines, Kabir 4 lines, both columns fit at 360 with no wrap inside a line. The three option buttons (Meera / Kabir / Both) sit on one row at every size. The question card and both students stay visible above the answer card (360 `09_ask-s02`, `12_ask-s02`).
- **Verdict lines (s03):** written in two `write` items as the guide prescribes. At 360 and 390 the first item ends on a short line ("the economies") and the indented line follows. That is the guide's split and reads fine.
- **MCQ (s04):** the three options wrap to two lines each at 360 and stay legible when the red cross or green tick is added (360 `19_after-s04` to `22_after-s04`). The verdict lines stay visible above the card. No answer is on the board before the ask: the board holds only the verdict.
- **Points (s05, s06):** both headed points fit the width at 360. Heading colour, numbers and the "✓ 1" marks are aligned, and nothing runs past the edge. The quote marks around ‘the largest garage sale in history’ show.
- **End:** title and both `remember` lines fit at 360 and 390. The end card does not cover them.
- No Devanagari anywhere on screen. Feedback bubbles carry romanised Hinglish only.
- Transition frames (360 `14_1-0-s03`, `23_1-1-ask`; 390 `12_1-0-s03`, `17_1-1-ask`) are mid-fade or mid-slide only. The next screen is settled, and no line vanishes between screens.

## Problems

### 1. Point 1 is one block: its whole body and its mark appear before Sir reaches them (s05)
- Where: 360 `sheet2.png` → `24_2-0-s05.png`; 390 `sheet1.png` → `18_2-0-s05.png`; 1280 `sheet1.png` → `15_2-0-s05.png`.
- What: the whole 222-character body is drawn at `at: 0.3`, together with "✓ 1" beside the heading. This includes "The value of the ruble fell sharply, and Russia’s real GDP in 1999 was below what it was in 1989." Sir only dictates that sentence in say line 3 ("Then your line: the ruble fell sharply…"). On screen 24 he is still on "Phrase, the largest garage sale in history" while the GDP years are already on the board, so the board runs ahead of the voice for one whole sentence. The guide (section 2, Q3) asks for exactly this split: body over 200 characters, so the first sentence goes in the `point` and the rest goes in a `write wrap` line, **with the mark on the last line**.
- Fix: in s05 change the `point` to `text: "The large state-controlled industries were sold at throwaway prices in what was called ‘the largest garage sale in history’."` with no `mark`. Then add `{"at": 2.1, "type": "write", "wrap": true, "text": "The value of the ruble fell sharply, and Russia’s real GDP in 1999 was below what it was in 1989.", "mark": "1"}` (timed into say line 3). The teachers' words stay unchanged.

### 2. Point 2’s closing sentence is on the board two sentences early (s06): minor
- Where: 360 `sheet2.png` → `26_2-1-s06.png`; 390 `sheet1.png` → `20_2-1-s06.png`.
- What: "A gradual change would have been better." is drawn at `at: 0.6`. Sir points it out as "the closing judgement" only in say line 3. Under the guide, the Q3 format keeps point 2 as one block of 182 characters, so this is allowed. Still, Sir's line 3 then talks over a board that is already finished.
- Fix (choose one): keep the block but move it to `at: 1.0`, so the body is written while Sir reads it (say line 2) and finishes as he reaches line 3; or merge say lines 2 and 3 into one sentence. Do not split the teachers' sentence off the point (the guide keeps it inside point 2).

### 3. Empty board under the question card for about two sentences (s01): minor
- Where: 360 `sheet0.png` → `00` to `05_0-0-s01.png`; 390 `sheet0.png` → `00` to `06`.
- What: between the `when` underline (0.45) and the `ask` highlight (3.45), Sir says "After December 1991 … called Shock Therapy" and "The student who lost the marks wrote only what Shock Therapy was". The lower two-thirds of the board stays blank and nothing changes. This is the student story that the hook promises.
- Fix: put a small red line or `copy` block at about `at: 2.1`, under the card, for the student who lost the marks, for example the red line `Wrote only what Shock Therapy was: 0 of 2`. The guide allows a deliberately wrong answer only in a `copy` or `students` block or a red line, never in the copy. Keep it to one line so that s02's students block still fits at 360.

### Shared player (not for this lesson's writer; for KNOWN-ISSUES.md)
- The floating "Earlier boards · N" pill sits on top of the first visible board line when the board has glided: 360 `28_2-1-end.png` covers "Economic c[ollapse:]"; 1280 `14_2-0-s05.png` covers "THE VERDIC[T LINE · WHICH TWO] REASONS"; 390 `22_2-1-end.png` covers part of point 1's first line. Give the pill its own strip, or add top padding to the board under it, in `pipeline/player/`. This needs no change in the lesson.

## Fixes

1. s05: split point 1 as the guide's Q3 format prescribes. The point keeps the first sentence only, with no mark. A `write` + `wrap` line timed at about `2.1` carries "The value of the ruble fell sharply, and Russia’s real GDP in 1999 was below what it was in 1989." with `mark: "1"`. As built, the board shows the GDP years and the mark before Sir dictates them.
2. s06: move point 2 to about `at: 1.0`, or fold say line 3 into line 2, so that "A gradual change would have been better." is not finished on the board before Sir reaches it.
3. s01: add one red line or `copy` line (for example `Wrote only what Shock Therapy was: 0 of 2`) at about `at: 2.1`, so that the board is not blank under the question card for two sentences.

Screen verdict: FIX
