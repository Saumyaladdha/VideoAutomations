# Video review · round 3 · c10-electricity-parallel-01

Video: `video/c10-electricity-parallel-01.mp4`, 5:52 (352.64 s), 780x1688, recorded 2026-12-15 16:54. That is after `lesson.json` (14:07), the last player change (`engine.js` 16:22) and `index.html` (16:31). So this is the current lesson, with the signature interactions and the figure-glide fix.
Video check: PASS · 0 errors · 2 warnings (the picture is still at 2:31–2:45 and 5:34–5:51). Speech check: 30 of 30 clips, median 0.99, lowest 0.921. `record.json`: finished, no warnings, 18 clips all played in full (`cut: false`), slip 52 ms or less, all 7 answers given.
Earlier video rounds: rounds 1 and 2 passed with no fixes, but they reviewed the older lesson. This is the first video review of the new version.

What I looked at:
- All seven sheets.
- Extra frames pulled from the MP4 with the bundled ffmpeg into the session scratchpad (`/private/tmp/claude-501/s/360924955875/scratchpad/vr3/`):
  - the two still stretches, every 2 s;
  - the last 2.6 s, every 0.2 s;
  - the circuit build (3:58.6–4:02.8), every 0.2 s, plus three full-size frames;
  - the order ask (4:54–4:59.6), every 0.25 s;
  - the sample-split line (5:15–5:20.4);
  - all seven board changes (0:46, 1:24, 2:04, 2:56, 3:30, 4:32, 5:20) at 8 fps, plus 2:04.15 frame by frame.

| Item | | Note |
|---|---|---|
| Opening | ✓ | 0:01 is the question screen: "Practice question · 3 marks", the full question and the hook card, all readable. Sir reads the intro until 0:17.7. The tap comes at 0:18.75, and Part 1 · Read starts at 0:19 with s01. |
| Sync | ✗ | At 16 of the 18 end-of-line frames, the board shows what Sir has just said. Two fail. (1) The exam "sample split" line is written in the last second of s10_ok, and it is complete for only about 0.3 s before the end board takes over (fix 1). (2) Sir sets the what-if challenge, but it is never written on the board (fix 2). The 1:01 lag on the s03 line is still there (note 1). |
| Asks | ✓ | Six asks: pick 1:07, tiles 1:48, two 2:26, mcq 3:14, circuit 3:58, order 4:53. Each prompt and all options are readable, and no card covers the thing being asked about. No answer shows before its ask: before s07 there is no "R = 2 Ω", and Aman's "R = 1/2 Ω" is the claim being judged; before s08 only "V = 6 V, R = 2 Ω" shows; before s09 the ammeter reads 0.27 A for the series start, not 3 A; the s10 sheet is empty and the card's lines are shuffled. Each right answer turns green, the praise gives a reason, and the board moves on. |
| Flow | ✗ | Nothing written vanishes, and each part starts under its heading. The round-6 figure glide works (see "Board changes"). Three flow problems: (1) the board stands still for 14 s during the s07 praise (fix 4); (2) the board stands still for 17 s while Sir gives the challenge (fix 2); (3) at 2:04.2 the figure jumps up about 60 px in one frame when the "Riya vs Aman" part starts (fix 6). The longest gap between voice lines is 4.6 s (the student ordering the exam lines). |
| Picture | ✓ | Text is crisp at phone size, including the stacked fractions, the student cards and the circuit labels. Nothing is cut off at rest. Lines cut by the pinned figure appear only while the board is moving. There are no black, white or loading flashes, no debug text and no Devanagari on screen. |
| Sound | ✗ | No clip is under 0.85. The spelling differences (class, fractions, reciprocal, rearrange, "dein" → "de") are the transcriber. Every "extra: barabar" is real speech. The voice reads the lesson's `dev` text exactly, and that text says "बराबर" for "=" in 12 sentences across 10 clips. "barabar" is on the banned list in lesson-rules §1 ("Not barabar · Say equal"). The video says it 10 times (fix 5). There are no pause, loudness or speed warnings. |
| Ending | ✗ | Sir's closing words show in the card. Points 1–3 are written as he says them (between 5:27 and 5:32), so point 3 is now spoken, and the XP chip does not move. But the challenge, which is the lesson's chosen ending, is only spoken. Its written form ("Try it: remove the 12 Ω. What current flows now?") appears in the card at 5:51.6, and the video ends at 5:52.6. It is on screen for about 1 s, which is too short to read or copy (fixes 2 and 3). The video does end on the end card, 1.5 s after Sir's last word. |
| Length | ✓ | 5:52 fits the 4–6 min guide for 3 marks (it was 3:45 before the signature interactions). An ask comes every 38–55 s. The build and the order taps are quick, and each is followed by a praise that walks through the result, so nothing rushes. |

## Signature interactions, as the video shows them

- **s07 "two" (2:04–2:57).** The part starts under "RIYA VS AMAN". "1/R = 1/2" is written on the words. Then the two cards appear: Riya "R = 4 + 6 + 12, R = 22 Ω"; Aman "1/R = 1/2, so R = 1/2 Ω". The card offers Riya / Aman / Neither, readable. On "Neither", the praise names both mistakes, and "R = 2 Ω (< 4 Ω ✓)" is written in green at 2:45, as Sir says "R = 2 ohm". The cards are shown at about 2:09, roughly 7 s before Sir reads out the two answers (note 3).
- **s09 circuit (3:31–4:32).** The live circuit appears at about 3:35: three resistors in a line, the ammeter next to the battery before any junction, reading I = 0.27 A. The student's taps rebuild it:
  - 4:01.4: 4 Ω side by side. It is still in series, at 0.27 A.
  - 4:02.2: 4 Ω ∥ 6 Ω, with 12 Ω in series: 0.42 A.
  - 4:02.6: all three side by side: 3 A.

  Every reading is right (6/22, 6/14.4, 6/2). The labels are clear of the boxes, and the round-4 player fixes hold. The praise then writes "side by side: R = 2 Ω, so I = 3 A" and "in a line: R = 22 Ω, so I ≈ 0.27 A" as Sir says them.
- **s10 order (4:32–5:20).** "marks for every step…" is written, then an empty 4-row sheet titled "Same order as we solved · units on answers". The card lists the four lines shuffled (neither in order nor reversed). The student taps them from 4:56.0 to 4:57.6, and each line is written into its row. The card then says "All 4 lines are in the copy". The taps come about 0.5 s apart, so for about 2 s two pens write at once (note 4).
- **What-if ending (5:20–5:52).** See Ending above, and fixes 2 and 3.

## Board changes (the round-6 glide fix)

- **0:46.9–0:47.25, s02 → s03.** The old board fades, and the figure glides from under the question card up to the top of Part 2, growing from its small size. There is no blink and no blank box.
- **1:24.6–1:25.1, s04 → s05.** The figure stays exactly in place while the old lines fade.
- **2:57.0–2:57.25, s07 → s08.** The figure glides down from the pinned top to its place under "SOLVE (B)". It is smooth.
- **3:31.25–3:31.6, s08 → s09, and 4:32.6–4:33.1, s09 → s10.** The old board, figure included, glides up behind "Earlier boards · N", and the new part starts empty under its heading.
- **5:20.4–5:20.9, s10 → end.** The sheet glides up behind "Earlier boards · 6" while "You solved this yourself!" is written.
- **2:04.2, inside Part 3 ("Riya vs Aman").** This is not a glide (fix 6).

## Problems

1. **5:19.5–5:20.7 · `frames/45_5-20_after-s10_ok.jpg` · s10_ok · [lesson].**
   - The problem: "sample split: ½ + 1 + ½ + 1 = 3 marks" is at `ok:3.62`. Its pen starts at about 5:19.5, finishes at 5:20.4, and the board glides to the end at 5:20.4–5:20.7. The line is complete for about 0.3 s. Before that, Sir gives the four marks one by one for about 15 s (5:02–5:18), with no change on the board. This is the only written mark split in the lesson, and in the video it cannot be read.
   - Fix: move it to `ok:1.05`, on "Formula likhne ka half mark", so it is written as Sir starts the split and stays about 18 s. Do not put it later than `ok:2.9`, which leaves about 3 s to read.
2. **5:34–5:52 · `frames/47_5-37_end-b.jpg`, `48_5-44_end-c.jpg`, `50_5-51_end-card.jpg` · end · [player].**
   - The problem: after point 3 is written (5:32), Sir spends 17 s on the challenge ("Agar 12 ohm wala resistor hata dein…", "Pehle socho, 3 ampere se zyada hoga ya kam…"). The board does not change, and there is a large empty area under the XP chip. The schema has no way to write the challenge: `end` offers only the title, the remember points, a static figure and the card line. The card line replaces Sir's words only after the clip ends (5:51.6). `record.js` stops 1.5 s after the closing line, so the written challenge is on screen for about 1 s.
   - Fix: let the end board write `end.card` as a board line, in the room kept under the points, at a new `end.card_at` (sentence + fraction, like `remember_at`). Also have `record.js` hold the finished end card about 3 s after the closing line, not 1.5 s. If only one change is possible, do the 3 s hold: it makes the challenge readable, but it leaves the 17 s still.
3. **5:38 · end · [lesson], after fix 2.**
   - Set `end.card_at` to about 5.1, on "Agar 12 ohm wala resistor hata dein".
   - Make the card line fit one board line (44 characters at most), e.g. "Remove the 12 Ω: more or less than 3 A?". The present "Try it: remove the 12 Ω. What current flows now?" has 48 characters.
   - Keep the answer (2.5 A) off the screen.
4. **2:31–2:45 · `frames/26_2-42_mid-s07_ok.jpg` · s07_ok · [lesson].**
   - The problem: during the praise the board stays exactly as it was at the ask for 14 s. Only the card bubble changes, while Sir explains "Riya ne series ki tarah… directly add kar diye, aur Aman 1 by R par hi ruk gaya". The two mistakes are the point of this ask, but neither card is marked. lesson-rules §2 says "Write what Sir says", and KNOWN-ISSUES says "time an item into long sentences".
   - Fix: write two short red lines on the words, under the cards:
     - "Riya: added like series ✗" at about `ok:1.15`;
     - "Aman: stopped at 1/R, no flip ✗" at about `ok:1.7`.
   - Keep "R = 2 Ω (< 4 Ω ✓)" at `ok:2.78`. There is room: frame 27 shows the lower half of the board empty.
5. **Whole video · s04_ok, s07, s07_ok, s09_ok, s10_ok, end (and s07_w1, s08_w0, s08_w1, s10_w2, which are not in the video) · [lesson].**
   - The problem: the `dev` text that the voice reads says "बराबर" for "=" in 12 sentences. The voice says "R barabar 22 ohm", "1 by R barabar 1 by 2", "I barabar V by R" and so on, 10 times in the video. lesson-rules §1 lists "barabar" as a word the reviewer flagged ("Say: equal"). The content reviews could not see it, because `script.md` shows `hi`, where it is "=".
   - Fix: in those 12 `dev` sentences, replace "बराबर" with "इक्वल्स" ("equals"). Change no other words. The 10 clips then record again with the next voice run (about 10 requests).
6. **2:04.20 → 2:04.23 · between `frames/21_2-03_after-s06_ok.jpg` and `22_2-15_mid-s07.jpg` · s07 heading "Riya vs Aman" · [player].**
   - The problem: when the heading moves the board on inside Part 3, the board goes into its "stuck" state. In one frame, the "3 SOLVE (A) · 1/R" heading and the "Earlier boards · 2" tab vanish, and the pinned figure jumps about 60 px up. Only after that do the older lines slide up under it (until about 2:04.5). The check rules say "nothing jumps". It is brief, but on a phone you can see it.
   - Fix: glide the figure (and fade the tab) into the stuck position over the same ~0.3 s as the lines. Or add it to KNOWN-ISSUES.

## Notes (no fix now)

1. **1:01 · `frames/09_1-01_after-s03.jpg` · s03.** The note from rounds 1 and 2 is still true: "but the current is different in each branch" is still being written as Sir ends the sentence, and it is complete at 1:07, before the ask. Moving it from 2.6 to 2.4 would fix it if the lesson is reopened for fixes 1–5.
2. **Subtitles ahead of the voice.** The card bubble shows "…flip karo, R = 2 ohm" from about 2:40, while "R = 2 Ω" is written at 2:45, and it shows "Sab milakar…" from 5:16.8. This is the known `syncCap` lead in KNOWN-ISSUES, not a lesson fault.
3. **2:09 · s07.** The two student cards are written at 1.2, on "Riya aur Aman ne bhi solve kiya". That is about 7 s before Sir reads their answers (2:16–2:21). It reads naturally ("here are their copies"), and it gives nothing away. 1.85 (on "dono ke answers alag aaye") would be closer.
4. **4:56.5–4:58.4 · s10 order · [record], cosmetic.** The recorder taps a line about every 0.5 s, and each line takes about 1 s to write, so two pens write at the same time. A pause of about 1 s between taps in `record.js` would look calmer. It does not affect the interactive lesson.
5. **1:24.6 · s04_ok → s05 · cosmetic.** After the card slides away, the last praise chunk shows again in the caption bar for about 0.25 s, before "Ab part (a)…". It is the same family as the round-2 note 2.
6. **KNOWN-ISSUES can be updated.** The item "c10 end: point 3 … Sir's end line does not say it" is solved: Sir now says "Aur current ke liye I = V by R, unit ke saath", and point 3 is written on those words at about 5:32.
7. **Earlier fixes, seen in the video.** All of these held:
   - the ammeter is placed before the junction;
   - the order card is shuffled and says "All 4 lines are in the copy";
   - no line is half cut while the board is at rest;
   - the s08 prompt is "So the total current is…";
   - the exam lines are labelled (a)/(b);
   - "R = 2 Ω (< 4 Ω ✓)" is one line;
   - the sheet title carries the order rule;
   - the figure glides between boards.
8. **Wrong-answer and hint clips.** s04_w1, s04_w2, s06_w1, s06_w2, s07_w0, s07_w1, s08_w0, s08_w1, s10_w1–w3 and s09_hint are not in the video, because every ask is answered right. All of them passed the speech check (0.92–1.00). Fix 5 still applies to s07_w1, s08_w0, s08_w1 and s10_w2.
9. **s04 pace.** `status.json` says "speed far off: s04" (6.3 s for 9 words). The clip has not changed since rounds 1 and 2, videocheck does not flag it, and the ask reads naturally in the video.

Fixes:
1. [lesson] 5:19.5 · s10_ok: move the "sample split" line from `ok:3.62` to `ok:1.05`. It is now on screen complete for only about 0.3 s.
2. [player] 5:34–5:52 · end: write `end.card` on the end board at a new `end.card_at`, and have `record.js` hold the finished end card about 3 s. The challenge is now visible for about 1 s, after 17 s of a still board.
3. [lesson] 5:38 · end: after fix 2, set `end.card_at` ≈ 5.1 and make the card line one board line (≤ 44 characters), e.g. "Remove the 12 Ω: more or less than 3 A?".
4. [lesson] 2:31–2:45 · s07_ok: write "Riya: added like series ✗" (≈ `ok:1.15`) and "Aman: stopped at 1/R, no flip ✗" (≈ `ok:1.7`) in red, so the 14 s still board follows Sir.
5. [lesson] whole video: in the 12 `dev` sentences that say "बराबर" for "=", replace it with "इक्वल्स" (lesson-rules §1). Then voice records the 10 changed clips: s04_ok, s07, s07_w1, s07_ok, s08_w0, s08_w1, s09_ok, s10_w2, s10_ok and end.
6. [player] 2:04.2 · s07 heading: the pinned figure jumps about 60 px in one frame when the board goes "stuck". Glide it, or add it to KNOWN-ISSUES.

Video verdict: FIX
