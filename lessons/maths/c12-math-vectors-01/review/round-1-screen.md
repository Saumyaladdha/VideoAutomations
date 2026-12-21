# Screen review, round 1: c12-math-vectors-01

Reviewer: screen-reviewer (a fresh agent; it did not write the lesson). This is the first screen round, so there are no earlier screen fixes to check.

Runs checked:
- `test/360x640-wrong`: 3 sheets, 27 screens.
- `test/390x844`: 2 sheets, 20 screens.
- `test/1280x720`: 2 sheets, 21 screens.

All three `report.json` files say: finished, 0 errors, 0 overflow, 0 hidden, 0 size changes, and every ask was found. The 360 run taps a wrong answer first in s02 (examine) and in s04 (`nodiv`), then recovers.

Every sheet was opened. These single screens were also opened, with crops where needed:
- 360: 06, 11, 17, 18, 24, 25, 26;
- 390: 06, 18;
- 1280: 19.

## What works

- **Long vector fractions (the challenge in question.json) fit at 360.** The widest line, `= {(8î−2ĵ+10k̂)+(î+2ĵ−k̂)/3}`, fits on one row with room to spare (360 `17_1-1-s03`). Every cap and arrow in the numerators is drawn, including `2q⃗+1⋅p⃗`. The fraction bars are level, and no line collides with the next.
- **The question card fits at 360 without scrolling** (360 00–06). Sir's marks sit on the right words: the underlines on the two vectors, "internally" and "2:1", and the highlight on the asked phrase. It folds into "Earlier boards · 1" when the "Checkpoint R" section starts.
- **The figure.** The P–R–Q segment, the cut ticks, and the "2 parts / 1 part" braces are clean at every size. R sits at the second cut from P. No label sits on a line.
  - `1·p⃗` and `2q⃗` appear only after the examine. That makes it visible that the 2 sits on q⃗, as question.json asks.
  - The `3î + 3k̂` label over R appears only after the MCQ.
- **The examine card (s02).** Aman's three lines and their ✓/✗ boxes fit at 360 (`11_after-s02`). The card leaves the figure in view, so the student can check line 3 against "R is nearer Q". After a wrong tap the red-bordered box stays on line 3, so the student can see what to change.
- **No answer before its ask.**
  - "R is nearer Q: Q's vector takes the 2" waits for the examine to be done.
  - At the s04 ask, the board ends at the `/3` line: neither `9î+0ĵ+9k̂` nor `3î+3k̂` is on screen.
- **The options.** `9î+9k̂`, `3î+3k̂` and `3î−{4/3}ĵ+3k̂` each fit their tile at 360 without wrapping, and the small 4/3 is readable (360 `24`). In `18_1-2-ask` the tiles are cut by the bottom bar, but that is the card sliding in: they are whole in `19_ask-s04`.
- **Other checks.**
  - No Devanagari on screen.
  - The desktop run shows the same phone column, with nothing cut off.
  - The board never sits empty while Sir talks: the question card fills s01.

## Problems

### 1. The final "Hence" line (the second mark) is never seen whole on any screen (s04 and the end; all three sizes)
- **When it is written:** `ok:3.3` in s04, during the MCQ praise, while the answer card is still open.
- **390x844, `18_1-2-s04-ok.png`:** the card covers the second row of the line ("checkpoint R is 3î+3k̂"). Only the top half of the letters shows. `19_end.png` then jumps to the end board.
- **360x640:**
  - `24_1-2-s04-ok.png`: only "Hence, the position vector of the" has been written when the card is up.
  - `25_1-2-end.png`: the board has glided on. The whole `9î+0ĵ+9k̂ / 3`, `= 3î+3k̂`, `Hence …` block is out of sight under the pinned figure, and the end title "Check…" is being written.
  - So the student never sees the finished answer at rest.
- **1280x720, `19_1-2-end.png`:** the line's second row and its red ✓ mark sit under the "Lesson complete" card. Only a red fragment of the mark peeks out at the card's top-right edge.
- **Why it matters:** this line carries 1 of the 2 marks, and it is the answer of the whole question.
- **Fix [lesson]:**
  1. Take "Last line Hence se: checkpoint R ka position vector 3 i cap plus 3 k cap." out of the s04 `ok_say`.
  2. Take the `Hence` write and `show ans` out of the s04 board.
  3. Add a short scene `s05` "The last line" in the same `checkpoint` section, so the figure stays pinned. It has no ask:
     - say: that one sentence;
     - board: `{"at":0.3,"type":"write","color":"green","mark":"1","text":"Hence, the position vector of R is 3\\hat{i}+3\\hat{k}."}` (no `wrap`; see Problem 2), then `{"at":0.85,"type":"show","ids":["ans"]}`.
  4. Re-test. At 360 and 390, one screen of s05, with no card open, must show `= 3î+3k̂` and the whole Hence line with its ✓1.

### 2. The wrapped "Hence" line: the caps of its second row are drawn into the first row (s04; all three sizes)
- **Where:**
  - 360 `24_1-2-s04-ok.png`: two loose `^` marks hang under "positi**o**n" and "v**e**ctor" before row 2 is even written.
  - 390 `18_1-2-s04-ok.png` and 1280 `19_1-2-end.png`: the caps of "3î+3k̂" on row 2 touch the letters of row 1.
- **Cause:** a `wrap: true` write does not leave room for accents on its second row. Problem 3 has the same cause at the other end of the lesson.
- **Fix [lesson]:** make the line short enough for one row and drop `wrap`: "Hence, the position vector of R is 3\hat{i}+3\hat{k}."
  - That is 41 visible characters, under the 44 limit.
  - At 360 a 47-character line already fits one row ("Position vector of R, dividing PQ internally in").
  - The board then reads "Let p⃗ … / … / Hence, the position vector of R is …", which matches the guide's "Hence …" ending. Nothing in the teachers' model answer changes.
  - This is the same write as in Fix 1.
- **[player] note for KNOWN-ISSUES:** a wrapped `write` should give each row the height its accents (`\hat`, `\vec`) need.

### 3. s01: the "Let" line loses its arrows and caps under the question card (360 and 390)
- **Where:** 360 `06_0-0-s01.png` (crop: only the bottom tips of the arrows and caps show, at the card's lower edge) and 390 `06_0-0-ask.png` (same). The line reads "Let p = i+2j−k and q = 4i−j+5k." with no arrow on p or q and no cap on i, j, k.
- **Why it matters:**
  - This is the only screen that shows the "Let" line. Once the next section starts it folds into Earlier boards.
  - The challenge in question.json says every vector needs its arrow or cap. The first line of the copy breaks that rule.
- **Fix [lesson]:**
  - Drop `"wrap": true` from the s01 write: at 360 the line already fits one row (`06_0-0-s01`), so `wrap` only does harm here.
  - If the accents are still clipped against the card, split the line into two plain writes: "Let \vec{p} = \hat{i}+2\hat{j}−\hat{k} and" and, with `indent`, "\vec{q} = 4\hat{i}−\hat{j}+5\hat{k}.".
  - Re-test, then crop 360 06 and 390 06: both arrows and all six caps must be whole.

### 4. Question card: the "2 marks" part of the tag runs past the card's right edge (360, 390)
- **390, `00`–`06`:** a clipped "2 M" sticks out to the right of "COMPETENCY-BASED QUESTION · TEACHERS' BANK", outside the card border (see `06_0-0-ask.png`).
- **360, `00`–`06`:** the marks are clipped off entirely, so no marks show at all.
- This is the same defect as in c12-math-determinants-01, round 1, fix 3.
- **Fix [lesson]:** give the question a shorter label so the tag and the marks fit on one line at 360, e.g. `"source": {"label": "Case-based question · teachers' bank"}` (the question is a 2-mark case-based sub-part).
- **[player]:** the question-card head should wrap the marks under the tag instead of overflowing. This belongs in KNOWN-ISSUES, since every bank lesson uses the same long label.

### 5. Question card at 390: the vector `4î−ĵ+5k̂` breaks across two rows ([player])
- **Where:** 390 `00`–`06`, rows 4–5 of the card: "…î+2ĵ−k̂ and 4" / "î−ĵ+5k̂ respectively." The coefficient 4 is left alone at the end of a row, and the wavy underline is split in two. At 360 the vector happens to fit on one row.
- **Fix [player]:** give inline math, and mark spans that hold math, `white-space: nowrap`, so a vector never breaks inside itself. The question's wording must not change, so there is nothing to change in the lesson. Log it in KNOWN-ISSUES.

### 6. The sub-part heading shows in capitals: "(III) (A)" ([player])
- **Where:** 360 `17_1-1-s03.png`, 390 `12`–`18`. The board text and the question card both say "(iii) (a)".
- This is the same shared `.slab` uppercase rule as in c12-math-determinants-01, round 1, fix 4.
- **Fix [player]:** keep sub-part headings in their own case, e.g. `.slab.sb span{text-transform:none}`. Nothing to change in the lesson.

## Minor (not blocking)

- **The `3î` in the figure's answer label keeps the dot of the i under its cap** (1280 `19`, 360 `25`). The cap is drawn as a path over a normal "i". In `fig_pq.py`, use the dotless "ı" (U+0131) under both caps, for the i and for the j wherever a cap sits over one.
- **The "Earlier boards · 2" pill touches the caps of the end title** "Checkpoint R: 3î+3k̂" (360 `26_end`). This is shared pill placement in the player (already noted in other reviews).
- **Card bubbles show only the current chunk of a sentence,** so some begin in lowercase mid-sentence:
  - 360 `11`: "aur line 1 me m kis par tha, phir dekho." (the "Line 3 me 2 kis vector par laga hai" half is gone);
  - 360 `24`: "checkpoint R ka position vector …".
  - With voice this follows Sir, so it is not a lesson fix. It is worth checking in the video round.

Screen verdict: FIX

1. [lesson] Move the "Hence" line out of the s04 praise into its own short scene s05, with no card open, so `= 3î+3k̂` and the whole Hence line with its ✓1 are seen at rest at every size. At present the second mark is never seen whole: it sits under the MCQ card (390 18), glides away (360 25), or sits under the end card (1280 19).
2. [lesson] Write the Hence line on one row without `wrap`: "Hence, the position vector of R is 3\hat{i}+3\hat{k}." (41 characters). This stops row 2's caps landing in row 1 (360 24, 390 18, 1280 19). [player] Wrapped writes need room for accents (KNOWN-ISSUES).
3. [lesson] s01: drop `wrap` from the "Let p⃗ = …, q⃗ = …" line, or split it into two plain writes, so its arrows and caps are not clipped under the question card (360 06, 390 06).
4. [lesson] Shorten the question label to "Case-based question · teachers' bank" so "2 marks" fits inside the card at 360 and 390. [player] Make the card head wrap the marks.
5. [player] Keep inline vectors on one row in the question card (390: "4" / "î−ĵ+5k̂"). Log in KNOWN-ISSUES; the teachers' wording stays unchanged.
6. [player] Show sub-part headings as "(iii) (a)", not "(III) (A)".
