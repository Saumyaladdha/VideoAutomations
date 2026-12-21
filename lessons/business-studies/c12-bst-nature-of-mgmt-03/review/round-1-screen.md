# Screen review, round 1 (re-run): c12-bst-nature-of-mgmt-03

Business Studies, Class 12, "Explain the following characteristics of management" (teachers' bank Q6, 6 marks, format `points`).

Note on this file: it replaces an earlier `round-1-screen.md` (17:59). That review's seven fixes were applied by the writer (`review.md`, "Changes made (round 1)") and passed in `review/round-2-final.md`. `lesson.json` (18:52) and `index.html` (19:15) have not changed since. The player files were last changed at 18:59, before the build. This review looks at the current test runs and checks again that every earlier fix is still on screen.

## Runs looked at

| Run | Time | Report | Sheets |
|---|---|---|---|
| `test/360x640-wrong` | 20:44 to 20:47 | finished, 0 errors, 0 overflow, 0 hidden, 0 size changes, 10 taps (a wrong one first at every ask, then the right one) | sheet0 to sheet5 (67 screens), all opened |
| `test/390x844` | 19:15 to 19:17 | finished, 0 errors / overflow / hidden / size changes, 5 asks found | sheet0 to sheet4 (52 screens), all opened |
| `test/1280x720` | 20:50 to 20:52 | finished, 0 errors / overflow / hidden / size changes, 5 asks found | sheet0 to sheet4 (52 screens), opened. The sheets are small at this size, so I also opened `15_ask-s02`, `37_2-2-s07` and `04_0-0-s01` full size |

The 1280x720 run before this one (19:57, report written at 20:14) stopped at s01 after 5 screens ("the lesson did not reach the end (stuck at guided:0:0:s01:)"). Its five screens were normal (`04_0-0-s01.png`: the question card whole, Sir on "Question kehta hai:"), and the same `index.html` finished at 390x844 before it and at 1280x720 after it. Several `test.js` runs were sharing the machine at the time (load average 6 to 8). I read that as a stall of the test machine, not a fault in the lesson. The 20:52 run is the one that counts. I also tried a copy at 1280x720 in the scratchpad, but Chrome gave "detached Frame" while other tests were running. That attempt left no files in the lesson folder.

Single screens opened at 360x640: `18_ask-s02`, `43_after-s06`, `60_after-s09`, `65_3-2-s10`.

## Earlier fixes: are they still on screen?

| # | Earlier fix | On screen now |
|---|---|---|
| 1 | s09 heading gave the answer away | Yes. The heading is "(III) ALL PERVASIVE · INDIA AND JAPAN" (`360x640-wrong/56`, `57`; `390x844/44` to `47`). It does not give the answer |
| 2 | "6 MARKS" cut off on the question card | Yes. "COMPETENCY-BASED" and "6 MARKS" both sit inside the card at all three sizes (`360x640-wrong/00`, `18`; `390x844/00`; `1280x720/04`, `15`) |
| 3 | Headings wrapped to two lines | Yes. Every heading is one line at 360, including the longest, "THREE HEADINGS, 6 MARKS · FOUR SCENES" (`360x640-wrong/18`). The board does not move 13 px at scene changes |
| 4 | Point (iii) was never seen whole | Yes. In s10 the card is closed and the struck line, the heading, the text, both continuation lines and "✓ 2" are all on one screen (`360x640-wrong/65`, `390x844/50`, `1280x720/50`) |
| 5 | s08 opened on an empty board | Yes. The red line "Management means management of work, people and operations." is written as Sir reads it, before the card opens (`360x640-wrong/49`), and is struck out on the right answer (`54`, `55`) |
| 6 | "simultaneously" did not stand out | Yes. It is underlined in the handwriting (`360x640-wrong/43`; `1280x720/37`) |
| 7 | Options left one word on a second line | Yes. All 12 options are one line at 360x640, before and after a tap, including the red ✗ and green ✓ states (`360x640-wrong/25` to `29`, `40` to `44`, `51` to `55`, `60` to `63`) |

## What I checked on the 360x640 run

- **Question card:** short, with 5 lines at 360. "Explain" and "the following" have the wavy underline. The tag and marks fit. With the sort card open, the whole question card is still visible above it (`18_ask-s02`), so the student can see what is being sorted.
- **Sort card (s02):** two boxes and four cards fit at 360 before and after sorting, and each sorted pill stays on one line ("✓ Plans monthly", "✓ Club needs it too") (`19_after-s02`, `20_0-1-s02-ok`). The wrong-answer nudges fit their bubbles (`16`, `17`).
- **Points:** in (i), (ii) and (iii), the `point` block and the `write` lines under it keep inside the board at 360. No word runs past the right edge. The indented continuation lines ("plans, organises and directs all its / efforts towards this target.", "recruit staff in the afternoon and / check today's output in the evening.", "only the way they are carried out / differs with culture and conditions.") are indented correctly. Each "✓ 2" sits level with the last line of its point (`33_1-1-s04`, `47_2-2-s07`, `65_3-2-s10`).
- **Answer before its ask:** none. s03: only the heading "(I) GOAL-ORIENTED" is on the board while the card is open (`24` to `27`), and point (i) is written on the right answer (`28`). s06: the "simultaneously" line is written only on the right answer (`42` and `43`). s08: point (iii) is written only on the right answer (`54`). s09: the board shows only the school/hospital line; "The basic functions are the same everywhere;" comes on the right answer (`63`).
- **The answer card never covers what is being asked about.** At s06, point (ii) is visible above the card. At s08, the red line being judged is visible above the card. At s09, the card covers nothing the student needs (`60_after-s09`).
- **Devanagari on screen:** none. Board, cards, options and nudges are all in English letters.
- **Jumps or vanished lines:** none between screens that follow each other. The board glides up when a line is added above an open card (`42` to `43`), and every line is still there when the card closes (`46`). There were 0 size changes in all three runs.
- **Empty board:** s03 and s05 still open on a heading alone for a few seconds, as the earlier review and round 2 accepted. A `point` writes its heading and its text together, and writing the text there would give the answer away.
- **End screen:** the title and "1. Explain = heading" are being written when the test takes its last screenshot, and the end card fits (`66_end`). The test takes that screenshot too early to show the finished summary (known, in KNOWN-ISSUES).

## Small things that are not faults of this lesson (no fix asked)

- `360x640-wrong/60_after-s09.png` to `63`: with the s09 card open, the board has glided so far that the top of the struck red line touches the top edge of the board. The line is already struck and nothing is asked about it, and the whole board is back in `65`. `[player]`
- Glide frames `14_0-1-ask`, `21_0-1-ask`, `30_1-1-s04`, `56_3-1-s09` and `64_3-2-s10` show a card halfway in or out, or the "Earlier boards" chip passing over a heading. The next frame is clean each time.
- `1280x720/15_ask-s02.png`: the round "1" of the heading is cut a little at the top edge while the sort card is open (already noted in round 2). `[player]`
- Within each point, the `point` text is small navy handwriting and the `write` lines are larger blue handwriting (`33_1-1-s04`). This comes from the shared player and was noted in the earlier round. `[player]`

Screen verdict: PASS

Fixes: none. All seven fixes from the earlier screen review are still on screen. All three runs finish with 0 errors, 0 overflow and 0 size changes. At 360x640, no point, option, sort pill or question card line is cut off, wrapped badly or shown before its ask.
