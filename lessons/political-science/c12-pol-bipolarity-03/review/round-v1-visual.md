# Visual review, round v1: c12-pol-bipolarity-03

Reviewer: fresh visual reviewer (did not write the lesson).

## What I checked

- Rules: `pipeline/rules/visual-first.md`, `figure-guide.md`, `schema.md`, `subjects/political-science/guide.md` (Q6 layout).
- Lesson files: `question.json`, `lesson.json`, `script.md`, `review.md` (visual-rework notes), `make_lesson.py`, `fig_india_russia.py`, `validate.json`, `compare.json`.
- `validate.py c12-pol-bipolarity-03`: PASS, 0 errors, 0 warnings, 8 asks (mcq+bet, catch, pick, examine, mcq, mcq, sort, tiles), about 8.4 min of speech in all, 42 clips. The main path is about 336 s, inside the 330 to 500 s limit for 6 marks.
- Test sheets: all three folders (18:29:58 to 18:37) are newer than `index.html` (18:29:48), so no rerun was needed. 390x844 has 49 screens, 360x640 --wrong has 73, 1280x720 has 50. Every report shows 0 errors, overflow, hidden or size changes. I looked at every 390 sheet, 360 sheets 0/1/2/4, and 1280 sheets 1/3.
- Copy: I checked each clause of the model answer (opening line, the 3 heads and bodies, closing line) by script against the board text. All are present word for word, and the marks are 2 + 2 + 2 = 6 on the last line of each point.
- Facts:
  - Bhilai was built with Soviet aid before 1991.
  - More than 80 agreements under the 2001 Strategic Agreement.
  - The USSR broke into 15 states in December 1991.
  - The Central Asian republics are listed correctly.
  - Unipolar after 1991 and two blocs in the Cold War are both correct.
  - The `split` timeline puts Riya's fact before December 1991 and Aman's (2001) after it, which is right.
  - In `twoway`, oil, nuclear energy and the rocket go to India and the arms market goes to Russia, which is right.
- Give-aways:
  - `twoway` shows its labels only after the sort.
  - The "Talks, not force" bubble and the UN appear only after the examine.
  - In `worlds`, "Several powers" is teal, not the green used for answers, so it hints nothing.
  - The catch phrase is highlighted only after the tap.
  - Nothing above gives an answer away.

## visual-first.md, point by point

- **Opening:**
  - Sir no longer reads the question (s01 is two story lines with highlights). Good.
  - The first thing to see or do comes too late. For the first ~8 s after the intro (s01) the board shows only the question card. Riya's and Aman's rows appear at about 10 to 11 s, and the ask at about 13 s.
  - Riya and Aman are two text rows, not people. Rule 0b asks for the story's characters on the board from the first scene. (Fix 1)
- **Different from 01 and 02:** yes. This one opens with a one-tap challenge plus a bet; 01 opens on a picture, and 02 on a scene then `two`.
- **Every main idea has something to see:**
  - Each idea has one:
    - time limit: `split`
    - point 1: `worlds` (the multipolar world)
    - point 2: `gains`
    - point 3: `twoway`
  - Each figure is built part by part. Good.
  - The exception is s04 (the opening line), a plain "now write this line" scene with nothing to see, which 0b forbids. (Fix 2)
- **Hands busy:** 8 asks in ~336 s is one every ~42 s, slower than the 20 to 30 s target, but 8 is the cap for 6 marks. The worst stretch is s03's praise, all of s04 and s05's say: about 55 s with no tap. (Fix 2 shortens and fills it.)
- **Props in a row:** s07 `mcq` is followed by s08 `mcq`. The rework notes say "all different from the one before", but these two are not. (Fix 3)
- **Length and Hinglish:**
  - Length is within the limit.
  - The Hinglish is natural and storyteller-like ("Itne pakke the, to ek baar aur dekho", "aaj examiner tum ho").
  - A level-up (s10, a fourth reason earns 0 marks) and a memory line are present.

## Screens

- 390x844:
  - Clean overall.
  - In s06, the ask opens while Zoya's 4th line is still being written: `21_ask-s06` shows "Big powers decide for small o". (Fix 5)
- 360x640:
  - The same s06 problem (`30_ask-s06`: "Big powers decide for sma").
  - In s06 the pinned multipolar figure covers the "Zoya's answer" header and clips the top of row 1, "Several powers co-exist", during the ask. (Fix 6)
  - In s08 the pinned `gains` figure keeps an empty band for the chips. It pushes the "2. Strategic and political cooperation:" heading under the figure while the ask is open (`48_ask-s08` to `53`). (Fix 7)
- Colour clash:
  - The sort bins are "India benefits" in blue and "Russia benefits" in orange (the player's default bin colours).
  - All four figures draw India orange and Russia blue.
  - At the s09 sort, the student sees an orange India circle above a blue "India benefits" box. That clash invites wrong drops. (Fix 4)
- 1280x720: the phone column is centred, with nothing cut off or crowded.
- The end card covers the closing line at the end. This is the known player issue (KNOWN-ISSUES), not this lesson's.

## Fixes

1. **s01 (opening picture):**
   - Add a pinned scene-kit figure `riya_aman`: `scene.student` for Riya and for Aman, each holding a note card with "Soviet aid: Bhilai plant" or "More than 80 agreements".
   - Show it at s01 sentence 0.3, so the picture is there within 10 s of the intro.
   - Drop the two s02 text rows; the tick at s02 `ok` then lands on Aman's card.
   - Reuse the same two busts as the end markers of the `split` figure in s03, so the characters carry through.
2. **s04 (opening line, text-only, ~55 s without a tap from s03 to s05):**
   - Draw a small copy skeleton as Sir starts: four boxes "Opening line" · "3 headed points (2 marks each)" · "Closing line".
   - Glow the "Opening line" box while the opening line is written.
   - Cut s04 `say[0]` ("To time limit clear hai, ab copy shuru karte hain.") into s03's last praise sentence. This shortens the silent stretch by about 5 s without adding minutes.
3. **s07 (two mcq in a row):**
   - Change s07's ask from `mcq` to `two`: Aman heads his fact "Strategic and political cooperation" and Zoya heads it "Cooperation in defence, energy and science". Who is right?
   - Keep the current nudges as each side's feedback (Zoya's heading "belongs to the third reason, about arms and oil").
   - s08 stays `mcq`.
   - Rerun `compare.py`: `two` in lesson 02 is at a different position, so the kind order still differs.
4. **s09 + `fig_india_russia.py` (colour clash with the sort bins):**
   - Recolour India to blue (s1/f1/t1) and Russia to orange (s2/f2/t2) in `split`, `gains` and `twoway`, so they match the "India benefits" (blue) and "Russia benefits" (orange) bins.
   - In `twoway`, the arrow into India then becomes blue and the arrow into Russia orange.
5. **s06 (Zoya's lines still writing when the ask opens):** move the `examine` board item from `at` 1.35 to 1.0 (sentence 1, "Zoya ne is vision par chaar lines likhi hain"). All four lines are then fully written before "Har line par tick ya cross" ends and the ask opens, at 390 and at 360.
6. **s06 (360x640: the pinned figure hides Zoya's header and row 1):**
   - Make the `big` state of the `worlds` figure shorter, with a viewBox height of about 70% of the current one and the "Collective security" label moved beside the ring, not above it.
   - Alternatively, unpin it for s06 only.
   - Recheck `30_ask-s06` at 360: "Zoya's answer" and all four rows must be fully visible.
7. **s08 (360x640: point 2 heading under the pinned `gains` figure):** in `fig_india_russia.py`, put the five gain chips (Kashmir, Energy, Terrorism info, Central Asia, China balance) in one or two rows tight under the India–Russia line, and drop the empty reserved band. At 360 during the s08 ask, "2. Strategic and political cooperation:" must show below the figure.

After the fixes, run validate, compare, build and the three `test.js` runs, then check the 360 sheets for s06 and s08 by eye.

Visual verdict: FIX
