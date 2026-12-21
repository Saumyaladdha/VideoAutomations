# Video review · round 3 · c12-prism-min-deviation-01

- Video: `video/c12-prism-min-deviation-01.mp4`, 4:50.9, 780×1688 (390×844 at 2×). Recorded 2026-12-15 16:47, after the last player change (`engine.js` 16:22) and the build (`index.html` 16:26).
- Video check: PASS, 0 errors, 0 warnings (`video/videocheck.md`). Speech check: 23 of 23 clips, median similarity 1.00.
- Step 9 status: `Verdict: PASS` (round 6 check).
- This is a new recording of a changed lesson. It has a common-mistake hook, a s04 sort, a s05 mcq with a bet, and a s07 aim on a live prism with a δ graph. Rounds 1–2 reviewed the older version.
- What I looked at:
  - all 5 sheets (38 frames), plus single frames 01, 28 and 31;
  - `video/videocheck.json` (timeline, every transcript) and `video/<id>.record.json` (clip starts, answers);
  - my own frames from the video:
    - the s02 → s03 board change at 15 fps (0:47.9–0:50.3);
    - the sort (1:38.7–1:47.1);
    - the mcq and bet at 10 fps (2:26.6–2:30.6);
    - the whole aim at 2 fps (3:35.8–3:47.8);
    - the aim praise (3:45.9–4:05.9);
    - the board changes at 1:17, 2:00, 3:07, 4:06 and 4:26;
  - the sound track: silences over 1.2 s, the pauses inside s07, and the loudness and pace of each clip;
  - `freezedetect` over the whole video;
  - `pipeline/player/asks.js` (`ASKX.bet`) and `pipeline/scripts/record.js` (`plan()`), to explain the bet timing.

## Earlier fixes

| Earlier item | Now |
|---|---|
| Round 1: end card still for 21 s with no subtitle | ✓ Still fixed. Sir's words change in the card, and the three points are written one by one as he reaches them (4:26–4:48). |
| Round 2, follow-up 1 [player]: subtitles lead the voice by 1–2.5 s | Logged in `KNOWN-ISSUES.md`, not changed. Not blocking. |
| Round 2, follow-up 2 [lesson]: the "inside ray ∥ base" label came 10 s early | No longer applies. s07 now uses the live prism, which has no ∥ label. The green line "then the ray inside is parallel to the base" is written at 4:02, as Sir says "andar wali ray base ke parallel chalti hai". The `KNOWN-ISSUES.md` line "c12 s07: the figure label…" can be removed. |
| Round 6 [player]: the figure carry between boards | ✓ Landed. At s02 → s03 (0:48.6–0:49.1) the prism is on screen in every frame. It glides down into place under "2 SEE IT" while the "IN SYMBOLS" lines fade behind it. There is no blink, no faint copy and no blank box. |

## Table

| Item | | Note |
|---|---|---|
| Opening | ✓ | At 0:01 the question screen is readable, and the hook says "Most students write 45° here and lose the marks. Can you see why?". The intro runs 0:00–0:16.7, "Solve with Sir" is tapped at 0:17.8, and Part 1 · Equilateral prism is on screen at 0:18.2. |
| Sync | ✓ | At every end-of-line frame (3, 6, 7, 9, 11, 15, 17, 20, 22, 25, 27, 31, 33, 37), the board shows what Sir has just said and nothing he has not reached. The s07 praise lines come on his words: "smallest δ = 30° when i = e = 45° ✓" at about 3:57, during "tab sabse kam, 30 degree", and the ∥ line at 4:02. |
| Asks | ✗ | Sort, mcq, tiles and aim are each readable, nothing covers them, and no answer shows before its ask. The aim plays exactly as intended (see below). **But the bet is a 0.7 s flash.** "How sure are you?" and its three buttons show only from 2:29.0 to 2:29.6. After the answer they vanish, and the label goes back to "Choose an answer". The only trace of the bet is a small "+20" by the XP chip. This does not block (problem 1). |
| Flow | ✓ | Nothing written vanishes, and finished parts fold into "Earlier boards · N". Every board change glides: 0:48.6, 1:17.5, 2:00, 3:07.1, 4:05.8 and 4:26.7. The only silences over 1.4 s are answer time: mcq 3.8 s, tiles 3.6 s, sort 8.5 s and aim 10.6 s. In each one, the student's finger is visibly working. Inside the lesson, the longest still pictures are 6.6 s (s05_ok, 2:30.0–2:36.6) and 6.2 s (s07_ok, 3:46.1–3:52.4). Both are within the 7 s already in KNOWN-ISSUES. |
| Picture | ✓ | Text is crisp at phone size, and the live prism's "60°" stays whole at 4:05 (frame 31). Nothing is cut off or hidden under the subtitles. There are no flashes, no debug text and no Devanagari. The ray running off the right edge at i = 30° is a ray, not cut-off text. |
| Sound | ✓ | 23 of 23 clips are checked. Of the 14 clips played in this video, the lowest scores are s02 (0.93) and s04 (0.949), and both differences are only "3/4" written for "three-fourth". Every other difference is the transcriber's spelling (hain/hai, hon/ho, yahan/yaha, kat-te/katte). Each clip's mean loudness is between −26.6 and −27.5 dB. Pace is 1.5–2.4 words/s; s05_ok is the slowest, a formula line already listed. No pause inside a line is longer than 1.2 s. s07_hint (0.903) is not played in this video; see Notes. |
| Ending | ✓ | The end card glides in at 4:26.7, with "You didn't stop at 45°!". Points 1–3 are written as Sir reaches them, and his words show in the card. The last frame (4:50) is the complete end card, "Question complete · Keep these points in mind". The video stops about 2 s after his last word. |
| Length | ✓ | 4:50.9 for 2 marks (target 3–5 min), 19 s longer than round 2 because of the new asks. Intro 0:18, Equilateral prism 0:31, See it 0:29, Solve 1:50, Check 0:59, Three exam lines 0:20, End 0:24. Nothing drags. Only the bet rushes (problem 1). |

## The aim, as it plays (s07, 3:36–3:46; frames 28–30)

| Time | What the student does | What the screen shows |
|---|---|---|
| 3:36.3 | The card opens: "At which i is δ the smallest?" and "Drag the ray's tail both ways" | A teal grip ring is on the ray's tail. The readouts are i 30°, e 63.6° and δ 33.6°, and one blue dot is on the graph. |
| 3:38.0 | The finger dot lands on the ring | — |
| 3:38.3–3:43.3 | The student drags 31° → 59° | The ray swings with the finger, and one dot is added for each i. δ falls (33.0, 31.7, 30.8, 30.3), bottoms out at 30.0° for 43–47°, and rises again (30.2, 30.5, 31.1, 31.8, 32.1 at 59°). The graph shows the dip and the rise. The inside ray stays red and every dot stays blue. |
| 3:43.8–3:45.3 | The student drags back 56° → 47° | Still red and blue. |
| 3:45.8 | The student lets go at i = 45° | Only now does the inside ray turn green (horizontal), and the dots at the bottom of the U turn green. The readouts are 45°, 45.0° and 30.0°. XP goes from 40 to 50, and "Haan! Yahi! Dekha, dono taraf deviation increase hota hai…" starts at 3:45.9. |

- The finger dot drags the ray ✓. The U is clear, with both sides explored ✓. Green appears only on the final release ✓.
- I checked the readouts with n = √2: i = 39° gives e = 51.5° and δ = 30.5°, and i = 59° gives e = 33.1° and δ = 32.1°. Both match the screen.

## Problems

None of them blocks the lesson.

### 1. The bet ("How sure are you?") is on screen for only 0.7 s, and the choice is not shown afterwards. [record] + [player]; does not block.

- **Where:** 2:28.7–2:29.9, scene s05, between frames `18_2-28_ask-s05.jpg` and `19_2-30_answered-s05.jpg`. Neither sheet frame catches the bet row.
- **What happens, frame by frame:**

  | Time | On screen |
  |---|---|
  | 2:28.7 | The student taps δ = i + e − A. |
  | 2:29.0 | The label changes to "How sure are you?", and "Sure / Think so / Guessing" appear under the options. |
  | 2:29.4 | The finger is on "Sure". |
  | 2:29.7 | The bet row is gone, the option is green, "Bilkul!" shows, and the label reads "Choose an answer" again. |
  | 2:29.9 | A small "+20" shows by the XP chip (10 → 30 XP). |

- **Why it matters:**
  - Sir sets the bet up ("…aur tum kitne sure ho?"), and it is one of this lesson's signature interactions. In the video, a student sees three buttons flicker and cannot tell what was chosen or why 20 XP came.
  - Nothing is wrong or given away, so it is not a FIX rule.
- **Cause:**
  - `record.js` `plan()` makes every tap 300 ms of hover plus 420 ms after the click. So the bet is tapped about 0.7 s after it appears.
  - `asks.js` `ASKX.bet` sets `st.pick = null` and redraws on the right answer. That removes the bet row and resets the label.
- **Fix:**
  - [record] In `plan()`, wait about 1.5 s before a tap whose target appeared because of the previous tap (the bet row), so "How sure are you?" can be read. One way is a `wait` field on that step in `ASKPLAN`.
  - [player] After the right answer, keep the chosen bet visible, for example the picked button highlighted, or a label such as "Sure · ×2 XP". The label should not go back to "Choose an answer".
  - Both are shared changes and help every lesson with a bet. If they are not made now, add them to `pipeline/KNOWN-ISSUES.md`.

## Notes (nothing to fix now)

- **s07_hint, speech check 0.903 (not played in this video):**
  - Both times, the transcriber wrote "teer" (arrow) for "tail": "teer ko dono taraf ghuma ke dekho… wahin teer chhod do".
  - In s07 the same transcriber heard "ray ki tail" correctly. So the voice may really say "teer" in the hint, or the transcriber may have guessed a likelier Hindi word.
  - The score is above 0.85, and the clip only plays in the interactive lesson (idle, or a release with one side unexplored).
  - Someone should listen to `audio/s07_hint.mp4` once. If it says "teer", re-voice it [voice]: `voice.py c12-prism-min-deviation-01 --only s07_hint --force`. The video does not need recording again for this.
- **Question screen still for 17.8 s (0:00–0:17.8):**
  - It is longer than round 2's 12.7 s because the intro is longer.
  - Sir asks the student to think first ("pehle khud socho"), and the hook on screen says the same thing, so a still question screen fits here.
  - The round-2 idea still stands [player]: show Sir's words in the hook card, as the end card does.
- **Sort chips reflow (1:43.6):**
  - When the last chip of the first row is placed, the pool drops to one row. The Given / To find boxes then jump up about one chip row at once, just under the finger.
  - The card's height does not change, and the test reports no size change.
  - Cosmetic [player]: keep the pool's height while sorting.
- **Small things already listed (round 5/6 polish), unchanged:**
  - the grip ring appears only when the aim card opens, so "Yahan ray ki tail pakad ke…" (3:14) points at nothing yet;
  - "Drag the ray's tail both ways" stays after the goal;
  - the readouts mix 45° with 45.0°;
  - the subtitles lead the voice (KNOWN-ISSUES).
- **Unchanged from round 2:**
  - "isi minimum / deviation position…" is split across two chunks in the end card;
  - "Lesson complete" and "Question complete" both show at the end;
  - the header title is shortened;
  - the "Now find the deviation" heading leaves a light screen at 2:13.
- **Timeline labels:** "Student finds the angle" (3:38) marks the start of the drag. The drag ends with the release at 3:45.8.

Video verdict: PASS

Follow-ups that do not block packaging:
1. [record] + [player] 2:28.7–2:29.9, s05 bet: the bet row shows for only 0.7 s and the choice disappears. In `record.js` `plan()`, wait about 1.5 s before tapping the bet. In `asks.js` `ASKX.bet`, keep the chosen bet (for example "Sure · ×2 XP") on the card after the right answer. Or add both to `pipeline/KNOWN-ISSUES.md`.
2. [voice] Optional, s07_hint (not in this video): the speech check heard "teer" for "tail" twice. Listen once, and re-voice only if it really says "teer".
3. [player] Optional, 1:43.6, s04 sort: keep the chip pool's height while sorting, so the boxes do not jump under the finger.
