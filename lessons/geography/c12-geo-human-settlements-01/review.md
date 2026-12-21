
## Changes made (round 1)

Examiner: PASS, no fixes. Advisory on s03 say[0] applied: "Ab yaad rakho: level ek share hai, count nahi; 1911 me share gira tha, par Rohan logon ki ginti ki baat kar raha hai." (the old line said Rohan's claim trips on share against count; it trips on towns against people, the share is only the tempting cell).

Content review:
1. s04 option B nudge now names the mistake: "Jo fall dikha wo level ke column ka hai, 1911 me 10.84 se 10.29, aur 1901 ka dash to koi figure hi nahi hai." / "Decennial growth ka column 1911 se neeche padho, phir socho." (`dev`, `en` to match).
2. s04 say[2] no longer gives the reason: "Ab is column ko 1911 se 1951 tak khud padho, aur reason ke liye socho, ye growth kahan se aayi: purane towns se, naye towns se, ya dono se?" NCERT's reason stays in the right-answer praise and the `ok:2.35` board line.
3. "farq" → "difference" in s02 praise sentences 2 and 3 ("difference 6.45"; "Do percentages ka difference percentage points me hota hai") and the End exam tip; s02 option D nudge "kul population" → "total population". `dev` updated (डिफ़रेंस, टोटल).
4. s04 options shortened as suggested: A "Increased continuously, 0.35 to 41.42 per cent." · B "First fell, then rose, as new towns came up." · C "Increased continuously; towns grew and new ones came up." (trend + reason) · D "Towns rose from 1,815 to 2,843, so growth rose." Each now wraps to two lines. The card is lower, but the column is still hidden (390: rows 1901 and 1911 only; 360: table body hidden) because the view resets to the card's top: logged in `pipeline/KNOWN-ISSUES.md` as a [player] issue and in plan.md "Needs".

Screen review:
1. [player] Ask card hides the marked rows of the tall question card (s04 at 390 and 360, s02 at 360): not fixable in the lesson (the `question` block has no table-only option; `only` works on `subs`). Lesson fallback applied: the s04 prompt now names the column, "Decennial growth, 1911 to 1951: which answer earns the mark?"; options shortened (content fix 4). Player fix logged in `pipeline/KNOWN-ISSUES.md` with the test case to add.
2. s04 say line 3 no longer says option C's reason (same change as content fix 2; the content reviewer's wording used, since it also makes the student think where the growth came from).
3. [player] "Earlier boards · N" pill over text at 360×640: logged in `pipeline/KNOWN-ISSUES.md`.
4. [player] End card opens before the `remember` tips are written (still seen in the new 390 `29_2-0-end`, `30_end`): logged in `pipeline/KNOWN-ISSUES.md`, to confirm in the video.

Checks rerun: validate.py PASS (0 errors, 0 warnings, 22 voice clips); compare.py PASS (0 errors, 0 warnings); build.py OK; test.js 390×844, 360×640 --wrong and 1280×720 all PASS (no errors, overflow, hidden items or size changes); 390×844 sheets looked at; export_script.py rewrote script.md.

## Round 1
- Examiner: PASS: copy matches the model answer word for word, marks 1+1+1 = 3, all numbers recomputed; one optional wording advisory for s03 (review/round-1-examiner.md)
- Content: FIX: s04 option B nudge did not name the mistake, s04 say gave the reason before the ask, "farq"/"kul" for "difference"/"total", s04 options too long (review/round-1-content.md)
- Screens: FIX: ask card hides the marked table rows (s04 at 390/360, s02 at 360) [player], s04 say line 3 gave option C away, "Earlier boards" pill over text [player], end card before the tips [player] (review/round-1-screen.md)
Fixes for the writer:
1. s04 option B nudge: name the fall in the level column (10.84 to 10.29) and the 1901 dash.
2. s04 say[2]: drop NCERT's reason before the ask; ask where the growth came from instead.
3. "difference" for "farq" (s02 praise, End tip), "total population" for "kul population" (s02 option D); dev to match.
4. Shorten the four s04 options; name the column in the s04 prompt; log the ask-card, pill and end-card issues in KNOWN-ISSUES.md [player].
Verdict: FIX

## Round 2
- Final review: PASS: every round-1 fix landed (the three [player] items logged in KNOWN-ISSUES.md, with the lesson fallback in the s04 prompt); validate and compare 0 errors, 0 warnings; tests fresh (newer than index.html) and clean at all three sizes; copy is the model answer word for word, 3 marks; every number recomputed (review/round-2-final.md)
Fixes for the writer:
none
Verdict: PASS

## Visual rework
- Opening: Sir no longer reads the question. s01 tells Rohan's claim in two short sentences and highlights it on the card (the card is the subject's own table); s02 is a 24-second true/false blitz (`lightning`, 4 cards on the claims: fewer towns in 1911 (T), so fewer urban people (F, Rohan's "so"), population in thousands (T), a 1901 growth figure (F)). It starts about 11 s into the lesson. The other two Geography lessons open with an estimate (world population) and given-first (primary activities); style.opening is now `recall-first`.
- Pictures (made by `fig_settlements.py`, which checks every number against the table and writes them into lesson.json; looked at with render_svg and in the 390x844 sheets). Each column keeps its own colour throughout: towns blue, urban people orange, share green, growth purple.
  - `cols` (4.1, pinned): the four columns as four pictures (houses, people, a pie share, rising bars), shown one by one as Sir names them; after the answer, the share in 1901 and 1951 as two bars with a "+6.45 points" bracket.
  - `ba` (4.2, `draw` in the copy after the answer): 1901 to 1911 before and after. Towns 1,827 to 1,815 (−12, red down arrow), urban people 25,851.9 to 25,941.6 thousand (+0.35%, green up arrow). Colours are written in as attributes because a `draw` sits outside the pinned-figure styles.
  - `gr` (4.3, pinned): decennial growth 1911 to 1951 as bars that appear year by year; after the answer, a trend arrow and the reason, towns 1,815 to 2,843.
- Interactions: there were 3 asks (mcq, catch, mcq) and now there are 5: lightning (opening), pick (tap the picture that is the level of urbanisation), tiles (the rise: 41.07 / 6.45 / 7.00 / 36,591.8, with the earlier mcq's real-mistake nudges), catch (the 1911 cell that tests Rohan, unchanged), mcq (trend + reason, unchanged). On the main path they come at about 11, 42, 57, 88 and 135 s. No kind repeats back to back, and there is no slider.
- The 4.2 and 4.3 sections no longer show the tall question card again where it is not needed (4.3 reads the bars instead), so the picture keeps its place on the board.
- The teachers' copy is unchanged word for word (4.1, 4.2 in three lines, 4.3 in two lines; 1 + 1 + 1 = 3 marks).
- Main-path speech went from about 218 s to about 191 s (limit for 3 marks: 165 to 255 s). The whole script is about 5.2 min with every nudge. There are now 31 voice clips, and voice must be recorded again.
- Checks: validate PASS (0 errors, 0 warnings). compare PASS (0 errors; 2 library-budget warnings: pick and its device "where-on-figure" are in 2 of 3 Geography lessons, as the world-population lesson also has a pick). build OK. test.js 390x844, 360x640 --wrong and 1280x720 all PASS (no errors, overflow, hidden items or size changes). The 390x844 sheets were looked at. export_script.py rewrote script.md.

## Changes made (visual review)
Visual review round v1 (review/round-v1-visual.md), every fix applied; the teachers' copy, the 1 + 1 + 1 = 3 marks and the length are unchanged.
1. s01 underlines t01 (0.5) and t11 (0.7); the s02 lightning ask has `focus: "t11"`; card 3 is now "In 1911 the share of urban people was lower than in 1901." (true: 10.29 against 10.84). The marks and the focus did not move the card window, because of a [player] bug (offsetTop of a table cell, logged in pipeline/KNOWN-ISSUES.md). Lesson fallback: a small table "From the table: 1901 and 1911" (towns, urban people, % of total, growth) is written under the card at s01 1.15, so all four blitz cards can be judged on screen (05_ask-s02: at 390 the whole table is in view above the ask card; at 360×640 only its title shows, and the two rows are under the ask card, the same [player] ask-card issue already logged for this lesson).
2. s04: underline l01 at 0.4, show b01 at 0.5, underline l51 at 0.8, show b51 at 0.9 (before the tiles ask); the "+6.45 points" bracket and the 4.1 line stay at the praise. 14_ask-s04 at 390: the 1901 and 1951 share bars, with 10.84 % and 17.29 %, are on screen above the tiles.
3. s05: the `ba` before/after picture is drawn at ok:0.3, before the 4.2 copy lines.
4. Cut: s05 praise line 3 (unit tip, still in end.say[3] and remember[2]); s06 say[0] (status now at 0.1; bars g11 0.5, g21 1.2, g31 1.4, g41 1.6, g51 1.85); s07 say[1]. The 4.2 copy lines are re-timed to the two praise lines (ok:1.1, mark p01 ok:1.4, ok:1.6, ok:1.85). Catch answered to mcq open is now 63 words, about 25 s.
5. s05 say[1] is the bus-depot analogy (hi / dev / en as given), with the note "Like a bus depot · Fewer buses ≠ fewer passengers" at 1.4.
6. s07 option A nudge, line 2: "Status line dekho: trend ke saath ek reason bhi maanga hai, phir socho." (dev and en to match).
7. `fig_gr` is shorter: H 236 to 148 (base 122, top 24). The title is now on two lines at the top left ("Decennial / growth (%)"), the towns note (houses, "Towns 1,815 to 2,843") sits in the empty corner left of the 1911 bar, and the trend arrow runs from (110, 92) to (318, 16). New asserts: the arrow clears the 1921, 1931 and 1941 value labels, the 1911 label, the title and the 1951 label; the note clears the arrow and the title. At 360×640 the s07 ask screen (36_ask-s07) shows the title, all five bars with their values and the axis years. In the praise screen (40_2-1-s07-ok) the board glides about 15 px as the copy lines are written, so the top of the title and the "41.42" label touch the top edge. This is a [player] glide, logged in KNOWN-ISSUES.md.
- Not changed (nit): the `pick` / `where-on-figure` budget warning stays, as the reviewer allowed (the pick teaches level = share).
- Checks: validate PASS (0 errors, 0 warnings, about 4.9 min of speech, 31 clips); compare PASS (0 errors, the same 2 budget warnings); build OK; test.js 390x844, 360x640 --wrong and 1280x720 all PASS (no errors, overflow, hidden items or size changes); export_script.py rewrote script.md. Voice must be recorded again: it has not been recorded for this version.

## Visual rework check
Final checker (did not write or fix the lesson). Read round-v1-visual.md and "Changes made (visual review)"; checked lesson.json, the newest tests and sheets.
- Tests are fresh (index.html 18:49:56; 390x844 18:50, 360x640-wrong 18:52, 1280x720 18:53). All three reports: finished, 0 errors, 0 overflow, 0 hidden, 0 size changes. validate.py rerun: PASS, 0 errors, 0 warnings, about 4.9 min of speech, 31 clips.
- Fix 1 landed: s01 underlines t01/t11, s02 `focus: "t11"`, card 3 is now "In 1911 the share of urban people was lower than in 1901." (true, 10.29 < 10.84), and the fallback table "From the table: 1901 and 1911" is in view above the blitz card at 390 (05_ask-s02). At 360 the two rows sit under the ask card: the logged [player] issue (KNOWN-ISSUES.md, offsetTop of a table cell), not a lesson fault.
- Fix 2 landed: 1901 and 1951 share bars (10.84 %, 17.29 %) are on screen above the tiles ask (14_ask-s04); the "+6.45 points" bracket and the 4.1 line come with the praise.
- Fix 3 landed: the before/after `ba` picture (towns 1,827 to 1,815, −12; urban people 25,851.9 to 25,941.6 thousand, +0.35 %) is drawn before the 4.2 copy lines (20_after-s05, 21).
- Fix 4 landed: the three lines are cut; catch to mcq is about 25 s.
- Fix 5 landed: bus-depot analogy in s05 with the note "Like a bus depot · Fewer buses ≠ fewer passengers"; it does not name the cell.
- Fix 6 landed: option A nudge "Status line dekho: … phir socho." (seen at 360, 37_2-1-ask).
- Fix 7 landed: `gr` is shorter; at 360 the ask screen (38_ask-s07) shows the title, all five bars with values and the years. The ~15 px glide in the praise screen is the logged [player] issue.
- Opening: Rohan's claim in one line plus the true/false blitz; Sir does not read the question aloud. Student busy: 5 asks (lightning, pick, tiles, catch, mcq), a figure for every main idea.
- Copy and marks unchanged: the three copy lines equal question.json model_answer word for word; marks 1 + 1 + 1 = 3. No answer given away before its ask; no figure numbers wrong.
- Open (not a FIX): voice must be recorded for this version; the two [player] issues above stay in KNOWN-ISSUES.md.
Verdict: PASS
