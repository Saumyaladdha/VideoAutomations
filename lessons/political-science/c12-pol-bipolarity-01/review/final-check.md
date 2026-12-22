# Final check: c12-pol-bipolarity-01 (Political Science, 1 mark, four events in time order)

Independent reviewer, 21 December 2026. Judged as on disk: `lesson.json` 17:44, `index.html` 17:45, screen tests 17:45 to 17:46 (newer than the build). Nothing edited except this file.

## The asks

| Scene | Kind | On the board and said before the ask | Verdict | Why |
|---|---|---|---|---|
| s02 | order (4 events into the "Oldest first" sheet) | Map with USSR, Moscow, East Europe, Berlin. Sir: Moscow was the Soviet centre, East Berlin was in the Soviet bloc; the four events go oldest first; "which event could not happen without which?" No year, no order and no option letter is shown or spoken. The empty sheet has four numbered rows. | pass | An outsider can guess the revolution first and the disintegration last, but not Gorbachev (1985) before the Wall (November 1989). That pair is the only difference between options (B) and (C), so the ask is the mark. |

Other points on the ask:
- One right answer, checked in Python against `question.json`: by date the order is (ii), (i), (iii), (iv), which is option (B) and only (B). (B) and (C) are the two options that share both ends, as the trap line says.
- Hook, intro, section titles and word cards do not give the order away.
- Prompt "Arrange the four events, oldest first" is clear without Sir. Praise 13 words. Nudges 18, 17 and 17 words, each ending "phir socho". Hint 11 words; it names no event.
- Sir names the option by letter and words: "option B: two, one, three, four". The answer line carries the full string and the mark.

Facts against NCERT (Contemporary World Politics, The End of Bipolarity, reprint 2026-27, chapter PDF read today):
- 1917: "came into being after the socialist revolution in Russia in 1917". Correct.
- 1985: Gorbachev "had become General Secretary of the Communist Party of the Soviet Union in 1985" (time line: March 1985). Correct.
- November 1989: the Wall "was finally broken by the people on 9 November 1989". Correct.
- December 1991: "In December 1991 ... declared that the Soviet Union was disbanded". Correct.
- "Under Gorbachev the Soviet Union did not intervene": NCERT's sentence, almost word for word. Correct.
- All four years match the teachers' answer line.

Earlier review (`review/ask-review-1.md`): fix 1 (intro and hook) applied; fix 2 (digits in `hi`) applied; fix 3 was optional and s01 was kept.

## The screens

Opened all 12 in `test/360x640-wrong/`, all 9 in `test/1280x720/` and 5 in `test/390x844/`.

No screen fault that belongs to this lesson. The ask card shows all four events as buttons, the sheet is visible above it, the question is one tap away (the page icon). The board ends with the four events and their years, the trap in red and "Answer: (B) (ii), (i), (iii), (iv)" with ✓ 1; the end shows the model answer with "Marks: 1 of 1". No Devanagari, no draft tag.

Things I saw that come from the shared player, not from this lesson (not counted in the verdict; for whoever owns the player):
- `390x844/07_2-0-end.png`, `360x640-wrong/10_2-0-end.png`, `1280x720/07_2-0-end.png`: while the board scrolls for the end, the "Earlier boards" pill sits over the middle of the top line ("Trap: two option…", "(iv) disintegra… cember 1991)"). Gone on the next screen.
- `1280x720/04_after-s02.png`, `390x844/04_after-s02.png`: row 2 of the sheet wraps to two lines and the ruled line runs through the row number "2". `360x640-wrong/03_ask-s02.png`: in the empty sheet the "4" sits on its rule.
- The order card's helper says "Tap the first line to write it". The first line on the card is "(iii) fall of the Berlin Wall". "Tap the event that comes first" would be clearer.

## The numbers

- `validate.py c12-pol-bipolarity-01`: PASS, 0 errors, 1 warning (C8: 11 lines on the copy for 1 mark).
- `test/*/report.json`, all three sizes: finished, 0 errors, 0 overflow, 0 hidden, 0 size changes, figure clean. Wrong-first run: wrong plan then right plan, both found.
- Voice on the main path, from `dur.json`: 54.2 s (limit 75 s). One ask (1 or 2 allowed). End 8.7 s.
- First ask: the validator says 19 s; it does not count the intro. With the intro the ask opens at 21.1 s (4.95 + 7.48 + 8.65).
- Speech check: `check_speech.py c12-pol-bipolarity-01` only transcribes and compares, it records nothing, so I ran it. Result: "10 of 10 clips pass". The clip `intro` that was once flagged as too fast now passes: 11 words in 4.95 s, 2.2 words a second, similarity 0.94.

## Polish (none of it misleads a student; the lesson passes without it)

1. **s01 does not say what the question is about, and the map shows Berlin just outside the shaded area.** `lesson-rules.md` (the user's run-through, 18 December) asks that the first scene stand without the start-screen intro. The map tool draws today's borders, so East Germany is not shaded, while the Berlin nudge says "Recall the map: Berlin was in the Soviet bloc". New s01 line, one sentence of 15 words:
   - `hi`: "Chaar events ka order chahiye: map par Moscow Soviet centre, East Berlin Soviet bloc ka edge."
   - `en`: "We need the order of four events: on the map, Moscow is the Soviet centre and East Berlin the edge of the Soviet bloc."
   - Board timings: USSR at 0.4, Moscow at 0.5, East Europe at 0.75, Berlin at 0.85.
   - Nudge for line (iii), first sentence: "Map yaad karo: Berlin Soviet bloc ka edge tha." (the nudge stays at 17 words).
   - Clips to record again: `s01`, `s02_w2`.
2. **The trap line names no option, and the options are not on the board while Sir compares them.** s03, the red line: change "Trap: two options share both ends" to "Trap: (B) and (C) both start (ii) and end (iv)". No voice change.
3. **The four events are written twice (the validator's C8 warning).** The subject guide says that with an order ask the sheet replaces the four lines and Sir adds one line of years. In s03 replace the four `write` lines with one: `1917 → 1985 → November 1989 → December 1991` (`"size": "sm"`, at 0.5). The copy drops from 11 lines to 8. No voice change.
4. **First ask at 21.1 s when the intro is counted.** Fix 1 keeps s01 at the same length; if the 20 s is to hold with the intro, drop s01's second half ("East Berlin …") and keep the Berlin sentence only in the nudge.

Verdict: PASS

## Re-check after the year fix (22 December)

Checked on 22 December 2026 by a fresh reviewer who did not write, review or fix this lesson. The change: the voice reads the years in English (owner's request). Nothing was edited except this file. This lesson was rebuilt and retested again at 11:52 to 11:54, while this check was running: a test had touched the date of `lesson.json` without changing it. The check below is of that last build and test.

- **What changed in `lesson.json`** (structural diff against the last commit, run again after the 11:52 rebuild): two fields, both in clip s03.
  - `sections[2].scenes[0].say[0].dev`: "उन्नीस सौ सत्रह, उन्नीस सौ पचासी" became "नाइनटीन सेवेंटीन, नाइनटीन एटी फ़ाइव". `hi`: "Ab har event ke saath uska year likho: 1917, 1985."
  - `sections[2].scenes[0].say[1].dev`: "नवंबर उन्नीस सौ नवासी, और दिसंबर उन्नीस सौ इक्यानवे" became "नवंबर नाइनटीन एटी नाइन, और दिसंबर नाइनटीन नाइनटी वन". `hi`: "Phir November 1989, aur December 1991."

  `hi` and `en` are unchanged. Nothing changed in the board, the asks or the timings. Every reading matches the digits: 1917 is nineteen seventeen, 1985 is nineteen eighty-five, 1989 is nineteen eighty-nine, 1991 is nineteen ninety-one.
- **Other files.** `dur.json` changed only for s03 (18.22 to 20.23 s). `index.html` (11:52:35) holds the new `dev` and `DUR`. Besides those, it picked up the player changes already committed in `pipeline/player` (9b90315, 14acafa), which are not part of this change.
- **No Hindi year is left.** These are the only `dev` lines whose `hi` holds a year, and no `dev` contains सौ or हज़ार. `validate.py`: PASS, 0 errors, 1 warning (the same C8 note as before: 11 lines on the copy for 1 mark). Voice 52 s of 75 s. Longest talk 33 s (was 31 s).
- **Voice.** s03 matches the current words (its `voice-meta.json` hash is one of `voice.valid_hashes`), and no clip of the lesson has an old hash. The audio was recorded at 11:37:02, after the dev change. `lesson.json`'s own date (11:52:10) is later only because of the touch described above; the content is the same. The stored speech check is for this exact audio: score 0.995 (the one difference: "hain" heard as "hai"), no silence of 1.5 s or more. Pace is 2.41 words a second, inside C5's 1.8 to 3.6, and `voice.py` flagged nothing. One extra transcription request, asking for numbers in words as pronounced, heard "… nineteen seventeen nineteen eighty-five fir November nineteen eighty-nine aur December nineteen ninety-one …": every year is said in English.
- **Screens.** All three `test/*/report.json` (11:53:01 to 11:53:58) are newer than `index.html` (11:52:35): finished true; errors, overflow, hidden, sizeChanges, figure, figcut and tapWarnings are all empty. In `test/360x640-wrong/`:
  - `08_2-0-s03.png` (start of s03): caught while the dock fades back in after the order card. The bubble "Now write each event with its year: 1917, 1985." is half-faded, and the same frame appears in `390x844/05_2-0-s03.png`. It is a passing frame, not a fault.
  - `09_2-0-s03.png`: the four events written with their years, "(1917)", "(1985)", "(November 1989)" and "(December 1991)", whole, with the bubble "Two options have the same first and last number,".

  Nothing is cut off or overlapping.
- **Bookkeeping only, not the lesson.** `status.json`'s `voice` line again reads the 21 December record ("10 of 10 clips, 80 s"). The earlier 11:37 run had written "82 s", and the touch put the old line back. `dur.json` and `voice-meta.json` are right: s03 is 20.23 s. Correct the line if the status page is to show the 82 s; the lesson does not need it.

No new fault. No fix needed.

Verdict: PASS
