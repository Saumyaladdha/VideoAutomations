# Screen review: c12-chem-carbonyl-01, round 1

Reviewer: screen-reviewer (fresh agent, did not write the lesson).
Runs looked at: `test/360x640-wrong` (sheet0 to sheet3, 39 screens), `test/390x844` (sheet0 to sheet2, 30 screens), `test/1280x720` (sheet0 to sheet2, 26 screens). I also opened these single screens: 360 `15_0-2-s03`, `27_1-0-ask`, `35_2-0-ask`, `37_3-0-s07`; 390 `21_2-0-s06`.
Earlier rounds: none. There is no `review.md` and no earlier file in `review/`.

All three `report.json` files say `finished: true`, with no errors, no overflow, nothing hidden and no size changes. Every ask was found. The 360 run took each wrong option once.

## Checks

| Item | Result |
|---|---|
| Text cut off, overlapping or past the edge | ✓ Board lines, option tiles, the Riya/Aman cards and the long question card all fit at 360. The longest line, s05 `C_6H_5C(CH_3)=N–NH–C_6H_3(NO_2)_2 + H_2O`, ends about 10 px before the ✓½ at both 390 (`21_2-0-s06`) and 360 (estimated from `27_1-0-ask`). It is tight but not touching. |
| Reaction arrows, conditions over and under the arrow | ✓ `H^+` over the arrow (s05), `→` at the end of the s06 left side, and `KMnO_4` over with `drastic oxidation` under (s07) are drawn correctly and do not collide (360 `37_3-0-s07`). |
| Structures and their labels | ✗ At 360 and 390 the figure text is about 6 to 7 CSS px: the compound names, the arrow conditions and the atom labels on the hydrazone. See fix 1. |
| Long question card | ✓ Sir reads it all in s01 with underlines. It pushes the rest down but is not cut off. A part heading starts each reaction on a fresh board. |
| Crowded screen under a figure | ✓ Sections 2 to 4 each have one figure and two or three lines. |
| Empty board while Sir talks | ✓ |
| Figure physically right | ✓ Acetophenone, the 2,4-DNP hydrazone (C=N–NH, two NO_2 groups at 2 and 4), sodium benzoate (–C(=O)–O–Na) and benzoic acid are all correct. |
| Answer visible before its ask | ✓ s02 shows the two candidate A's (this is the ask itself), and `A = …` is written only in the praise. Nothing before the s03 ask names CHI_3. The arrow in the s06 figure reads `NaOH + I_2` with no coefficients, and before the ask the status line shows only the right side. `4NaOH` appears only in the praise. |
| Devanagari on screen | ✓ None |
| Answer card covering the thing asked | ✓ The s06 card leaves the figure and the `Right side :` line visible. The s03 card leaves the notes and Riya's line visible. |
| Options wrap badly | ✓ `C_6H_5COONa`, `CH_3I` and `CHI_3` fit on one line in their tiles at 360. |
| Jumps or vanished lines | ✓ No lines are lost. The s06 status line changes from `Right side : …` to `Na : 1 + 3 = 4, so 4NaOH` as a status line should. There are two small motion notes below. |

## Problems

1. **Figure text is unreadable on a phone (s05 r1, s06 r2, s07 r3).** Screens: 360 `26_1-0-s05`, `27_1-0-ask`, `28_2-0-s06`, `35_2-0-ask`, `36/37_3-0-s07`, and the same screens at 390 (`20_1-0-s05`, `22_2-0-s06`, `27/28_3-0-s07`).
   - The figures are about 520 units wide (`fig_r1.svg` 529×250, `fig_r2.svg` 529×250, `fig_r3.svg` 512×233). On a 320 px board they shrink to about 0.6.
   - As a result, the `--label` names (font 12) come out at about 7 px:
     - "Acetophenone"
     - "Acetophenone 2,4-dinitrophenylhydrazone"
     - "Sodium benzoate"
     - "Benzoic acid"
   - The arrow conditions (font 11) come out at about 6.5 px: "2,4-DNP", "NaOH + I_2", "KMnO_4", "drastic oxidation".
   - In r1 the hydrazone's NO_2 / NH / N atom labels are just as small.
   - In the teachers' model answer the names under the structures are part of each drawn reaction, so the student must be able to read them.
   - The names also sit about 45 px below the short acetophenone structure, which leaves a band of empty space inside the figure.
   - `KNOWN-ISSUES.md` already records small figure labels at 360 for the shared player. This lesson can fix it in its own figure files without touching `subjects/chemistry/tools/`.
2. **The ½ lines are still being written when the next scene starts (s02, and the section ends of s05 and s07).**
   - 360 `15_0-2-s03` and 390 `12_0-2-s03` show `A = C_6H_5–CO–` still being drawn while Sir has moved on to "Ab B dekho: NaOH aur I_2". The write is set at praise 2.8, near the end of the last praise sentence.
   - At 360 the s05 hydrazone line is half written on the last screen of the section (`27_1-0-ask`, "To pehli reaction poori hui"). The next screen is already the new board. The s07 line is likewise unfinished on `37_3-0-s07`.
   - The test runs at 3x, so part of this lag comes from the test speed. The s02 spill-over shows at both phone sizes, though.

## Notes for the pipeline (not lesson fixes)

- **"Earlier boards" chip over the part heading.** When the board scrolls inside a part, the chip covers the part heading: 360 `35_2-0-ask` hides "THE YELLOW PRECIPITATE". During the glide into part 2 it also covers question text (360 `25_1-0-s05`). This is a shared player issue for `KNOWN-ISSUES.md`.
- **Board glides back up at the start of s03.** At 360 (`14` → `15/16` → `17`) the board glides up to the question card to highlight "yellow precipitate 'B'", then glides back down for the ask. The motion is smooth and nothing vanishes, so it is acceptable. If round 2 wants less motion at 360, the highlight could be dropped.

Screen verdict: FIX

1. **Make the figure text readable at 360 (s05 `r1`, s06 `r2`, s07 `r3`).** Do this in the lesson's own `fig_r1.sh`, `fig_r2.sh` and `fig_r3.sh` by post-processing the SVG they write, for example with a `sed` after the tool call:
   - Raise the name labels from `font-size="12"` to about 20.
   - Raise the arrow conditions from `font-size="11"` to about 17, and the subscript tspans to match.
   - Grow the viewBox height by the extra label height so nothing is clipped.
   - In r1, split "Acetophenone 2,4-dinitrophenylhydrazone" into two lines ("Acetophenone" / "2,4-dinitrophenylhydrazone", two tspans) so it stays inside the product's width.
   - If the tool's layout allows it, move the labels up closer to the structures.
   - Rebuild and re-run the 360 test, then check `26_1-0-s05` and `35_2-0-ask`: the names should be at least about 11 px and still clear of the bonds.
2. **Finish each ½ line before the scene moves on.**
   - In s02, move the `A = C_6H_5–CO–CH_3 (Acetophenone)` write from praise 2.8 to about praise 2.2.
   - In s05, move the hydrazone line from 2.45 to about 2.1.
   - In s07, move the KMnO_4 line from 2.3 to about 2.0.
   - These changes make each marked line complete on screen while Sir is still on it. Re-check 360 `15_0-2-s03`, the last s05 screen and the last s07 screen.
