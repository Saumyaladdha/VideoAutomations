# Video review · round 2 · c12-prism-min-deviation-01

- Video: `video/c12-prism-min-deviation-01.mp4`, 4:31.8, 780×1688 (390×844 at 2×), recorded again 2026-12-15 after the round-1 end-card fix.
- Video check: PASS, 0 errors, 0 warnings (`video/videocheck.md`). The round-1 warning about the still end card is gone.
- Step 9 status: `Verdict: PASS` (round 3). The voice was not re-recorded; only the player's end screen and the lesson's `remember` order and `end.remember_at` changed.
- What I looked at:
  - all 5 sheets (36 frames) and single frame 34;
  - the timings of every clip in `video/<id>.record.json`;
  - the speech check in `video/videocheck.json`.
- I also checked the ending more closely myself, from the video:
  - frames every 0.1 s from 4:06.5 to 4:31.8 (when each point is written, when the subtitle in the card changes, whether anything moves);
  - a 15 fps strip across the change from the exam sheet to the end screen;
  - the pauses in the end line, from the sound track.
  - To see whether the subtitle timing is the same elsewhere, I ran the same check on s03.

## Round-1 fix: did it land?

Yes, all three parts.

| Round-1 fix | Now |
|---|---|
| Show Sir's words while the end line plays | ✓ His closing words show in the card's bubble, one or two lines at a time, from 4:07.9 to 4:30.3. The lab line, which had nothing on screen in round 1, is now readable. |
| Write each point when he says it | ✓ The three points are written one by one, in the order he says them (the times are in Ending, below). |
| Show the points once | ✓ They are on the board only. The card has "Lesson complete", Sir's bubble, "Back to the question" and "Watch the lesson again". |

## Table

| Item | | Note |
|---|---|---|
| Opening | ✓ | The question screen at 0:01 is readable and shows the hook. The intro ends at 0:11.8, "Solve with Sir" is tapped at 0:12.8, and Part 1 · Read is on screen at 0:13. |
| Sync | ✓ | At every end-of-line frame the board shows what Sir has just said, and nothing he has not reached. The end points come 0.7–0.9 s before his words, in the pause just before them. The subtitles run 1–2.5 s ahead of the voice all through the video; see follow-up 1. |
| Asks | ✓ | Catch (1:37), mcq (2:22), tiles (2:49) and slider (3:29): the prompt and every option are readable, and nothing covers what is asked. Each answer is marked green, the praise gives a reason, and the board moves on. No answer is on screen before its ask. |
| Flow | ✓ | Nothing written vanishes, and earlier parts fold into "Earlier boards · N". The longest silence is 2.8 s. The longest still picture inside the lesson is 6.1 s (s04_ok, 1:49–1:55), within the 7 s already in KNOWN-ISSUES. The end card is no longer still: something changes on it every 3–5 s. |
| Picture | ✓ | Text is crisp. Nothing is cut off. No flashes, no debug text, no Devanagari. The change to the end screen (4:07.6–4:08.2) is a smooth glide with no flash. |
| Sound | ✓ | 21 of 21 clips are checked, the lowest at 0.943 (s02), and `end` scores 0.996. Every difference is the transcriber's spelling: "3/4" for "three-fourth", hain/hai, yahan/yaha, hon/ho, kahin/kahi, haan/ha. No pause or loudness warnings: mean −27.1 dB, peak −6.5 dB. |
| Ending | ✓ | Each point is written as Sir reaches it, nothing jumps, his words are readable in the card, and the end card is complete at the last frame (4:31.8). Details below. |
| Length | ✓ | 4:31.8 for 2 marks (target 3–5 min). The end part is now 24 s of steady writing and subtitles, not 21 s of still picture. |

## Ending, as it plays (clip `end`, 4:07.7–4:30.3; frames 33–36)

The sound track shows when Sir speaks, so I could line his phrases up with the screen.

| Sir says (from the sound track) | On the board | In the card |
|---|---|---|
| — | 4:07.6–4:08.2: the exam sheet glides up into "Earlier boards · 5"; the card slides in | 4:07.9: "To bas itna tha." |
| "To bas itna tha." 4:08.0–4:09.3 | 4:08.1–4:08.7: "You spotted the one word!" is written | 4:08.4: changes to "45 degree par mat rukna, question ne deviation poocha tha." |
| "45 degree par mat rukna, question ne deviation poocha tha." 4:10.2–4:14.1 | 4:09.4–4:10.8: "1. Answer what is asked: δ, not i" | 4:13.4: changes to "Aur yaad rakhna: i aur e equal hon to minimum deviation," |
| "Aur yaad rakhna, i aur e equal hon, to minimum deviation," 4:14.8–4:19.4 | 4:15.3–4:16.6: "2. i = e ⇒ minimum deviation" (green), just as he starts "i aur e equal hon" (4:16.2) | 4:18.3: changes to "aur delta equal to i plus e minus A." |
| "aur delta, equal to i plus e minus A." 4:19.9–4:23.4 | 4:19.2–4:20.1: "3. δ = i + e − A" | 4:21.5: changes to "Lab me bhi prism ka refractive index isi minimum" |
| "Lab me bhi prism ka refractive index, isi minimum deviation position par measure karte hain." 4:24.1–4:29.7 | no change (all 3 points are written) | 4:25.7: changes to "deviation position par measure karte hain." |
| (silence) 4:29.7–4:31.8 | no change | 4:30.3: "Question complete · Keep these points in mind." |

- **Each point as Sir reaches it:** ✓. Each point is written in the short pause just before he says it (0.7–0.9 s early). The board is never a whole phrase ahead, and the points come in the same order as his words.
- **Nothing jumps:** ✓. The "40 XP in this question" chip and the card stay exactly where they are from 4:08.2 to the last frame; the points are written into room that was kept for them. The only movement is the glide into the end screen, which is smooth (15 fps strip, 4:07.6–4:08.2).
- **Readable in the card:** ✓. The text is dark on light teal, one or two lines, about 14 px at 390 px wide. Each chunk stays for 3.2–5 s, except "To bas itna tha.", which shows for only about 0.5 s. It is filler, so nothing is lost. The chunks lead his voice by 1.4–2.6 s (see follow-up 1).
- **Complete at the last frame:** ✓. Frame 36, `check/frames/36_4-31_end-card.jpg`, shows:
  - on the board: "You spotted the one word!", points 1–3 and the XP chip;
  - in the card: "Lesson complete", "Question complete · Keep these points in mind.", "Back to the question" and "Watch the lesson again".

  The video stops 2.1 s after Sir's last word, not mid-sentence and not long after.

## Problems

None of them blocks the lesson.

### 1. The subtitles run 1–2.5 s ahead of Sir's voice, in every scene. Shared player; does not block.

- **Where:** the whole video. I measured it in two places:
  - clip `s03` (0:46.9–1:15);
  - clip `end` (4:07.9–4:30.3; frames `34_4-18_mid-end.jpg` and `35_4-30_after-end.jpg`).
- **What is wrong:**
  - In s03:
    - "Ray prism me ghuste waqt bhi bend hoti hai," shows at 0:48.9, but Sir starts it at 0:50.5, while he is still saying "…matlab samjho";
    - "wahi angle of deviation hai." shows at 1:01.3, but he says it at 1:03.1.
  - In the end line:
    - "aur delta equal to i plus e minus A." shows at 4:18.3, while he is still saying "to minimum deviation". It is gone at 4:21.5, before he says "minus A";
    - "Lab me bhi prism ka refractive index…" shows 2.6 s before he says it.
  - The cause is in `pipeline/player/engine.js`, `syncCap`:
    - it adds a fixed lead of 4% of the clip (`+ 0.04`), which is 0.9 s on the 22.5 s end line and 1.1 s on s03;
    - it places each chunk by its share of the characters, which does not allow for the voice's pauses (the silence at the start of a clip, the pause after a short first sentence).
  - The board reveals use the same character timing without the lead, so they are only 0.7–0.9 s early. That is why the board looks right while the subtitle is a phrase ahead of it.
- **Does it hurt?** A little. A student with the sound on reads the next phrase while Sir is still finishing the last one, and a chunk can leave before he finishes it. Nothing is wrong or contradicted. The same thing happened in round 1; it is easier to see now that the end card has subtitles.
- **Fix [player]:**
  - lower the subtitle lead to about 0.2–0.3 s, a fixed time rather than 4% of the clip;
  - better: time the sentences from the voice itself. `voice.py` could store each clip's sentence start times, found from its pauses, beside `dur.json`, and both the subtitles and the board reveals could use them.
  - Or add this to `pipeline/KNOWN-ISSUES.md`.

## Notes (nothing to fix now)

- **Round-1 note, still open (optional) [lesson]:** at 3:31 (frame `29_3-32_answered-s07.jpg`, s07) the label "inside ray ∥ base" (`lbpar`) appears as soon as the slider is answered. Sir says it about 10 s later. It gives nothing away. If the lesson is opened again, show `lbpar` on `ok:2.4` with the board line.
- **Line break in the card:** the lab sentence is cut at a space, so "isi minimum" is in one chunk and "deviation position…" in the next. "minimum deviation", the key term, is split across two screens.
  - A comma after "refractive index" in `end.say[3].hi` would give a cleaner break: "Lab me bhi prism ka refractive index," / "isi minimum deviation position par measure karte hain."
  - Only if the lesson is opened again, and only if it does not trigger a re-voice.
- **Two "complete" headings at the end:** from 4:30.3, the card's label says "Lesson complete" and the bubble's heading says "Question complete". This is cosmetic, from the player's `scEnd`.
- **Opening:** the question screen is still for about 12.7 s while Sir reads the intro (0:00–0:13). It has no subtitle, but the hook line on screen carries the same idea, and the student is reading the question. It was accepted in round 1.
  - If the player changes again, the intro could show Sir's words in the hook card, as the end card now does [player].
- **`script.md` in the lesson folder is out of date:** its "Remember:" line still has the old order. `package.py` exports it again before copying, so the package will be right.
- **Unchanged from round 1:**
  - the "i = 30°: δ = 33.6°" status line during s03;
  - the "Now find the deviation" heading leaving a light screen at 2:08;
  - the 1.8–2.3 s think time before each answer;
  - the shortened header title.

Video verdict: PASS

Follow-ups that do not block packaging:
1. [player] Whole video; measured in s03 (0:48.9–1:04) and `end` (4:08–4:30): the subtitles lead Sir's voice by 1–2.5 s. Lower the fixed 4% lead in `syncCap`, or time sentences from the voice's pauses. Or add this to `pipeline/KNOWN-ISSUES.md`.
2. [lesson] Optional, 3:31, s07: show `lbpar` ("inside ray ∥ base") on `ok:2.4`, with the board line (carried over from round 1).
