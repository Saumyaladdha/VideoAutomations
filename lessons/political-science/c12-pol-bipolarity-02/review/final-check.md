# Final check: c12-pol-bipolarity-02 (Political Science, 2 marks, "Can Shock Therapy be called the best way?")

Independent reviewer, 21 December 2026. Judged as on disk: `lesson.json` 17:45, `index.html` 17:47, screen tests 17:48 to 17:49 (newer than the build, and they show the new examine ask in s04). Nothing edited except this file.

## The asks

| Scene | Kind | On the board and said before the ask | Verdict | Why |
|---|---|---|---|---|
| s02 | mcq, 4 options: "Which opening line fits this question?" | Map (Russia, Central Asia). Note: Shock Therapy is "the model of transition in Russia, Central Asia and east Europe, influenced by the World Bank and the IMF". Question card with "Can Shock Therapy be called the best way" highlighted. Hook and intro say only: a verdict, with its reason. | pass | Two "Yes" and two "No" lines. An outsider cannot tell the result (ruin) from the plan (private ownership, free trade) or know that real GDP fell. The verdict is the trap of the question, so the ask is earned although the line has no mark. |
| s04 | examine: mark Meera's four lines ✓ or ✗ ("Tick a line only if it is a result of Shock Therapy") | The verdict line ("… ruin to the economies and disaster upon the people of the region."), "Explain = 2 results that prove the ‘No’", and Meera's four lines. Sir: the verdict has no mark, the marks are on two results. | pass | "Severe consumer shortages" looks like a result of economic ruin, and an outsider ticks it. Only the chapter says it belongs to the Soviet years. Lines 2 and 4 become the two marked points. Causes written for consequences is the real mistake here. |

Checked for both asks:
- Right answers, against NCERT (reprint 2026-27, chapter PDF read today) and `question.json`:
  - s02 right option: "it brought ruin to the economies and disaster upon the people of the entire region" is NCERT's sentence and the teachers' verdict.
  - s02 option C: "The Soviet system, however, became very bureaucratic and authoritarian" is true but from before 1991. Option D is false: "The real GDP of Russia in 1999 was below what it was in 1989."
  - s04 line 1: "Economic stagnation for many years led to severe consumer shortages" stands in NCERT under why the Soviet system collapsed. Not a result of Shock Therapy.
  - s04 line 3: nationalism was "the final and most immediate cause for the disintegration". Not a result.
  - s04 lines 2 and 4: the ruble "declined dramatically" and "The old system of social welfare was systematically destroyed" stand under Shock Therapy. Results.
- Nothing before either ask shows or says its answer. Nudges do not point at a written answer.
- Word counts: praise 13 and 13; nudges 10 to 18, each ending "phir socho"; hints 10. No sentence over 16 words.
- Tick and cross on every line, 48 px each; "Done marking" button; after a wrong try the card says "2 lines are marked wrong: find them".
- Copy: verdict, point 1 and point 2 match the teachers' answer character for character (Python); 1 mark a point, none on the verdict. The quoted phrase keeps its quote marks.

Earlier review (`review/ask-review-1.md`): fix 1 applied with the exact four options; fix 2 applied (1991, 1999, 1989 as digits in `hi`); fix 3 applied (two short sentences); fix 4 applied ("Sahi decision!").

## Screen faults

Opened all 21 in `test/360x640-wrong/`, all 15 in `test/1280x720/` and 3 in `test/390x844/`.

1. **The model answer at the end has no verdict line.** `390x844/14_end.png`, `1280x720/14_end.png`, `360x640-wrong/20_end.png`: the "Model answer" card holds point 1 and point 2 and "Marks: 2 of 2". The sentence "No, Shock Therapy cannot be called the best way of transition, because …" is missing. The end title above it reads "A verdict, then two reasons" and the first remember line reads "the verdict first, with its reason". A teacher will see a model answer for a "Can … be called" question that starts at point 1. Cause: the player builds the card only from board items that carry a `mark`, and the verdict rightly has none.
2. Small, no fix asked: `360x640-wrong/01_0-0-ask.png`, `1280x720/01_0-0-ask.png`: the map has three coloured patches with no name (Baltic, west, Caucasus), and the "Central Asia" label touches its own outline at both ends. Readable.
3. Small, shared player: at 360x640 and in the 1280x720 frame the end board is drawn at about three-quarters size (`360x640-wrong/20_end.png`: body text near 12 to 13 px). Readable, but small. At 390x844 it is full size.
4. Small, shared player: `360x640-wrong/08_2-0-s03.png` and `390x844/01_1-0-s02.png`: the "Earlier boards" pill sits over the top line while the board scrolls.

Otherwise clean: all four options visible with the question above them; the copy with its eight buttons fits at 360 wide; points and marks are not cut; no Devanagari, no draft tag.

## The numbers

- `validate.py c12-pol-bipolarity-02`: PASS, 0 errors, 0 warnings.
- `test/*/report.json`, all three sizes: finished, 0 errors, 0 overflow, 0 hidden, 0 size changes, figure clean. Wrong-first run: both asks answered wrong, then right. Tap spots 48 x 48.
- Voice on the main path, from `dur.json`: 86.1 s (limit 120 s). Two asks (2 allowed). First ask at 19.9 s with the intro (validator: 18 s). End 9.1 s.
- Stored speech check: 18 of 18 clips checked, none wrong (not run again).

## Fixes

1. **Put the verdict line into the model answer.** `[player]` and `[lesson]`.
   - `pipeline/player/runtime.js`, function `answerHTML`, the two lines that now read `if (!it.mark || it.type === "mark") continue;` and `g.m += MVAL(it.mark);` (lines 300 and 301) become:
     `if (it.type === "mark" || (!it.mark && !it.model)) continue;`
     `if (it.mark) g.m += MVAL(it.mark);`
     A `write` line without a mark already draws without a mark chip.
   - `lesson.json`, s02 board: add `"model": true` to both verdict `write` items ("No, Shock Therapy cannot be called …" and "and disaster upon the people of the region.").
   - Add one line to `pipeline/rules/schema.md` under `end.answer`: a copy line that has no mark (verdict, opening or closing sentence) carries `"model": true` and is shown in the model answer without a mark.
   - Then build, and run the screen tests for this lesson and for `pipeline/tests/all-blocks`. The end card must read: verdict, point 1 ✓ 1, point 2 ✓ 1, Marks: 2 of 2.
   - The same gap is in `c12-pol-bipolarity-03` (opening and closing sentences have no mark) and `geography/c12-geo-world-population-01`. Not checked here.
2. **Introduce Meera** (`lesson-rules.md`: every person is introduced at first mention). s04, first sentence:
   - `hi`: "Ek student, Meera, ne chaar reasons likhe hain."
   - `dev`: "एक स्टूडेंट, मीरा, ने चार रीज़न्स लिखे हैं।"
   - `en`: "A student, Meera, has written four reasons."
   - Record clip `s04` again.
3. **s04 prompt says what both buttons mean.** Now: "Tick a line only if it is a result of Shock Therapy", with the player's line "Mark each line: ✓ right or ✗ wrong" under it; a true fact that is not a result has no clear button. New prompt: "Result of Shock Therapy? ✓ if it is, ✗ if it is not". No voice change.
4. **s02, nudge for option A is loose.** "Private ownership and free trade were its aim, not its result": NCERT says about 90 per cent of industries were put up for sale, so private ownership did come. New nudge, 18 words:
   - `hi`: "Ye Shock Therapy ka plan tha." / "Best way result se judge hota hai; result kya nikla, phir socho."
   - `en`: "That was the plan of Shock Therapy." / "The best way is judged by its result; recall the result; think again."
   - Record clip `s02_w0` again.

Polish, optional:
- The verdict breaks badly on a phone ("… ruin to the economies", then an indented "and disaster upon the people of the region."). Split the two `write` items at the comma instead: "No, Shock Therapy cannot be called the best way of transition," and, indented, "because it brought ruin to the economies and disaster upon the people of the region." Same words.
- s05, first sentence: Sir says "valuable industries", the board says "The large state-controlled industries". Say "bade state-controlled industries" when the clip is next recorded.

Verdict: FIX

## Re-check after the fixes

Fresh reviewer (not the writer, not the first reviewer), 21 December 2026, 19:14 to 19:30. Judged as on disk: `lesson.json` 19:00, `index.html` 19:00, screen tests 19:07 to 19:09 (newer than the build). Nothing edited except this section. No screen test and no voice step was run; no clip was listened to.

### The four fixes

1. **Verdict line in the model answer: done.**
   - `lesson.json`, s02: both verdict lines carry `"answer": true` (the flag the shared player settled on; the first check called it `"model"`). `answerHTML` in `pipeline/player/runtime.js` line 300 now reads `if (it.type === "mark" || (!it.mark && !it.answer)) continue;` and adds to the total only when there is a mark. The built `index.html` carries this code.
   - `390x844/14_end.png`: the whole block on one screen: "Model answer", "No, Shock Therapy cannot be called the best way of transition," / "because it brought ruin to the economies and disaster upon the people of the region.", point 1 ✓ 1, point 2 ✓ 1, "Marks: 2 of 2".
   - `360x640-wrong/20_end.png` and `1280x720/14_end.png`: the block is the same, but the board has moved down to the last remember line, so the heading "Model answer" and the first verdict line ("No, Shock Therapy cannot … of transition,") are just above the top edge. Visible: "because it brought ruin to the economies and disaster upon the people of the region.", point 1 ✓ 1, point 2 ✓ 1, "Marks: 2 of 2". The board scrolls by hand (`.board{overflow-y:auto}`), so the line is one swipe away. See note A below.
   - The optional polish was also applied: the verdict is split at the comma ("… of transition," then, indented, "because it brought ruin …"). Same words.
2. **Meera is introduced: done.** `lesson.json` s04, first sentence: "Ek student, Meera, ne chaar reasons likhe hain." / "A student, Meera, has written four reasons." On screen in `360x640-wrong/09_2-1-s04.png` (Sir's line) with "Meera’s answer" as the heading of the copy in `10_2-1-ask.png`. Clip `audio/s04.mp4` is from 19:00:43, after the change.
3. **s04 prompt says what both buttons mean: done.** `360x640-wrong/10_2-1-ask.png`, `11_ask-s04.png`, `14_ask-s04.png` and `1280x720/07_2-1-ask.png`, `08_ask-s04.png`: "Result of Shock Therapy? ✓ if it is, ✗ if it is not", the player's line "Mark each line: ✓ right or ✗ wrong" under it, a tick and a cross on each of the four lines, "Done marking". After the wrong try (`12_after-s04.png`): "2 lines are marked wrong: find them".
4. **s02 nudge for option A: done.** `lesson.json` has the two sentences word for word (6 + 12 = 18 words, ends "phir socho"). On screen in the wrong-first run: `360x640-wrong/04_after-s02.png` "No problem! That was the plan of Shock Therapy." and `05_1-0-ask.png` "recall the result; think again." Clip `audio/s02_w0.mp4` is from 19:00:42.

### The asks, looked at again as they open

- s02 (`360x640-wrong/03_ask-s02.png`, `1280x720/03_ask-s02.png`): the whole question with "Can Shock Therapy be called the best way" highlighted, the prompt, four options A to D, all whole, nothing covered. Unchanged from the first check; still passes R7 (nothing on the screen tells the plan from the result).
- s04: the writer's note is right, and it is a test-speed effect. As the card opens, `360x640-wrong/10_2-1-ask.png` shows line 3 as "3. Rise of nation" and line 4 as "4."; `11_ask-s04.png` (card fully open, "Done marking" showing) shows "4. Welfare system d"; `1280x720/07_2-1-ask.png` shows "3. Rise of nationalis" and "4. Welf", and `08_ask-s04.png` has all four lines whole, as do `12_after-s04.png` and `14_ask-s04.png` at 360x640. Cause: the copy's lines are written on a fixed clock (`asks.js`, `BOARDX.copy`: line i starts 0.3 + 0.7 × i s after the copy appears, so line 4 ends about 3 s in), while the test plays Sir at 3x. At lesson speed the copy appears about 0.6 s into a 7.9 s clip and is whole about 4 s before the card opens. A student who sets 3x sees line 4 finish about half a second after the card opens; all eight buttons are there from the start. Not a fault for a teacher; see note B.

### Every screen, both sizes

Read `360x640-wrong/sheet0.png`, `sheet1.png` (21 screens, readable) and `1280x720/sheet0.png`, `sheet1.png` (too small to read, so the single screenshots were opened: `03_ask-s02`, `07_2-1-ask`, `08_ask-s04`, `14_end`), plus `390x844/14_end.png`. Nothing cut off or covered in the asks; the copy with its eight buttons fits at 360 wide; points 1 and 2 with their ✓ 1 are whole (`17_2-2-s05.png`, `18_2-2-s05.png`); no Devanagari, no draft tag. The small points 2 to 4 of the first check (unnamed map patches, three-quarter size end board, "Earlier boards" pill on the top line in `08_2-0-s03.png`) are as they were; none was asked to be fixed.

### The numbers

- `python3 pipeline/steps/step05_validate/validate.py c12-pol-bipolarity-02`: PASS, 0 errors, 0 warnings.
- `test/360x640-wrong/report.json`, `test/390x844/report.json`, `test/1280x720/report.json`: finished true; errors, overflow, hidden, sizeChanges, figure all empty; tap spots 48 x 48; wrong-first run: both asks wrong, then right.

### Notes, no fix asked of this lesson

- A. `[player]` At 360x640 and in the 1280x720 frame the end board stops with the top of the "Model answer" block above the top edge, because it follows the last remember line. For a "Can … be called" answer the first thing a teacher wants to see is the "No". For the pipeline list: when the end line finishes, bring the top of the "Model answer" block back to the top of the board (the remember lines have been written by then and stay one swipe below). The same shows in `c12-pol-bipolarity-03`.
- B. `[player]` Optional: at speeds above 1x, divide the copy's line delays (0.3 + 0.7 × i s) by the speed, so the last line of a copy is whole before the card opens.
- C. Still open from the first check, optional: s05 first sentence says "valuable industries" where the board says "The large state-controlled industries".

Verdict: PASS

## Re-check after the year fix (22 December)

Checked on 22 December 2026 by a fresh reviewer who did not write, review or fix this lesson. The change: the voice reads the years in English (owner's request). Nothing was edited except this file.

- **What changed in `lesson.json`** (structural diff against the last commit): two fields, both `dev`.
  - `sections[0].scenes[0].say[0].dev` (clip s01): "उन्नीस सौ इक्यानवे के बाद" became "नाइनटीन नाइनटी वन के बाद". `hi`: "1991 ke baad Russia, …".
  - `sections[2].scenes[2].say[3].dev` (clip s05): "उन्नीस सौ निन्यानवे का रियल जी डी पी, उन्नीस सौ नवासी से नीचे रहा" became "नाइनटीन नाइनटी नाइन का रियल जी डी पी, नाइनटीन एटी नाइन से नीचे रहा". `hi`: "1999 ka real GDP 1989 se neeche raha."

  `hi` and `en` are unchanged. Nothing changed in the board, the asks or the timings. Every reading matches the digits: 1991 is nineteen ninety-one, 1999 is nineteen ninety-nine, 1989 is nineteen eighty-nine.
- **Other files.** `dur.json` changed only for s01 (8.37 to 8.20 s) and s05 (27.55 to 27.95 s). `index.html` was rebuilt, and its only changes are the new `dev` and `DUR`.
- **No Hindi year is left.** These are the only `dev` lines whose `hi` holds a year, and no `dev` contains सौ or हज़ार. `validate.py`: PASS, 0 errors, 0 warnings. Voice 81 s of 120 s, first ask at 17 s, longest talk 41 s.
- **Voice.** s01 and s05 match the current words (their `voice-meta.json` hashes are among `voice.valid_hashes`). Both were recorded at 11:37:23, after the change to `lesson.json` (11:36:08). No clip of the lesson has an old hash. The stored speech check is for this exact audio: score 1.0 for both, no silence of 1.5 s or more. Pace is 2.15 and 2.32 words a second, inside C5's 1.8 to 3.6, and `voice.py` flagged nothing. One extra transcription request, asking for numbers in words as pronounced, heard "nineteen ninety-one ke baad …" and "… nineteen ninety-nine ka real GDP nineteen eighty-nine se neeche raha": every year is said in English.
- **Screens.** All three `test/*/report.json` (11:41:56 to 11:43:21) are newer than `index.html` (11:41:17): finished true; errors, overflow, hidden, sizeChanges, figure, figcut and tapWarnings are all empty. In `test/360x640-wrong/`:
  - `00_0-0-s01.png` (s01): the heading "After December 1991", the map and the bubble "After 1991, the model of transition in Russia,".
  - `17_2-2-s05.png` (s05): Meera's answer marked, and point 1 written whole ("… Russia's real GDP in 1999 was below what it was in 1989.").

  Nothing is cut off or overlapping.

No new fault. No fix needed.

Verdict: PASS
