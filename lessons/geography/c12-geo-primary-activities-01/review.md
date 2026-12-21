
## Changes made (round 1)

Lesson changes are made in `make_lesson.py` (which writes `lesson.json` and checks the table and naming lines against `question.json`), then `lesson.json` is generated again. The copy (naming lines and the five rows, 1 mark each) is unchanged: it still matches `model_answer` / `answer_tables` exactly.

**Examiner (PASS, no numbered fixes).** I applied the two optional wording notes. (1) s02 say[1]: "yaani kuch becha nahi jaata…" is now "yaani jaanwar family ki apni zaroorat ke liye hain". (2) The nudge for s04 examine line 1 now says "Ranch par ghaas fenced parcels ke andar hi hai" (grass only, no water). The player and guide notes are in `plan.md` → Needs.

**Content reviewer**
1. s03 pointless ask: say[1] and say[2] are replaced with the reviewer's lines. Sir now points at "only cattle / permanent farm" and says that cattle does not decide the type, without defining dairy or mixed farming. The underlines are re-timed to `c2one` 1.35 and `c2perm` 1.75. I also applied the optional change: the warning moved into the dairy nudge, "Only cattle dekh kar dairy socha, par dairy farming milk ke liye hoti hai." It is one sentence because validate.py rejects two sentences in one entry.
2. Trap in red: added `write` wrap red "Sheep and cattle appear on both sides, so 'sheep against cattle' is not a difference." at 3.45 in s06. At 360×640 it lands under the table while row 3 is still visible (`41_2-1-s06`).
3. s04 set-up: say[2] is now "…par kuch lines sirf ek jaana pehchaana word dekh kar daal di." Kabir's `copy` moves from 3.3 to 2.0 (screen fix 4's time; both reviewers wanted it at the start of the Kabir sentence). The old "too wide" pen failure does not come back: all three test runs pass.
4. Language: s04 line-2 nudge now says "moving path" instead of "chalte raaste". The s02 shifting-cultivation nudges now read "crops ki farming hai, forest clear karke" and "fields hain ya animals". s01 now says "NCERT kehta hai" (dev "एन सी ई आर टी कहता है").
5. s01 repeat: the two case-retelling sentences are deleted. s01 now opens on "Question do kaam maangta hai…", and the highlights are re-timed to `typ` 0.45 and `five` 0.8.
6. End: sentence 1 now carries the transhumance trap. Sentence 3 is "Teesra, sheep aur cattle dono sides par hain, isliye fark variety aur only one type ka hai." `card_at` is 1.35 and `remember_at` is [1.75, 2.45, 3.3].
- Note C (optional) applied: the hook says "Many students" instead of "Most students".
- Notes A and B (player and guide) are recorded in `plan.md` → Needs.

**Screen reviewer**
1. s07: say[1] no longer reads the nomadic list. It is now "Nomadic side ki list hum row me likhenge, pehle commercial side decide karo." In the right-answer reply, after "Ekdum perfect!", Sir now says the nomadic list, and the Main areas row is revealed at `ok:1.0` as he says it (360 `50_after-s07`, 390 `38_after-s07`).
2. Header jump of the held stacked table [player]: **not applied**. The fix is in the shared `pipeline/player/blocks.css`, which the lesson writer may not edit. The jump is still visible after the rebuild (360 `37`→`38`). The suggested CSS and test case are written in `plan.md` → Needs for the pipeline owner.
3. "5 MARKS" label: rebuilt with the current player and retested. "5 MARKS" is now fully visible at 360 and 390 (`00_0-0-s01` in both runs). The chip shows "COMPETENCY-BASED QUES…" with an ellipsis. **I did not shorten `source.label`.** The writer's rules require `source.label` to be exactly `question.json` → `source_text`, and CLAUDE.md forbids changing the source. The marks, which were the problem, now show. If a shorter chip is wanted, it should be decided at the intake/source level for every lesson.
4. s04 empty board: the `copy` is now at 2.0, so Kabir's lines appear as Sir names him (390 `21_1-0-s04`).
5. s06 title is now "Rows 2 to 4". The part heading fits on one line at 360, and the "Earlier boards" pill no longer covers it (`39_2-1-s06`).

**Checks after the changes:** validate.py PASS (0 errors, 0 warnings, about 6.8 min of speech, 26 voice clips). compare.py PASS (0 errors, 0 warnings). build.py done. test.js PASS at 390×844 (43 screens), at 360×640 wrong-first (55 screens) and at 1280×720 (41 screens), each with 0 errors, overflow, hidden items or size changes. I looked at the contact sheets. export_script.py: script.md written.

## Round 1
- Examiner: PASS: copy = model answer (naming line + five rows, 1 each, total 5); two optional wording notes (review/round-1-examiner.md)
- Content: FIX: s03 set-up gave the answer away, no red trap, s04 set-up and empty board, Hinglish wording, s01 repeat, end repeat (review/round-1-content.md)
- Screens: FIX: s07 list said over an unchanged board, stacked-table header jump [player], "5 MARKS" cut off, s04 empty board, s06 heading under pill (review/round-1-screen.md)
Fixes for the writer:
1. s03: rewrite say[1] and say[2] so the set-up no longer rules out dairy and mixed farming; re-time underlines.
2. s06: add the red trap line "Sheep and cattle appear on both sides, so 'sheep against cattle' is not a difference." at 3.45.
3. s04: say[2] "kuch lines…"; move Kabir's copy to 2.0.
4. Language fixes in s02, s04 and s01.
5. s01: cut the two case-retelling sentences.
6. End: transhumance said once; sentence 3 on sheep and cattle; re-time card and remember.
7. s07: say the nomadic list in the ok reply; reveal row 4 at ok:1.0.
8. Rebuild and retest so "5 MARKS" shows.
9. s06 title "Rows 2 to 4".
(Header jump: [player], not a lesson fix.)
Verdict: FIX

## Round 2
- Final review: PASS: every round-1 fix landed; the header jump was rightly refused as [player]. validate and compare PASS with 0 errors and 0 warnings. All 13 sheets are newer than index.html and clean. The copy equals the model answer, the marks are 5/5 and every number was rechecked (review/round-2-final.md)
Fixes for the writer: none.
Notes (no lesson change): add the stacked-table header jump to pipeline/KNOWN-ISSUES.md [player]; refresh guide §3 on `stack`.
Verdict: PASS

## Visual rework
- **Opening (spot the mistake):** Sir no longer reads the question. He tells the two cases as a two-sentence story, and the new picture `cases` (`fig_cases.py` → `fig_cases.svg`) draws itself part by part as he speaks: plains and mountain pastures, Tenzin's tent, the sheep, the summer path up and the winter path down, then Peter's fenced parcels, the cattle and the meat shipped to other countries. The deciding phrases "moves with its sheep", "only cattle" and "sent to other countries" are highlighted on the card as he says them. About 12 s after the intro, Rohan's three-line copy appears and the student marks it as the examiner (`examine`: Purpose right; "Tenzin sheep, Peter cattle" wrong; capital sides swapped, wrong). The other Geography lessons open with lightning and estimate, so this opening is its own. `style.opening` is now `wrong-answer-first`.
- **Visual anchors:** the picture stays pinned while the student names both types. Sir pulses the family, the path, the cattle, the fence and the ship as he refers to them. A green "= nomadic herding" or "= ranching" label appears under each half after each ask. Row 1 uses the case clues. The Movement and Capital rows come from a two-box sort. The Animals row has its own grid. The red trap line stays.
- **Interactions (main path, 8 asks, about one every 25 to 35 s):** examine (Rohan's copy) → mcq Case 1 → mcq with bet Case 2 (the "only cattle → dairy" trap) → tiles, which basis is "food for the family, meat for sale" (writes row 1) → sort, four of the teachers' phrases into Nomadic herding or Ranching (writes rows 2 and 3) → cell, where "only one type of animal" goes (writes row 4 and the red trap) → mcq main areas (kept, writes row 5) → tiles, how many marks Riya's five bases earn when one repeats (4). Kabir's six-line examine and the long spoken row explanations were replaced by these quick taps.
- **Kept:** the teachers' naming line and the five table rows, word for word, at 1 mark each (5 in total). The mark-earning decisions (naming both types, the main-areas list) stay as mcq asks. Asks for 5 marks: 8, within 5 to 8. There is no slider, and no special kind comes twice in a row.
- **Main path:** 307 s before, 291 s after (validate: 4.8 min; target 4.8 to 7.3 min for 5 marks).
- **Checks:** validate.py PASS (0 errors, 0 warnings). compare.py PASS (0 errors, 0 warnings). build.py done (41 clips, no audio yet). test.js PASS at 390×844 (47 screens), 360×640 wrong-first (70 screens) and 1280×720 (42 screens), each with 0 errors, overflow, hidden items or size changes. Contact sheets checked. script.md re-exported.
- **Needs before voice:** a fresh review round, because the scenes changed (new s01 to s09). Voice must be recorded for all clips.

## Changes made (visual review)

Applied in make_lesson.py, lesson.json regenerated (review/round-v1-visual.md):

1. **hook.text**: replaced with "Rohan compared Tenzin and Peter in three lines, and only one of them earns a mark. Can you catch the other two?" (title kept). The hook no longer gives away Rohan's line 2.
2. **Picture for the table section (s05 to s08)**: s05 now pins `cases` (`"size":"s"`) at 0 with all its parts shown, so the 15 s of empty table header is gone. Pulses tie each row to the picture: s05 family (food, clothing, shelter) and export (meat sold); s06 path at ok:1.2 (pastures), fence at ok:1.6 (fenced parcel), family at ok:2.2 (tradition); s07 sheep at 1.3, cattle at ok:1.3 (only one type). Checked at 360x640-wrong: with the small figure, the five-row stacked table and the ask card, the newest row and all five marks stay visible (`63_1-3-ask`, `62_1-3-s08-ok`), so the figure stays through s08.
3. **s04 say[1]**: replaced with "Picture me Peter ka farm aur ship dekho." (hi/dev/en), so dairy is no longer ruled out before the bet. The pulses/underline at 1.55 to 1.85 still fall inside that sentence.

Extra: the shorter s04 line put the main path just under the 4.8 min floor (validate warning). Added one s05 line pointing to the re-pinned picture ("Tenzin aur Peter upar picture me hain, har row ka jawab wahin se niklega.") with a pulse on the two name tags. s05 pulses re-timed (2.35, 2.8). Teachers' rows, naming line and marks are unchanged (make_lesson.py asserts still pass).

Checks: validate PASS (0 errors, 0 warnings), compare PASS (0/0), build OK, test.js 390x844 PASS, 360x640 --wrong PASS, 1280x720 PASS (0 errors, 0 overflow, 0 hidden), export_script.py rerun. Still a [player] note: the "Earlier boards" pill sits over the pinned figure's top line at 360 (KNOWN-ISSUES).

## Visual rework check
Checked by a fresh final checker (not the writer or the visual reviewer). Read review/round-v1-visual.md, "Changes made (visual review)", lesson.json, make_lesson.py; reran validate.py and compare.py; looked at the newest 390x844 and 360x640-wrong contact sheets (index.html 18:44:05; all test sheets 18:44:09 to 18:50, so newer, no rerun needed).
- Fix 1 landed: hook.text is now "Rohan compared Tenzin and Peter in three lines, and only one of them earns a mark. Can you catch the other two?" It no longer gives away Rohan's line 2.
- Fix 2 landed: s05 pins `cases` (size s) at 0 and shows all its parts; pulses on name tags (1.4), family (2.35), export (2.8); s06 pulses path/fence/family at ok:1.2/1.6/2.2; s07 pulses sheep at 1.3 and cattle at ok:1.3. The small picture stays pinned above the stacked table through s08 at 390 and 360 (sheets 2 and 3), and the newest row plus its marks stay visible.
- Fix 3 landed: s04 say[1] is "Picture me Peter ka farm aur ship dekho." (hi/dev/en), so dairy is no longer ruled out before the bet; fence/export pulses at 1.55/1.85 fall inside it.
- The extra s05 line ("Tenzin aur Peter upar picture me hain…") points at the picture and gives nothing away.
- Picture first: the `cases` figure draws part by part from the first seconds of s01, with the deciding phrases highlighted; Sir tells a two-sentence story and does not read the question aloud.
- Student busy: 8 asks (examine, mcq, mcq+bet, tiles, sort, cell, mcq, tiles); test runs tapped all of them, the wrong-first run got nudges ending "phir socho".
- Copy and marks: unchanged. make_lesson.py asserts the naming line and five rows equal the teachers' model answer; five rows at 1 mark each, total 5.
- Checks: validate.py PASS (0 errors, 0 warnings, 41 clips); compare.py PASS (0/0); test.js reports at 390x844, 360x640-wrong and 1280x720 all finished with 0 errors, overflow, hidden items or size changes. Nothing cut off or overlapping on the sheets beyond the known [player] "Earlier boards" pill over the board's top line (KNOWN-ISSUES).
Fixes: none.
Verdict: PASS

## Map added
- **The map:** `areas`, a world map drawn by `pipeline/tools/map.py` (script `fig_areas.sh` → `fig_areas.svg`, look-at copy `fig_areas.png`; box 180° W to 180° E, 72° S to 84° N, 400 × 174 units). Nothing is drawn by hand. Two colours, the same as in the `cases` picture: orange (Tenzin) and crimson (Peter's cattle).
  - Orange pins with names, the areas of nomadic herding in the teachers' row 5: North Africa, Mongolia, Central China, Tundra of Eurasia, South-west Africa, Madagascar.
  - Crimson shaded countries with names, the five countries of commercial livestock rearing in row 5: New Zealand, Australia, Argentina, Uruguay, USA.
- **Source of the coordinates:** the country shapes are Natural Earth (India point of view, `data/maps/`; the tool's India boundary check passed). A named area can only be a pin, so each pin sits on a well-known place inside that area, with standard gazetteer coordinates: North Africa = Tamanrasset in the central Sahara (22.79 N, 5.53 E); Mongolia = the centre of the country (46.0 N, 105.0 E; Natural Earth's own label point is 46.0 N, 104.15 E); Central China = Lanzhou, near the centre of China (36.06 N, 103.83 E); Tundra of Eurasia = Yamal Peninsula (70.0 N, 70.0 E); South-west Africa = Windhoek, Namibia (22.56 S, 17.08 E); Madagascar = the centre of the island (20.0 S, 47.0 E; Natural Earth's label point is 18.63 S, 46.7 E). The tool's printout puts them in Algeria, Mongolia, China, Russia, Namibia and Madagascar, as intended. The coordinates were written from memory, not looked up online in this run: a checker can confirm them in any atlas.
- **Where it appears:** s08 (Main areas), now its own part "Main areas on the map" (section `areas`, between the table part and Riya's check). The outline comes up as Sir says "Last basis main areas". The six orange pins appear one by one in his next sentence, with the status line "Orange pins: areas of nomadic herding". The table heading for row 5 appears as he asks about the commercial column. After the right answer each pin glows as Sir names its area, then the five countries are shaded one by one as he says "yahi paanch countries", and the status line becomes "Orange: nomadic herding · Red: ranching". The ask is still the same mcq (the ranching list against the grain and dairy lists); no pick ask was added, because that list decision is the one that earns the mark.
- **What it replaced:** in s08 the small `cases` picture stayed pinned with nothing happening on it, about 20 s of talk over a still board. A section holds one pinned figure, so s08 moved to its own section, and the comparison table is now in two pieces: rows 1 to 4 in the table part (`t1`), row 5 under the map (`t2`, titled "Row 5 of the same table"). The teachers' words in all five rows, the naming line and the marks (1 a row, 5 in all) are unchanged; make_lesson.py still asserts them.
- **Voice clips changed: 1** (`s08`). One sentence: "Nomadic side ki list hum row me likhenge, pehle commercial side decide karo." became "Nomadic herding ke areas map par dekho, pehle commercial side decide karo." (one word shorter, so the length is unchanged). No clip has audio yet, so nothing recorded is lost.
- **Checks:** validate.py PASS (0 errors, 0 warnings, 41 clips). compare.py PASS (0 errors, 0 warnings). build.py done. test.js PASS at 390×844 (49 screens), 360×640 wrong-first (73 screens) and 1280×720 (47 screens), each with 0 errors, overflow, hidden items or size changes. export_script.py rerun. I looked at `fig_areas.png` and at the 390×844 sheet: every name is readable, nothing overlaps, the pins sit where they should.
- **To look at (not fixed):**
  1. While the answer card is open after the tap, the card covers the lower board. At 360×640 only the lower half of the map shows during Sir's praise (the USA and the Tundra pin are above the view), and row 5 is under the card. Both are in full view as soon as the card closes (`390x844/43_2-0-ask.png`). This is how the player treats a tall mcq card [player].
  2. test.js prints a note for this figure at all three sizes: "the drawing runs 5 to the right of its edge". On the screens the map frame is whole and New Zealand is inside it; I did not trace which part causes the note.
  3. The whole of the USA and Australia are shaded because the teachers' row names countries; NCERT's own map shades only the ranching areas inside them. The map was not compared with the NCERT figure in this run.
  4. The scenes changed (a new section, the table in two pieces, one new sentence), so the earlier `Verdict: PASS` was given on the lesson before this map. A fresh review should look at s08 before voice.

## Map check
Checked by a fresh checker (not the writer). Read figure-guide "Maps", the map demo, the schema, the Geography guide, lesson.json (s08), question.json, fig_areas.sh and make_lesson.py. Reran the map.py command from fig_areas.sh into a scratch folder, reran validate.py, and opened the s08 screens at all three sizes (all test sheets, 12:23 to 12:28, are newer than index.html, 12:20, so no test rerun was needed).
- **Drawn by the tool, unchanged:** the fresh map.py output is byte-for-byte the same as `fig_areas.svg` and as `figures.areas` in lesson.json. Nothing is hand-drawn or edited. The tool's India boundary check passed (13 places inside, 8 outside).
- **Pins (each worked out again):** North Africa 22.79 N, 5.53 E (Tamanrasset, central Sahara) falls in Algeria; Mongolia 46 N, 105 E in Mongolia; Central China 36.06 N, 103.83 E (Lanzhou) in China; Tundra of Eurasia 70 N, 70 E (Yamal, north of the tree line) in Russia; South-west Africa 22.56 S, 17.08 E (Windhoek) in Namibia; Madagascar 20 S, 47 E in Madagascar. All six are right, and none has latitude and longitude swapped.
- **Shaded countries:** New Zealand, Australia, Argentina, Uruguay (ringed, because it is small) and USA with Alaska. These are the five in the teachers' row 5, and each is the right country.
- **Names:** spelled as in the teachers' row. Two short forms on the map only: "Tundra of Eurasia" (row: "tundra region of Eurasia") and "USA" (row: "United States of America"). The row itself is word for word.
- **Timing and give-away:** the outline appears at 0.05 as Sir says "main areas". The six orange pins appear in the sentence that points at the map. They are the nomadic side, which is not asked. The five shaded countries, which are the answer, appear only after the right tap (ok:2.1 to 2.42), so nothing is given away. The ask is still the mcq with 3 options and the ranching list is the right one. There is no tap-on-map ask (`--pick none`), so the 2 to 4 rule does not apply.
- **Copy and marks:** all five table rows equal question.json `answer_tables` exactly (rows 1 to 4 in `t1`, row 5 in `t2`), the naming line is present, 5 marks at 1 a row. validate.py PASS, 0 errors, 0 warnings; it prints about 7.6 min for all speech including wrong-answer replies, and gives no main-path warning, so the main path is inside the 5-mark target.
- **Screens:** at 390×844, 360×640 and 1280×720 the map frame is whole, every name is readable at 360, and no two names overlap. The "runs 5 to the right of its edge" note comes from the "New Zealand" name near the right edge; on all three screens it ends inside the frame.

Fixes:
1. **"South-west Africa" is written on the wrong side of the Atlantic.** The pin is right (Namibia), but the tool put the name far to the left of it with no leader line. The name starts on the east coast of Brazil and sits directly above "Argentina" (360 `56_2-0-s08`, `64_3-0-s09`; 390 `43_2-0-ask`). A student reads an African area as a label on South America, and the Namibia pin looks unnamed. Get the name beside its own pin or joined to it by a leader, as "Madagascar" and "Central China" are. map.py has no option for the side of a name, so this may need a small tool change [tool]; do not move the text by hand in the SVG.
2. **At 360×640 the top of the map is off screen while Sir names it.** After the right tap the answer card pushes the board up, so the pulses on the Tundra and Mongolia pins and the shading of the USA happen out of view (360 `63_2-0-s08-ok` shows only the lower half). The full map is visible again once the card closes. This is the writer's own note 1; either keep the map in view during the reply [player] or move those pulses and the shading to after the card closes.
Notes (no fix asked): "Central China" has a leader, but its name sits over the South China Sea; it would read better to the right of or above the pin. The whole of the USA and Australia are shaded, while NCERT's own map shades only the ranching areas inside them; acceptable because the row names countries.

Map verdict: FIX

## Changes made (map check)
Both fixes of the map check are applied. Sir's sentences, the teachers' five rows, the naming line and the marks (1 a row, 5 in all) are word for word as before.

1. **"South-west Africa" now sits under its own pin in Namibia** (fix 1, [tool]).
   - `pipeline/tools/map.py` has a new option, `--side "Name:side;Name:side"` with side = `left`, `right`, `above` or `below`. It keeps that pin's name right beside its pin on that side, at one of two distances, never with a leader, and places it before the other names. Every check of the tool still runs: a name that does not fit there fails with the usual message ("sits on pin_…", "leaves the frame"). A name that is not a pin, or a side that is not one of the four, stops the tool with a plain message.
   - Without the option nothing changes. Proof: the three map-demo figures regenerated with the new tool are byte-for-byte the committed `pipeline/tests/map-demo/fig_harappa.svg`, `fig_harappa_zoom.svg` and `fig_harappa_letters.svg`, with the same printout; this lesson's own command without `--side` gives the old `fig_areas.svg` byte for byte; and eight more commands (regions, countries, letters, rivers, picks, a failing check) give the same SVG, printout and exit code from the old and the new tool.
   - The option has one row in `pipeline/rules/figure-guide.md` (Maps table) and a "Sides" line in the tool's own help.
   - `fig_areas.sh` now ends `--side "South-west Africa:below;Madagascar:right"`. "South-west Africa" is centred under the Namibia pin. "Madagascar" is right beside its pin (without that, the tool sent it far to the upper left with a leader across Africa). Two names moved by themselves to make room: "Uruguay" is now to the left of its ring with a leader, and "Australia" sits a little to the east on Australia. The tool printed "all checks passed"; the six pins fall in the same six countries as before.
   - "Central China" is unchanged, under its pin with a leader (the checker's note, no fix asked). I tried the other sides: to the right the name leaves the frame, above it sits on the Mongolia pin (the tool refuses both), and to the left it fits but pushes "North Africa" out over the Atlantic, which is the same fault as fix 1. So it stays.
2. **At 360×640 the whole map is in view when Sir names it** (fix 2, in the lesson, the player is untouched).
   - Board items timed in the reply (`ok:…`) run while the answer card is open, and items timed `end` run in the same instant in which the next part replaces the board, so neither can show the top of the map on a small phone. The only place with the card closed and Sir still speaking is a scene of the same part.
   - So the two sentences that followed the praise word in the reply of s08 ("Nomadic side par North Africa se Mongolia…" and "Commercial side par NCERT ki yahi paanch countries hain…") are now a new scene `s08b` ("Both sides") in the same part, word for word and in the same order. The right answer's reply in s08 is the praise word "Ekdum perfect!", the card closes, and Sir goes straight on with the same words as before.
   - Everything that was timed in the reply moved with those sentences, at the same points of the same words: row 5 is written (✓ 1), the six pins pulse one by one as Sir names each area, the five countries are shaded one by one at "yahi paanch countries", then the status line becomes "Orange: nomadic herding · Red: ranching". s08 itself and its ask (the same mcq, the same three options) are unchanged.
   - Row 5 was also under the card during the reply at 360×640 (the writer's note 1); it is now written in full view.
- **Voice:** 0 sentences changed, added or removed (97 before, 97 after, the same sentences). The cut into clips changed in one place: clip `s08_ok` is now only "Ekdum perfect!" and the new clip `s08b` holds the other two sentences, so there are 42 clips, not 41. No clip of this lesson has audio yet (build: "42 clips · 0 with audio"), so nothing recorded is lost and nothing has to be recorded twice. voice.py was not run.
- **Checks:** make_lesson.py ok (its asserts on the rows and the naming line pass). validate.py PASS, 0 errors, 0 warnings, about 7.6 min of speech as before. compare.py PASS, 0 errors, 0 warnings. build.py done. test.js PASS at 390×844 (43 screens), 360×640 wrong-first (72 screens) and 1280×720 (45 screens), each with 0 errors, overflow, hidden items or size changes. The note "the drawing runs 5 to the right of its edge" is still printed (the "New Zealand" name, inside the frame on the screens, as the checker found). export_script.py rerun.
- **Seen on the screens (by me):**
  - `fig_areas.png`: "South-west Africa" is centred under the Namibia pin, on the African side of the Atlantic; nothing sits over Brazil or above "Argentina"; no two names overlap; every name is readable.
  - 360×640 wrong-first `61_after-s08.png`: the card has closed, the whole map (Tundra and Mongolia pins at the top included), the status line and row 5 are in view while the caption reads "On the nomadic side: North Africa to Mongolia and Central China,". `62_2-1-s08b.png`: Australia, New Zealand and Argentina are shaded and Uruguay is fading in while the caption reads "On the commercial side, NCERT gives exactly these five countries,". `63_3-0-s09.png`: the finished map with the USA shaded, all in view.
  - 390×844 `36_2-1-s08b.png` and 1280×720 `38_2-1-s08b.png` show the same scene, whole.
- **For the next reviewer to look at (not faults I could confirm):**
  1. The right answer's reply in s08 is now the praise word alone; its reason is Sir's next two sentences in s08b, with no gap for the student. lesson-rules asks for "one praise word + one or two sentences with the reason" in the reply. What the student hears is unchanged, but the data now splits it over two clips.
  2. The earlier `Verdict: PASS` was given before the map and before this scene; s08 and s08b should be read once more before voice.
  3. During a wrong answer's nudge at 360×640 the card is open and only the lower half of the map shows. Nothing happens on the map then, so nothing is missed.

Map verdict: PASS
