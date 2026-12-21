# Round 3 · screen review · c10-electricity-parallel-01

Reviewer: screen-reviewer (fresh; did not build the lesson).

I looked at every screen on all 10 contact sheets. The 1280x720 sheets are too small to read, so I also opened every desktop screenshot, cropped to the player. I opened single screenshots where a sheet was unclear. I also replayed two stretches myself to see the states between test shots:
- s01–s02 at 360x640, to see the end of s02;
- s05–s07 at 1280x720.

## Runs

| Run | Sheets | Screens | Finished | Errors | Overflow | Hidden | Size changes |
|---|---|---|---|---|---|---|---|
| 390x844 (right answers) | sheet0–2 | 30 | yes | 0 | 0 | 0 | 0 |
| 360x640-wrong (wrong answer first) | sheet0–3 | 41 | yes | 0 | 0 | 0 | 0 |
| 1280x720 (desktop) | sheet0–2 | 29 | yes | 0 | 0 | 0 | 0 |

## Round-2 fixes: both landed

### 1. s02 Given box: fixed

- The Given box now has two short lines, "4 Ω, 6 Ω, 12 Ω" and "parallel, V = 6 V". Neither wraps at any size:
  - 390x844 sheet0 `03_1-0-s03.png`;
  - 360x640-wrong sheet0 `03_1-0-s03.png`;
  - 1280x720 `03_0-1-ask.png`.
- The s02 figure is now small. At 360x640 the box's bottom border is fully visible above Sir's bar, about 40 px clear:
  - in `03_1-0-s03.png`;
  - in my own replay at the end of s02, with the question, figure and Given/Asked box all on screen together.

### 2. s07 crowding: fixed

- s07 now opens a fresh part. The "CHECK SIR'S ANSWER" heading sits right under the pinned figure, followed by "1/R = 1/2" and "R = 1/2 Ω":
  - 390x844 sheet1 `17_2-2-s07.png`;
  - 360x640-wrong sheet1 `22_2-2-s07.png`;
  - 1280x720 `16_2-2-s07.png`.
- At 390x844 (`17`–`20`), no formula fragment is cut in half under the figure.
- At 360x640, the s07 card closes in sheet2 `29_2-2-ask.png`. These are all on screen as it closes:
  - "1/R = 1/2";
  - the struck "R = 1/2 Ω";
  - the red flip line;
  - the green "R = 2 Ω";
  - the check line.
- The full check line "check: 2 Ω is less than the smallest (4 Ω) ✓" fits on one line (1280x720 `20_2-2-ask.png`, and my replay).
- Solve (b) now starts clean at 360x640 (sheet2 `30_3-0-s08.png`): no old lines are left under Sir's bar.

## Shared-player changes: confirmed

- **Question-card marks.** The board does not scroll while the s02 circles, underline and highlights are drawn (`01`–`03` in every run).
- **Circles.** They now enclose "4 Ω, 6 Ω and 12 Ω" and "6 V battery" completely (390x844 `03_1-0-s03.png`, zoomed in). No digit is cut. Their edges just touch the neighbouring "of", "are" and "a", which stay readable.
- **Section headings.** No two headings overlap at section changes:
  - 360x640 `03`, `13`, `30`;
  - 1280x720 `04`;
  - 390x844 `10`, `21`.
- **Subtitle row.** I found no stale line.
  - The grey captions in a few shots (390x844 `03`/`04`, 1280x720 `21`) are the new line in its 0.28 s fade-in.
  - In 390x844 `23_3-0-ask.png`, the speaker row is caught fading out as the card rises. This is a short transition.

## Fresh look: what is fine

- **No Devanagari on screen.** Board, card prompts, options and end card are English. Sir's bubbles are romanised Hinglish.
- **No answer before its ask:**
  - s04: the branch arrows are equal, and "1.5 A" appears only after the answer.
  - s06: the board shows only up to "1/R = 1/4 + 1/6 + 1/12".
  - s07: "R = 2 Ω" is not shown before the answer.
  - s08: the figure shows "I = ?", and the board only "V = 6 V, R = 2 Ω". "I = 3 A", "1 A" and "0.5 A" come after the answer.
- **The card never covers what is asked,** and the figure keeps its size when the card opens (no size changes in any run).
- **Options fit,** including "Yes, R = ½ Ω" and "No, R = 12 Ω" at 360 px.
- **Wrong-answer path:**
  - the 6 Ω branch greys out;
  - the wrong tile or option turns red;
  - each nudge ends "phir socho".
- **Exam sheet and end card.** The s09 exam sheet rows and the marks split read cleanly at all sizes. The end card is clean.

## Minor notes (not blocking)

1. **s06 nudge bubble at 360x640** (sheet1 `18_2-1-ask.png`, wrong tile 3/22).
   - The nudge "Fractions add karne se pehle denominator same karna padta hai, phir socho." takes three lines, and the text touches the bubble's top and bottom edges.
   - It is fully readable.
   - Optional: shorten that spoken line the next time the voice is redone. It is not worth a re-record on its own.
2. **For `/audit-pipeline` (shared player, not this lesson):**
   - **Desktop s06 praise.** The board glides up about 30 px to fit "1/R = 6/12 = 1/2".
     - Mid-glide, the "SOLVE (A) · 1/R" heading slides under the "Earlier boards" tab (1280x720 `15_2-1-s06-ok.png`).
     - At rest, the heading is cut in half at the top edge for about a second, until s07 moves on (seen in my replay).
     - The glide should either keep the heading whole or go far enough to pin the figure at the top.
   - **Board dip at 360x640.** The board dips about 7 px while the s06 card slides in, then returns (`15_2-1-ask.png` → `16_ask-s06.png`). This is barely visible.
   - **End card at 360x640.** The "Watch the lesson again" link is not in view (`40_end.png`). It is visible at 390 and 1280.
   - **Remember card spacing.** On the end card, "Parallel: 1/R = 1/R₁ + 1/R₂ + …" is still spaced wide. It is readable.

Screen verdict: PASS
