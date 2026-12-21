# Video review · round 1 · c10-electricity-parallel-01

Video: `video/c10-electricity-parallel-01.mp4`, 3:45, 780x1688, recorded 2026-12-14 18:03. It was made after the round-3 PASS and the two player fixes (`index.html` 17:54), so it is the current lesson.
Video check: PASS · 0 errors · 0 warnings. Speech check: 23 of 23 clips, median 1.00, lowest 0.921.
Earlier video rounds: none.

Looked at: all four sheets, plus the single frames 05, 06, 08, 16, 23 and 24.

| Item | | Note |
|---|---|---|
| Opening | ✓ | 0:01 shows the question screen: "Practice question · 3 marks", the full question and the hook card, all readable. Sir reads the intro over it until 0:17; the picture standing still there is by design. The tap comes at 0:18, and Part 1 · Read starts at 0:19 with s01 straight away. |
| Sync | ✓ | At all 15 end-of-line frames the board shows what Sir has just said and nothing he has not reached. The only lag: at 1:01 the last s03 line is still being drawn as Sir finishes it. It is complete by 1:07 (note 1). |
| Asks | ✓ | 4 asks: pick 1:07, tiles 1:48, mcq 2:14, mcq 2:56. Each prompt and all its options are readable, and the card never covers the figure. No answer shows before its ask: before s04 the branch arrows are equal and there is no 1.5 A label; before s06 there is no sum; before s07 only "R = 1/2 Ω" shows, which is the claim being checked; before s08 only V and R show. After each answer the right option turns green, the praise has a reason, and the board moves on. |
| Flow | ✓ | Nothing is wiped. Earlier parts slide up behind the "Earlier boards · N" tab, which is the player's design. The figure stays pinned. Each new part starts under a heading: Read, Think, Solve (a) with "Check Sir's answer", Solve (b), Write in exam. At most 5 short lines sit under the figure. The longest gap is 2.8 s, and there is no freeze. |
| Picture | ✓ | Text is crisp at phone size. Nothing is cut off, and Sir's caption bar never covers a board line. No black, white or loading flash, no debug text, no Devanagari on screen. |
| Sound | ✓ | No clip is under 0.85. Every listed difference is the transcriber spelling an English word in Devanagari: reciprocal (s06_w2), fractions (s06_w1), rearrange (s08_w0, s08_w1), class (intro). All numbers and key terms match the script. There are no pause, loudness or speed warnings, and Sir speaks at 1.6 to 2.8 words per second. |
| Ending | ✓ | At 3:32 the board shows "You solved this yourself!" and the three points. The end card with the same points is up at 3:43 to 3:44. Sir's last line ends at 3:43.5, and the video stops 1.7 s later. |
| Length | ✓ | 3:45 is about 15 s under the 4–6 min guide for 3 marks, but inside the checklist's 3–8 min. Nothing rushes: an ask comes every 26 to 42 s, each with praise and a bridge, and no part drags. |

## Problems

None that need a fix.

## Notes (no fix now)

1. **1:01 · `frames/06_1-01_after-s03.jpg` · s03.** "but the current is different in each branch" (at 2.6) is still being drawn when Sir finishes "Par current har branch me alag-alag jaata hai". It is complete in frame 07 (1:07), before the ask. If the lesson is touched again, 2.4 would let the line finish with the sentence.
2. **1:36 to 1:43 · s05.** After "{1/R} = {1/4} + {1/6} + {1/12}" lands (on "1 by 4"), the board holds about 7 s while Sir finishes the values and says "Ab bas in teeno fractions ko add karna hai". This is well under the 12 s freeze limit and is the pattern already in KNOWN-ISSUES ("Board pauses during long subtitles"). It does not hurt here, because the ask follows at once.
3. **Repeated praise word.** Both the s04 praise (1:11) and the s07 praise (2:18) open with "Sahi pakda!". Round-3 content already listed this as optional.
4. **Wrong-answer clips.** s04_w1, s04_w2, s06_w1, s06_w2, s07_w0, s07_w2, s08_w0 and s08_w1 are not in the video, because the recording answers every ask right. All eight still passed the speech check at 0.92 to 1.00, so a student who taps a wrong option in the interactive lesson hears the script.
5. **Tab hidden on purpose.** From 2:13 to 2:37 the "Earlier boards" tab is hidden while the board is scrolled inside Part 3 under the pinned figure. This is the player's "stuck" state (`.frame.stuck .htab`), not a fault.
6. **Capture log.** `record.json` shows a longest frame interval of 17.3 s. That is the still question screen during the intro, which `videocheck.py` skips by design. It logs 19 gaps over 1 s in all. Those are moments when nothing on screen changes, and the video check found no frozen picture while Sir talks.

Fixes: none.

Video verdict: PASS
