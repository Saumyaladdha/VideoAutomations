## Changes made (round 1)

Reviews read: review/round-1-examiner.md (PASS, no fix; one observation), review/round-1-content.md (PASS, 3 fixes), review/round-1-screen.md (FIX, 6 fixes). All fixes applied; none rejected.

Examiner
- Observation (s03 green "After December 1991" note): recoloured to navy (default ink) so green stays for answer lines only. The red "Before" line is unchanged.

Content
1. end + remember: `end.say[2]` now "Har reason me heading, fact, phir use kholo, jaise kisko kya benefit mila, tabhi Examine ka answer poora hota hai." (dev and en to match); `remember[1]` now "Each reason: heading, fact, then open it up" (43 chars). Optional part also applied: s08 praise sentence 1 now "Examine ka matlab hai reason ko kholna, yahan, kisko kya mila, aur kis issue par."
2. s05 option `one`, nudge sentence 2: now "Vision us duniya ka hai jo dono banana chahte hain, phir socho." ("abhi nahi hai" removed: no claim about today's world order).
3. s09 `ok_say[1]`: "NCERT me" replaced by "Is answer me" (the wording that follows is the bank's "one of the largest", not NCERT's "second largest").

Screen
1. s02 rows shortened: Riya "Soviet aid: Bhilai plant" (24), Aman "More than 80 agreements" (23, hedge kept). Voice unchanged. Both rows end inside the box at all three sizes (360 `16_0-2-s03-ok`, 390 sheet0/1).
2. s01 `question` item given `"label": "CBQ · Teachers' bank"`; `source.label` unchanged. "6 MARKS" now sits on the chip line inside the card at 360, 390 and 1280.
3. s09: two `sm` working lines added, "A friendship lasts when both sides gain" at 0.6 and "For each fact: who gave it, who needed it?" at 2.3 (navy, not the copy's blue). The board now changes during say 0 to 2; point 3 stays at `ans`, so the sort answer is not shown early. (Chosen over the heading-only option: that would have put the 136-character first sentence in a `write wrap`, over the 110 limit, and broken the guide's Q6 layout.)
4. s09 sort: prompt "Where does each fact go?" (one line); cards "Oil needs", "Arms market", "Cryogenic rocket", "Nuclear energy". At 360x640 all four cards show in two rows (`46_ask-s09`).
5. s08 option B: "Nothing: the fact is enough" (one line with the ✗). The first 360 test then flagged option C as cut off at the bottom of the card, because option A still took two lines, so option A was also shortened to "Who gains, on which issues". All three options are now one line, and hidden=0.
6. s10 closing line `at` 5.35 → 5.1. At 360x640 the line is fully written while Sir is still reading it (`54_3-1-s10`). The end card covering it afterwards is the shared player's end-card timing (already in KNOWN-ISSUES).

Checks rerun: validate 0 errors 0 warnings (6.8 min, 27 clips); compare 0 errors, the same 3 variety warnings justified in plan.md s6; build OK (no audio yet); test 390x844 PASS (47 screens), 360x640 --wrong PASS (57), 1280x720 PASS (43), all with 0 errors/overflow/hidden/size changes; export_script rewritten. The 390x844 sheets were checked by eye.

## Round 1
- Examiner: PASS: every mark-earning line of the model answer is on the copy word for word, marks 2+2+2 = 6; one observation (green s03 note) (review/round-1-examiner.md)
- Content: PASS: correct and well bridged; 3 non-blocking fixes (end/remember rule, s05 "abhi" nudge, s09 "NCERT me") (review/round-1-content.md)
- Screens: FIX: s02 rows cut off, 6 marks off the card, s09 empty board, s09 sort card below the fold at 360, s08 option B wrap, s10 closing line covered by the end card (review/round-1-screen.md)
Fixes for the writer:
1. s02: row texts ≤ 24 characters ("Soviet aid: Bhilai plant", "More than 80 agreements").
2. s01: `question` item label "CBQ · Teachers' bank".
3. s09: two `sm` working lines at 0.6 and 2.3.
4. s09 sort: one-line prompt and short cards.
5. s08: option B "Nothing: the fact is enough".
6. s10: closing line at 5.1.
7. end.say[2] + remember[1]: make the "Examine" rule fit all three points.
8. s05 option `one` nudge: drop "abhi nahi hai".
9. s09 ok_say[1]: "Is answer me" for "NCERT me".
Verdict: FIX

## Round 2
- Final review: PASS: all 9 round-1 fixes (and the examiner's observation) landed; validate 0/0, compare 0 errors (3 justified variety warnings); 3 fresh test runs with 0 errors/overflow/hidden; all 13 sheets clean; the copy is the model answer word for word, 2+2+2 = 6, numbers (More than 80, 2001) correct (review/round-2-final.md)
Fixes for the writer: none.
Verdict: PASS

## Visual rework

Made by `make_lesson.py` (intro, sections, style) and `fig_india_russia.py` (the four figures, written into `lesson.json`); both can be rerun. The teachers' copy is unchanged: the same 11 board items, word for word, 2 + 2 + 2 = 6 marks on the same lines.

- **Opening: one-tap challenge.** Sir no longer reads the question. He tells the story in two short sentences ("pakke dost … kyon?", "any three … Examine") and highlights "friendly and cooperative relations", then underlines "any three" and "Examine" as he says them. About 11 s after the intro the student answers "Quick! Whose first fact earns marks?" (Riya's Bhilai plant or Aman's 80+ agreements) and bets how sure they are. Then they find the phrase themselves with a catch: "after the disintegration". It is highlighted only after they tap it. This opening is different from lesson 01 (a picture) and lesson 02 (a real scene, then `two`).
- **Pictures (4 new, each built part by part):**
  - `split`: a time line cut at December 1991, India + USSR before it and India + Russia after it. Riya's fact gets a cross, Aman's fact gets a tick (s03). It replaces the two red/navy "Before/After" lines.
  - `worlds`: three world orders to tap (one superpower, two blocs, several powers). The multipolar world then grows its collective-security ring, the "Talks, not force" bubble and the UN at the centre.
  - `gains`: India and Russia joined by "More than 80 agreements, Strategic Agreement, 2001", and India's five gains appear as chips while Sir dictates them.
  - `twoway`: the two-way street of point 3. Oil, nuclear energy and the cryogenic rocket flow to India; "a market for its arms" flows to Russia; "Both sides gain".
- **Interactions: 8 asks (was 4)**, all different from the one before:
  - s02 mcq with bet (confidence-bet)
  - s03 catch (trap-word)
  - s05 pick on the figure (replaces the reason-1 mcq)
  - s06 examine of Zoya's four vision lines (new; replaces Sir explaining collective security and negotiation)
  - s07 mcq: which heading fits Aman's fact (new)
  - s08 mcq: what Examine still needs (kept)
  - s09 sort: India or Russia benefits (kept)
  - s10 tiles: a fourth true reason earns 0 extra marks (new; replaces Sir's statement)
- **Mark-earning decisions are unchanged:** multipolar, the "who gains" line of point 2, and the sort that decides point 3.
- **Main path:** 335 s before, 336 s after (the limit for 6 marks is 330 to 500 s). Explaining was cut to make room for the asks.
- **Checks:**
  - validate: 0 errors, 0 warnings.
  - compare: 0 errors and 2 warnings (sort device "predict-then-see", kept from round 1; pick in 2 of 3 chapter lessons, kept because tapping the world is the teaching). A lightning round was tried in s06 first; compare rejected it because lesson 02 now has one, so it became `examine`.
  - build OK (42 clips, no audio yet).
  - test PASS at 390x844 (49 screens), at 360x640 with --wrong (73 screens) and at 1280x720 (50 screens), all with 0 errors, overflow, hidden or size changes.
  - The 390x844 sheets were checked by eye.
  - script.md exported again.
- **Needs voice:** all 42 clips are new or changed. Needs a fresh review round before voice.

## Changes made (visual review)

Review read: review/round-v1-visual.md (FIX, 7 fixes). Six are applied as written; fix 3 is applied in another form, because the form the reviewer asked for fails `compare.py`. An earlier fixer had put the changes into `make_lesson.py` and `fig_india_russia.py` and was cut off during the 1280x720 test; this pass checked each fix against the scripts and `lesson.json` (remaking the lesson gives the same file, byte for byte), reran every check and looked at the screens. The teachers' copy is unchanged: the same 11 board items, word for word, 2 + 2 + 2 = 6 marks on the last line of each point.

1. **s01, the opening picture: applied.** The `split` figure is pinned at s01 sentence 0.3. Riya and Aman are scene-kit busts (`scene.bust`), each with a note card: "Soviet aid: Bhilai plant", "More than 80 agreements". Riya appears at 0.4 and Aman at 0.7, about 2 to 3 s into the first sentence. The two s02 text rows are gone; the tick at the s02 answer lands on Aman's card. In s03 the time line is drawn under the same two students: a line drops from each card onto its side of December 1991, and Riya's card gets the cross.
2. **s04, the copy skeleton: applied.** The `worlds` figure opens with the shape of the copy: "Opening line", three boxes "Point 1/2/3 · 2 marks", "Closing line", built over sentence 0, and the "Opening line" box glows as the line is written. "ab copy shuru karte hain" moved into s03's last praise sentence; s04's first sentence now names the skeleton as it is drawn. The skeleton is swapped for the three world orders at s05.
3. **s07, two mcq in a row: applied as `tiles`, not `two`.** A `two` ask is a `compare.py` error here: the chapter's previous lesson, c12-pol-bipolarity-02, already has one ("use it in every other lesson at most", `variety.py`). So the same disagreement is shown on the figure: Aman's heading "Strategic and political cooperation" and Zoya's "Cooperation in defence, energy and science", each beside its bust, and the student taps a tile: Aman, Zoya or Both. The right answer ticks Aman's heading and strikes Zoya's. The reviewer's nudges are kept (Zoya's heading "belongs to the third reason, about arms and oil"). s07 is now `tiles` and s08 `mcq`, so no kind repeats in a row.
4. **Colours: applied.** India is blue (s1/f1/t1) and Russia orange (s2/f2/t2) in `split`, `gains` and `twoway`, the colours of the "India benefits" and "Russia benefits" boxes of the sort. In `twoway` the arrow into India is blue and the arrow into Russia orange. The USSR era stays purple.
5. **s06, Zoya's lines: applied.** The `copy` item is at 1.0. All four lines are fully written when the ask opens at 390 (`25_ask-s06`) and at 360 (`34_ask-s06`).
6. **s06 at 360x640: applied.** The large multipolar world is shorter (viewBox height 150, ring radius 48), with "Collective security" beside the ring and "Multipolar world" at the lower right. At 360 "Zoya's answer" and all four rows are fully visible during the ask (`34_ask-s06`).
7. **s08 at 360x640: applied.** The five gain chips sit in two rows tight under the India–Russia line (figure height 142, no reserved band). At 360 during the s08 ask, "2. Strategic and political cooperation:" and its three lines show below the figure (`52_ask-s08`).

Parts: the question has one part ("Examine any three reasons"), so the lesson has no `parts`.

Checks rerun, one after another:
- validate: PASS, 0 errors, 0 warnings. 8 asks (mcq+bet, catch, pick, examine, tiles, mcq, sort, tiles), 42 clips, about 8.7 min of speech in all. The main path is 829 words, about 360 s (limit for 6 marks: 330 to 500 s).
- compare: PASS, 0 errors, 2 warnings, both kept from before (sort with the device "predict-then-see"; pick in 2 of 3 chapter lessons).
- build: OK (42 clips, no audio yet).
- test 390x844: PASS, 55 screens. 360x640 --wrong: PASS, 78 screens. 1280x720: PASS, 54 screens. All three: 0 errors, overflow, hidden or size changes.
- Seen by eye: all five 390 sheets; at 360 the opening, s03, s04, s06, s07, s08 and s09 screens; one 1280 sheet.
- script.md exported again.

Needs voice: all 42 clips are new or changed (none recorded yet). Needs a fresh review round before voice.

## Visual rework check

Checker: fresh final checker (did not write or fix the lesson). `lesson.json` not edited.

What I checked
- Rules read: `visual-first.md`, `schema.md`, `figure-guide.md`, the Political Science guide (Q6 layout). Lesson files read: `question.json`, `lesson.json` (every scene, ask, nudge and figure part), `review/round-v1-visual.md`, the "Changes made (visual review)" block above.
- `validate.py c12-pol-bipolarity-03`, rerun now: PASS, 0 errors, 0 warnings, 8 asks (mcq+bet, catch, pick, examine, tiles, mcq, sort, tiles), 42 clips.
- Tests: the three reports (12:16, 12:18, 12:21) are newer than `lesson.json` (12:13:28) and `index.html` (12:13:46), so no rerun was needed. 390x844: 55 screens; 360x640 --wrong: 78 screens; 1280x720: 54 screens; each finished with 0 errors, overflow, hidden and size changes. I looked at all five 390x844 sheets and all seven 360x640-wrong sheets.
- The seven fixes of round v1, each seen in `lesson.json` and on the sheets:
  1. Opening picture: landed. Riya and Aman are busts with note cards from s01 sentence 0 (390 `04`, 360 `04`); the tick lands on Aman's card; the time line grows under the same two students in s03.
  2. Copy skeleton in s04: landed (Opening line · Point 1/2/3 · 2 marks · Closing line, "Opening line" glows).
  3. s07 no longer an mcq: landed as `tiles` (Aman / Zoya / Both) with the two headings beside the busts; s08 stays mcq, so no kind repeats in a row. The reason for `tiles` in place of `two` (compare.py) is sound.
  4. Colours: landed. India blue, Russia orange in `split`, `gains`, `twoway`, matching the sort boxes.
  5. Zoya's four lines are fully written when the s06 ask is open (390 `25`, 360 `34`).
  6. 360x640, s06: "Zoya's answer" and all four rows are visible under the shorter figure (`34_ask-s06`).
  7. 360x640, s08: "2. Strategic and political cooperation:" and its body show below the figure (`52_ask-s08`).
- Picture or playable moment first: yes. The two students appear about 3 s into s01 and the one-tap challenge with a bet follows.
- Sir does not read the question aloud: yes. Two story sentences, with "friendly and cooperative relations" highlighted and "any three", "Examine" underlined as he says them.
- Student busy: 8 asks of 7 kinds in about 360 s; every mark-earning idea has its own picture built part by part.
- Copy and marks: compared by script. The question text equals `question.json` once the marks are removed; the 11 board items joined equal the model answer word for word (opening line, three heads and bodies, closing line); marks 2 + 2 + 2 = 6 on the last line of each point, none on the opening or closing line.
- Facts and figures: December 1991, 2001, "More than 80", USSR before and Russia after the cut, oil / nuclear energy / cryogenic rocket to India and the arms market to Russia: all correct. "One of the largest markets" is kept as the bank has it.
- Screens: nothing cut off, overlapping or crowded at either phone size. The end card over the closing line is the known shared-player issue.
- Give-aways: s02, s03, s05, s07, s08, s09 and s10 show nothing of their answer before the ask (the `twoway` labels, the heading ticks, the "after the disintegration" highlight and the gain chips all come after the answer). **s06 does give its answer away**, see below.

Fixes
1. **s06 examine: the answer is written on the board just above the ask.** The `point` item of reason 1 is written at s05 `ok:2.4`, and its body reads "…several powers co-exist, security is collective, conflicts are settled through negotiation,". Ten seconds later Zoya's copy asks the student to judge "Several powers co-exist", "Security is collective" and "Conflicts are settled by force": three of the four lines can be marked by reading the line above (390 `24`, `25_ask-s06`; 360 `32`, `33`). This breaks "never ask what is already on the board" and undoes the reason the examine was added. Fix in `make_lesson.py` (not by hand): move the `point` 1 item from s05 `ok:2.4` to s06 `ok:1.1`, so the heading and body are written while Sir says "conflicts are settled through negotiation, force se nahi", before the wrap line at `ok:3.3`; the text and the mark stay exactly as they are. In s05 the praise then needs one board change of its own that is not the body (the glow on "Several powers" at `ans` is already there; add a `pulse` of `w3` at about `ok:2.4`). Then remake, validate, compare, build, the three tests, and check 390 `25_ask-s06` and 360 `34_ask-s06`: no line of the point body may be visible before the ask is answered.

Not blocking (no change asked): the two heading lines in the `gains` figure and the note cards in `split` are small on a 360 px phone, though readable.

Verdict: FIX

## Changes made (final check fix)

The one fix of the "Visual rework check" block, applied in `make_lesson.py` (not by hand), then remade.

- **Moved:** the `point` item of reason 1 (`n` "1.", head "Shared vision of a multipolar world:", body "Both countries want a world order in which several powers co-exist, security is collective, conflicts are settled through negotiation,") from s05 `ok:2.4` to s06 `ok:1.1`. Head, body and mark are unchanged, word for word. It is now written while Sir says "conflicts are settled through negotiation, force se nahi", before "Talks, not force" (`ok:1.6`) and before the rest of the point with its 2 marks (`ok:3.3`).
- **Added:** in s05, `pulse` of `w3` at `ok:2.4`, so the praise still has a board change of its own (the glow on "Several powers" at `ans` stays).
- **Not changed:** every sentence of Sir (all `say`, option, hint and praise lines compared field by field with the earlier `lesson.json`: identical, so no new voice lines), the question, the figures, the asks, and the copy: the sequence of written lines and marks on the board is the same as before (opening line, point 1, 2, 3 with 2 + 2 + 2 marks, closing line).

Checks, all rerun after the remake
- `make_lesson.py`: wrote `lesson.json`.
- `validate.py`: PASS, 0 errors, 0 warnings, 8 asks, 42 voice clips.
- `compare.py`: PASS, 0 errors, 2 warnings (the same two as before: s09 device on a sort ask; pick asks in 2 of 3 lessons).
- `build.py`: built, 42 clips.
- `test.js` 390x844: PASS, finished, 8 asks, 0 errors, overflow, hidden, size changes, 54 screens.
- `test.js` 360x640 `--wrong`: PASS, finished, 16 asks, 0 errors, overflow, hidden, size changes, 78 screens.
- `test.js` 1280x720: PASS, finished, 8 asks, 0 errors, overflow, hidden, size changes, 48 screens.
- `export_script.py`: `script.md` written again.

Screens looked at
- 390 `22_1-1-s05-ok` (s05 praise): the board shows the three worlds with "Several powers" glowing and the opening line only; no point 1 heading or body.
- 390 `23_1-2-s06`, `25_ask-s06` and 360 `34_ask-s06` (s06 ask open): the figure, the opening line (390) and "Zoya's answer" with its four lines and empty boxes; no line of the point 1 body anywhere on the board.
- 390 `27_1-2-s06-ok` and 360 `39_1-2-s06-ok` (after the right answer): the ticks and crosses are on Zoya's lines, "Talks, not force" is on the figure, and "1. Shared vision of a multipolar world:" with its body is now written under Zoya's answer.
- 390 `28_1-2-s06-ok`, 360 `40_1-2-s06-ok`: "every country has an independent foreign policy, …" follows straight under the body, so point 1 now reads as one piece (before, Zoya's answer sat between its two halves). At the moment of these two screens the last line and its "2" are still behind the open praise card as the board glides; the tests count 0 hidden.

## Visual rework check: the one remaining fix confirmed (2026-12-18)
- Checked by the orchestrator (not the writer, not the fixer): the point 1 body now appears at s06 ok:1.1, after the examine ask. On the 390×844 screen `25_ask-s06` the board shows only the opening lines and Zoya's four lines with empty boxes; nothing gives the answer away.
- validate 0 errors, 0 warnings; the three screen tests pass; the copy and the 2 + 2 + 2 marks are unchanged; none of Sir's sentences changed.
Verdict: PASS
