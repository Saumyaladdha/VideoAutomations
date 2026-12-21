# Visual review, round v1: c12-geo-primary-activities-01 (Geography, 5 marks)

Fresh reviewer. Read: visual-first.md, figure-guide.md, schema.md, subjects/geography/guide.md, question.json, plan.md, review.md, make_lesson.py, fig_cases.py / fig_cases.svg, lesson.json. Ran validate.py. Opened all contact sheets at 390x844, 360x640-wrong and 1280x720, plus single screens where the sheet was too small to read.

## What I checked

**Opening (visual-first §1).** Pass. Intro is about 12 s. At 0.05 of s01 the `cases` picture starts drawing part by part (land, family, sheep, summer/winter paths, fence, cattle, ship), and the three deciding phrases are highlighted on the card as Sir names them. Sir does not read the question aloud: two short story sentences. The first ask (examine on Rohan's copy) comes about 22 s after the intro. The two other Geography lessons open with recall-first (lightning) and predict-first (estimate). This one opens with wrong-answer-first (examine), so it is its own. compare.py has 0 warnings.

**Figure.** Correct: summer path goes up from the plains to the mountain pastures, winter path comes down. Tent and family are there (shelter). Peter has cattle only, in four fenced parcels, and meat goes on a ship "to other countries". Five colours, all labelled, `lb sm` (15) minimum. It is readable at 360 (checked `12_0-2-s03.png` at full size). No answer is on it: "= nomadic herding" and "= ranching" are separate parts shown only at ok:.

**Copy and marks.** The naming line and the five table rows are the teachers' words. make_lesson.py asserts the rows equal `answer_tables` and the naming line equals `model_answer[0]`. Each row is revealed with mark 1, 5 in total, and the naming line has no mark, as the bank's note says. The sort cards are the teachers' own phrases. Facts: NCERT's transhumance definition, the dairy regions list (NW Europe, Canada, SE Australia, NZ, Tasmania), the grain grasslands list and the ranching countries are all right. Nothing is invented.

**Asks and pace (visual-first §3).** 8 asks: examine, mcq, mcq+bet, tiles, sort, cell, mcq, tiles. That is the top of the 5 to 8 range, with no slider and no special kind twice in a row. Estimated main path (validate's 2.3 words/s): intro 12, s01 13, s02 9+17, s03 17+11, s04 17+15, s05 15+18, s06 17+20, s07 14+14, s08 22+16, s09 10+12, end 21, total 291 s (4.85 min). That is inside the 290 to 440 s for 5 marks, but at its floor. Gaps between asks: 22, 34, 28, 30, 35, 34, 36, 26 s. Four gaps are over 30 s. With at most 8 asks and at least 290 s, the average gap cannot fall below about 36 s, so I do not ask for cuts here: cuts would push the lesson under the length floor. I note it only.

**Something to see for every idea (visual-first §2).** Section 1 (s01 to s04) is strong: the picture stays pinned, parts pulse as Sir names them, and names appear under each half. Section 2 (s05 to s08, about 2.5 min, all five mark rows) has **no picture at all**. The board is only the stacked text table. s05 opens with just an empty table header for about 15 s while Sir talks about food, clothing, shelter and meat (390 `19_1-0-s05`, 1280 `16/17_1-0-s05`). The sort and the cell grid give the student something to do, but nothing on the board ties rows 1 to 4 back to Tenzin and Peter. Row 5 (main areas) has no picture, which is acceptable because maps are not built (guide §143).

**Answer given away before an ask.**
- The hook card ("Tenzin keeps sheep and Peter keeps cattle. Many students write exactly that in the Animals row, and the row earns nothing.") is on the start sheet before the lesson. It gives away the answer to line 2 of Rohan's copy, the very first ask.
- s04 say[1] ("Par type jaanwar se nahi, kaam ke tareeke se decide hota hai, fences aur export dekho.") rules out the dairy trap before the student bets on it. It is the same kind of set-up giveaway that round 1 fixed in the old s03.

**Screens.** All sheets are newer than index.html (index 18:33:34; sheets 18:36 to 18:40). At 390, 360-wrong and 1280: nothing is cut off, overlapping or crowded from the lesson. The stacked table, sort bins, cell grid and the long main-areas options all fit. The only overlap is the shared "Earlier boards" pill sitting over the top line of the board (390 `41_2-0-s09`, `45_2-0-end`; 360 `68_2-0-end`). That is [player], not a lesson fix.

**Hinglish and repeats.** The Hinglish is natural, and every nudge ends "phir socho/dekho". "Sheep and cattle on both sides" is said in the hook, s02 ok_say, s07 (twice: spoken plus the red line) and the end. Fix 1 removes the hook copy, and the rest is acceptable as the lesson's trap.

## Fixes (make_lesson.py, then regenerate lesson.json; do not hand-edit lesson.json)

1. **hook.text**: stop giving away Rohan's line 2. Replace it with: "Rohan compared Tenzin and Peter in three lines, and only one of them earns a mark. Can you catch the other two?" (Keep hook.title.)
2. **s05 to s08, picture for the table section**: pin the `cases` figure again at the start of the section so every row has its visual anchor, and pulse the part behind each row:
   - s05 board: add `{"type":"fig","fig":"cases","size":"s","at":0}` and `{"type":"show","ids":["land","family","sheep","path","fence","cattle","export","name1","name2"],"at":0}`. Add `{"type":"pulse","ids":["family"],"at":1.35}` (on "food, clothing aur shelter") and `{"type":"pulse","ids":["export"],"at":1.8}` (on "Peter ka meat bikta hai"). This also ends the 15 s of empty board before the table.
   - s06 board: `{"type":"pulse","ids":["path"],"at":"ok:1.2"}` with row 2 (pastures), `{"type":"pulse","ids":["fence"],"at":"ok:1.6"}` (fenced parcel), `{"type":"pulse","ids":["family"],"at":"ok:2.2"}` (tradition).
   - s07 board: `{"type":"pulse","ids":["sheep"],"at":1.3}` and `{"type":"pulse","ids":["cattle"],"at":"ok:1.3"}` (only one type).
   - Re-run test.js at 360x640-wrong and check the small pinned figure plus the five-row stacked table plus the ask card still leave the newest row visible (`50_*-s08`, `60_1-3-s08-ok`). If the 360 board gets crowded, keep the fig only in s05 to s07 by not re-showing it in s08.
3. **s04 say[1]**: remove the hint that rules out dairy before the bet. Replace it with "Picture me Peter ka farm aur ship dekho." (hi/dev/en to match), and keep the pulses/underline at 1.55 to 1.85 (re-time if the shorter sentence moves them). The dairy nudge already teaches "dairy is for milk" when the student falls for it.

Not lesson fixes (notes): the "Earlier boards" pill overlapping the board's top line is [player] (already in KNOWN-ISSUES for the stacked table). The ask cadence of about 35 s is set by the 290 s floor and the 8-ask cap, not by the writer.

Visual verdict: FIX
