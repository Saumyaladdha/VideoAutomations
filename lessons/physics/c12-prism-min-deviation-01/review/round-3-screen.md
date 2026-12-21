## Screen review, round 3

Reviewer: `screen-reviewer`, a fresh agent that did not build this lesson. This is the first screen review of the current build: `index.html` 17:38, tests 17:40–17:43, after the voice.

### What I looked at

- **Contact sheets:** I opened every one: `test/390x844/sheet0–2`, `test/360x640-wrong/sheet0–3` and `test/1280x720/sheet0–2`.
- **Single screenshots:** I opened them where a sheet was unclear: 360 `06_1-0-s03`, `35_3-0-s07`, `38_after-s07`, `39_3-0-s07-ok`, `01/02_0-0-s01`; 390 `28_after-s07`; 1280 `06_1-0-s03`, `30_3-0-s07-ok`.
- **Extra captures:** the tests skip some states, so I made my own in headless Chrome, written to the scratchpad only (no lesson file touched):
  - slider states i = 30°, 38° and 55° at 360×640 and 390×844;
  - the finished exam sheet and end board at 360×640, played at 1× speed.
- **`report.json`, all three runs:** finished, with no errors, overflow, hidden lines or size changes. Every ask was found and answered. The 360 run answered each ask wrongly first.

### Figure

- **Rays bend at the faces.** In every state the ray bends exactly where it meets a face, both times towards the base.
  - st0: the ray comes in level, so i = 30°.
  - goal state: the ray inside is level with the base.
  - st4: the ray leaves almost level.
  - This matches the numbers on the status lines and the slider labels.
- **Normals and δ arc (goal state).**
  - Both normals are dashed, square to their faces, and cross the face at the ray's entry and exit points.
  - The i and e arcs sit between the ray and its normal.
  - The δ arc sits where the dashed continuation of the incoming ray meets the dashed trace-back of the outgoing ray.
  - The green δ letter sits inside that angle.
  - The dotted ∥ line and "inside ray ∥ base" sit under the ray inside the glass.
- **No labels on lines.** "A = 60°", "i = 45°", "e = 45°", "δ" and "inside ray ∥ base" each clear the nearest line by a few px at every size. The closest is δ in the goal state, about 4 CSS px below the dashed incoming line: clear, but snug.
- **Label size at 360 px.**
  - At 360×640 the player limits the figure by height: it shows about 268 px wide, against 343 px at 390. So the 15-unit labels come out at about 10 CSS px, against 13 px at 390 and 14 px on desktop.
  - In the captures they are small but readable: `38_after-s07`, `39_3-0-s07-ok`, and my 360 slider shots.
  - Nothing is lost if a student misses one. Each label repeats something written larger elsewhere:
    - A = 60°: the Given block;
    - i and e: the slider label in the card;
    - δ: the status line;
    - "∥ base": the green board line.
  - **Not blocking.** Optional polish 2 below gains about 15%.

### Every slider state (s07)

| State | Figure | Status line | Card label |
|---|---|---|---|
| i = 30° | ray level in, bends down twice; δ wedge right of the exit | deviation δ = 33.6° | i = 30° · e = 63.6° |
| i = 38° | ✓ | δ = 30.6° | i = 38° · e = 52.6° |
| i = 45° (goal) | ray inside level with the base; normals, i/e and ∥ appear only now | smallest δ = 30.0°: our answer ✓ (green) | i = 45° · e = 45° |
| i = 55° | ✓ | δ = 31.1° | i = 55° · e = 36.1° |
| i = 65° (start) | ✓ | δ = 34.1° | i = 65° · e = 29.1° |

- The slider starts at 65°, the state s07 had just swapped in, so nothing jumps when the card opens.
- The card never covers the figure or the status line at any size.

### Answers visible before their ask

None. Each ask in turn:

- **s04 catch.** "deviation" is only in the question text, which a catch needs.
  - The s02 ASKED box has scrolled away by then.
  - The "Answer: 45°" decoy is on the board during the ask, as intended (`10_ask-s04`, 390 `09_ask-s04`).
- **s05 mcq.** Only "here i = e: minimum deviation case" and "δ = bend at entry + bend at exit" are on the board. "δ = i + e − A" is written only after the right tap (360 `19–24`).
- **s06 tiles.** The board shows "δ = i + e − A" and "i = e = 45°, A = 60°". The substitution and "δ = 30°" appear only after 30° is tapped. After the wrong 90° tap the board does not change (360 `29_after-s06`). **Round-2 fix 1 is visible on screen.**
- **s07 slider.** The normals, i/e labels and ∥ appear only on the answer (`nrm lbi lbe lbpar` on "ans"). Before that, the status shows only the current state's δ.

### Crowding, cut-offs, overlaps, Devanagari

- **Crowding.** No screen is crowded.
  - Solve restarts with the question card (s04).
  - "Now find the deviation" starts a light page for s05–s06, with at most 6 short lines.
  - Check and Write in exam each start under their own heading.
- **Nothing is cut off.**
  - Every mcq option and tile fits one line at 360, with no wrap.
  - Exam row 3, "δ = i + e − A = 45° + 45° − 60° = 30°", fits on one line at 360, with its "✓ 1".
- **Exam row 3 in the 3× runs.** The row looks unfinished in the test sheets (`41_4-0-s08`, 390 `31_4-0-s08`). That is only the 3× test speed: the clip runs 3× faster, but the pen does not.
  - At 1× the row starts at 17.0 s of the 20.4 s clip and is fully written by 18.7 s.
  - My 1× capture shows it complete before the end board.
- **Devanagari.** None on screen anywhere; subtitles are roman Hinglish.
- **Content changes from rounds 1–2.** The new s04 lines and praise, the new s08 lines, and the end title "You spotted the one word!" all show correctly.

### Jumps between screens

- **No real jumps.**
  - The board only grows and glides.
  - s07 starts with the figure as s03 left it (st0 with its δ marking), so it does not jump.
  - The 30° → 65° change is a state swap on Sir's words.
- **Frames caught mid-glide.** These are not defects:
  - 390 `23_3-0-s07` and 360 `33_3-0-s07`: the "Earlier boards" pill briefly over the old heading;
  - 390 `12_2-1-s05` and `18_2-2-s06`: the praise card sliding away.
- **One small layout shift (optional polish 1).** At 360×640 the question card reflows in s01 at 3.4 (`01_0-0-s01` → `02_0-0-s01`), when the red circle is drawn round "3/4 of the angle of the prism".
  - The player makes a circled phrase unbreakable (`.rc` nowrap), so the whole phrase drops to the next line.
  - The card grows by one line and the prism below slides down about 20 px.
  - At 390 the text reflows without growing, leaving a short line, "each of these angles is".
  - This is cosmetic, not broken.
- **CHECK heading at 360.** On 360 `39_3-0-s07-ok`, after the two green lines, the board scrolls about 30 px. The "4 CHECK" heading is half under the top edge, while the figure and every line stay fully visible. This is acceptable.

### Optional polish (not blocking; the writer may do these if another round happens)

1. **s01, 360 `02_0-0-s01`: the reflow when the circle is drawn.** In the s01 board item `{"at": 3.4, "type": "mark", "target": "34", "style": "circle"}`, change `"circle"` to `"underline"` (or `"highlight"`). Those styles do not make the phrase unbreakable: the long "ie" highlight and the "eq" underline did not reflow. The segment and the catch options stay as they are.
2. **`figures.prism`: labels at 360×640, 360 `38_after-s07`.**
   - In `fig_prism.py`, change the viewBox from `0 0 400 236` to `0 12 400 206`.
   - The drawing spans y 22–209.1, so this only trims empty space: 10 units are left above the apex and 8.9 below the base.
   - At 360×640 the figure is limited by height, so it grows about 15% and the labels go from about 10 to about 11.5 px. Nothing moves at 390 or on desktop, apart from a little less empty space.
   - Regenerate the figure, then re-run the figure check.

### Notes for the orchestrator (shared player, not this lesson)

- The end card says "QUESTION COMPLETE · You solved this yourself." under the board title "You spotted the one word!". The card text is hard-coded in `app.js` line 106.
- In a catch ask, a wrong tap strikes the tapped words through in red, and the strike stays after the right answer. Here, the given condition "the angle of incidence is equal to the angle of emergence" stays crossed out on the question card (360 `11–16`). A student who scrolls back may read it as "wrong".
- `test.js` at 3× catches the last exam row half-written, because the pen speed does not scale with RATE. The end of every lesson's sheet looks unfinished in the tests even when it is fine at 1×.

Screen verdict: PASS
