# Final check: c12-bst-nature-of-mgmt-02 (3 marks, objectives of management, quoting lines)

Checked: `lesson.json` of 21 Dec 2026, 18:31; screenshots of 18:34 to 18:36 (they match this lesson.json). Rules version 2. The checker did not write the lesson.

**Earlier review (`ask-review-1.md`):**
- Fix 1 (s04 before the profit sentence and the bars): applied. The second picture and point 2 come after the answer.
- Fix 2 (four real tiles in s02): applied in part. There are three tiles, Profit / Survival / Efficiency; Growth was left out. The reason in `plan.md` is good: four word tiles break mid-word at 360 px, and the review itself called Growth "not a real mistake". Sir no longer names the set of three before the ask. Accepted.
- Fixes 3, 4 and 5 (Aman's last line, growth in the book's words, the key words in the s02 prompt): applied.

## The asks

| Scene | Kind | On the board and said before it | Verdict | Why |
|---|---|---|---|---|
| s02 | tiles (Profit / Survival / Efficiency) | Question card; the line "…was earning enough revenue to cover the costs" underlined and written. No objective named | pass | "Cover the costs" pulls to Profit and to Efficiency; only the chapter says it is Survival. First mark. |
| s03 | two (Riya / Aman / Both) | First picture with "Survival"; the opening line of the copy; two students' point 1 | pass | The trap of "Quoting lines": Riya has no line from the case. "Both" is the real mistake. See fix 2 on its timing. |
| s04 | tiles (Personal / Survival / Profit) | The case card open at "…the company started making profits. It was a big incentive for Sana and Mihir…", the second sentence underlined. In s03 the board said "the three organisational objectives of management: survival, profit and growth" | **fail** | The right tile repeats the word printed just above the underlined line ("making profits. It was…"). The s03 line has also named the three objectives, and Profit is the only unused one among the tiles. `validate.py` warns of the same thing. The profit point is answered straight from the case, so by R7 it gets no ask. |

Checked: the three points on the board (heading, quote, sentence, 1 mark each) and the opening line equal the teachers' answer word for word. Survival, profit and growth are stated as NCERT states them; a personal objective is about the needs of employees. Praise 15 words or fewer; nudges 18 words or fewer, ending "phir socho"; no sentence over 16 words. No numbers to recompute.

## The screens

Looked at: the three contact sheets of `360x640-wrong`, sheet 0 of `1280x720`, and single screens 14, 23, 31, 33 (360), 11 and 23 (390) and 22 (1280).

- `360x640-wrong/14_ask-s03.png` and `390x844/11_ask-s03.png`: the card "Who gets the full mark for point 1?" is open while the two copies are still being written; Aman's copy shows only "1) Survival". The tests run at 3x. At normal speed the copies get about 4.5 s, which may be just enough, but a student can be asked to compare two copies that are not there yet.
- `360x640-wrong/32_2-1-end.png`: the "Earlier boards · 3" tab covers the title "Slowly" of the middle picture while the end is spoken.
- `360x640-wrong/23_ask-s04.png`: "making profits" stands directly above the underlined line. This is the s04 fault above.
- End (`390x844/23_end.png`, `1280x720/22_end.png`, `360x640-wrong/33_end.png`): the model answer block has the three points with quotes, "Marks: 3 of 3"; nothing is cut at the right edge. It does not carry the opening line "The case shows the three organisational objectives of management: survival, profit and growth." (no mark is on that line).
- Figure: three small framed pictures (Revenue and Costs bars; three arrows), each with its label. Clean, no clip-art. The text inside the frames is about 11 px on a 360 px screen: small but readable. No Devanagari, no draft tag.

## The numbers

- `validate.py`: PASS, 0 errors, 3 warnings (Efficiency tile long; "Profit" may be visible before the s04 ask; no catch ask on a quoting-lines question). Voice 89 s of 150 s, 3 asks (2 or 3 allowed), first ask at 16 s, longest talk 41 s, 1 choose-one.
- `test/*/report.json` at the three sizes: finished, and errors, overflow, hidden, sizeChanges and figure are all empty.

## Fixes

1. **s04: remove the ask; Sir writes point 2 and names the trap.** Two asks remain (tiles, two), which the table allows for 3 marks.
   - s04 say: "Point two: case kehta hai company started making profits; agli line ka 'It' yahi hai." / "Isliye dono lines Profit ke quote me jayengi; Personal objective ka point mat banao." / "Neeche likho: profit costs aur risks cover karta hai, aur incentive deta hai."
   - s04 board: question card with `inc` underlined at 0.05; `f2`, `bars2`, `lab2` at 0.6; point 2) Profit at 1.2.
   - s05 say: "Point three, Growth: sales, employees, products aur capital investment ke increase se measure hoti hai." / "Quote me do pieces jodo, chhode hue words ki place par teen dots." / "Aur neeche ek line: growth business ki long-term success dikhati hai." Board as now from `f3` on.
   - End: keep only the first sentence ("Yaad rakho: revenue sirf costs cover kare to survival, profit nahi."); the remember lines already show the quoting-lines rule. This keeps the talk after the s03 answer near 42 s (about 81 words, plus the praise and the end). Run `validate.py`; if it reports a talk over 45 s, drop "Quote me do pieces jodo…" and leave that tip to the remember line.
2. **s03: both copies must be complete before the question.** Move the `students` item from `"at": 1.5` to `"at": 1.05` (the start of "Point one ke liye do students…").
3. **Figure (`fig_story.py`).** Add about 18 units of empty space above the three frame titles, so the "Earlier boards" tab does not sit on "Slowly" at 360x640.

Polish, not blocking: add the opening line to the end card's model answer if the block allows an unmarked first line.

Verdict: FIX

## Re-check after the fixes

Re-checked by a fresh agent (did not write or review this lesson before). Checked: `lesson.json` of 21 Dec 2026, 19:31; the screen tests of 19:31 to 19:33 (newer than `lesson.json`, so they show this version); the writer's 1x run at 360x640 (`/private/tmp/claude-501/s/630150766882/scratchpad/bst02-1x/`, 19:33 to 19:34).

**The earlier fixes:**
- Fix 1 (remove the s04 ask): done. s04 "Point 2: Profit" has no ask. Its three lines are the ones in the fix. The case card is shown with `inc` underlined, then picture 2, then "The exam answer" and point 2) Profit at "Neeche likho…". s05 has the three lines of the fix, with the board timed to them. The end says only "Yaad rakho: revenue sirf costs cover kare to survival, profit nahi." The lesson now has 2 asks, which the table allows for 3 marks.
- Fix 2 (both copies complete before the s03 card): done. The `students` item is at 1.0. In the 1x run (`13_1-0-ask.png`) both copies are fully written when the card opens: Riya has 4 lines and Aman has 6 lines, ending "So the business continues to exist." The card's top edge sits just below the copies and covers no text. In the 3x tests (`360x640-wrong/10_1-0-ask.png`, `11_ask-s03.png`; `390x844/07_1-0-ask.png`) the copies are still being written. That comes from the test speed, not from the lesson.
- Fix 3 (space above the figure titles): done. In `360x640-wrong/20_2-1-end.png` the "Earlier boards · 3" tab sits above the three frames, and "Slowly" is clear.
- Polish (the opening line in the model answer): done. The end card's model answer opens with "The case shows the three organisational objectives of management: survival, profit and growth." See `360x640-wrong/21_end.png` and `1280x720/14_end.png`.

### The asks (judged fresh)

| Scene | Kind | On the board and said before it | Verdict | Why |
|---|---|---|---|---|
| s02 | tiles (Profit / Survival / Efficiency) | The case card with "was earning enough revenue to cover the costs" underlined, and the same sentence written below. Sir says only "look at this line" and "which objective of management is this?" No figure and no objective name anywhere yet (`03_ask-s02.png`). | pass | Naming the objective is the identify mark, and it is the trap of this question: "cover the costs" pulls to Profit, and "costs" pulls to Efficiency. Survival is NCERT's own definition ("earn enough revenues to cover costs"). The two nudges (14 and 15 words) end "phir socho". The praise is 13 words. |
| s03 | two (Riya / Aman / Both) | Picture 1 labelled Survival. The opening line naming survival, profit and growth. Two copies with the same heading and the same idea: Riya paraphrases, Aman quotes "… earning enough revenue to cover the costs." Nothing on the board or in Sir's words mentions quoting. The question card has scrolled off and is one tap away in the header. | pass | This is the trap of the "quoting lines" pattern (guide, reviewer's list item 3). "Both" is the real mistake, since the idea and the heading are the same in both copies. Aman's quote matches the case word for word, with "…" in place of the cut words. The nudges are 12 and 17 words and end "phir socho". The praise is 13 words. |

The three points and the opening line on the board and on the end card match the teachers' answer word for word. Profit is described as covering costs and risks and giving an incentive (NCERT). Growth is measured by sales, employees, products and capital investment, as the book puts it. `validate.py`: PASS, 0 errors, 2 warnings (the Efficiency tile is long but shows fully at 360; no catch ask). Speech is about 1.9 min of the 150 s allowed, with 2 asks and 1 of them choose-one. `test/*/report.json` at 360x640-wrong, 390x844 and 1280x720: finished, and errors, overflow, hidden, sizeChanges and figure are all empty. The 1x run is clean too.

### The screens

I looked at both contact sheets of `360x640-wrong` and singly at `03_ask-s02`, `04_after-s02`, `12_after-s03`, `20_2-1-end` and `21_end`. I also looked at the `1280x720` sheet and `14_end`, the `390x844` sheet 1, and the 1x run's three sheets plus `13_1-0-ask` and `19_2-0-s04`. Nothing is covered. Nothing is cut off at the right edge. No Devanagari and no draft tag. The figure is three framed pictures (bars and arrows) that carry information from the case. The end shows the complete model answer, the three points with quotes, and "Marks: 3 of 3".

No screen faults.

Polish, not blocking:
- The copies are written on a real-time clock. At the player's 1.25x or 1.5x speed they finish about 1 to 2 s after the s03 card opens. They stay in view, not covered, so nothing misleads the student.
- The Riya nudge says "look at the first two words of the question" while the question card is off screen. It is one tap away in the header, and the hint names the two words.

Verdict: PASS
