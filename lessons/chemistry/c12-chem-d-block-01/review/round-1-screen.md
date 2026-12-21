# Screen review, round 1: c12-chem-d-block-01 (Yellow turned orange)

Reviewer: screen-reviewer (fresh agent; did not write the lesson). Round 1: there is no earlier `review.md` or `review/` file to check against.

## What I looked at

- `test/1280x720/sheet0-1.png`, `test/390x844/sheet0-1.png`, `test/360x640-wrong/sheet0-1.png`, plus single screens at 360x640.
- All three `report.json`: finished, 0 errors, 0 overflow, 0 hidden, 0 size changes.
- The 3x runs skip the last two lines of s03 ("∴ The liquid present ..." and "Answer : (D) HCl solution"). No stored screenshot shows them. To see them I ran the same `test.js` at `--rate 1` on a **scratch copy** of the lesson (`/private/tmp/claude-501/s/360924955875/scratchpad/dblock/test/360x640/`), plus a probe that times how long the answer line stays on screen (`.../dblock/ans_mid.png`, `.../dblock/ans_gone.png`). The lesson folder was not touched.

## Checklist (screen items)

| Item | Result |
|---|---|
| Question card at 360x640 (long story + 4 options) | ✓ The whole card fits above Sir's bar (00 to 04, 360x640-wrong). Underlines and the highlight on "most likely to be present in the test tube" land on the right words. |
| Text cut off / overlapping / past the edge | ✗ The part heading is half covered by the "Earlier boards · 1" pill (fix 1). Nothing else. |
| Equation and charges (CrO_4^{2−}, Cr_2O_7^{2−}, H^{+}) | ✓ Subscripts, superscripts and the arrow render correctly at all three sizes. No raw `_`, `^` or `{`. The "∴ ... H^{+} ions, i.e. / it is HCl solution." line wraps cleanly at 360 (`ans_mid.png`). |
| Answer line + mark | ✓ "Answer : (D) HCl solution" in green, with "✓ 1" level at the right margin (`ans_mid.png`). ✗ It stays on screen only about 3 s (fix 2). |
| Labels on figure lines | ✓ The leader line ends at the drops. "a few drops :" / "?" / "H^{+}" do not touch it, and "yellow"/"orange" and the ion labels stay clear of the tube wall. |
| Figure physically right | ✓ Chromate is yellow and dichromate orange. The drops sit at the bottom. The swap to orange happens only on the right answer. |
| Answer visible before its ask | ✓ At the ask (08_ask-s02, all sizes) the tube is still yellow, with a red "?" for the drops. After the wrong tap (360x640-wrong 10_1-0-s02-w0) it stays yellow with "?". Nothing gives away H^{+} early. |
| Devanagari on screen | ✓ None (cards, options and subtitles are Roman/English). |
| Answer card covering what is asked | ✓ The card opens below the figure. The tube, the "?" and the labels stay visible at 360x640 (08, 09, 10). |
| Options wrap badly | ✓ All three options sit on one line at 360. |
| Empty board while Sir talks | ✓ s02 sentence 2 has only the figure, which is what he is talking about. |
| Crowded screen | ✓ s03's finished copy at 360 (figure + 4 lines + answer) fits with room to spare (`ans_mid.png`). |
| Jumps / vanished lines | ✗ At 360x640 the board glides up during the praise and back down after the card closes (fix 1). The end board takes the copy away quickly (fix 2). |
| Size changes when the card opens | ✓ `sizeChanges` is empty in all runs. |

## Problems and fixes

### 1. 360x640: the praise-time write pushes the figure and heading up under the card, then the board drops back (jump)

- **Where:** scene s02, the board item at `"ok:1.25"` ("The yellow chromate ion changes to the orange dichromate ion when the solution is acidified :").
- **Seen in:**
  - Scratch run at rate 1, `14_1-0-s02-ok.png`: the card is open, so the board glides up to fit the new line above it. The "2 YELLOW TO ORANGE" heading leaves the screen and the rim of the tube is cut at the top.
  - The same run, `15_1-1-s03.png`: after the card closes the board glides back down, and the "Earlier boards · 1" pill now sits on top of the heading "YELLOW TO ORANGE · THE COPY".
  - The stored run `test/360x640-wrong/12_after-s02.png`: the board has moved up about 26 px, the pill covers the lower half of "YELLOW TO ORANGE", and the new line itself is hidden under the card.
- **At 390x844:** the line fits above the card (`test/390x844/10_1-1-s03.png`), so this happens only on the small phone.
- **Fix:** take that write out of the praise and put it at the start of s03 (e.g. `"at": 0.1`, before the equation at 0.3), when the card is closed. So that Sir says it as it is written, start s03 sentence 0 with it. For example: "Acid me yellow chromate ion, orange dichromate ion ban jaata hai; ab ise equation me likho: two C r O four two minus, ...". The `dev` and `en` lines change to match. The praise keeps its spoken reason, and only the figure swaps (`q` → `hplus`, `ion2`) happen while the card is open. Voice is not recorded yet, so nothing is wasted.

### 2. The finished exam copy is on screen for only about 3 s before the end board replaces it

- **Where:** scene s03. The green answer line is written at `2.45`, near the very end of the last sentence. The end then starts a fresh board ("Earlier boards · 2").
- **Seen in:** the probe at rate 1 (`ans_mid.png` → `ans_gone.png`): the answer line is visible for 2.9 s, and about 1 s of that is the pen still writing it.
- **At 3x:** none of the three stored runs catches the "∴" line or the answer line at all (the 1280x720 11_1-1-end, 390x844 12_1-1-end and 360x640-wrong 15_1-1-end screens come straight after the equation). In the video the student will barely see the complete 1-mark copy, which is the point of the lesson ("exam-copy" skeleton).
- **Fix:** give the complete copy a beat before the end:
  - write the answer line earlier in sentence 2 (about `2.2`, as Sir starts "Answer, option D ...");
  - add a short fourth s03 sentence that points at the whole copy, so the board holds for about 3 s after the pen lifts. For example: "Bas, ek mark ke liye itna hi likhna hai." / "That is all you write for one mark."

### 3. Figure labels "yellow" and "orange" are drawn at the smallest size, though the colour is the clue

- **Where:** `figures.tube`, the `<text data-p="st1" class="lb sm">yellow</text>` and `<text data-p="st2" class="lb sm">orange</text>` (and "a few drops :").
- **Seen in:** `test/360x640-wrong/06_1-0-s02.png` and `12_after-s02.png`. These words render at about 11 to 12 CSS px at 360 wide, smaller than the ion labels beside them. The 400x160 viewBox leaves wide empty margins (content spans about x 40 to 300).
- **Fix:** drop `sm` from the "yellow" and "orange" labels (19 px; the 27-unit gap to the ion label at y=124 is enough). Optionally keep "a few drops :" at `sm`. Re-render with `fig_tube.py` and check at 360 that "orange" still clears the right edge of the viewBox by 8 px.

## Notes for the player (not lesson fixes; for KNOWN-ISSUES.md if they recur)

- **Pill over the heading:** the "Earlier boards · N" pill overlaps the part heading whenever the board is scrolled a few px from its rest position (360x640-wrong 12_after-s02, rate-1 run 15_1-1-s03). Fix 1 removes the trigger in this lesson, but the pill sitting on top of a heading is a shared-player behaviour.
- **Empty tube on the end board:** 360x640-wrong `15_1-1-end.png` shows, at 3x, a fragment of the tube with **no liquid fill** at the top of the end board, under the pill, while the exam lines are already gone. The rate-1 run and 390x844 do not show it, so it looks like a frame caught mid-flip at 3x. Worth a look in the video check (step 10): the clip-path fill disappears before the figure does.

Screen verdict: FIX

1. s02 `"ok:1.25"` write: move "The yellow chromate ion changes to the orange dichromate ion when the solution is acidified :" out of the praise to s03 at about 0.1, and have Sir say it at the start of s03 sentence 0. At 360x640 it pushes the heading and the tube rim off the top while the card is open, then the board drops back with the "Earlier boards" pill over the heading.
2. s03: write "Answer : (D) HCl solution" earlier (about 2.2) and add a short closing sentence, so the complete exam copy stays on screen about 3 s or more before the end board. It now shows for about 3 s including the pen stroke, and never appears in the 3x test runs.
3. `figures.tube`: draw the "yellow" / "orange" labels at the normal label size (drop `sm`). They are the clue and render at about 11 px on a 360 phone.
