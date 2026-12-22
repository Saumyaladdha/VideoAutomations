# Final check: c12-geo-human-settlements-01 (Geography, 3 marks, table 1 + 1 + 1)

Checked: `lesson.json` (17:41, `"rules": 2`), `index.html` (17:48), the screenshots in `test/360x640-wrong/` (all 22), `test/1280x720/` (all 16) and `test/390x844/` (4), on 21 December 2026. Independent checker; nothing was edited except this file.

## A. The asks

| Scene | Kind | On the board and said before the ask | Verdict | Why |
|---|---|---|---|---|
| s02 | tiles: 6.45 / 41.42 / 59.5 | Question card with "level of urbanisation" highlighted and "percentage points" underlined. Table "From the table: 1901 and 1951" with all five columns. Sir: "4.1 asks for the rise in the level of urbanisation, from 1901 to 1951. So by how many percentage points did the level rise?" No definition, no working, no bar figure yet. | pass | The student chooses the column and does the subtraction; Sir has set up neither. 41.42 is the growth column, 59.5 is the rise as a per cent (6.45 ÷ 10.84 × 100 = 59.50). The definition and the working are written only after the answer. |
| s04 | mcq: 3 reasons | Figure `ba` with three rows: Towns/UAs 1,827 → 1,815, Urban population (thousand) 25,851.9 → 25,941.6, Level of urbanisation 10.84% → 10.29%. Status line "Rohan: towns fell, so urban population fell". Header title "Towns fell, people r…" (390 wide). From 4.1, further up: "Level of urbanisation = percentage of urban population to total population". Sir: "Rohan says: the towns decreased, so the urban population did too. So is Rohan correct?" | **fail** | The answer is on the screen and a person who never studied the chapter can tap it. See below. |

4.2 has one ask and 4.3 has none. 4.3 without an ask is right under R7: the trend is read off the column and the reason is a plain NCERT fact; Sir writes both and says why the mark needs both.

### Why s04 fails

1. **The row gives the answer away (the writer's declared deviation).** The claim on the status line says "urban population fell". The row directly above it is labelled "Urban population" and shows 25,851.9 → 25,941.6. The student compares two numbers that Sir has already picked out and laid side by side. This is reading a value off the board.
2. **Option B proves itself.** "No: the urban population rose from 25,851.9 to 25,941.6 thousand" carries the verdict, the direction and both figures. It is the only "No" and the only option about the urban population. Options A and C say "Yes" about something else, so nobody who reads B chooses them. Moving the three rows after the answer would not cure this on its own: the option holds the same figures.
3. **The title names the answer.** The lesson is called "Towns fell, people rose". At 390 wide the header shows "Towns fell, people r…" on the ask screen itself.
4. **Both nudges and the hint point at the row.** "Which row holds the second half of the claim?" With the rows on the board, that is the place where the answer is written.

Earlier review (`review/ask-review-1.md`):

| Fix asked | Applied? |
|---|---|
| 1. s04 asks "Is Rohan correct? Tap the reason from the table", with the three options; Sir's lines and the three figure rows come after the answer | Partly. The prompt, the options and Sir's lines are as asked. The three rows are on the board before the ask. The writer's reason (the options cite those numbers) is not a good one: the numbers are in the question's own table. |
| 2. "Why did the level fall" as one blue line after point 4.2, no ask | Applied (s05, at 2.8). No screenshot was taken late enough to show it, so I did not see it drawn. The statement is right: total population 2,38,486 thousand to 2,52,105 thousand is +5.71 per cent, against +0.35 per cent urban. |
| 3. Praise wording "faster badhi" | No longer applies: that praise line is gone. |

I also differ from the first reviewer on one point: its three options, applied to the letter, still leave B as the only sensible option (point 2 above). Fix 1 below changes the options as well as the board.

A limit to state openly: 4.2 is a table-reading part by the paper's own design, so a careful outsider can always answer it from the question's table. R7's last line says such a part gets no ask, but check C6 fails a 3-mark lesson with one ask. Fix 1 keeps an ask on the named trap of this question ("one column only") and removes everything Sir adds that hands it over. If the owner wants the stricter reading, the other way is to drop the s04 ask and allow one ask for this lesson in C6.

### Wording

- s02 praise: 10 words, word and reason. s02 nudges: 17 and 15 words, both end "phir socho". Hint: 10 words.
- s04 praise: 11 words. Nudges: 18 and 18 words, both end "phir socho". Hint: 11 words.
- s04 praise shows "Yes!" on screen (the English of "Wah!") straight after the student taps "No: …" to "Is Rohan correct?". It reads as "Yes, Rohan is correct". Fix 3.
- Sir's Hinglish uses everyday English words and the book's terms. No Devanagari and no draft tag on any screen.

## B. Screen faults

1. `360x640-wrong/21_end.png`, `390x844/14_end.png`, `1280x720/15_end.png`: the first remember line, "1. The level of urbanisation is a share of the total population, not a count", runs off the right edge at all three sizes. It ends at "…total population, n" (360), "…population, no" (390) and "…populatio" (1280). The line cannot wrap (`.hw` is `white-space: nowrap`), and 76 characters do not fit. The test report's `overflow` list did not catch it. Fix 4.
2. `360x640-wrong/12_ask-s04.png`, `390x844/08_ask-s04.png`, `1280x720/09_ask-s04.png`: the urban population row and the claim sit together above the card; the answer is on the screen (section A). At 390 the header also reads "Towns fell, people r…". Fixes 1 and 2.
3. `360x640-wrong/16_after-s04.png`, `1280x720/10_after-s04.png`: the green bubble says "Yes!" above the ticked option "No: …". Fix 3.
4. `360x640-wrong/12_ask-s04.png`: with the card open at 360x640 the 1901 and 1911 column heads of the figure have scrolled off, so the numbers stand without their years. This goes away with fix 1, but the same must be checked for the new table.
5. `360x640-wrong/18_1-1-s05.png`, `1280x720/12_1-1-s05.png` (polish): the change in the level is written "−0.55" with no unit, next to "+0.35%". In a lesson whose 4.1 trap is per cent against percentage points, a student can read it as −0.55 per cent.
6. Shared player, not this lesson's file (already in `pipeline/KNOWN-ISSUES.md`): the "Earlier boards · N" pill sits on board text while the board moves to a new part. On a written line: `360x640-wrong/10_0-2-ask.png`, `1280x720/07_1-0-s04.png`. On a part heading: `360x640-wrong/17_1-1-s05.png`, `360x640-wrong/20_2-0-end.png`. In `1280x720/14_2-0-end.png` the pinned bar chart also cuts through a line of the 4.3 answer while the board glides to the end. In `360x640-wrong/21_end.png` and `1280x720/15_end.png` the "XP in this question" chip is half under the end card.

Clean otherwise:

- Nothing in the three figures covers anything. No icons, no empty boxes. `level`: bars at 12.5 px per 1 per cent, and the 6.45 arrow is to the same scale. `gr`: bars at 2.37 px per 1 per cent; the 0.35 bar is drawn 2.5 px high so that it can be seen. The trend arrow clears every value label.
- Tiles and options look like buttons and nothing else does.
- The question card is in view at the s02 ask.
- Each part ends with its point and "✓ 1". The end shows the model answer, "Marks: 3 of 3".

## C. The numbers

Recomputed in Python from the table in `question.json`:

| Item | Value | In the lesson |
|---|---|---|
| 4.1 rise in level, 17.29 − 10.84 | 6.45 percentage points | right |
| The same rise as a per cent, 6.45 ÷ 10.84 × 100 | 59.50 | tile 59.5, right |
| Towns 1901 to 1911, 1,815 − 1,827 | −12 | right |
| Urban population 1901 to 1911 | +89.7 thousand, +0.347 per cent | "+0.35%" and "0.35 per cent", right |
| Level 1901 to 1911, 10.29 − 10.84 | −0.55 | right |
| Decennial growth from the population column | 0.35, 8.27, 19.12, 31.97, 41.42 | equal to the table; rises every decade |
| Towns 1911 and 1951 | 1,815 and 2,843 | right |

- The question table, its headings and the three sub-parts in `lesson.json` equal `question.json`. Points 4.1, 4.2 and 4.3 equal the teachers' answer word for word, 1 mark each.
- `python3 pipeline/steps/step05_validate/validate.py c12-geo-human-settlements-01`: PASS, 0 errors, 0 warnings, pattern T A:tiles T A:mcq T T, about 1.9 min of speech, 18 clips. (Running it rewrote `validate.json` and the validate line of `status.json`.) Voice on the main path 76 s of 150 s; 2 asks (2 or 3 allowed); first ask at 11 s; longest talk 40 s.
- `test/360x640-wrong/report.json`, `test/390x844/report.json`, `test/1280x720/report.json`: finished true; errors, overflow, hidden, sizeChanges and figure all empty. The tests (17:48 to 17:49) are newer than `lesson.json` and `index.html`.
- `compare.json`: 0 errors, 1 warning (no signature interaction). Not a fault under this brief.
- The `video/` folder is from 18 December (an older version with 6 asks) and does not match this lesson.

## Fixes

1. **s04: ask on the question's own excerpt, with options that do not prove themselves.**
   - Board before the ask, in place of `fig ba`, the `show` and the status line:
     - at 0, `write` (wrap, sm): "Rohan: the towns decreased in 1911, so the urban population also decreased."
     - at 0.5, `table` (size sm), title "From the table: 1901 and 1911", the same five columns as the s01 table (Year, Towns/UAs, Urban population ('000), % of total population, Decennial growth (%)), rows `1901 | 1,827 | 25,851.9 | 10.84 | -` and `1911 | 1,815 | 25,941.6 | 10.29 | 0.35`.
   - Figure `ba` and its three rows (`tw`, `pp`, `lv`) appear only after the right answer: at `"ans"`, or at 0 of s05 if that lays out more cleanly. The s05 marks (`twd` 0.3, `lvd` 0.75, `ppu` 1.6) stay as they are. The figure is then the proof, as the first review asked.
   - Prompt: "Is Rohan correct? Tap your verdict and the column that decides it."
   - Options, in this order: "Yes, by the Towns/UAs column" · "No, by the Urban population column" (right) · "Yes, by the % of total population column".
   - Nudge for the first option: "Towns gire, ye sahi hai. Par 'so' ke baad wala part bhi check karo, phir socho." / "The towns did fall. But check the part after 'so' as well; think again."
   - Nudge for the third option: "Ye percentage ek share hai, total population ka. Share gira, to kya people bhi kam hue, phir socho." / "This percentage is a share of the total population. The share fell, but did the people become fewer? Think again."
   - Hint: "Rohan ke claim ke do parts hain; table me dono check karo." / "Rohan's claim has two parts; check both in the table."
   - Praise: keep the Hinglish ("Wah!" + "Claim urban population par hai, aur wo figure badhi hai.").
   - After the rebuild, check at 360x640 that the table's heading row and both rows are in view above the card when the ask opens, and that nothing else on the board shows which way the urban population moved.
2. **Title.** Change `title` from "Towns fell, people rose" to "Twelve fewer towns in 1911". The end title "A share, not a count" stays.
3. **s04 praise, English.** Change the `en` of "Wah!" from "Yes!" to "Right!".
4. **Remember line 1.** Change `remember[0]` from "The level of urbanisation is a share of the total population, not a count" to "Level of urbanisation: a share, not a count" (46 characters with its number, the same as line 2, which fits). Check the end screen at 360x640 after the rebuild.

Polish, not needed for a PASS:

- `fig_ba`: write the level's change as "−0.55 points", so that it cannot be read as a per cent.
- s02 hint: it states the definition ("Level total population ka ek percentage hai; wo column dhoondho"). A question would hand over less: "Level kis cheez ka percentage hai? Us column ki do figures lo."

Verdict: FIX

## Re-check after the fixes

Re-checked on 21 December 2026 by a fresh reviewer who neither wrote nor reviewed this lesson before. Read: `lesson.json` and `index.html` of 19:04, the screen tests of 19:08 to 19:09 (newer than both). Nothing was edited except this file; no screen test and no voice step was run.

### The four fixes, on the screens

| Fix | Applied? | Seen on |
|---|---|---|
| 1. s04 asks on the question's own two rows; options no longer prove themselves | Yes | `360x640-wrong/11_1-0-ask.png`, `12_ask-s04.png`, `390x844/08_ask-s04.png`, `1280x720/09_ask-s04.png` |
| 2. Title "Twelve fewer towns in 1911" | Yes | header "Twelve fewer tow…" on every screen (`360x640-wrong/12_ask-s04.png`, `390x844/08_ask-s04.png`) |
| 3. Praise heading "Right!" in place of "Yes!" | Yes | `360x640-wrong/16_after-s04.png`, `1280x720/10_after-s04.png`: "Right! The claim is about the urban population, and that figure rose." above the ticked "No, by the Urban population column" |
| 4. End line 1 shortened | Yes | `360x640-wrong/21_end.png`, `1280x720/15_end.png`: "1. Level of urbanisation: a share, not a count" and "2. Two percentages differ by percentage points" are both whole, with room to the right |

Both polish items were applied as well: the figure now says "−0.55 points" (`360x640-wrong/18_1-1-s05.png`, `1280x720/12_1-1-s05.png`), and the s02 hint is now a question ("Level kis cheez ka percentage hai? Us column ki do figures lo.").

### The new s04 ask, judged fresh against R7

What is on the screen when the card opens (`360x640-wrong/12_ask-s04.png`, `1280x720/09_ask-s04.png`):

- the part heading "4.2 Rohan's claim";
- the line "Rohan: the towns decreased in 1911, so the urban population also decreased.";
- the table "From the table: 1901 and 1911" with the question's five columns and its two rows, `1901 | 1,827 | 25,851.9 | 10.84 | -` and `1911 | 1,815 | 25,941.6 | 10.29 | 0.35`;
- the card: "Is Rohan correct? Tap your verdict and the column that decides it." with A "Yes, by the Towns/UAs column", B "No, by the Urban population column", C "Yes, by the % of total population column".

Verdict on the ask: **pass**.

- Nothing Sir has added is on the screen. Figure `ba` (the three rows with arrows) appears only after the right answer (`16_after-s04.png`); its −12, +0.35% and −0.55 points marks come in s05 (`18_1-1-s05.png`). No status line, no arrow, no colour and no highlight shows which way any column moved. The 4.1 lines and the definition have scrolled out of view at all three sizes.
- The title, the hook ("Did the urban population fall too?") and the prompt do not name the answer or the column.
- No option carries a figure, a direction or a reason. All three are column names from the table's own heading, so none stands out as "the words on the board". Two of the three columns did fall, so "Yes" is a real mistake twice over: A is Rohan's own slip, C is the level-against-count trap of this chapter.
- The nudges do not point at the answer cell ("check the part after 'so'"; "the share fell, but did the people become fewer?"). The hint says the claim has two parts.
- At 360x640 the heading row and both rows of the table are whole above the card, and the claim is whole above the table. The same at 390x844 and 1280x720. The three options are whole; B and C wrap to two lines at 360 and are fully readable.

The limit the first check stated still holds and is not a fault of the writer: 4.2 is a table-reading part by the paper's design, so a careful outsider who compares 25,851.9 with 25,941.6 can answer it. What the lesson now asks is the decision the mark is for (which column the claim must be checked in), and nothing on the screen makes that decision for the student. If the owner wants R7's last sentence read strictly (no ask on a part answered from the table), the other way remains: drop this ask and allow one ask for this lesson in check C6.

### The numbers, recomputed in Python from `question.json`

| Item | Value | In the lesson |
|---|---|---|
| Towns 1901 to 1911, 1,815 − 1,827 | −12 | "−12", right |
| Urban population, 25,941.6 − 25,851.9 | +89.7 thousand, +0.347 per cent | "+0.35%", "a growth of 0.35 per cent", right |
| Level, 10.29 − 10.84 | −0.55 | "−0.55 points", right |
| 4.1 rise, 17.29 − 10.84 | 6.45 percentage points; as a per cent 59.50 | tiles 6.45 and 59.5, right |
| Decennial growth from the population column | 0.35, 8.27, 19.12, 31.97, 41.42 | equal to the table |
| Total population implied, 1901 and 1911 | 2,38,486 and 2,52,105 thousand, +5.71 per cent | supports the blue line of s05 |

The two rows in the s04 table equal `question.json` cell for cell.

### Every screen, both sizes

Looked at `360x640-wrong/sheet0.png`, `sheet1.png` and `1280x720/sheet0.png`, `sheet1.png`, then singly: `360x640-wrong/03_ask-s02.png`, `11_1-0-ask.png`, `12_ask-s04.png`, `16_after-s04.png`, `18_1-1-s05.png`, `19_2-0-s06.png`, `21_end.png`; `1280x720/03_ask-s02.png`, `09_ask-s04.png`, `12_1-1-s05.png`, `13_2-0-s06.png`, `15_end.png`; `390x844/08_ask-s04.png`.

- Nothing is cut off, covered or unclear to tap. Tiles and options look like buttons, nothing else does. The bar figure, the 4.3 point and the model answer ("Marks: 3 of 3") are whole.
- Still there, shared player, already in `pipeline/KNOWN-ISSUES.md`, not this lesson's file: the "Earlier boards" pill sits over a written line while the board glides to a new part (`360x640-wrong/10_1-0-s04.png`), and the "XP in this question" chip is half under the end card (`21_end.png`, `1280x720/15_end.png`).
- Not seen on any screenshot (no shot is taken that late): the blue line of s05, "The level fell because the total population grew faster than the urban population." It is in `lesson.json` at 2.8 and the statement is right.

### Checks

- `python3 pipeline/steps/step05_validate/validate.py c12-geo-human-settlements-01`: PASS, 0 errors, 0 warnings, pattern T A:tiles T A:mcq T T, 18 clips. Voice on the main path 76 s of 150 s, 2 asks, first ask at 11 s, longest talk 40 s. (Running it rewrote `validate.json` and the validate line of `status.json`.)
- `test/360x640-wrong/report.json`, `test/390x844/report.json`, `test/1280x720/report.json`: finished true; errors, overflow, hidden, sizeChanges and figure all empty. Wrong-first run: s02 "41.42" then right, s04 "Yes, by the Towns/UAs column" then right.
- Note for the voice step, not a screen fault: the nudge clips `s02_w1` (7.3 s) and `s04_w2` (7.4 s) are a little over the 7 s of R8, within the word limit; `status.json` carries the note "speed far off: s02_ok".

No new fault. No fix needed.

Verdict: PASS

## Re-check after the year fix (22 December)

Checked on 22 December 2026 by a fresh reviewer who did not write, review or fix this lesson. The change: the voice reads the years in English (owner's request). Nothing was edited except this file.

- **What changed in `lesson.json`** (structural diff against the last commit): one field, `sections[0].scenes[0].say[0].dev` (clip s01). "उन्नीस सौ एक से उन्नीस सौ इक्यावन" became "नाइनटीन ओ वन से नाइनटीन फ़िफ़्टी वन". `hi` ("… 1901 se 1951 tak.") and `en` are unchanged. Nothing changed in the board, the asks or the timings. Both readings match the digits: 1901 is "nineteen oh one" and 1951 is "nineteen fifty-one".
- **Other files.** `dur.json` changed only for s01 (7.42 to 6.90 s). `index.html` was rebuilt. Besides the new `dev` and `DUR`, it picked up two player changes that are already committed (`pipeline/player`, commits 9b90315 and 14acafa: the end board glides back only after Sir's last word; on small phones the four-long-options card drops the tick/cross circle). These are not part of this change and are not new to the lesson library.
- **No Hindi year is left.** Every `dev` whose `hi` holds a year was listed: there is only this one, and no `dev` contains सौ or हज़ार. `validate.py`: PASS, 0 errors, 0 warnings. Voice 76 s of 150 s, first ask at 10 s, longest talk 40 s.
- **Voice.** s01 matches the current words (its `voice-meta.json` hash is one of `voice.valid_hashes`). It was recorded at 11:36:34 (`audio/s01.mp4`, `audio/raw/s01.wav`), after the change to `lesson.json` (11:35:37). No clip of the lesson has an old hash. The stored speech check (`video/check/speech.json`) is for this exact audio (its hash equals the mp4's): score 0.97, no silence of 1.5 s or more. I also sent one extra transcription request, asking for numbers in words as pronounced. It heard "… nineteen zero one se nineteen fifty-one tak", so both years are said in English. ("zero" may be the transcriber's spelling of "oh"; either way the year is English. Listen once if in doubt.)
- **Screens.** All three `test/*/report.json` (11:38:32 to 11:39:54) are newer than `index.html` (11:37:54): finished true; errors, overflow, hidden, sizeChanges, figure, figcut and tapWarnings are all empty. `test/360x640-wrong/00_0-0-s01.png` (the s01 scene) shows the question card with the "India - Trends of Urbanisation 1901-1951" table and the bubble "4.1 asks for the rise in the level of urbanisation,". Nothing is cut off or overlapping.
- **"Check these by ear (speed far off): s02_ok."** s02_ok is not one of the changed clips. It was recorded 21 December 17:34:52, its hash is unchanged, and its words ("Perfect! Level, total population me urban population ka percentage hai.") hold no year. The passed version already carried the same note. Its pace is 1.94 words a second (10 words in 5.15 s of speech). That is inside the pace limit that applies, C5 in `check_speech.py`/`clipcheck.py` (1.8 to 3.6), and inside `voice.py`'s absolute range (1.44 to 4.18). `voice.py` flags it only by its relative test: 1.94 is just under 0.72 × the lesson median of 2.73 (1.96). It has no pause of 0.6 s or more inside. `validate.py`/`rules2.py` set no words-a-second limit: they use the recorded speech time only for the time budgets, and those pass. It is not a fault.

No new fault. No fix needed.

Verdict: PASS
