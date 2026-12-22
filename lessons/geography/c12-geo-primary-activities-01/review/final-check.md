# Final check: c12-geo-primary-activities-01 (Geography, 5 marks, nomadic herding against commercial livestock rearing)

Checked on 21 December 2026 by an independent reviewer. Judged as on disk: `lesson.json` and `index.html` of 17:48, screen tests of 17:50 to 17:52. Nothing was edited except this file.

The asks, the geography and the map are sound. The lesson fails on the end screen: one line is cut off at every size, and the end model answer does not say which case is which type. Both fixes are small.

## A. The asks

| Scene | Kind | On the board and said before the ask | Verdict | Why |
|---|---|---|---|---|
| s02 | mcq, 4 pairs | Figure "cases" with the question's own words only (plains, mountain pastures, summer, winter, only cattle, fenced parcels, meat packed). Sir retold both cases. The two green names are hidden until the answer. | pass | Transhumance against nomadic herding is the trap; an outsider cannot choose between options C and D. Key is right: NCERT calls transhumance "the process of migration", the type is nomadic herding. Dairy and factory farming are real NCERT types. |
| s04 | tiles: labour / capital / land | Rows 1 and 2 of the table, and the line "Row 3 · nomadic herding: by tradition, on natural pastures". The basis name "Capital and method" and Peter's line appear only after the answer. | pass | Asked cold now. "land" (a ranch is large) and "labour" are real mistakes. NCERT: "more organised and capital intensive". Earns the row 3 mark. |
| s05 | two: Rohan / Meera / Both | Rows 1 to 3, and the two students' rows. Nothing on the board gives the Animals row. | pass | Needs NCERT's "a wide variety" against "only one type"; Rohan copies the cases, "Both" is a real mistake. Earns the row 4 mark. |
| s06 | pick A, B, C on the map | Map with four named orange pins (North Africa, Mongolia, Central China, Tundra of Eurasia). Sir named the first two regions. A, B, C carry letters only; all three are in the southern hemisphere. | pass | A is Windhoek, Namibia (South-west Africa); B and C are Argentina and Australia, the ranching column of the same row. Earns the row 5 mark. |

Other points on the asks:
- Facts checked against NCERT, Fundamentals of Human Geography, chapter 4 (reprint 2026-27, downloaded from ncert.nic.in): the three regions of pastoral nomadism, the definition of transhumance, every feature of commercial livestock rearing, the five countries, factory farming "in stalls and pens", dairy. All match. All five table rows equal `question.json` cell for cell.
- Wording: every praise is 9 to 14 words, every nudge 14 to 17 words and ends "phir socho", no sentence over 16 words. No Devanagari outside the voice fields, no draft tags.
- Earlier review (`ask-review-1.md`): fix 1 applied (seen on `12_ask-s04.png`), fix 2 applied, fix 4 applied (all three wordings). Fix 3 not applied: mcq and two are still 2 of 4 choose-one asks; the validator reports `choose_one: 2` without an error. Left as it is.

## B. Screen faults

1. `360x640-wrong/34_end.png`, `390x844/22_end.png`, `1280x720/22_end.png`: the first end line "1. Name the type, not the movement: transhumance is a movement" runs off the right edge and is cut ("moveme", "movemer", "mov"). End lines do not wrap in the player (`.hw` is `nowrap`); about 58 characters fit at 360.
2. End model answer: it shows the two tables only. The player puts only marked items there (`runtime.js`, `answerHTML`: lines without a `mark` are skipped), so the line "Case 1 shows nomadic herding ... Case 2 shows commercial livestock rearing (ranching)" is missing, and nothing on the end copy ties a case to a type, although the question says "Identify". The top of the end board is not in any screenshot; this is read from the player code.
3. `1280x720/17_2-0-ask.png`, `19_after-s06.png`, `20_2-1-s07.png` (and `360x640-wrong/26`, `31`, `32`): the status line says "Orange pins: areas of nomadic herding" while B and C (Argentina, Australia) carry orange letters, and after the answer C stays an orange pin on Australia until Sir's second sentence of s07.
4. `360x640-wrong/19_ask-s05.png`, `390x844/13_ask-s05.png`, `1280x720/13_ask-s05.png`: the ask opens while Meera's row is still being written ("a wide va"). It is complete a moment later (`21_1-2-ask.png`).

Looked at and clean:
- The test's note "areas runs 8 to the right of its edge" is a false alarm. The test measures the figure outside the board, in a wider font. On the board "Central China" ends about 10 units inside the frame at all three sizes, "New Zealand" too, and no path leaves the frame (measured: 0 to 400).
- India: `fig_areas.svg` is byte for byte what `map.py` draws from the same command, and the same as the copy in `lesson.json`. The tool reports the official boundary (Gilgit, Aksai Chin, Tawang inside). No pin or label touches India; "North Africa" ends about 5 px west of Gujarat at 360.
- The cases figure is a clean schematic, no clip-art. Tap spots are 48 px with rings; the card names A, B or C. Tables, tiles and cards are whole at all sizes.

## C. The numbers

- `validate.py`: PASS, 0 errors, 0 warnings.
- `report.json` at 360x640 (wrong first), 390x844, 1280x720: finished, errors, overflow, hidden, sizeChanges, figure all empty; three tap spots of 48 x 48.
- Voice on the main path: 114.5 s from `dur.json` (limit 240 s). First ask at 18.2 s. 4 asks.
- Praise clips s04_ok and s05_ok are 7.1 s and 7.2 s (rule: 6 s), within the word limit.

## Fixes

1. `remember[0]`: change to "Name the type: transhumance is only a movement" (46 characters). Keep every end line at 50 characters or fewer.
2. In both tables (`t1` in s03, `t2` in s07) change the column heads to `["Basis", "Nomadic herding (Case 1)", "Commercial livestock rearing (Case 2)"]`, as the subject guide's own compare example does. Then open the end screen and confirm the model answer names the case with each type.
3. s06: change the status text at 3.4 to "Named pins: areas of nomadic herding". Move the `hide` of `pin_b`, `lab_b`, `pin_c`, `lab_c` from s07 (at 1.0) to s06 at `"ok:0.5"`, with the Madagascar pin.
4. s05: start the `students` block at `"at": 0` (it is 0.6), so both rows are written before the ask opens.

Polish, not needed for a pass:
- s04, nudge for "labour": "Ranch par money kis par lagta hai" nearly says capital. A version that points to the case: "Labour intensive wo hai jahan bahut workers chahiye. Peter ke farm par kya-kya laga hai, phir socho." (17 words).
- At 360x640 the naming line is written behind the answer card (`07_after-s02.png`, `08_0-1-ask.png`); it shows at 390 and 1280. This is the player, for KNOWN-ISSUES.
- On the last map a red speck sits east of Kamchatka (the western Aleutians, part of the USA) and a short red line at the left edge (the Alaska panhandle, cut by the frame).

Verdict: FIX

## Re-check after the fixes

Re-checked on 21 December 2026 by a fresh reviewer who neither wrote nor reviewed this lesson before. Read: `lesson.json` and `index.html` of 18:35, the screen tests of 18:41 (390x844), 18:59 (1280x720) and 19:01 (360x640, wrong first), all newer than both. Nothing was edited except this file; no screen test and no voice step was run.

### The four fixes, on the screens

| Fix | Applied? | Seen on |
|---|---|---|
| 1. End line 1 shortened to "Name the type: transhumance is only a movement" | Yes | `360x640-wrong/34_end.png`: whole on one line, ends well inside the board. `1280x720/23_end.png`: whole, wrapped onto two lines ("…is only a / movement"), nothing cut. Line 2 "Animals row: wide variety against one type" whole at both. |
| 2. The model answer ties each case to its type | Yes | Both tables now head their columns "Nomadic herding (Case 1)" and "Commercial livestock rearing (Case 2)". On the board: `360x640-wrong/09_1-0-s03.png`, `1280x720/10_ask-s04.png`. In the end model answer: `360x640-wrong/34_end.png`, `1280x720/23_end.png`, `390x844/29_end.png` (the head of the row 5 table, inside the answer card, "Marks: 5 of 5"). |
| 3. s06 legend and pins | Yes | `360x640-wrong/27_ask-s06.png`, `1280x720/19_ask-s06.png`: the line reads "Named pins: areas of nomadic herding"; A, B, C carry letters only. `360x640-wrong/31_after-s06.png`: after the right answer B and C are gone, A and the new Madagascar pin stay, "A is South-west Africa". No orange pin is left on Argentina or Australia. |
| 4. s05: both students' rows before the ask | Yes in `lesson.json` (`students` at 0). On the screens: see below. |

Polish from the first check: the s04 nudge for "labour" was changed as proposed (`360x640-wrong/13_after-s04.png`, `14_1-1-ask.png`: "Labour intensive is where many workers are needed." / "Think again: what all has gone into Peter's farm?").

### s05: what the screens show

- `360x640-wrong/19_ask-s05.png`: the card is open and Meera's box reads "Nomadic herding: / a wide variety / Con". `1280x720/14_ask-s05.png`: the same, "Comn". Rohan's box is complete in both.
- `360x640-wrong/22_ask-s05.png` (the card a moment later, after the wrong tap): both boxes complete, "Commercial: / only one type".
- `390x844/18_ask-s05.png`: both boxes complete as the card opens.

All three runs play at 3x. The lines of a `students` block are written on a fixed clock that does not follow the playing speed (`pipeline/player/asks.js`: each line starts 0.3 + 1.4 per student + 0.7 per line seconds after the block appears; `player.css`: 36 ms a letter + 0.3 s). Meera's last line therefore ends about 4.6 s after the scene starts. The s05 clip is 6.81 s (`dur.json`), so at normal speed the row is complete about 2 s before the card opens, and at 1.25x still about 1 s before. At 3x the clip lasts 2.3 s, which is what the two screenshots caught. The writer's note is right; this is the test speed, not a fault a student sees.

### The end screens

- No end line is cut off at 360x640 or 1280x720 (above). At `390x844/29_end.png` the shot is taken while Sir is still on his first end sentence and line 1 is just rising from behind the end card; it is not cut at the right edge.
- The model answer shows which case is which through the column heads. Not on any screenshot: the top of the end copy (the head of the first table inside the answer card), because every end shot is scrolled to the bottom. It is the same table block with the same `cols` as the row 5 table whose head is on all three end shots, so I take it as shown; I did not see it drawn.
- No table column is squeezed or cut: in the answer card at 360 the two columns are equal, "Commercial livestock rearing (Case 2)" wraps onto two lines, every cell is whole (`34_end.png`); the same on the board (`33_2-1-s07.png`, `09_1-0-s03.png`, `1280x720/22_2-1-s07.png`).
- The last map, enlarged 2.5 times from `1280x720/22_2-1-s07.png` and `360x640-wrong/33_2-1-s07.png`: no red speck east of Kamchatka and no red line at the left edge any more. Red is only the five ranching countries (USA, Argentina, Uruguay with its ring, Australia, New Zealand). New Zealand and its label end inside the frame. The small dark dots are island outlines of the base map, the same as on the earlier maps.

### Every screen, both sizes

Looked at `360x640-wrong/sheet0.png`, `sheet1.png`, `sheet2.png` and `1280x720/sheet0.png`, `sheet1.png`, then singly: `360x640-wrong/08_1-0-s03.png`, `09_1-0-s03.png`, `19_ask-s05.png`, `27_ask-s06.png`, `31_after-s06.png`, `33_2-1-s07.png`, `34_end.png`; `1280x720/04_ask-s02.png`, `10_ask-s04.png`, `14_ask-s05.png`, `19_ask-s06.png`, `22_2-1-s07.png`, `23_end.png`; `390x844/18_ask-s05.png`, `29_end.png`.

- Each ask as it opens: options, tiles and the three ringed spots are whole and look like buttons; the card names "A, B or C" and "Tap one of the 3 marked spots on the figure". Nothing else looks tappable.
- Nothing is cut off or covered that a student would miss.
- Still there, shared player, not this lesson's file: the "Earlier boards" pill over a table band while the board glides to the map (`360x640-wrong/24_2-0-s06.png`); at 360 the naming line of Case 1 is under the pinned figure while the board moves to part 2 (`08_1-0-s03.png`), as the first check noted for `07_after-s02.png`; the "XP in this question" chip half under the end card.

### Checks

- `python3 pipeline/steps/step05_validate/validate.py c12-geo-primary-activities-01`: PASS, 0 errors, 0 warnings, pattern T A:mcq T A:tiles A:two A:pick T, 26 clips. (Running it rewrote `validate.json` and the validate line of `status.json`.)
- `test/360x640-wrong/report.json`, `test/390x844/report.json`, `test/1280x720/report.json`: finished true; errors, overflow, hidden, sizeChanges and figure all empty; three tap spots of 48 x 48, no tap warnings. The note "areas: the drawing runs 8 to the right of its edge" is still in `figcut`; the first check showed it to be a false alarm, and on the screens every label ends inside the frame.

Polish, not needed for a pass:

- On the last map the label "Argentina" sits north of the red shape, over Bolivia and Paraguay (`33_2-1-s07.png`). The red colour ties it to the shape, so it reads correctly; moving the label to the sea west or east of the country would remove any doubt.
- Praise clips `s04_ok` (7.1 s) and `s05_ok` (7.2 s) are still over the 6 s of R8, within the word limit; `status.json` carries the note "speed far off: s02_ok". For the voice step.

No new fault. No fix needed.

Verdict: PASS
