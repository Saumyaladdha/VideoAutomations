# Review log: c10-electricity-parallel-01

## Round 1
- Content: FIX. The physics is correct. Blocking issues:
  - an invented source label;
  - an option that gave itself away (s07);
  - a nudge that gave the answer (s04);
  - Sir did the student's steps: the LCM addition (s05/s06) and Ohm's law (s08).
  Full review: review/round-1-content.md.
- Screens: not reviewed in round 1 (the tests were stale); done in round 2.

Fixes for the writer: 1–13, as listed in review/round-1-content.md.

Verdict: FIX

## Changes made (round 1)

Writer: lesson-writer, applying the content review's fixes 1–13. Every sentence is still its own entry in `hi`, `dev` and `en`.

1. `source` is now `{"label": "Practice question"}`. The hook title is now "Practice · Class 10 · Electricity · 3 marks". The same two values are changed on lines 22–24 of `_make_example_c10.py`.
2. s07 option `flip` text is now "No, R = 2 Ω".
3. s04 option `b2` (6 Ω) feedback is replaced with the two given sentences ("6 ohm na sabse kam hai, na sabse zyada." / "Voltage teeno par same hai, … phir socho.").
4. s05: sentence 3 is now "Ab bas in teeno fractions ko add karna hai.", and the LCM line at 3.4 is deleted. s06: the options are now `half` 1/2 (ok, first, with the new LCM praise), `num` 3/22 (new feedback) and `direct` 1/22 (kept); `sum` 6/36 is deleted. The `ans` write is replaced by "= {3/12} + {2/12} + {1/12}" at `ok:1.3` and "{1/R} = {6/12} = {1/2}" (id `half`) at `ok:1.85`.
5. s08: the say list is now the three given sentences. The "I = {V/R}" item is deleted, "V = 6 V,  R = 2 Ω" is moved to 1.8, and the `ans` write is now "I = {V/R} = {6/2} = 3 A". The second sentences of `mul` and `inv` are replaced with the "rearrange" nudges.
6. s07: the praise is now 4 sentences (Sahi pakda / flip it: R = 2 ohm / Bahut bachche… / Check bhi ho gaya…). The red line is now at `ok:1.3`, "R = 2 Ω" at `ok:1.8` and the check line at `ok:3.5`. "R = {1/2} Ω" (id `wrong`) is now blue instead of navy.
7. s08 praise timing: `i2`/`i3` now appear at `ok:2.3` and the "check: 1.5 + 1 + 0.5 = 3 A ✓" line at `ok:2.6`.
8. `hook.text` is now "One forgotten step in part (a) can cost marks in both parts. Try it yourself first!". Intro sentence 1 now says "…part (a) ke last step par…" in all three languages.
9. s09 sentence 0 is now "To dono parts ho gaye, ab exam me aise likho." (with the given dev and en).
10. The s09 exam sheet rows 2 and 3 are now "(a) R = 2 Ω" and "(b) I = {V/R} = {6/2} = 3 A".
11. The s03 line at 2.6 is now "but the current is different in each branch".
12. The generator is no longer treated as the source. A "HISTORICAL: … do not re-run" line now opens the docstring of `_make_example_c10.py` and of `_make_example_c12.py` (which names `c12-prism-min-deviation-01/lesson.json`). Neither script was re-run or rewritten; the only other change is the fix 1 source/hook lines in the c10 script.
13. s02 sentence 1 is now "Ye teeno parallel me connected hain." (the underline stays at 1.2). In s03 sentence 1, "jude hain" is now "connected hain" and "जुड़े हैं" is now "कनेक्टेड हैं" (en unchanged).

**Timing check.** I used the player's own rule (sentence starts in the joined `hi`, then linear by characters). Every changed timing lands on the matching words:
- s06 `ok:1.3`: "to 3 by 12, plus…"
- s06 `ok:1.85`: "jo 1 by 2 hai"
- s07 `ok:1.3`: "1 by R nikala tha, R nahi"
- s07 `ok:1.8`: "flip karo: R = 2 ohm"
- s07 `ok:3.5`: "smallest resistor, 4 ohm, se bhi kam"
- s08 1.8: "jis par poore 6 volt"
- s08 `ok:2.3`: "teeno branches ka current"
- s08 `ok:2.6`: "1.5 plus 1 plus 0.5"
- s03 2.6: "alag-alag"

**Checks.**
- `validate.py`: PASS, 0 errors and 0 warnings, about 4.3 minutes of speech, 23 clips.
- `compare.py`: PASS, 0 errors and 0 warnings.
- `script.md` is exported again.

**Voice clips with changed text (to re-record):**
- Changed: intro, s02, s03, s04_w1, s05, s06_ok, s07_ok, s08, s08_w0, s08_w1, s09.
- New: s06_w1 (the 3/22 option).
- Removed: s06_w0 (the old 6/36 option).
- Unchanged: s06_w2 keeps its text and its index.

## Round 2
- Content: FIX. All 13 round-1 fixes landed and the physics is verified; one blocking leak remains. Full review: review/round-2-content.md.
- Screens: FIX. All three runs finish clean; two layout problems. Full review: review/round-2-screen.md.

Fixes for the writer:
1. **Word card leak.** `words[0][2]` ("equivalent resistance") says "a single 2 Ω resistor", which gives away part (a), and the card can be opened at any time. Change it to "Here it is the one resistor that could replace the 4 Ω, 6 Ω and 12 Ω together." (validate.py now flags this as an error.)
2. **s02 Given box.**
   - "R₁ = 4 Ω, R₂ = 6 Ω, R₃ = 12 Ω" wraps mid-equation at all sizes. At 360x640 the box's last line is half hidden under Sir's caption bar.
   - Make the Given lines short, e.g. `["4 Ω, 6 Ω, 12 Ω", "parallel,  V = 6 V"]`, and set the s02 figure to `"size": "s"`.
3. **s07 crowding.**
   - Eight lines pile up under the figure in Solve (a), and older lines are cut in half under the pinned figure when the card opens.
   - Start s07 with a part `heading` "Check Sir's answer", then a recap line "{1/R} = {1/2}" at 0.2, so the screen starts fresh.

Verdict: FIX

## Changes made (round 2)

1. **Word card.**
   - The reviewer's exact text ("…replace the 4 Ω, 6 Ω and 12 Ω together") made the new `validate.py` check fail, because the s04 answer "4 Ω" appears in it.
   - `words[0][2]` is therefore now "Here it is the one resistor that could replace all three given resistors together." It gives no value and no answer. The meaning line is unchanged.
2. **s02.**
   - The `given` list is now `["4 Ω, 6 Ω, 12 Ω", "parallel,  V = 6 V"]`. `asked` is unchanged.
   - The s02 `fig` item now has `"size": "s"`.
3. **s07.**
   - The board now starts with `{"at": 0, "type": "heading", "text": "Check Sir's answer"}`.
   - Next comes the recap `{"at": 0.2, "type": "write", "text": "{1/R} = {1/2}", "color": "blue", "eq": true}`, placed before "R = {1/2} Ω" (id `wrong`, 0.4) in the board order.
   - The recap lands on "To answer aa gaya…".

**Spoken text.** No spoken sentence changed in any clip (the diff of every clip is empty), so no clip needs re-recording.

**Checks.**
- `validate.py`: PASS, 0 errors and 1 warning.
  - The warning says that "No, R = 2 Ω" may be visible before the s07 ask. It is a false match: the s07 line "R = {1/2} Ω" (Sir's deliberate wrong value, struck later) contains "2 Ω".
  - The line was there in round 1. The word-card error used to hide this warning.
  - It is for `/audit-pipeline`: the check's pattern should not match after "/".
- `compare.py`: PASS, 0 errors and 0 warnings.
- `script.md` is exported again.

## Round 3
- Content: PASS. The round-2 fixes landed; physics re-checked; validate and compare are clean (review/round-3-content.md). Optional: s04 and s07 both open with "Sahi pakda!".
- Screens: PASS. The Given box and the s07 part are fixed at all sizes, and the four player fixes hold (review/round-3-screen.md). Minor player notes are kept for /audit-pipeline.

After the review, two shared-player fixes were made and covered by a re-test, with no lesson change:
- the end card no longer always says "You solved this yourself";
- a wrong tap in a catch ask no longer leaves the question's words struck through.

Verdict: PASS

## Video review (round 1)
- Video check: PASS · 0 errors · 0 warnings (video/videocheck.md)
- Video review: PASS: opening, sync, asks, flow, picture, sound and ending all fine; 23 of 23 voice clips say the script (lowest 0.92, transcriber spelling only); notes only (review/video-round-1.md)
Video verdict: PASS

## Changes made (video round 1)
- [player] End screen (found in the Class 12 video review, applies to every lesson): Sir's closing words now show in the end card as he speaks. The remember points are written on the board one by one as he says them (`end.remember_at`), and their room is kept. The card no longer repeats the points.
- [lesson] `end.remember_at` = [2.12, 2.55, 2.85]: the points come as Sir says "parallel me reciprocal…", "flip karna mat bhoolna", then the end. No spoken words changed (voice.py: 0 to record).
- Tests: all 3 sizes PASS. The video was recorded again for round 2.
Video verdict: FIX (changed after round 1: the new recording needs its own review)

## Video review (round 2)
- Video check: PASS · 0 errors · 0 warnings (video/videocheck.md)
- Video review: PASS: the new end screen works (Sir's words in the card; points written at 3:37, 3:41 and 3:43 as he says them; the XP chip never moves; the end card is complete at the last frame). Notes only (review/video-round-2.md)
Video verdict: PASS
