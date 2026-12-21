# Video review · round 2 · c10-electricity-parallel-01

Video: `video/c10-electricity-parallel-01.mp4`, 3:45 (225.68 s), 780x1688, recorded 2026-12-15 11:19. That is after the end-screen player change (`app.js`, `runtime.js`, `player.css` 11:05), `lesson.json` (11:05) and `index.html` (11:06, which contains `end.remember_at`), so this is the current lesson.
Video check: PASS · 0 errors · 0 warnings. Speech check: 23 of 23 clips, median 1.00, lowest 0.921. `record.json`: finished, no warnings, every clip played in full (`cut: false`).
Earlier video rounds: round 1 PASS with no fixes. After it, the end screen changed (review.md, "Changes made (video round 1)"); this round checks that change on the new recording.

Looked at: all five sheets and the single frames 06 and 35. The sheets have no frame inside the end line, so I also pulled 40 extra frames from the MP4 between 3:32.0 and 3:45.4 (every 0.1 s across the board change and the card change, and every 0.5 s in between), with the bundled ffmpeg into the scratchpad. No lesson file was touched.

| Item | | Note |
|---|---|---|
| Opening | ✓ | 0:01 is the question screen: "Practice question · 3 marks", the full question, and the hook card ("One forgotten step in part (a)…"), all readable. Sir reads the intro over it until 0:17. The tap comes at 0:18, and Part 1 · Read starts at 0:19 with s01 at once. |
| Sync | ✓ | At all 15 end-of-line frames the board shows what Sir has just said and nothing he has not reached yet. The one small lag from round 1 is still there: at 1:01, "but the current is different in each branch" is still being written as Sir ends s03. It is complete at 1:07, before the ask (note 1). In the end line each point comes as Sir reaches it (see Ending). |
| Asks | ✓ | There are 4 asks: pick at 1:07, tiles at 1:48, mcq at 2:15, mcq at 2:56. Each prompt and all its options are readable, and the card never covers the figure or the line being asked about. No answer shows before its ask. Before s04 the branch arrows are equal and there is no 1.5 A. Before s06 there is no sum. Before s07 only "R = 1/2 Ω" shows, which is the claim being checked. Before s08 only "V = 6 V, R = 2 Ω" shows. After each answer the right option turns green, the praise has a reason, and the board moves on. |
| Flow | ✓ | Nothing is wiped. Earlier parts glide up behind the "Earlier boards · N" tab, and the figure stays pinned. Each part starts under a heading: Read, Think, Solve (a) with "Check Sir's answer", Solve (b), Write in exam. The end board follows the same rule: it is written under the exam sheet, and the sheet glides up behind "Earlier boards · 5" (3:32.8 to 3:33.2, an eased glide, no jump). The longest gap is 2.8 s, and there is no freeze. |
| Picture | ✓ | Text is crisp at phone size, including the stacked fractions in the remember points. Nothing is cut off, and the caption bar never covers a board line. There is no black, white or loading flash, no debug text and no Devanagari on screen. |
| Sound | ✓ | No clip is under 0.85. Every listed difference is the transcriber spelling an English word in Devanagari: reciprocal (s06_w2), fractions (s06_w1), rearrange (s08_w0 and s08_w1), class (intro). The end clip scores 1.00. No spoken text changed since round 1 (0 clips re-voiced), and there are no pause, loudness or speed warnings. |
| Ending | ✓ | Each point appears as Sir reaches it, nothing jumps, his words are readable in the card, and the card is complete at the last frame. Timings are below. |
| Length | ✓ | 3:45 is about 15 s under the 4–6 min guide for 3 marks, but inside the checklist's 3–8 min. An ask comes every 26 to 42 s, each with praise and a bridge. No part drags or rushes. |

## The ending, frame by frame

Times are video times. The end clip starts at 3:32.7 and ends at 3:44.1 (`record.json`: start 212.74 s, 11.35 s long).

| Time | Board | Card (Sir's words) |
|---|---|---|
| 3:32.5 | The exam sheet, all four rows. Sir's s09 caption is in the bar. | — |
| 3:32.7 | Unchanged. The caption bar fades as the card slides up (one crossfade frame, note 2). | The card rises. |
| 3:32.8–3:33.2 | "You" is written under the sheet note. The board glides up, and the exam sheet goes behind "Earlier boards · 5". | "Dekha? Ye question tumne khud solve kiya." |
| 3:33.2–3:34.0 | "You solved this yourself!" is written at the top. The "40 XP in this question" chip sits below an empty gap kept for the three points, and it does not move again. | Same. |
| ~3:36 | Title only. | "Bas yaad rakhna: parallel me reciprocal add hote hain," |
| 3:37.3–3:38.5 | Point 1 is written: "1. Parallel: 1/R = 1/R₁ + 1/R₂ + …". This is `remember_at` 2.12, which falls on "…parallel". | Same. |
| ~3:40.7 | Point 1 only. | "aur last me flip karna mat bhoolna." |
| 3:40.8–3:42.0 | Point 2 is written: "2. After adding, flip to get R" (green). This is 2.55, on "aur last me flip". | Same. |
| 3:43.3–3:44.2 | Point 3 is written: "3. I = V/R, with units". This is 2.85, as Sir says "mat bhoolna". It finishes about 0.1 s after the clip ends. | Same. Sir's ring goes off at the end of the clip. |
| 3:44.7 | All three points are written. | The bubble changes to "QUESTION COMPLETE · Keep these points in mind.". The bubble is the same size, so nothing moves. |
| 3:44.7–3:45.7 (last frame) | Same. | The card is complete: "Lesson complete", Sir's bubble, "Back to the question" and "Watch the lesson again". |

- **The round-1 change landed.**
  - Sir's closing words show in the card as he speaks, in two readable chunks, with no caption bar under the card.
  - The points come one by one.
  - Their room is kept: the XP chip stays at the same height from 3:33.2 to the end.
  - The card no longer repeats the points.
- **The video stops cleanly.** It ends 1.6 s after Sir's last word, on the finished end card, so it neither stops mid-sentence nor runs on.

## Problems

None that need a fix.

## Notes (no fix now)

1. **1:01 · `frames/09_1-01_after-s03.jpg` · s03.** This is round-1 note 1 again. "but the current is different in each branch" (at 2.6) is still being written as Sir ends "…alag-alag jaata hai". It is complete at 1:07, before the ask. If the lesson is touched again, 2.4 would let the line finish with the sentence.
2. **3:32.7 · end screen · [player], cosmetic.** For one frame (about 0.1 s), the fading caption bar and a faint copy of the XP chip show mid-board while the card slides up. You cannot see it at speed, and it is not a jump.
3. **3:43.3 · end · point 3.** "I = V/R, with units" is not said in the end line. It is written over "mat bhoolna", as planned ("then the end"). Sir did say "unit ke saath" and "ampere me" in s09, so it is not new to the student. If the end line is ever voiced again, a short clause such as "aur current ampere me likhna" would give point 3 its own words.
4. **End card · [player], cosmetic.** The card no longer lists the points, but it keeps its old height. The lower third of the card, under "Watch the lesson again", is now empty. The bubble heading "QUESTION COMPLETE" also repeats the label "Lesson complete" just above it. This is for `/audit-pipeline`, not a fix.
5. **0:37 · `frames/06_0-37_mid-s02.jpg`.** The caption is caught mid-fade as it changes chunk. This is the subtitle swap animation, not a fault.
6. **Repeated praise word.** Both the s04 and the s07 praise open with "Sahi pakda!". This is unchanged from round 1 and optional.
7. **Wrong-answer clips.** The eight wrong-answer clips are not in the video, because every ask is answered right. All of them passed the speech check (0.92 to 1.00).
8. **Capture log.** The longest frame interval is 17.3 s. That is the still question screen during the intro, which `videocheck.py` skips by design. There are 22 gaps over 1 s (19 in round 1). They are moments when nothing on screen changes, and the video check found no frozen picture while Sir talks.

Fixes: none.

Video verdict: PASS
