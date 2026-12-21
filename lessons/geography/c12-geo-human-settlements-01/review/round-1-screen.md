# Screen review, round 1: c12-geo-human-settlements-01

Runs looked at: `test/360x640-wrong/` (sheet0 to sheet3, 39 screens, wrong answer first), `test/390x844/` (sheet0, sheet1, 24 screens), `test/1280x720/` (sheet0, sheet1, 21 screens). All three `report.json`: finished, no errors, no overflow, no hidden items, no size changes; every ask was found. There are no earlier rounds to check.

## What works

- **The 5-column table at 360 px is readable.** The long headings break with hyphens ("Popu-lation", "Thou-sands", "Decen-nial"), but no figure wraps. 25,851.9 and the other figures stay on one line, the columns line up and the title "India - Trends of Urbanisation 1901-1951" shows above the table.
- **The long question card (s01).** At 360 the card is taller than the board. It starts at its top, and Sir's marks (`lvl`, `pp`, `rsn`) bring 4.2 and 4.3 into view (09_0-0-s01). While Sir reads the table aloud, the board is never empty.
- **The catch in s03.** At both phone sizes the 1911 row stays above the card (22_ask-s03, 13_1-0-ask at 390). The wrong tap on 1,815 is struck through clearly (24_1-0-ask).
- **The written answers.** All three answers (4.1, 4.2 in two indented lines, 4.3 in two lines) wrap cleanly with the tick and mark at the right. Nothing overlaps, and "per cent", "percentage points" and "thousand" are written in full.
- **Language and options.** There is no Devanagari on screen. The options wrap to at most three lines and the letters stay aligned.
- **No early answers on the board.** No answer is written on the board before its ask: every answer line and every confirming mark is timed `ok:`.

## Problems

### 1. The ask card in s04 covers the column the student is asked about (360x640 and 390x844). Blocking
- Screens: 360 `30_2-0-s04.png` → `31_ask-s04.png` (sheet2) and 33 to 35. At 390: `18_2-0-s04.png` → `19_2-0-ask.png` (sheet1).
- Scene: s04. Just before the ask, the view shows the table rows with 0.35 and 41.42 underlined (30_2-0-s04). When the card opens, the board jumps back to the top of the "The table, for 4.3" card. At 360 only the header row is left, cut in half ("Year / Number of / Popu- / % of Total / Decen-"). At 390 only rows 1901 and 1911 are left. The ask is "What trend is seen in the decennial growth…" (option A against B: "increased continuously" or "first fell, then rose"), so the student cannot see the column they must read. The jump from screen 30 to 31 is also a visible jump.
- The same thing happens in s02 at 360 (`11_0-1-s02.png` → `12_ask-s02.png`, sheet0/1). The table body is hidden under the card, so the student cannot check which column holds 10.84 and 17.29. At 390 the table fits above the card (08_ask-s02), so this one is 360 only.
- Cause: `ensure()` in `pipeline/player/engine.js`. A block taller than the board, here the whole question card, "start[s] at its top" when the board shrinks for the card. It ignores the last `mark` that Sir pointed at.
- Fix [player]: when an ask card opens and the newest block is a question card taller than the board, keep the last marked piece in view, the way `peek()` does. In s04 that is `g51` (`g11` to `g51` if they fit). In s02 it is the table body. Do not reset to the card's top. Add a test case to `pipeline/tests/all-blocks/` (a tall question card with a table, a mark, then an ask at 360x640).
- Fix [lesson], if the player cannot change this round: in s04, show only the part of the table the ask needs. If `question` has no "rows/cols only" option, add the bank's 4.3 wording to the ask prompt so the column is named ("Decennial growth, 1911 to 1951: which answer earns the mark for 4.3?"). The column would still be hidden, so this only softens the problem. The player fix is the real one.

### 2. Sir says option C's reason just before the s04 ask (subtitle on screen). Blocking: it gives the answer away
- Screens: 360 `30_2-0-s04.png` (subtitle "purane urban centres bade hue, aur naye towns bane."), 390 `18_2-0-s04.png`. The ask card opens straight after.
- Scene: s04, say line 3 ("…aur NCERT ka reason yaad karo: purane urban centres bade hue, aur naye towns bane."). Option C is "It increased continuously; urban centres grew and new towns emerged." The student can pick C by matching Sir's last words, without reading the column or knowing that 4.3 needs both a trend and a reason.
- Fix: cut the reason from line 3. Say only that the mark needs NCERT's reason as well, for example "Ab is column ko 1911 se 1951 tak khud padho, aur yaad rakho, mark ke liye NCERT ka ek reason bhi chahiye." Let Sir give the reason after the answer, in the `ok` reply ("Bahut khoob! … naye towns bane, aur towns 1,815 se 2,843 ho gaye" already says it), and in the board line timed `ok:2.35`.

### 3. The "Earlier boards · N" pill sits on top of written text (360x640). Minor [player]
- Screens: 360 `18_0-1-ask.png` (covers "level of urba|nisation"), `28_2-0-s04.png` (sits on the "1951? (1)" line of the card), `37_2-0-end.png` (covers "emergence of new towns played a").
- Fix [player]: give the pill a solid background with a small gap below it, or keep the top 28 px of the board free of text while the pill shows. Add this to `pipeline/KNOWN-ISSUES.md` if it is not fixed now.

### 4. The end card comes up while the "Quote the cells" tips are still being written. Minor: check in the video
- Screens: 360 `37_2-0-end.png` ("Quoti" with the pen, end card already up), `38_end.png` (tip 1 cut at "differ by per"; tips 2 and 3 never shown). At 390, `23_end.png` shows tip 2 half written. At 360 the "15 XP in this question" pill is half hidden behind the end card (37_2-0-end).
- This may only be where the test takes its last screenshot, but the student never sees the full `remember` list before the card covers the board. Fix [player], or a check by the video reviewer: open the end card only after the last `remember` line is written, or let the tips finish above the card's top edge. If the video shows the same thing, list it in `KNOWN-ISSUES.md`.

## Notes (no change needed)
- The 1280x720 run shows the lesson as the usual phone-width column in the middle. It is the same as the other lessons and is not a problem of this lesson.
- 360 `26_after-s03.png`: the table's header row is cut at the top edge while the 1911 row is in view. That is acceptable for a block taller than the board (edgeSnap keeps tall blocks).

Screen verdict: FIX

1. s04 (and s02 at 360x640): when the ask card opens, the board jumps to the top of the tall question card and hides the table rows the ask is about. The player should keep the last marked cell (g51 / the table body) in view above the card [player; lesson fallback: name the column in the prompt].
2. s04 say line 3: remove "purane urban centres bade hue, aur naye towns bane" before the ask, because it is option C word for word. Give the reason only in the `ok` reply and the `ok:` board line.
3. The "Earlier boards" pill overlaps the top line of text at 360x640 (18_0-1-ask, 28_2-0-s04, 37_2-0-end) [player / KNOWN-ISSUES].
4. The end card opens before the `remember` tips are written (37_2-0-end, 38_end, 390 23_end). Check this in the video, and fix it or list it in KNOWN-ISSUES [player].
