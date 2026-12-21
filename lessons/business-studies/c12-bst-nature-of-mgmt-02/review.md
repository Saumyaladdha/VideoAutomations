# Review: c12-bst-nature-of-mgmt-02

Round 1 reviews: review/round-1-examiner.md (FIX), review/round-1-content.md (PASS with 4 fixes), review/round-1-screen.md (FIX).

## Changes made (round 1)

Examiner
1. s03 say[2], invented "half ... half" mark split: replaced with the examiner's exact line ("Ye ek poora mark hai: objective, uski line, aur ye sentence, teeno milkar." / "That is one full mark: the objective, its line and this sentence, together."), `dev` to match. Point 1 stays at 1.15.
2. s04 say[0], "so the second objective is plain, Profit" before the tiles ask: replaced with the examiner's exact line ("Ab story aage badhti hai: software ko recognition mila aur company ne profits banane shuru kiye."), `dev` to match. Profit is named only in the `ok` feedback.

Content
1. s05 say[1], "story ke last hisse me" cue: replaced with "Dhyan rakho, is story me kai achhi baatein hain, par har achhi baat growth nahi hoti." (hi/dev/en as given).
2. s03 say[2], mark split: same sentence as examiner fix 1. The two fixes disagree only in wording; the examiner's text was used, as the examiner wins.
3. s02 right-answer line and hint, "upar kuch nahi bacha" (a detail the case does not print): replaced with the reviewer's exact right-answer line and hint (hi/dev/en). The Profit nudge asks "does the line say anything was left after the costs", a question, not a claim; kept.
4. End say[0], the library's stock "Dekha, ..." opener: replaced with "Survival, profit aur growth, teeno ka saboot case ki apni lines me tha." `remember_at` kept at [1.3, 2.25, 2.75].

Screen
1. s01, the ask line and its two highlights never on screen: added a `write` under the card at s01 3.4, `Quoting lines = case's exact words in " "` (41 characters), as Sir says it. The 390x844 run now shows the full ask line with both highlights and the new line below it (03_0-0-s01). The player bug (`peek()` inside a tall card) is written under "Needs" in plan.md for KNOWN-ISSUES.md; the writer does not edit `pipeline/`.
2. s04, "to doosra objective saaf hai, Profit": cut (same change as examiner fix 2).
3. s04, empty board while Sir reads the line asked about: added a `write` `wrap` at s04 1.2 as Sir reads it. Not the reviewer's exact text: with "... the company started making profits." on the board, validate.py fails with an ERROR ("the right answer "Profit" is already written on the board before the ask"), so the board carries the case's next sentence only, word for word: "It was a big incentive for Sana and Mihir for the continued successful operation of the enterprise." This is the line the ask is about, and it gives nothing away.
4. Part heading `Point 3, with "..."`: s06 title renamed to "Point 3: Growth"; the optional rename was done too, section "After survival" is now "Points 2 and 3". For the same reason (stray quote marks, and the word "profits" next to the s04 ask), the s04 title `The line after "profits"` is now "Where the next line goes".

Minor items in the screen review (end card over the tips, closing quote alone on a line at 390x844, the "Earlier boards" pill, the half-hidden line over the s05 card) are player items; no lesson change.

Checks after the changes (2026-12-17)
- validate.py: PASS, 0 errors, 2 warnings. Both are answered in plan.md section 10: "Profit" in the s03 opening line (a list of the three names; the ask is where the "It" line goes), and the catch ask (refused by compare.py because lesson -01 of the chapter has one).
- compare.py: PASS, 0 errors, 0 warnings.
- build.py: built, 19 clips, 13 with audio. 6 clips changed since recording and play as subtitles until voiced again: s02_ok, s02_hint, s03, s04, s05, end.
- test.js: 390x844 PASS (29 screens), 360x640 wrong-first PASS (39 screens), 1280x720 PASS (29 screens); 0 errors, 0 overflow, 0 hidden. All 390x844 contact sheets looked at.
- export_script.py: script.md rewritten.
- Main path after the changes needs the new recordings to measure; the old lengths were 229.7 s, and the changed sentences are about the same length or shorter.

## Round 1
- Examiner: FIX: copy matches the model answer in every field, 1+1+1 = 3; two fixes: invented half/half mark split in s03, "Profit" spoken just before the s04 ask (review/round-1-examiner.md)
- Content: PASS: correct and well taught; 4 non-blocking fixes (s05 cue to the answer's place, s03 mark split, s02 added detail "upar kuch nahi bacha", stock "Dekha" end opener) (review/round-1-content.md)
- Screens: FIX: s01 ask line and highlights off screen, s04 answer said before the ask, s04 board empty, s06 title with stray quotes (review/round-1-screen.md)
Fixes for the writer:
1. s03 say[2]: replace the half/half mark split with the one-full-mark line.
2. s04 say[0]: stop naming Profit before the tiles ask.
3. s05 say[1]: drop the "last part of the story" cue.
4. s02 right-answer line and hint: say only what the case says.
5. End say[0]: replace the stock "Dekha, ..." opener.
6. s01: add a short write under the card so the ask line and its highlights come on screen.
7. s04: write the line being asked about on the board as Sir reads it.
8. s06 title to "Point 3: Growth" (section "Points 2 and 3").
Verdict: FIX

## Round 2
- Final review: PASS: every round-1 fix landed (s04 board line changed for a good reason: the validator refuses "making profits" before the ask); validate PASS 0 errors, compare PASS; 10 fresh sheets looked at, nothing cut off or given away; copy identical to the model answer, 1+1+1 = 3, every quote word for word and once in the case; main path about 229 s. Voice: 6 changed clips (s02_ok, s02_hint, s03, s04, s05, end) are not recorded yet and the Dec 16 video is out of date; run voice to test, then the video step again. Non-blocking: copy the peek() tall-card bug into KNOWN-ISSUES.md; refresh plan.md §4. (review/round-2-final.md)
Fixes for the writer: none.
Verdict: PASS

## Visual rework
What changed (2026-12-17; visual-first.md):
- Opening (`style.opening` now `draw-first`): a three-panel story strip, `figures.story` (made by `fig_story.py`; render checked), draws itself part by part as Sir tells the case in three short sentences: Day 1 (Sana and Mihir at their laptops, Revenue bar = Costs bar), Slowly (Revenue above Costs), 2 years on (more staff, new products, customers). Sir no longer reads the question; he highlights "was earning enough revenue to cover the costs", "the customer base increased manifold" (new `[[cust|…]]` piece, wording unchanged), "Quoting lines" and "the objectives of management" on the card as he says them. The strip stays pinned in all three parts (small in parts 2 and 3); each objective gets its label (Survival, Profit, Growth) under its panel once the student has named it, and the panel Sir talks about glows or pulses.
- Interactions, 3 → 5 asks (T A:cell A:mcq A:two A:tiles A:mcq T): new s02 `cell` (where on the Day 1 / Slowly / 2 years on timeline does the survival line belong), the s03 bet (Survival vs Profit, kept), new s04 `two` (Riya without the quote vs Aman with it: who gets the full mark for point 1; point 1 is written in the praise), s05 tiles ("It" line → Profit, kept), s06 growth line (mcq, kept). A `pick` was first tried for s02 but compare.py refused it, because lesson -01 now opens with a pick.
- The copy is unchanged: opening line and points 1 to 3 word for word, 1 + 1 + 1 = 3. To make room, the intro, the s04 praise (the extra "social or personal" line dropped) and the end's last line are shorter.
- Main path: 246 s before, 227 s after (limit 255 s). Two warnings from before remain (the catch ask that compare.py refuses; "Profit" in the opening line before the s05 tiles), both answered in plan.md section 10.
- Checks: validate PASS (0 errors, 2 warnings), compare PASS (0 errors, 0 warnings), build OK, test.js 390x844 PASS, 360x640 wrong-first PASS, 1280x720 PASS (0 hidden, 0 overflow); I looked at the 390x844 sheets. A player detail found along the way: showing a figure part after a tall question card has scrolled moves the view back up to the card (ensure() on the figure sets LASTEL), so the reveals in part 1 after s01 are pulses and the Survival label appears at the start of part 2.
- Voice: none of the 28 clips match the new words. Run voice again, then the video step.
- No generator script: lesson.json was edited directly; `python3 fig_story.py --write` remakes the figure.

## Changes made (visual review)
Fixes from `review/round-v1-visual.md`, applied to lesson.json directly (no generator script; the figure is unchanged).
1. s01 picture first: `show f1` 0.02, `sana` 0.08, `mihir` 0.14; the question card moved from 0.05 to 0.6. In the tests the Day 1 panel is now the first thing on the board (390x844 and 1280x720 from the first frame).
2. s01 say[1] no longer gives the s02 answer: "Pehle revenue aur costs equal, phir software chal nikla aur revenue costs se upar gaya." The reviewer's "barabar" was changed to "equal", because validate.py fails a Hindi word for an everyday English one. `mark surv` at 1.2 deleted (s02 marks it).
3. s01 say[3] no longer reads the ask line: "Hamara kaam: is story me management ke objectives pakdo, har ek case ki apni line ke saath." `obj` highlight at 3.45 (on "objectives"), `ql` at 3.8 (on "apni line"), the write at 3.95.
4. s02 say[0]: "Board par ye line dekho." (the line is written at 0.5).
5. s06: the 2.3 pulse is now `f3` (whole panel), and the `team3` pulse moved to `"at": "ans"` beside the swap to `lab3`.
6. Not as written: validate.py fails a section with more than one `fig` ("at most one figure per section"), and s05, s06 and s07 are one section. Instead the section's single figure (s05) is now default size instead of "s", so it stays readable through s06 and s07. Checked at 360x640: at the s06 ask the "+ staff", "products" and "customers" labels are readable, and nothing overflows or is hidden.
7. s07 say[0] shortened ("Case ki agli line ek aur proof deti hai: expanded their product line."), s07 say[3] deleted, the `lab1 lab2 lab3` pulse moved from 3.2 to 2.9. End say[2] deleted; the remember list was put in spoken order ("Quoting lines" in say[0], "Survival, not Profit" in say[1], then "Each point: heading, quote, one sentence") with `remember_at` [0.6, 1.3, 1.8].
8. s05 say[1]: "Par theek agli line dekho, jo board par likhi hai." The write stays at 1.2.
- The teachers' copy (opening line, points 1 to 3, quotes, marks 1 + 1 + 1 = 3) is unchanged. Speech in all clips dropped from about 5.9 to about 5.4 min. The main path is shorter than the 227 s from before and stays within the 255 s limit.
- Checks: validate PASS (0 errors, 2 old warnings: "Profit" visible before s05; no catch ask, which compare.py refuses), compare PASS (0/0), build OK (28 clips, no audio yet), test.js 390x844 PASS (34 screens), 360x640 wrong-first PASS (50 screens), 1280x720 PASS (35 screens), 0 errors, 0 overflow, 0 hidden at all three. export_script.py: script.md rewritten.
- In test mode the first sentence of s01 holds for about 13 s with no audio, and at 360x640 the panel only appears in the 6th frame. This is a timing quirk of playing without audio. With voice, 0.02 of the first sentence is about 0.1 s.
- Voice: run voice again for every changed clip (s01, s02, s05, s07, end, and the others that build.py lists as changed), then the video step.

## Visual rework check
Final checker (did not write or fix the lesson). Rule: `pipeline/rules/visual-first.md`.
- Fixes from `review/round-v1-visual.md`, checked in lesson.json:
  1. s01 picture first: landed. `show f1` 0.02, `sana` 0.08, `mihir` 0.14, the question card at 0.6. In the 390x844 sheet the Day 1 panel is on the board from the first frame. The figures inside only appear by frame 5, which is the known no-audio test timing.
  2. s01 say[1] no longer pairs the survival line with panel 1 ("Pehle revenue aur costs equal ..."). `mark surv` removed from s01: landed.
  3. s01 say[3] no longer reads the ask line: landed. The `obj`/`ql` highlights are kept.
  4. s02 say[0] is now "Board par ye line dekho.": landed.
  5. s06 2.3 pulse is now on `f3`, and the `team3` pulse is at "ans" beside the swap to `lab3`: landed. At the s06 ask no single option is highlighted.
  6. Done another way, because validate allows only one fig per section: the s05 figure is now default size. At 360x640 (sheet3, s06 ask frames 40 to 45) "+ staff", "products" and "customers" can be read: accepted.
  7. s07 say[0] is shorter, s07 say[3] and end say[2] are deleted, the pulse is at 2.9, and `remember_at` is [0.6, 1.3, 1.8]: landed.
  8. s05 say[1] is shorter, and the write stays at 1.2: landed.
- validate.py (rerun): PASS, 0 errors, the same 2 old warnings. 5.4 min of speech, 28 clips, pattern T A:cell A:mcq A:two A:tiles A:mcq T.
- The test sheets are newer than index.html (18:38): 390x844 at 18:39, 360x640-wrong at 18:41. report.json at both sizes: 0 errors, 0 overflow, 0 hidden, 0 size changes, finished. I looked at 390x844 sheets 0 and 2 and 360x640-wrong sheet 3. Nothing overlaps or is cut off. Wrong answers show the red mark and a nudge, and the end card is clean.
- Copy and marks: the opening line and points 1) to 3) (head, quote, text, mark) match question.json `model_answer` word for word. 1 + 1 + 1 = 3.
- Visual-first: the lesson opens on the story strip. Sir no longer reads the question or the board lines aloud. The student acts 5 times (cell, bet mcq, two, tiles, mcq). No answer is given away before its ask. The s05 "started making profits" line is already accepted as non-blocking.
- Still to do (not a fix to the lesson): run voice again for the changed clips, then the video step.
Verdict: PASS
