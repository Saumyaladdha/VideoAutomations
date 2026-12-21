# Video review · round 1 · c12-prism-min-deviation-01

- Video: `video/c12-prism-min-deviation-01.mp4`, 4:31, 780×1688 (390×844 at 2×), recorded 2026-12-14.
- Video check: PASS, 0 errors, 1 warning (`video/videocheck.md`).
- Step 9 status: `Verdict: PASS` (round 3).
- Earlier video rounds: none. This is round 1.
- What I looked at: all 4 sheets (25 frames), plus single frames 06, 08, 11, 19, 21, 23 and 24. I also read the speech transcripts in `video/check/speech.json` and the clip timings in `video/<id>.record.json`.

## Table

| Item | | Note |
|---|---|---|
| Opening | ✓ | At 0:01 the question screen is readable and shows the hook ("One small word in this question decides the answer. Can you spot it?"). The intro ends at 0:11.7, "Solve with Sir" is tapped at 0:12.7, and Part 1 · Read is on screen at 0:13. |
| Sync | ✓ | At every end-of-line frame (#2, 4–7, 10, 11, 14, 15, 18, 19, 22, 23) the board shows what Sir has just said, and nothing he has not reached. Two small leads are listed in Notes. |
| Asks | ✓ | Four asks: catch, mcq, tiles and slider. On each, the prompt and every option are readable, and nothing covers the question or the figure. The right answer is marked green, the praise gives a word and a reason, and the board moves on. No answer is on screen before its ask: "δ = 45° + 45° − 60°" appears only after the tiles answer (2:51). |
| Flow | ✓ | Nothing written vanishes; earlier parts fold into "Earlier boards · N". The longest silence is 2.8 s, the think time before the slider answer. Nothing freezes inside the lesson; the one freeze is on the end card (see Ending). |
| Picture | ✓ | Text is crisp at phone size. Nothing is cut off or hidden under the subtitle bar. No black, white or loading flashes, no debug text, no Devanagari. |
| Sound | ✓ | All 21 clips were checked. The lowest score is 0.943 (s02), and none is under 0.85. Every difference is the transcriber's spelling (see Notes). No pauses inside a line and no loudness warnings: mean −27.1 dB, peak −6.5 dB. |
| Ending | ✗ | It ends correctly: the wrap-up plays, the end card shows the three points, Sir finishes at 4:29.4 and the video stops at 4:31.1. But the end card stays completely still from 4:10 to 4:31 (21 s), with no subtitle, while Sir says four sentences. |
| Length | ✓ | 4:31 for 2 marks (target 3–5 min). Read 0:34, See it 0:29, Solve 1:44, Check 0:47, Write in exam 0:20, End 0:24. Nothing drags, and nothing rushes: the exam rows are written one per sentence. |

## Problems

### 1. The end card stays still for 21 s while Sir speaks (4:10–4:31). Does not block.

- **Where:** 4:10–4:31, clip `end`, frames `check/frames/24_4-29_after-end.jpg` and `check/frames/25_4-30_end-card.jpg`.
- **What is wrong:**
  - The end screen appears at about 4:07:
    - the board: "You spotted the one word!", points 1–3 and the XP chip;
    - the sheet below it: "Lesson complete", the same three points again, "Back to the question" and "Watch the lesson again".
  - After that, nothing on screen changes for 21 s while Sir says his 22.5 s closing line.
  - This is the only voice line in the video with no subtitle bar: the player plays the end line in the background (`sayBg` in `scEnd`, `pipeline/player/app.js`).
  - Nothing shows which point he is on, and he says them in a different order from the screen: point 3 first ("45 degree par mat rukna…"), then points 1 and 2.
  - His last sentence, about the lab (the link to real life), has nothing on screen.
- **Does it hurt?** A little.
  - Nothing is wrong or contradicted: what he says matches the points on screen, and the video stops cleanly 1.7 s after he finishes.
  - But it is the longest still stretch in the video, three times the 7 s board pause already listed in KNOWN-ISSUES. The screen looks finished, so a student may leave before the trap reminder ("45 degree par mat rukna, question ne deviation poocha tha"). A student watching on mute gets none of the close.
  - It comes from how the shared player handles the end card, so every lesson's video ends this way. It is not a fault of this lesson and does not meet any FIX rule.
- **Fix [player]:**
  - While the end line plays, show Sir's subtitle bar as in every other scene.
  - Reveal or pulse each point of the board's end list when Sir says it.
  - While making this change, show the three points once, not twice (now they are on the board and again in the sheet).
  - If the player is not changed now, add this to `pipeline/KNOWN-ISSUES.md`.

## Notes (nothing to fix now)

- **3:31, frame 21, s07, figure label `lbpar`:**
  - The label "inside ray ∥ base" appears with the goal state as soon as the slider is answered. Sir says "andar wali ray base ke parallel chalti hai" about 10 s later (about 3:41), at the same time as the board line on `ok:2.4`.
  - The label does not answer any ask and does not contradict him.
  - If the lesson is opened again, show `lbpar` on `ok:2.4` with the board line [lesson].
- **From about 1:03, frame 06, s03:**
  - The status line "i = 30°: δ = 33.6°" is on the board during s03, but Sir first says these numbers in s07 (about 3:05).
  - It reads as a label for the example ray, and it was the content reviewer's own set-up (round 1, fix 1), so leave it.
  - If s03 is ever voiced again, Sir could name the numbers in passing.
- **Speech check:** none of the differences is a real voice error. All are the transcriber's spelling:
  - "three-fourth" written as "3/4" (s01, s02, s04);
  - hain/hai, yahan/yaha, hon/ho, kahin/kahi, haan/ha, hume/hamen;
  - digits for "do" and "ek".
- **s05_ok pace:** at 1.6 words/s, `voice.py` flagged it as slow. It is a formula line, a case already in KNOWN-ISSUES. It lasts 12 s and does not hold up the scene.
- **Think time before answers:** each ask is answered 1.8–2.3 s after its card opens (the "human pace" in `record.js`).
  - That is enough to read the card on a phone, but short for a viewer who wants to think. The viewer can pause.
  - If these videos are meant to be watched without tapping, a 3–4 s think pause in `record.js` would help every lesson [record]. Not needed for this lesson.
- **2:20, frame 11:** the "Now find the deviation" heading moves the earlier Solve lines up off the screen, leaving two lines on a mostly empty screen.
  - The player does this on purpose: headings keep each screen light.
  - s06 writes i, e and A again on the board, so nothing the student needs is lost.
- **Header:** the title is shortened to "Equilateral prism, i …" with an ellipsis. This is the player's normal header, not text cut off.
- **Step-9 fixes, as they show in the video:**
  - the substitution comes only after the tiles answer;
  - s04 ("Exam me kai bachche…") and s04_ok ("Jo 45 likh ke ruk gaya…") are voiced as the script says;
  - s08 says "bas teen lines";
  - the end title is "You spotted the one word!";
  - in s01, "3/4 of the angle of the prism" is underlined, not circled.

Video verdict: PASS

Follow-up that does not block packaging:
1. [player] 4:10–4:31, end card, clip `end`: while the end line plays, show Sir's subtitle bar and reveal or pulse each end-list point when he says it. Show the three points once, not twice. Or add this to `pipeline/KNOWN-ISSUES.md`.
