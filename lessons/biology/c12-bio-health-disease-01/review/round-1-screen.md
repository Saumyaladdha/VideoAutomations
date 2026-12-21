# Screen review, round 1: c12-bio-health-disease-01

Reviewer: screen-reviewer (fresh agent, did not write the lesson).
There are no earlier rounds (no `review.md`, no `review/` before this one), so there are no earlier fixes to check.

## What I looked at

- `test/360x640-wrong/sheet0-2.png` (28 screens, wrong answer first), `test/390x844/sheet0-1.png` (22 screens), `test/1280x720/sheet0-1.png` (20 screens).
- I opened these single screens: 360 `13_1-0-s02-ok`, `15_1-1-s03`, `16_2-0-s04`, `23_ask-s05`, `25_2-1-s05-ok`, `26_2-1-end`, `27_end`; 390 `06_1-0-s02`, `20_2-1-s05-ok`; 1280 `16_ask-s05`.
- Reports: all three runs `finished: true`, with no errors, overflow, hidden items or size changes. Each ask was found, and the wrong-first run took both wrong paths and recovered.

## Checklist (experience items)

| Item | Result |
|---|---|
| Text cut off, overlapping or past the edge | ✗: the H_2L_2 line is cut in half by the ask card (fix 1) |
| A mark line written where the student can't see it | ✗: at 360 the B-lymphocytes ½-mark line is written behind the card (fix 1) |
| Long question card | ✓: the card is 6 lines at 360, and the figure fits under it (360 `04_0-0-s01`) |
| Labels on top of figure lines | ✓ when settled. "Light chain", "Heavy chain" and "Antigen-binding site" are clear of the chains on the question Y (360 `15`). One frame shows a short overlap (see note A) |
| Crowded screen where a heading should start a new part | ✓: three parts, each with a light board |
| Empty board while Sir talks | ✓ in the parts. At the end, Sir talks about "four lines" that are not on the board (fix 2) |
| Figure in the wrong place or wrong | ✓: the redrawn Y matches the brief (P on the long stem, Q on the short grey chain, R at the arm tip in the gap). The NCERT Fig 7.4 labels are legible at 360 |
| Answer visible before its ask | ✓: the pick in s02 comes before "Light chain"/"Heavy chain" are shown. In s05 the board shows "cells ?" and no cell name before the MCQ |
| Devanagari on screen | ✓: none |
| Answer card covering the thing asked about | ✓ for both asks: the figure stays visible above the pick card at 360 (`07`–`13`) |
| An option that wraps badly | ✓: the options are short, one line each |
| Board line wrap | ✗: "B-" / "lymphocytes." breaks the cell name across two lines (390 `20`, fix 3) |
| Jumps or lines vanishing | ✓ apart from the player transitions in note B |

## Problems and fixes

### 1. Part 3 at 360x640 (and 1280x720): the pinned NCERT figure is too tall. The H_2L_2 line is sliced by the card, and the B-lymphocytes line is never seen. **Blocking**
- **Screens:** 360 `19_2-1-ask` to `24_after-s05`; 360 `25_2-1-s05-ok`; 1280 `16_ask-s05`; 390 `17_2-1-ask` (second line hidden).
- **Scenes:** s04 → s05.
- **What happens:**
  - When the MCQ card opens, the top edge of the card cuts across the middle of "The molecule has two heavy and two light chains, so it is represented as H_2L_2." It looks like a struck-through blue line (360 `23`, 1280 `16`). A remnant of it is still there as a blue scrap in 360 `26_2-1-end`.
  - At 360, after the correct tap, the lesson writes "Antibodies are produced by B-lymphocytes. ✓½" behind the card. 360 `25` shows only the figure, the green status line and an empty dotted band above the card. The student never sees the line that wins the last ½ mark.
  - At 390 the same line is visible (`20`), so this only goes wrong on short screens.
- **Fix:**
  - Give the part-3 figure the small size: in s04, `{"type":"fig","fig":"ncert74","size":"s"}`. The figure plus the status line then take about a third of a 640-high screen instead of half, so the H_2L_2 line and the new B-lymphocytes line both sit above the card.
  - Re-run the 360 test and check that 360 `ask-s05` shows the H_2L_2 line whole and `2-1-s05-ok` shows the B-lymphocytes line with ✓½.
  - If the small figure is not enough, delay the B-lymphocytes `write` until after the praise card closes, so it is written on an open board.
  - Keep the line's wording: it is the teachers' model answer.

### 2. End board: Sir says "Poora answer sirf chaar lines ka" but none of the four lines are on screen. **Important**
- **Screens:** 360 `26_2-1-end`, `27_end`; 390 `21_end`; 1280 `19_end`.
- **Scene:** end.
- **What happens:**
  - The four answer lines have all folded into "Earlier boards · 3".
  - The end board shows only "Antibody: three names, one symbol", an empty band (kept for the remember lines that come at 2.5–3.5) and "(b) asks three things: write all three".
  - The student hears "the whole answer is four lines" and the exam tip "letter, dash, naam…", but cannot see the copy.
- **Fix (one of):**
  - Put the four exam lines on the end board as Sir says sentence 0: "(a) P – Heavy chain; Q – Light chain." / "(b) R – Antigen-binding site." / "H_2L_2" line / "B-lymphocytes" line. The exam sheet block or a compact recap is enough.
  - Or change sentence 0 so it points to the exam sheet button rather than to a board that is not there.

### 3. "B-lymphocytes" breaks at its hyphen. **Minor**
- **Screen:** 390 `20_2-1-s05-ok` shows "Antibodies are produced by B-" / "lymphocytes."
- **Scene:** s05 (the write during the praise).
- **Fix:** write it with a non-breaking hyphen (U+2011): "B‑lymphocytes". Then the whole word wraps to the next line and the cell name, which is the answer, stays in one piece. Check that the board font has the glyph; if it does not, use `wrap` with a manual break before "B".

### 4. Covered NCERT labels show as empty white boxes on the grey figure. **Minor**
- **Screen:** 360 `16_2-0-s04`, 390 `14_2-0-s04`, 1280 `13_2-0-s04`.
- **Scene:** s04, before `tH`/`tL` show.
- **What happens:**
  - On the left, the covers for "Light chain" and "Heavy chain" are bright white rectangles on the grey NCERT background. They look like blank answer boxes or a rendering fault.
  - The right-hand "Light chain" cover blends in, with no box, so the two sides do not match.
  - P, Q and R are all named before this figure appears, so nothing needs hiding for a reveal.
- **Fix:** in `fig_ncert74.py`, fill the covers with the figure's grey (sample it at the label position) so the hidden labels leave no visible box, as on the right side. Or drop the left covers and simply draw the large labels in on `tH`/`tL`.

## Notes (no lesson change needed)

- **A.** 360 `13_1-0-s02-ok`: "Heavy chain" is caught mid write-in on top of the letter P ("PHeavy chain"). One screen later (360 `14`, 390 `11`) it sits clear as "P  Heavy chain". This is the write-in animation, not the final layout. If the writer wants margin, move `LB_HEAVY` x from 292 to about 298 in `fig_antibody.py`.
- **B. Player transitions, caught mid-glide [player]:**
  - 390 `06_1-0-s02`: the new part's Y is drawn over the fading question card.
  - 360 `26_2-1-end`: the part-3 figure is half under the "Earlier boards · 3" pill.
  - Both are crossfade/glide frames of the shared player, similar to the KNOWN-ISSUES entry on desktop section headings. They are not caused by this lesson. Fix 1 will remove the blue scrap in 360 `26`.
- At 1280x720 the player shows the phone-width column, as in other lessons. Nothing there is cut off apart from fix 1.

Screen verdict: FIX

1. In s04, set the NCERT figure to the small size (`"size":"s"`), or otherwise make room, so that at 360x640 the H_2L_2 line is not sliced by the MCQ card and the "Antibodies are produced by B-lymphocytes. ✓½" line is visible above the card (360 `23`, `25`; 1280 `16`).
2. End: show the four exam lines on the end board while Sir says "Poora answer sirf chaar lines ka", or change that sentence so it points to the exam sheet.
3. Write "B‑lymphocytes" with a non-breaking hyphen so the cell name does not split as "B-" / "lymphocytes" (390 `20`).
4. Make the NCERT label covers in s04 match the grey background (or drop them), so no empty white boxes show (360 `16`).
