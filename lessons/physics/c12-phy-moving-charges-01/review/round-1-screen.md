# Screen review, round 1 (after the figure recolour): c12-phy-moving-charges-01

Reviewer: screen-reviewer (a fresh agent; I did not write or fix this lesson).

This is a new round 1, run after the figure was recoloured: `fig_loop-axis.py` and `.svg`, `lesson.json` at 18:48 and `index.html` at 18:49:06. `make_lesson.py` (18:27) has not changed since the round-2 final PASS (18:42), so only the figure changed. This file replaces the earlier round-1 screen review. All of that review's fixes, and the round-2 final, are listed in `review.md`. I checked again that each one still holds (see "Earlier fixes" below).

Read: `pipeline/rules/review-checklist.md`, `pipeline/rules/figure-guide.md` (Colour), `pipeline/KNOWN-ISSUES.md`, all three `report.json`, every sheet (390 ×5, 360-wrong ×6, 1280 ×5) and single screens where a sheet was unclear. I also read the player code (`runtime.js` figOp, `engine.js` ensure and edgeSnap) to find the cause of fix 1.

## Test runs

| Run | Started | Build tested | report.json |
|---|---|---|---|
| 390x844 | 18:49:12 | **new** (recoloured figure) | finished, errors/overflow/hidden/sizeChanges all empty, 5 of 5 asks found |
| 360x640 --wrong | 18:51:35 | **new** | finished, all empty, 10 taps (every wrong option, then the right one) |
| 1280x720 | **18:48:51** | **old**: it loaded before `index.html` was rebuilt at 18:49:06 | finished, all empty |

The 1280 run is stale. Its figure has the old colours: navy loop, navy r and r′, blue dB_x, no orange or purple (`1280x720/32_3-2-s07.png` next to `390x844/33_3-2-s07.png`). It cannot confirm the current build at 1280 (fix 2).

## The new colours (the user's request: "make diagrams colourful")

The figure now reads like coloured chalk, at 360 and 390:
- loop: blue (s1);
- r and r′: orange (s2), with an orange label;
- dB_x, dB⊥ and dB′⊥: purple (s5);
- the sum 2 dB_x, and B: green (s3);
- dl, I, dB and dB′: red;
- the right triangle O–dl–P: a soft yellow fill.

What works:
- **No answer is given away by colour.**
  - s04 pick: dB_x and dB⊥ are both purple, so colour does not say which one cancels (`390x844/19_2-0-s04`, `360x640-wrong/23_2-0-ask`).
  - s03 tiles: the yellow triangle and the right-angle mark at O appear only with the answer (`390x844/15_after-s03`; the ask frames 13–14 have no fill).
  - s05 mcq: θ at dl appears only on the right answer (`360x640-wrong/38_after-s05`).
- **Every colour also has a label or a line style.** dB⊥ is dashed. The cancelled components turn red dashed with × marks. The sum is thick green with its own label. A black-and-white print still reads it.
- **Labels do not sit on lines** at 360 or 390, including dB⊥, dB, θ, 2 dB_x, dB_x and dB′ in s05–s07 (`390x844/33_3-2-s07`, `360x640-wrong/42_3-2-s07`).
- **Physics is unchanged** from the checked figure: dB ⊥ r at P, dB′ is its mirror image, θ at dl equals θ at P, and B points along +x.
- **Accepted, not a fix:** dB⊥ changes from purple to red dashed once it is cancelled (after the s04 pick). This is a state change marked with × and a dashed line, not a part losing its identity.

## Earlier fixes (round 1 / round 2): still in place
- s03 at 360: the dB line is fully above the tiles card (`360x640-wrong/14_ask-s03`, `17_ask-s03`). The heading is one line.
- s05 at 360 and 390: the "Resolve dB" point and "Add the axial components: from the figure," stay above the cos θ card (`360x640-wrong/34_ask-s05`; `390x844/27_ask-s05`).
- s08: To find "x where B = B₀/8" sits on one line at both phone sizes.
- s08/s09: `B₀ = μ₀NI/2R` is followed directly by its "=" lines (`360x640-wrong/55_4-1-s09`).
- s11: the red line reads "2R is r (dl to P), not x".
- No Devanagari on screen. No option wraps. Stacked fractions with ^{1/2} and ^{3/2} are readable at 360.

## Problems

### 1. s11 at 360: on the right answer the board jumps back up, and the red trap line is written under the praise card. **Blocking**
- `360x640-wrong/63_ask-s11.png` → `64_after-s11.png` → `65_5-1-s11-ok.png`.
- In 63 the figure is pinned at the top, and the last line is `(x² + R²)^{1/2} = 2R`.
- In 64, one second later, the board has scrolled **back up** to the top of the part. The part heading and "Point where B = B₀/8:" are back on screen. The red line "2R is r (dl to P), not x", written at that moment, lies under the praise card, so the student never sees it being written.
- In 65 the board glides down again.
- So the board goes up and down within about 4 s, and the lesson's one trap line, the red line, goes under the card.
- At 390 the same moment (`47_ask-s11` → `48_after-s11`) looks fine only because the heading was still on screen there.
- **Cause, in the player:**
  - The board item `show lab_r` comes at "ans", *after* the red `write`.
  - `figOp("show")` calls `ensure()` on the figure (runtime.js line 71). For the figure, `edgeSnap()` runs with no figure cover (`cover = 0` when `blk === fig`). It finds the block hidden behind the pinned figure and scrolls **up** to show it whole.
  - A `pulse` does not call ensure, so the pulse at ok:0.6 is harmless.
- **The same order is in s12:** `write "x ≈ 17.3 cm"` at 0.3, then `show lab_x` at 0.7. This is very probably why the board scrolls back up at the end at every size, the "end-card scroll-back" logged in round 2. `360x640-wrong/66_5-2-end` and `390x844/50_5-2-end` show the board scrolled up, with the last two lines, including `x ≈ 17.3 cm ✓1`, under the end card.
- **Fix [lesson]:** in each scene, put the figure `show` *before* the board writes at the same moment, so the last `ensure()` is on the newest written line:
  - s11: `{"at":"ans","type":"show","ids":["lab_r"]}` first, then the red `write`. Keep the pulse at ok:0.6.
  - s12: show `lab_x` at 0.1, and write `x ≈ 17.3 cm` at 0.3 as now. It does not matter if Sir has not yet said "17.3" when the label appears: the answer was given in s11.
  - Rerun 360 --wrong and 390. Check that 63 → 64 → 65 has no scroll-back, that "2R is r (dl to P), not x" is visible above the praise card, and that the end frame still shows `x ≈ 17.3 cm ✓1` above the end card, or at least that the board no longer scrolls back up.

### 2. The 1280x720 run tested the old build. **Rerun needed**
- It started at 18:48:51, 15 s before `index.html` was rebuilt at 18:49:06. Every figure in it has the old navy colours.
- **Fix [process]:** run `test.js` at 1280x720 again on the current build, after fix 1. The next screen reviewer must look at s04–s07 (all figure colours at their largest) and s11–s12. I expect no layout change, because the geometry and the label positions are the same, but it has not been seen.

### 3. `[player]` `ensure()` scrolls the board up when a figure part is shown. Not a lesson fix
- In `engine.js` `ensure()`, the figure itself is the block (`blk = fig`), so `edgeSnap()` sees no cover. A block that sits behind the pinned figure is then taken as "cut at the top edge", and the view moves up to show it.
- Every lesson that does `show` on a pinned figure after its board has scrolled can jump like this.
- **Fix:** add to `pipeline/KNOWN-ISSUES.md` (orchestrator). Possible fixes:
  - skip `edgeSnap` when the shown element is inside the pinned figure (it is always on screen); or
  - pass `cover = fig.offsetHeight` when the figure is pinned (`y > natTop`).
- Add an all-blocks test: a pinned figure, a long board, then a `show` at 360x640.
- Also replace the round-2 note "end card scrolls the board back up" with this cause once fix 1 confirms it.

### 4. (nit) The "r = 2R" label is hard to read at 360.
- `lab_r` is `lb sm t2`: orange #D97706 on the yellow triangle fill. Contrast is about 2.5:1, at about 9 px on a 360 screen (`360x640-wrong/65_5-1-s11-ok`, `66_5-2-end`). "x = √3 R ≈ 17.3 cm" (`lb sm`, navy) is small too, but it is readable.
- **Fix [figure]:** keep the orange tie to r, but drop `sm` from `lab_r`, or write it in navy (≈ 11.7:1 on the fill). Do not use red: red is for current and the trap.

### Known, no new action
- The "Earlier boards · 4" pill covers the part heading "(B) COIL OF 100 TURNS" for one glide frame (`360x640-wrong/47_4-0-ask`). This is already in KNOWN-ISSUES ("Earlier boards pill covers text at 360×640").
- Transient frames where the card's top edge cuts a line for one frame before the board glides (`360x640-wrong/13_1-1-ask`, `33_3-0-ask`). The next frame is clean.

## Screen verdict: FIX

1. **s11 / s12 [lesson]:** a figure `show` after a board write makes the board jump back up. At 360 the red trap line "2R is r (dl to P), not x" is written under the praise card (`360x640-wrong/63 → 64 → 65`). At the end, `x ≈ 17.3 cm ✓1` is pushed under the end card. Put `show lab_r` before the red write at "ans", and `show lab_x` (at 0.1) before the `x ≈ 17.3 cm` write. Rerun 360 --wrong and 390 and recheck these frames.
2. **1280x720 [process]:** the run loaded the old build (18:48:51 < index.html 18:49:06), so the recoloured figure was never tested at desktop size. Rerun test.js at 1280x720 after fix 1.
3. **[player]:** `ensure()` → `edgeSnap()` ignores the pinned figure's cover when a figure part is shown, and scrolls up. Add to KNOWN-ISSUES.md with the code pointer. It is likely the cause of the logged end-card scroll-back.
4. **(nit) [figure]:** `lab_r` "r = 2R" is orange `sm` on the yellow fill (≈ 2.5:1, about 9 px at 360). Drop `sm` or write it in navy.
