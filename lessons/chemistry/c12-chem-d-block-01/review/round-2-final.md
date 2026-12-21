# Final review, round 2: c12-chem-d-block-01 (Chemistry, Ch 4 Q1, MCQ, 1 mark)

Reviewer: fresh final reviewer. I did not write or fix this lesson.

Read: step 9 README, `examiner.md`, `content-reviewer.md`, `screen-reviewer.md`, `subjects/chemistry/guide.md` sections 2, 3 and 7, `question.json`, `lesson.json`, `script.md`, `review/round-1-*.md`, `review.md`.

## 1. Round-1 fixes: did each land?

| Round-1 fix | Landed? | Where I checked |
|---|---|---|
| Examiner 1 / Content 1: the `dye` nudge in s02 stated a false fact ("a few drops cannot colour a whole tube") | Yes | `lesson.json` s02 option `dye`, `say[0]` hi/dev/en is now the examiner's text. It says methyl orange is only an indicator, does not change the chromate ion, and is yellow in this basic solution. It does not mention acid, H plus or dichromate, so it does not give the answer. It ends "phir socho". |
| Content 2: option (A) gets its sentence | Yes | s03 `say[2]`: "N a O H, sodium hydrogen carbonate basic hain, acid sirf H C l hai." dev and en match. The `hplus` pulse is at 2.1 and L3 is at 2.2. |
| Content 3: name the trap once, in red | Yes | s03 board: red `write` "Not (B) : methyl orange gives no H^{+}" (38 characters, no mark). It is at 4.1, after the [1] line, so it sits outside the teachers' copy. The end's second sentence is cut to "Methyl orange sirf indicator hai." |
| Content 4: Hinglish wording | Yes | s02 `say[0]` "unke upar daala"; s03 `say[1]` "... se banta hai ...". |
| Content 5: main path ≤ 100 s | Yes | I recounted: 228 Hinglish words (intro 10, s01 33, s02 43, praise 18, s03 84, end 32), about 99 s at 2.3 words/s. s03 is 84 words, under 85. |
| Screen 1: no write during the praise | Yes | No `ok:` write is left in s02; only the figure swaps (`q`→`hplus` at ok:1.15, `ion2` at ok:1.7). L1 is now at s03 0.25, on "Copy me likho: ...". At 360x640-wrong, `12_1-1-s03.png`: the heading "YELLOW TO ORANGE · THE COPY" is clear of the "Earlier boards" pill and the tube rim is whole. |
| Screen 2: the finished copy holds before the end | Yes | Answer line at 3.05, on its own sentence; the red line and "Bas, ek mark ke liye itna." follow. Writer's real-speed run (`/private/tmp/claude-501/s/360924955875/scratchpad/dblock-r1/test/360x640/sheet1.png`, frames 18 to 20): the full copy with ✓ 1 and the red line stays on screen through two sentences before the end board. |
| Screen 3: "yellow" / "orange" labels at normal size | Yes | `figures.tube`: the `sm` class is gone from both. They are readable at 360 and clear the right edge. "a few drops :" stays small. |

No fix was refused.

## 2. Checks I ran

- `validate.py c12-chem-d-block-01`: PASS, 0 errors, 0 warnings, 10 voice clips.
- `compare.py c12-chem-d-block-01`: PASS, 0 errors, 0 warnings (2 peers).
- Freshness: `index.html` 18:09:42. Every sheet is newer: 390x844 18:10:49/51, 360x640-wrong 18:11:51/54, 1280x720 18:12:49/50. No rebuild needed.
- `report.json` ×3: all finished; errors, overflow, hidden and sizeChanges are all empty. The ask is found in every run; the wrong-first run taps "OH^{−} ions : a base", then the right one.
- Contact sheets: I looked at all six (`sheet0`, `sheet1` × 3 sizes), plus single screens `390x844/11_1-1-end.png` and `1280x720/11_1-1-s03.png`.
  - Question card fits at 360 with all four options. The underlines and the highlight land on the right words.
  - At the ask (all sizes) the tube is yellow, with CrO_4^{2−} and a red "?". After the wrong tap (360 `09`, `10`) it stays yellow. The orange state, Cr_2O_7^{2−} and H^{+} appear only after the right answer (`11_after-s02`). Nothing is given away.
  - Charges, subscripts and the arrow render cleanly at every size; no raw `_ ^ {`. No Devanagari. The options are one line each at 360.
  - The s03 copy at 360 and 390 fits under the figure with room to spare.

## 3. The copy, marked against the teachers' model answer

| Model answer line | On the copy? | Note |
|---|---|---|
| Answer : (D) HCl solution | Yes, s03 at 3.05, green, [1] | Same string, character for character. Last, as guide §2 says for an MCQ. |
| Solution : | No | A label with no mark; guide §2's MCQ layout leaves it out. |
| The yellow chromate ion changes to the orange dichromate ion when the solution is acidified : | Yes, s03 at 0.25, wrap | Same string. |
| 2CrO_4^{2−} + 2H^{+} → Cr_2O_7^{2−} + H_2O | Yes, s03 at 1.05 | Same string; true minus and →. 29 characters as rendered, so no break needed (guide §2's own MCQ sample writes it on one line). |
| ∴ The liquid present must supply H^{+} ions, i.e. it is HCl solution. | Yes, s03 at 2.2, wrap | Same string. |

- Extra on the board: the red trap line, which carries no mark, comes after the answer line and is a true statement. Marks: 1 on the copy, 1 for the question.
- The question text and the four options match `question.json` exactly once the `[[…]]` marks are stripped (checked in Python).

**Numbers recomputed (Python).**
- 2CrO_4^{2−} + 2H^{+} → Cr_2O_7^{2−} + H_2O: atoms Cr 2/2, O 8/8, H 2/2; charge −2 / −2. Balanced.
- Cr is +6 in both ions, so this is not a redox change and acid alone does it.

**Facts.**
- Chromate is yellow and dichromate is orange (guide §7.8).
- HCl is the only acid among the four options. NaOH is a base. NaHCO_3 solution is mildly basic (pH about 8.3).
- Methyl orange is an indicator: it is yellow above pH about 4.4 and does not convert chromate. The `dye` nudge, the red line and the remember point are all true.

**The ask.** The right option is "H^{+} ions : an acid". "OH^{−} ions : a base" stands for options (A) and (C); "Its own colour : a dye" stands for (B). Both are real mistakes, and their nudges are correct and do not give the answer.

## Notes (no fix)

- `390x844/11_1-1-end.png` (3x): the end card slides up over the last s03 board, half covering the red line, just before the board turns to the end board. This is one frame caught mid-transition at 3x. At real speed (scratch frames 20 → 21) the copy is complete before the flip. It is the shared-player behaviour round-1 screen already noted; it is not a lesson fix.
- `1280x720/11_1-1-s03.png` (3x): the red line starts while the pen is still finishing the answer line. That is the 3x test speed. At real speed (scratch frame 18) the answer line is complete before the red line starts.
- At about 99 s the main path is near the 100 s limit. Check the real length when the voice is recorded.

## Remaining problems

None.

Final verdict: PASS
