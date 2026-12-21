# Screen review · c12-phy-dual-nature-01 · round 1 (after the colour change)

Reviewer: screen-reviewer (fresh agent, not the writer).
- This round follows the request "make diagrams colourful". After the round-2 PASS, `fig_v0nu.py`, `fig_v0nu.svg` and `lesson.json` were rewritten at 18:44 and `index.html` was rebuilt at 18:45.
- The earlier cycle's screen review is kept in `review/earlier-run/round-1-screen.md`. Its six fixes were checked again below.

Runs read (all newer than `index.html`):
- `test/390x844`: 36 screens, sheets 0 to 2.
- `test/360x640-wrong`: 48 screens, sheets 0 to 3, a wrong answer tapped first at every ask.
- `test/1280x720`: 36 screens, sheets 0 to 2.

All three `report.json` files show `finished: true` with no errors, no overflow, nothing hidden and no size changes. Every ask was found: s02 examine, s03 mcq, s05 tiles, s06 mcq.

I opened every sheet. I also opened these single screens at full size: 360 `02`, `03`, `27`; 390 `21`; 1280 `03`, `21`.

## The figure `v0nu` in colour (what changed)

- **Colours follow `figure-guide.md` "Colour".**
  - The axes stay navy.
  - The line V_0(ν), solid and dashed, is blue `s1`.
  - The ν_0 dot and its labels are orange `t2`.
  - The slope triangle and "slope = h/e" are green `s3`/`t3`.
  - The intercept dot and "−φ_0/e" are purple `t5`.
  - That is four colours plus navy, inside the 2-to-5 rule.
  - Every coloured part also has a label or a line style (solid, dashed or dotted), so it still reads in black and white.
  - Red is left for the traps on the board.
- **The colours are clean at every size.**
  - The line has class `ray s1 dr`, and it renders blue, not red (360 `27`, 390 `21`, 1280 `21`).
  - No label sits on a line. "slope = h/e" is under the dotted run, "ν_0 / 5.2 × 10^14 Hz" is under the ν axis and clear of "ν (Hz)", and "−φ_0/e" is left of the V_0 axis beside its dot.
- **Built part by part, nothing given away.**
  - Only the navy axes are on screen up to the s03 ask (360 `18` to `22`, 390 `15` to `17`, 1280 `15` to `17`).
  - The blue line, the orange ν_0, the green triangle and the purple intercept appear in s04, in that order (390 `18` to `21`).
  - No colour hints at the answer. The ask is about the algebra step, divide by e, not about the figure.
- **The figure stays pinned and keeps its size** while the s03 card opens and the s04 working is written under it.
- **Small text at 360.** "5.2 × 10^14 Hz" is the smallest text on the figure (about 12 px). It is readable in 360 `27`, so no fix is asked.

## Round-1 fixes of the earlier cycle: still in place?

| Earlier fix | Now |
|---|---|
| 1. s01: (iii) sentence before (iv); highlight in view | The lesson half holds: (iii) comes before (iv). The player half is **still open, and now it also shows at 360**. See Problem 1 |
| 2. slots rules through fractions | n/a. The `copy` block keeps its stacked fractions inside their rows at all three sizes (390 `09` to `12`, 360 `09` to `14`) |
| 3. "with slope h/e." on its own indented line | yes (390 `20`, 360 `26`, 1280 `21`) |
| 4. red status above (ii) | yes, removed. The red lines are only "φ_0 is in eV, h is in J s" (i) and "Brighter ≠ more energy per photon" (iii) |
| 5. idle board in s02 | yes: `thr` is highlighted, then blue "(i) hν_0 = φ_0" and red "φ_0 is in eV, h is in J s" (390 `05`, `06`) |
| 6. "Earlier boards" pill | Logged in `pipeline/KNOWN-ISSUES.md` line 18. It still sits briefly over the top of the (iv) block at the end (360 `46_4-0-end`, 390 `34_4-0-end`). It covers no ask and no answer |

## What is fine

- **Long question card (s01) at 360.**
  - The passage, four stems and sixteen options fit the width.
  - The 2 × 2 option grids of (i) and (ii) do not wrap.
  - The long options of (iii) and (iv) stack one per line and wrap cleanly, for example "(D) electrons are emitted only if the light is / bright".
  - The underlines on the givens (wf, dusk, h, eV) are visible as Sir reads them (360 `01` to `03`).
- **Per-part cards** for (i), (iii) and (iv) are short. They leave room for the ask card at 360 (`07`, `30`, `39`).
- **The examine ask (s02).**
  - Kabir's three lines with their stacked fractions sit inside their rows, and the ✓/✗ boxes line up with their rows.
  - On the wrong-first run (360 `09` to `12`) the red-outlined wrong marks and the nudge fit their bubbles.
  - The correct copy is written one "=" per line, with "Answer: (B) 5.2 × 10^14 Hz" and √1 level (360 `15`).
- **No answer is shown early.**
  - s02: the correct working appears only after Done.
  - s03: only "eV_0 = hν − φ_0" and the axes are on screen.
  - s05: only the (iii) card is on screen.
  - s06: "φ_0 = 2.14 eV (caesium)" and the card's 1.77 eV are the givens. "No electrons" appears only after the right tap (360 `40` to `44`).
- **Other checks.**
  - The options are short and none wraps.
  - The tiles "more / same / less" fit.
  - There is no Devanagari on any screen.
  - The ask card never covers the line being asked about.
  - The (iii) answer "Answer: (B) the saturation current / increases" wraps once, and its √1 is level with the last line (360 `36`, 390 `27`).

## Problems and fixes

### 1. s01: the "brighter at the same frequency" highlight is off screen while Sir talks about it, at 360×640 and 1280×720 (blocking for the long-card check)
- **360x640-wrong**, sheet0:
  - In `02_0-0-s01.png`, Sir starts "Part (iii) ka ye phrase dhyan se dekhna…".
  - In `03_0-0-s01.png`, he has finished that sentence and is on "Aur last part (iv)…". The `bright` highlight (at 3.5) should be on by now.
  - On both screens the card still shows only the passage through the start of (ii). Part (iii) is below the view.
  - The view reaches (iii) and (iv) only in `04_1-0-s02.png`, when the s01 caption has already faded and Sir is starting part (i).
- **1280x720**, sheet0: the same thing happens. In `03_0-0-s01.png` the card shows the passage through (ii) while Sir says the (iv) sentence. The scroll shows only in `04_1-0-s02.png`.
- **390x844** is fine: `03` shows the yellow highlight, and `04_0-0-ask` shows (iii) and (iv) together.
- **Why it matters.** This is the trap of the question ("yahin par marks kat-te hain"). On the smallest phone, the student hears Sir point at a phrase they cannot see.
- **Why it is the player.**
  - The `bright` mark calls `peek()` in `pipeline/player/engine.js`. On the shorter boards (640 and 720 tall) the view does not move at 3.5, although the later `e700` mark (4.65) does move it.
  - In the earlier cycle 360 was fine, so the new timings or sizes have exposed it.
  - It is not in `pipeline/KNOWN-ISSUES.md`. It is only listed under Needs in `plan.md`.
- **The timings may be stale.** The voice clips were recorded at 18:02 to 18:04 (`voice-meta.json`, `dur.json`), before the round-1 rewrite of s01, so these runs time s01 on the old clip.
- **Fix [player]:**
  - When a `mark` targets a piece of a question card taller than the board, `peek()` must bring that piece above Sir's caption at once.
  - Add a case to `pipeline/tests/all-blocks/`: a tall question card with a mark on its third part at 360×640.
  - Until this is fixed, add it to `pipeline/KNOWN-ISSUES.md`, naming this lesson and the screens above.
- **Fix [lesson]:** none is needed. The order of the sentences is already right.

### 2. The runs are timed on the old voice: re-record, then test and look at s01 again (important)
- 13 clips (intro, s01, s02, …, end) still hold the pre-round-1 words, and `s02_w0` has no audio. So every "at" in these runs lands on old sentence lengths.
- Screens that depend on timing may move once the real clips exist: the s01 marks, the s02 writes at 1.6 and 2.5, and the s04 figure parts.
- **Fix:** run `python3 pipeline/run.py c12-phy-dual-nature-01 --from voice --to test`, then `check_speech.py`. After that, look again at 360 and 1280 s01 (Problem 1) and at the s04 figure order.

## Notes (no fix asked)
- The end screens (360 `47_end`, 390 `35_end`, 1280 `35_end`) show only remember item 1 being written before the run stops. Check in the video that all three items are written and that the "Lesson complete" card does not cover them.
- The copy is written in the pen's blue and green. The figure uses its own part colours, for example ν_0 is orange on the figure and blue in the copy. This is the usual split between the figure and the student's pen, not a clash.

Screen verdict: FIX

1. [player] s01: the `bright` highlight on part (iii) of the long question card is never on screen while Sir says it, at 360×640 (`02`, `03`) and 1280×720 (`03`). The card reaches (iii) only after s02 begins (`04_1-0-s02`). `peek()` must bring a marked piece of a tall card into view at once. Add an all-blocks case, and log it in `pipeline/KNOWN-ISSUES.md` until it is fixed.
2. [voice → test] Re-record the 13 stale clips and the missing `s02_w0` (`run.py --from voice --to test`, then `check_speech.py`). Then look again at s01 at 360 and 1280 and at the s04 figure order, since the current runs are timed on the old clips.
