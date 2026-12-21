# Screen review · c12-phy-dual-nature-01 · round 1

Reviewer: screen-reviewer (fresh agent, not the writer). This is the first round: there is no earlier `review.md` or `review/` to check against.

Runs read: `test/1280x720` (41 screens, 4 sheets), `test/390x844` (40 screens, 4 sheets), `test/360x640-wrong` (54 screens, 5 sheets, wrong answer first). All three `report.json` have `finished: true`, no errors, no overflow, no hidden items and no size changes. Every ask was found (s02 order, s03 mcq, s05 tiles, s06 mcq). I opened every sheet, then single screenshots where the sheet was not clear: 360 `09`, `10`, `14`, `18`, `20`, `31`, `32`; 1280 `09`, `10`, `16`, `26`.

## What is fine

- **Question card (s01).** The card is long (passage, four stems, sixteen options) and has a scene of its own. Sir marks the givens as he reads them. At 360 the card scrolls down to (iv) and nothing is cut off sideways. The 2 × 2 option grids of (i) and (ii) do not wrap. The long options of (iii) and (iv) stack one per line and wrap cleanly ("(D) electrons are emitted only if the light is / bright").
- **Per-part question cards** (s02 `only 0`, s05 `only 2`, s06 `only 3`) are short and leave room for the ask card at 360.
- **Order ask (s02).** The four tiles hold two-storey fractions without clipping at 360 (`14_ask-s02`). The wrong-first nudges fit in their bubbles (`15_after-s02`, `16_1-0-ask`).
- **Figure `v0nu`.** It is computed, not sketched: the line crosses ν at 5.2 × 10^14 Hz, the dashed extension meets the V_0 axis at −φ_0/e, and the slope triangle sits on the line. No label sits on a line, including at 360 (`31_2-1-s04`). The axes are revealed first and only the axes are on screen before the s03 ask, so the slope is not given away. The figure stays pinned and keeps its size when the s03 card opens.
- **No answer early.** Each answer line appears only after its ask: (i) `ok:3.55`, (ii) after the s03 ask in s04, (iii) `ok:2.75`, (iv) `ok:2.5`. The (iv) point is written at `ans`.
- **Cards and text.** Option texts are short and none wraps (s03 and s06 mcq, s05 tiles). No Devanagari appears on any screen. The wrong-answer runs at 360 show the red ✗ and the nudge without covering the asked-about line.
- **Answer card.** At 360 the (iii) and (iv) question cards stay visible above the ask card (`35_3-0-ask`, `45_4-0-ask`).

## Problems and fixes

### 1. s01: the "brighter at the same frequency" highlight is never seen at 360 or 1280, and the card jumps back up while Sir is still on it (blocking)
- **360x640**, sheet0. In `09_0-0-s01.png`, Sir says "brighter at the same frequency; yahin par marks kat-te hain". Part (iii) is on screen but has no highlight yet. The card has scrolled to (iv) for the `e700` underline. In the next screen, `10_0-0-ask.png`, the caption is still that same s01 line, but the card has jumped back to the top (passage and (i)). Part (iii) and its highlight are off screen. The student never sees the phrase that Sir says is "where marks are lost".
- **1280x720**, sheet0. In `09_0-0-s01.png`, the highlighted "brighter at" is cut off at the bottom edge, under Sir's caption.
- **390x844** is fine (`09_0-0-s01.png` shows the yellow highlight).
- **Fix [lesson]:** in s01, swap sentences 3 and 4 so the card is read top to bottom. The (iii) sentence ("Part (iii) ka ye phrase dhyan se dekhna…") comes first with `bright` at about 3.55, then the (iv) sentence with `e700` at about 4.6. At 360 the card then scrolls downward only, and (iii) stays in view together with (iv), as `09` already shows. End the scene on the (iv) sentence, not on the trap phrase.
- **Fix [player]:** a `mark` on a card piece should scroll that piece into the area above Sir's caption. The card should not scroll back to the top before the scene's last line ends. Add this to `pipeline/KNOWN-ISSUES.md` if it is not fixed now.

### 2. s02: the ruled lines of the `slots` sheet run through the stacked fractions of (i), at every size (blocking: a fraction collides with the next line)
- Seen in 360 `18_after-s02.png`, `19_1-0-s02-ok.png` and `20_1-0-ask.png`, in 390 `14_after-s02.png` and `16_1-0-ask.png`, and in 1280 `16_1-0-s02-ok.png`.
  - Row 2's denominator "6.63 × 10^−34" sits on the rule between rows 2 and 3.
  - Row 3's fraction bar and numerator touch that same rule.
  - Row 1's "h" touches the rule below it.
  - The row number "4" sits higher than its line.
  - This is the student's own copy of (i), and it looks crossed out.
- **Fix [player]:** in the `slots` block, let a row grow to the height of its content when it holds a `{a/b}` fraction (the same height a `write eq` line gets), and centre the row number on the row. Check it in `pipeline/tests/all-blocks` at the three sizes.
- If the player cannot change in this round, the writer has no clean workaround (the guide asks for stacked fractions). In that case, flag the lesson as blocked on this player fix rather than writing the fractions inline.

### 3. s04: the fraction h/e is left alone on a second line ("slope / h/e.")
- Seen in 360 `30_2-1-s04.png`, `31_2-1-s04.png` and `32_2-1-ask.png`; in 390 `23_2-1-s04.png`, `24_2-1-s04.png` and `25_3-0-s05.png`; and in 1280 `26_3-0-s05.png` ("with / slope h/e."). The stacked h/e plus the full stop wraps onto a line of its own, under "with slope", and reads as a stray fraction.
- **Fix [lesson]:** split the teachers' line into two `write`s with the same words:
  - `This is a straight line (y = mx + c)`
  - then, with `"indent": 1`, `with slope {h/e}.`
  
  The first line fits on one line at 360 (it already does, up to "slope"). Time the second at about 1.5 so it lands with "to h by e hi slope hai".

### 4. s04: the red trap line sits above the working it comments on
- Seen in 360 `31_2-1-s04.png` and `32_2-1-ask.png`, 390 `25_3-0-s05.png`, and 1280 `26_3-0-s05.png`. The `status` "−φ_0/e is the intercept, not the slope" is drawn last, but it shows under the pinned figure, above "(ii) From Einstein's equation:". Read top to bottom, the copy opens (ii) with a correction before the equation.
- There are also now two red lines in the lesson: this one, and "Brighter ≠ more energy per photon" in s05. The plan lists only the s05 line as the trap.
- **Fix [lesson]:** do one of these:
  - drop the `status` and let Sir say the line (the voice already does: "Ye intercept hai, slope nahi, aur option D yahi galti hai");
  - or make it a red `write` with `"size": "sm"`, placed after "with slope h/e." and before "Answer: (C)", so it reads in order. (The content reviewer decides whether a second red line is wanted.)

### 5. s02: about three sentences with only the (i) question card on the board (important, not blocking)
- Seen in 360 `11_1-0-s02.png` and `12_1-0-s02.png`, and 390 `10_1-0-s02.png` and `11_1-0-s02.png`. In sentences 0 to 2 Sir defines the threshold frequency, says "h nu naught = phi naught" and explains the eV to J step. The board shows only the short (i) card above a large empty area. The `slots` sheet appears at 3.25.
- **Fix [lesson]:** add a `mark` on `thr` (highlight) at about 0.4, and bring the `slots` sheet in at about 1.2. An empty numbered sheet gives nothing away. Do not write hν_0 = φ_0 or the eV-to-J line, because those are the student's order lines.

### 6. The "Earlier boards · N" pill covers board text during the glide (player, not blocking)
- Seen in:
  - 360 `20_1-0-ask.png`: over option (D) of the (i) card;
  - 360 `29_2-1-s04.png` and 390 `22_2-1-s04.png`: over the section heading "(II) SLOPE OF THE GRAPH · READ THE LINE";
  - 390 `16_1-0-ask.png`: over "(i) Threshold frequency";
  - 360 `52_4-0-end.png` and 390 `38_4-0-end.png`: over the top of the (iv) block.
- It lasts only a moment while the board glides.
- **Fix [player]:** give the pill an opaque background with a soft fade below it, or let the board pad its top by the pill's height while the pill is shown. Add this to `pipeline/KNOWN-ISSUES.md`.

## Note for the video review (no fix asked here)
- The end screens of all three runs (360 `53_end`, 390 `39_end`, 1280 `40_end`) show only remember item 1 before the run stops. Items 2 and 3 (`remember_at` 2.3, 3.4) are not captured. In the video, check that all three are written and that the "Lesson complete" card does not cover them.

Screen verdict: FIX

1. [lesson + player] s01: swap the (iii) and (iv) sentences so the card scrolls downward only, and the "brighter at the same frequency" highlight is on screen while Sir says it. At 360, `10_0-0-ask` jumps back to the top with the highlight off screen, and at 1280 `09` it is hidden under the caption. Player: a `mark` scrolls its piece into view, and the card does not reset before the scene's last line ends.
2. [player] s02 `slots`: rows grow to fit stacked fractions and the row number is centred. Today the rules cut through the (i) working at all three sizes (360 `18`, 390 `14`, 1280 `16`).
3. [lesson] s04: split "This is a straight line (y = mx + c) with slope {h/e}." into two writes, the second indented "with slope {h/e}.", so h/e is no longer left alone on a line (360 `30` to `32`, 390 `23` to `25`, 1280 `26`).
4. [lesson] s04: remove the red `status` under the figure, or make it a red `sm` write placed after the slope line and before "Answer: (C)". As it stands, it sits above "(ii) From Einstein's equation".
5. [lesson] s02: highlight `thr` at about 0.4 and bring the `slots` sheet in at about 1.2, so the board is not idle for three sentences (360 `11` and `12`).
6. [player] the "Earlier boards" pill covers text during glides (360 `20`, `29`, `52`; 390 `16`, `22`). Make it opaque and pad the board top, or log it in KNOWN-ISSUES.md.
