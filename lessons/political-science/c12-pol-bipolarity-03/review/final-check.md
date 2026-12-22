# Final check: c12-pol-bipolarity-03 (Political Science, 6 marks, India and Russia after the end of bipolarity)

Checked: `lesson.json` as on disk at 17:51 on 21 December 2026 (`"rules": 2`), `script.md`, `question.json`, every screenshot in `test/360x640-wrong/` (32) and `test/1280x720/` (23), seven from `test/390x844/`, the three `report.json` files, and the NCERT chapter itself (Contemporary World Politics, Chapter 1, Reprint 2026-27, read from the official PDF). Independent reviewer: nothing was edited except this file. No screen test and no voice step was run.

**Result: FIX, 5 fixes.** The content is right and the three asks are the right three. What stops a PASS is on the screen: the first figure hints at the answer and its boxes look like buttons, one hint points at a wrong tile, and the end "Model answer" leaves out the opening and closing sentences that Sir himself tells the student to write.

## A. The asks

| Scene | Kind | On the board and said before it opens | Verdict | Why |
|---|---|---|---|---|
| s02 | mcq, 3 options | Question card with "Examine" and "any three" underlined. Hook and intro: "one phrase in the question decides which facts count" (the phrase is not named). Figure: three fact boxes, no time line yet. Sir: all three are true, only one earns marks. | **Fail, on the picture only** | The question is good: it is the trap of the question, and only a student who knows that Bhilai and trade in Indian currency are of the Soviet years can answer. But the figure sets the right fact apart: two boxes sit together on the left and "More than 80 agreements" stands alone on the right (fix 1). The same boxes look like buttons (fix 2). At 360x640 the phrase the ask turns on is off the screen (fix 5). |
| s05 | tiles, 3 tiles | Heading "Reason 1: the world both want", blue note "Reason 1: a vision both countries share". The word "multipolar" is nowhere before the ask; the three pictures appear only after the answer. | **Pass** (fix 3 for its hint) | Needs the chapter's term, and it is the heading of point 1 (2 marks). "Non-aligned" is the mistake a student really makes; "Unipolar" is the opposite. The idle hint is the fault: "Both want an independent foreign policy for every country" points at Non-aligned, the wrong tile. |
| s09 | sort, 3 cards into 2 boxes | Figure: India and Russia with two arrows and two "?" marks. Sir has named the heading of reason 3 and said marks are lost on the direction. Nothing on this board gives a direction. | **Pass, weak** | One right answer by NCERT: the arms market is Russia's only stated gain; oil, nuclear energy plans and the cryogenic rocket are India's. It is the step point 3 is marked on. Weak because a well-read outsider could place all three from general knowledge; nothing on the screen gives it away. |

Checked and right:
- **Facts, against NCERT and `question.json`.** Bhilai aid and Indian currency for trade are in the box "India and the USSR" (Soviet Union). "More than 80 bilateral agreements … Indo-Russian Strategic Agreement of 2001", the five issues on which India benefits, the multipolar vision and its parts, the meaning of collective security, the cryogenic rocket: all word for word as the book has them. December 1991 and 15 republics are right.
- **The copy, in Python.** Opening line, three points (number, heading, body, 2 marks each) and closing line are the teachers' answer character for character. "One of the largest markets" is kept as the teachers wrote it (NCERT: "the second largest arms market"); no ask touches that word.
- **Wording.** Praise 15, 14 and 11 words. Every nudge is 11 to 17 words and ends "phir socho". No sentence over 16 words. Everything on screen is English. No draft tag, no Devanagari.
- **Timing.** Main path 129 s of 300 allowed. First ask at 19.4 s. End 7.9 s. Longest stretch of talk 44.9 s (s05 praise to the s09 ask), just inside 45 s.

### The changes no reviewer had seen

- **Three tiles, not four (Bipolar dropped): agreed.** In a chapter called "The End of Bipolarity", Bipolar is the one option nobody picks. At 360 px the three tiles are whole; "Non-aligned" breaks at its hyphen, which reads normally.
- **Three cards in the sort ("Most military hardware" dropped): agreed.** The teachers' own sentence puts that fact inside "Russia benefits because …", and NCERT also lists it for the Soviet years. It reads both ways.
- **Three asks for 6 marks: agreed (R7).** I looked for a fourth and every candidate fails:
  - the year 2001, the number 80, or "balancing relations with which country": a plain fact, guessed;
  - "how many reasons do you write": answered by the words "any three";
  - the meaning of collective security: answered by the word "collective" (removed in review 1 for that reason);
  - a second "before or after 1991" ask (Kashmir appears on both sides in NCERT): the same trap as s02, and after s03 the name USSR gives it away;
  - a heading for point 2: read off the fact "Strategic Agreement".
  
  So I have no fourth ask to write out.

### Fixes of `ask-review-1.md`

All six were applied: the s06 ask is gone and its blue note kept; s05 is now tiles on the book's terms with the pictures after the answer; the sort has the merged card and a pointer in each nudge; digits in the Hinglish text; "need kis country ki thi"; praise is "Sahi pakda!", "Bilkul sahi.", "Exactly.". The two departures (three tiles, no hardware card) are judged above.

## B. Screen faults

1. **`360x640-wrong/02_0-1-ask.png`, `03_ask-s02.png` (also `1280x720/03_ask-s02.png`, `390x844/03_ask-s02.png`): the figure hints at the answer.** The boxes are at x = 12, 128 and 270: a gap of 12 between the first two and 38 before the third. The fact that earns marks is the one standing apart.
2. **Same screens: the three fact boxes look like buttons.** They are outlined rounded boxes in handwriting, the same look as the tiles of the next ask, and they carry the same words as the options below. A first-time student will tap them and nothing happens. This is the kind of thing behind the teacher's "dashboard is not working".
3. **`360x640-wrong/03_ask-s02.png`: the question is off the screen while its phrase is the whole ask.** Only the word "Union." shows; the empty space kept for the time line takes the room. The question is one tap away (the page icon), but the hook says "one phrase in the question decides", and both nudges point at that phrase.
4. **`360x640-wrong/31_end.png`, `1280x720/22_end.png`, `390x844/22_end.png`: the "Model answer" has only the three points.** The opening sentence and the closing sentence are missing. It adds up to 6 of 6, so no mark is lost, but it is 145 words where the teachers' answer is 183 (CBSE asks 170 to 180), and in s04 Sir says the copy is "opening line, three points, closing line".
5. **`360x640-wrong/30_4-1-end.png`, `1280x720/21_4-1-end.png`: the closing line is covered by the "Lesson complete" card** (two of its three rows at 360x640, all of it at 1280x720). With fault 4 this means the closing line is on screen in full for only the few seconds of Sir's last sentence.
6. Shared player, not this lesson (for the pipeline list, no fix asked of the writer):
   - `360x640-wrong/30_4-1-end.png`: the "Earlier boards · 5" tab sits on the figure label "Oil, nuclear energy, cryogenic rocket"; in `11_2-0-s05.png` it sits on a part heading.
   - `1280x720/04_after-s02.png`, `11_after-s05.png`: after the right answer the card still says "Tap to answer" / "Tap a tile" and the other options still look live.

Clean: the sort at 360x640 (`22_4-0-ask.png` to `27_after-s09.png`) shows both boxes and all three cards whole, the label changes to "Now tap its box" after a card is tapped, and a wrong drop shakes the card and gives its nudge. The three redrawn figures are plain and readable; nothing covers anything in them. Each point ends with its red "✓ 2".

## C. The numbers

- `validate.py`: **0 errors, 3 warnings** (two "tile text is long", one "3 asks for 6 marks"; the third is accepted above).
- `test/*/report.json`, all three sizes: finished true; errors, overflow, hidden, sizeChanges, figure, figureNotes, tapWarnings all empty. 360x640 wrong-first run: each ask answered wrong then right, 17.5 XP.
- Voice: 24 of 24 clips, all between 1.86 and 3.27 words a second. `voice.py` flagged `s02_hint` (1.86) for a listen; I could not listen to it.
- `video/` is the old 8-ask recording of 18 December and does not match this lesson.

## Fixes

1. **`fig_v2.py`, `time()`: equal gaps between the three fact boxes.** Move the second box from x = 128 to x = 141 (its two text lines from x = 180 to 193). The gaps become 25 and 25. Move its drop line and dot in `d12` from x = 180 to 193, and the label "no marks here" from x = 122 to 128. The cut stays at x = 250 (the box ends at 245 and at y = 70; the zigzag starts at y = 92). Correct the comment on line 25: the boxes are not in the order of the options.
2. **Same figure: the fact boxes must not look tappable.** Replace the navy outline and cream fill of the three boxes with a label style: `style="fill:#EEF1F6;stroke:none"`, same position and size. The only outlined boxes on the screen are then the three options in the card.
3. **s05 hint: replace it.** It must not point at Non-aligned.
   - `hi`: "World order yaani power kitni countries ke paas hai, kisi ek country ki policy nahi."
   - `dev`: "वर्ल्ड ऑर्डर यानी पावर कितनी कंट्रीज़ के पास है, किसी एक कंट्री की पॉलिसी नहीं।"
   - `en`: "A world order is about how many countries hold power; it is not one country's policy."
   
   Record `s05_hint` again, that clip only.
4. **The end "Model answer" must be the whole copy:** the opening sentence, the three points, the closing sentence; the two sentences without a mark, the total still "6 of 6". The block is built by `answerHTML` in `pipeline/player/runtime.js` from board items that carry a `mark`, so the lesson alone cannot do this, and a mark on those lines would be wrong (no scheme marks them). It needs a small shared change, for the owner of the pipeline and not the lesson writer: `answerHTML` also takes a `write` line flagged `"answer": true`, in lesson order, with no mark chip and nothing added to the total. Then flag the two opening lines in s04 and the closing line in s10. From the code and its `lesson.json` (not seen on a screen), the same gap leaves the verdict sentence "No, Shock Therapy cannot be called …" out of the Model answer of `c12-pol-bipolarity-02`. Once this is in, screen fault 5 no longer matters.
5. **s02 at 360x640: keep the question's phrase in view.** Add `"focus": "when"` to the s02 ask. Then check `360x640-wrong/03_ask-s02.png`: the line "Russia after the disintegration of the Soviet" and the three facts must both be whole above the card. If the facts slip under the card, shorten the figure instead: pack `time()` into a viewBox about 170 high (boxes at y = 10, band at y = 78 to 140, "December 1991" at y = 158).

After the fixes: build, the three screen tests, and a fresh look at screenshots 03, 30 and 31 at 360x640.

Polish, none of it blocking:
- s09 prompt and label say the same thing with two nouns ("Tap a fact, then tap its box" / "Tap a card, then its box"). Prompt: "Who benefits from each fact: India or Russia?"
- s09 hint "which country had the need?" can be read the wrong way for "A market for arms" (India needed the arms). Clearer: "Har card par poochho: ye cheez kis country ko mili?" ("Ask of each card: which country got this?").
- Figure `gains`: the chips "Terrorism info" and "China balance" are shorthand; the point under them has the book's words.

Verdict: FIX

## Re-check after the fixes

Fresh reviewer (not the writer, not the first reviewer), 21 December 2026, 19:14 to 19:30. Judged as on disk: `lesson.json` 19:08, `fig_v2.py` 19:03, `index.html` 19:08, screen tests 19:10 to 19:12 (newer than the build). Nothing edited except this section. No screen test and no voice step was run; no clip was listened to.

### The five fixes

1. **Equal gaps between the three fact boxes: done.** `fig_time.svg`: the boxes are at x = 12, 141 and 270, each 104 wide, so the gaps are 25 and 25. On `360x640-wrong/03_ask-s02.png` the boxes measure 60 to 225, 266 to 431 and 472 to 637 px: gaps 41 and 41. Same on `1280x720/03_ask-s02.png`. The drop line and dot of the second box moved with it (x = 193) and "no marks here" sits between the two dots: `360x640-wrong/09_0-2-ask.png` shows the finished time line with every label clear of every line.
2. **The fact boxes do not look tappable: done.** The three boxes are now flat pale labels (`fill:#EEF1F6;stroke:none`), with no outline and no shadow. On `360x640-wrong/03_ask-s02.png` and `1280x720/03_ask-s02.png` the only outlined things are the three options in the card, each with its letter and arrow under "Tap to answer". The tiles of s05 (`13_ask-s05.png`) keep the navy outline, so the two looks no longer match.
3. **s05 hint replaced: done.** `lesson.json` has the three texts word for word ("World order yaani power kitni countries ke paas hai, kisi ek country ki policy nahi." / "A world order is about how many countries hold power; it is not one country's policy."). The old words "Both want an independent …" are no longer in `index.html`. Clip `audio/s05_hint.mp4` is from 18:36. A hint shows only when the student waits, so it is on no screenshot.
4. **The end model answer is the whole copy: done.**
   - `lesson.json`: the two opening lines in s04 ("India has maintained good relations with all the post-communist countries," and "but its strongest relations are with Russia. The main reasons are:") and the closing line in s10 ("Thus, mutual benefit, trust and a history of friendship have kept Indo-Russian relations cooperative.") each carry `"answer": true`; no other unmarked line does.
   - `pipeline/player/runtime.js`, `answerHTML`, line 300: `if (it.type === "mark" || (!it.mark && !it.answer)) continue;`, line 301 adds to the total only when there is a mark. The lines go in lesson order: opening, points 1 to 3, closing. The built `index.html` carries this code.
   - Seen on a screen: `360x640-wrong/31_end.png` (end of point 2, point 3 ✓ 2, the closing sentence in three rows, "Marks: 6 of 6"), `1280x720/21_end.png` (the same) and `390x844/22_end.png` (end of point 1, point 2 ✓ 2, point 3 ✓ 2, the closing sentence, "Marks: 6 of 6").
   - Not seen on a screen: the two opening lines. At all three sizes the top of the block is above the top edge when the end screenshot is taken. They use the same flag and the same item type as the closing line that is on screen, and in `c12-pol-bipolarity-02/test/390x844/14_end.png` two such lines stand at the top of the block, the second with the same indent. I take them as present.
5. **s02 at 360x640, the question's phrase and the facts above the card: done.** `lesson.json` s02 ask has `"focus": "when"`. `360x640-wrong/03_ask-s02.png`: the whole question card (all four rows, with "Russia after the disintegration of the Soviet" and "Union.") and the three facts, all whole, above the card; in the card the prompt and options A, B and C. `06_ask-s02.png` (after the wrong try) is the same.

### s02 judged fresh against R7 (the writer's further changes)

On the screen when the ask opens (`360x640-wrong/03_ask-s02.png`, `1280x720/03_ask-s02.png`): the question with only "Examine" and "any three" underlined; three flat labels "Aid for Bhilai steel plant", "Trade in Indian currency", "More than 80 agreements"; prompt "Which fact earns marks in this answer?"; options A "Aid for the Bhilai steel plant", B "More than 80 agreements", C "Trade in Indian currency", one row each.

- **Nothing gives it away.** The hook and the intro say "one phrase in the question decides" and do not name it. "after the disintegration" gets its highlight only after the right answer (`07_after-s02.png`; not in `03` or `06`). The time line, "December 1991", "India + USSR" and "India + Russia" come after the answer (`07_after-s02.png`, `08_0-2-s03.png`). The three labels are evenly spaced and in a different order from the options. All three options repeat a label, so none stands out. Each is one row of three or four words, so length does not point at B.
- **Exactly one right answer.** By NCERT, Bhilai and trade in Indian currency are in the box on India and the USSR; the more than 80 agreements are with Russia (Strategic Agreement of 2001). The prompt asks for marks "in this answer", and the question stands whole above it, so "true but not after 1991" is clearly a wrong pick and the two nudges say why (`04_after-s02.png`, `05_0-1-ask.png`).
- **The outsider test.** Someone who has not read the chapter cannot tell which of the three is after 1991. Pass.
- **Tappable look.** See fix 2. Pass.
- The new prompt is the same question Sir speaks ("… marks sirf ek ko milenge: kaunsa?"). Shortening option B to "More than 80 agreements" makes it the same words as its label, like A and C. Agreed.

### The other asks and every screen, both sizes

Read `360x640-wrong/sheet0.png`, `sheet1.png`, `sheet2.png` (32 screens, readable) and `1280x720/sheet0.png` (too small to read, so the single screenshots were opened: `03_ask-s02`, `09_ask-s05`, `13_3-0-s08`, `16_ask-s09`, `20_4-1-end`, `21_end`).

- s05 (`360x640-wrong/13_ask-s05.png`, `1280x720/09_ask-s05.png`): only "Reason 1: a vision both countries share" on the board, prompt, "Tap a tile", three whole tiles. The word "multipolar" is nowhere before the answer. Wrong then right works (`14_after-s05.png`, `17_after-s05.png`).
- s09, the "dashboard" (`360x640-wrong/23_ask-s09.png`, `1280x720/16_ask-s09.png`): the figure with its two "?" marks, the new prompt "Who benefits from each fact: India or Russia?", "Tap a card, then its box", both boxes and all three cards whole, nothing under the control bar. A wrong drop gives its nudge (`24_after-s09.png`), the right plan ends in "Correct!" (`27_after-s09.png`) and the figure then names both directions (`28_4-1-s10.png`). `report.json` at all three sizes: every ask found, answered and finished.
- Nothing cut off, covered or unclear to tap on any screen. Small, no fix asked: on `360x640-wrong/03_ask-s02.png` the lower edge of option C touches the line above the control bar (text and tap area whole); on `30_4-1-end.png` and `1280x720/20_4-1-end.png` the "Earlier boards · 5" pill sits on the figure label "Oil, nuclear energy, cryogenic rocket" (shared player, already in `pipeline/KNOWN-ISSUES.md`).

### The numbers

- `python3 pipeline/steps/step05_validate/validate.py c12-pol-bipolarity-03`: PASS, 0 errors, 3 warnings (the same three as before: two "tile text is long", one "3 asks for 6 marks", accepted in the first check).
- `test/360x640-wrong/report.json`, `test/390x844/report.json`, `test/1280x720/report.json`: finished true; errors, overflow, hidden, sizeChanges, figure, figureNotes, tapWarnings all empty. Wrong-first run: each of the three asks wrong, then right.

### Notes, no fix asked of this lesson

- A. `[player]` The end board stops with the top of the "Model answer" block above the top edge at all three sizes, so the opening sentence is one swipe up. For the pipeline list: when the end line finishes, bring the top of the "Model answer" block back to the top of the board. Until then the next screen test of this lesson should add one screenshot of the end board scrolled to the top, so the opening lines are seen and not inferred.
- B. Still open from the first check, optional: the s09 hint "which country had the need?" can be read the wrong way for "A market for arms"; `voice.py` flagged `s02_hint` (1.86 words a second) for a listen.

Verdict: PASS

## Re-check after the year fix (22 December)

Checked on 22 December 2026 by a fresh reviewer who did not write, review or fix this lesson. The change: the voice reads the years in English (owner's request). Nothing was edited except this file.

- **What changed in `lesson.json`** (structural diff against the last commit): three fields, all `dev`.
  - `sections[0].scenes[2].say[1].dev` (clip s03): "दिसंबर उन्नीस सौ इक्यानवे" became "दिसंबर नाइनटीन नाइनटी वन". `hi`: "Yaani December 1991 ke baad …".
  - `sections[3].scenes[0].say[1].dev` (clip s08): "दो हज़ार एक" became "टू थाउज़ंड वन". `hi`: "… 2001 ke Strategic Agreement ke part."
  - `end.say[0].dev` (clip end): "दिसंबर उन्नीस सौ इक्यानवे" became "दिसंबर नाइनटीन नाइनटी वन". `hi`: "Yaad rakho: sirf December 1991 ke baad ke facts."

  `hi` and `en` are unchanged. Nothing changed in the board, the asks or the timings. Every reading matches the digits: 1991 is nineteen ninety-one, 2001 is two thousand one. "एटी" (80 agreements) is not a year and was rightly left alone.
- **Other files.** `dur.json` changed only for s03 (9.92 to 10.41 s), s08 (17.54 to 19.61 s) and end (7.85 to 8.09 s). `index.html` was rebuilt, and its only changes are the new `dev` and `DUR`.
- **No Hindi year is left.** These are the only `dev` lines whose `hi` holds a year, and no `dev` contains सौ or हज़ार. `validate.py`: PASS, 0 errors, 3 warnings (the same as before: two long tile texts in s05, and C6, 3 asks for 6 marks, allowed by R7). Voice 122 s of 300 s, first ask at 17 s. Longest talk is 44 s (was 42 s), still within the 45 s limit.
- **Voice.** s03, s08 and end match the current words (their `voice-meta.json` hashes are among `voice.valid_hashes`). They were recorded at 11:37:38 to 11:38:01, after the change to `lesson.json` (11:35:37). No clip of the lesson has an old hash. The stored speech check is for this exact audio: score 1.0 for all three, no silence of 1.5 s or more. One extra transcription request, asking for numbers in words as pronounced, heard "December nineteen ninety-one" (s03 and end) and "two thousand one ke strategic agreement" (s08): every year is said in English.
- **One new pace flag, not a fault.** The voice step now reads "speed far off: s02_hint, s08". s02_hint is old (recorded 21 December; noted above). s08 is one of the changed clips: 36 words in 18.86 s of speech, 1.91 words a second (the old take was 2.14). That is inside the pace limit that applies, C5 in `check_speech.py` (1.8 to 3.6), and inside `voice.py`'s absolute range (1.44 to 4.18). Only `voice.py`'s relative test flags it, by 0.01: the floor is 0.72 × the lesson median of 2.67, which is 1.92. Its longest pauses are 0.72 s and 0.73 s, at the two sentence ends. Optional: listen once; if it drags, `voice.py c12-pol-bipolarity-03 --only s08 --force --batch 1 --verify`.
- **Screens.** All three `test/*/report.json` (11:44:17 to 11:46:19) are newer than `index.html` (11:43:21): finished true; errors, overflow, hidden, sizeChanges, figure, figcut and tapWarnings are all empty. In `test/360x640-wrong/`:
  - `09_0-2-s03.png` (s03): the timeline with the December 1991 break, "After December 1991: Ru…" being written, and the bubble "and the name is Russia, not the USSR."
  - `21_3-0-s08.png` (s08): the India–Russia figure with "Strategic Agreement, 2001", and point 2 written whole.
  - `30_4-1-end.png` (end): the end card says "Remember: only facts from after December 1991."
  - `31_end.png`: the model answer behind the end card.

  Nothing is cut off or overlapping.

No new fault. No fix needed.

Verdict: PASS
