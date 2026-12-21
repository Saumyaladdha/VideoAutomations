# Final review, round 2: c12-chem-solutions-01

Chemistry, Class 12, Ch 1 Solutions · 5 marks (1 + 2 + 2) · format numerical. I did not write or fix this lesson.

Read: `pipeline/steps/step09_review/README.md`, the `examiner`, `content-reviewer` and `screen-reviewer` agent specs, `subjects/chemistry/guide.md` §2, §3, §7, `question.json`, `lesson.json`, `script.md`, `review/round-1-*.md`, `review.md` (Changes made, round 1), `plan.md` (Needs).

## 1. Round-1 fixes: did they land?

| Round-1 fix | Landed? | Evidence |
|---|---|---|
| Examiner 1: drop the s02 `given` in part (i) | **Refused, good reason** | `validate.py` (format `numerical`, `given: required`) errors if the first `given` comes after the first marked line, and part (i)'s point carries [1]. The block is small, unmarked and adds no fact. Logged under Needs in `plan.md` as a validator change. Format only; no mark is affected. |
| Examiner 2 / Content 2: rounded product is 4.8, not 4.89 | Yes | s07 `ok_say[1]`, `far_say[1]`: "about 4.8 × 10^{−3}, and the exact working gives 4.89 × 10^{−3} atm" in hi, dev, en. |
| Content 1: "ऐटम" read as "atom" | Yes | 0 occurrences of ऐटम in `lesson.json`; dev uses "ए टी एम". |
| Content 3: right reason benzene cannot H-bond | Yes | s03 `say[1]`: "na O–H hai, na koi O jiske lone pair se H-bond ban sake"; `solv` nudge rewritten, ends "phir socho". |
| Content 4: write as Sir reads; bridges | Yes, with a justified change of timing | s04/s08 open "Ab part (ii)… / Ab part (iii)…". The heading comes after the card is read and marked (3.05 / 3.55), because a heading sets the lowest scroll point and later card marks would be off screen. Given at 3.8 (as Sir says "298 K") and 3.85. The narration sentence was removed. Screens confirm the card is visible while it is marked. |
| Content 5: trap once; do not name M_2 early | Yes | s09 `say[4]` "Ye line half mark ki hai."; red line "Asked : formula S_x, not just molar mass" (40 characters). |
| Content 6: atomic mass wording; nudge points at something visible | Yes | s10 `say[1]` "atomic mass … ek mole sulphur atoms ka mass"; `z` nudge "16 sulphur ka atomic number hai, atomic mass nahi." |
| Content 7: s01 no promise of formula and ∴ for every part | Yes | s01 `say[1]`/`say[2]` reworded; board line "Count the particles first". |
| Content 8: rename the students | Yes | Neha and Kabir; no "Riya"/"Aman" left. |
| Screen 1 [lesson]: point (i) hidden under the figure at 360 | Yes | New scene s03b writes the point after the card closes. 360x640 `18_2-0-s04.png`, 390 `12_2-0-s04.png`, 1280 `15_1-2-ask.png`: head, text and ✓ 1 fully visible under the dimer. |
| Screen 6 [lesson]: R's unit split | Yes | Given now breaks only after "0.082"; "L atm K^{−1} mol^{−1}" on one line at all sizes. |
| Screen 7 [lesson]: off-screen `am` mark | Yes | Mark removed; blue line "Atomic mass of S = 32 g mol^{−1}" written at s10 1.45, visible at every size before the ask. |
| Screen 5 (stopgap): chip pushed off the card | Yes | `label: "CBQ · Teachers' bank"`; "5 MARKS" visible at 360 (`04_0-0-s01.png`) and 390. |
| Screen 2, 3, 4, 5 [player] | **Not fixed** (shared player; the writer may not edit it) | Still seen in round 2; see section 4. Listed in `plan.md` Needs. Only "Earlier boards" is in `pipeline/KNOWN-ISSUES.md`. |

## 2. Checks run by me

- `validate.py c12-chem-solutions-01`: PASS, 0 errors, 2 warnings (parts (ii)/(iii) open with "Ab part…", the bridge round 1 asked for; acceptable). Pattern T T A:mcq T T A:tiles T A:estimate T T A:mcq, 27 clips.
- `compare.py c12-chem-solutions-01`: PASS, 0 errors, 0 warnings.
- `test/*/report.json`: all three runs finished; errors, overflow, hidden and sizeChanges are all empty; asks found 4 / 7 (wrong-first) / 4.
- Freshness: `index.html` 18:23:52; contact sheets 18:26 (390), 18:28 (360-wrong), 18:30 (1280). All newer, so I did not rebuild.
- I opened all 13 contact sheets (390 sheet0–3, 360-wrong sheet0–4, 1280 sheet0–3), and full-size 1280 `15_1-2-ask.png` and `42_3-2-end.png` and 360 `35_ask-s07.png`.

## 3. The copy against the teachers' model answer

| Model answer line (mark) | On the copy | Note |
|---|---|---|
| (i) dimers through hydrogen bonding, particles nearly half, hence i close to 0.5 (1) | s03b point [1] | Every keyword present. |
| (ii) Given w, M, V, T = 25 °C = 298 K, R | s04 given | Same values and units; kelvin before the formula. |
| K_2SO_4 → 2K^{+} + SO_4^{2−}, so i = 3 | s05 (after the tiles ask) | Balanced: K 2, S 1, O 4; charge 2(+1) + (−2) = 0. Counted on the board, not announced. |
| Formula : π = i (w/M)(1/V) RT (½) | s06 [½] | Stacked fractions. |
| n = 1.333 × 10^{−4} mol ; C = 6.67 × 10^{−5} mol L^{−1} (½) | s06, two lines, ½ on C | One step per line. |
| π = 3 × 6.67 × 10^{−5} × 0.082 × 298 = 4.89 × 10^{−3} atm | s07, two lines | Same order. |
| ∴ Osmotic pressure of the solution = 4.89 × 10^{−3} atm (1) | s07, green, [1] on the value line | Unit present. |
| (iii) Given w_2, w_1, ΔT_f, K_f | s08 given | Subscripts per guide §3. |
| Formula : M_2 = (K_f × w_2 × 1000)/(ΔT_f × w_1) (½) | s09 [½] | |
| M_2 = … = 256 g mol^{−1} (½) | s09, substitution + "= 256 g mol^{−1}" [½] | |
| For S_x : 32 × x = 256, so x = 256/32 = 8 | s10, two lines | |
| ∴ Molecular formula of sulphur = S_8 (1) | s10, green [1] | Ends at what is asked (guide §7.7). |

Marks on the copy: 1 + (½ + ½ + 1) + (½ + ½ + 1) = 5. No mark-earning line is missing; order and marks match the bank. Extra lines (s01 "Count the particles first", s02 note and small Given, s03 two blue cues, s07 "0.082 × 298 ≈ 24", s08 red trap line, s10 "Atomic mass of S = 32 g mol^{−1}") are small teaching cues, none marked and none wrong.

### Numbers recomputed (Python)

- M(K_2SO_4) = 2 × 39 + 32 + 4 × 16 = 174 ✓
- n = 0.0232/174 = 1.3333 × 10^{−4} mol ✓; C = n/2 = 6.667 × 10^{−5} mol L^{−1} ✓
- π = 3 × 6.667 × 10^{−5} × 0.082 × 298 = 4.887 × 10^{−3} (4.890 × 10^{−3} with C = 6.67 × 10^{−5}) → 4.89 × 10^{−3} atm ✓
- 0.082 × 298 = 24.44 ≈ 24 ✓; 3 × 6.67 × 24 × 10^{−5} = 4.80 × 10^{−3} ("about 4.8", as Sir now says) ✓
- Estimate: answer 4.89, zone ±0.5; slips i = 1 / 2 / 7 → 1.63 / 3.26 / 11.40, T = 25 → 0.41, n for C → 9.77 (× 10^{−3}): all outside the zone ✓
- M_2 = 5.12 × 25.6 × 1000 / (0.512 × 1000) = 256 g mol^{−1} ✓; x = 256/32 = 8 ✓; distractor 256/16 = 16 ✓
- Longest marked line "∴ Molecular formula of sulphur = S_8": 36 characters (< 40) ✓

### Asks

s03 mcq (dimer ✓; ionise, H-bond to benzene, molar mass halves: real mistakes, correct nudges) · s05 tiles (3 ✓; 1, 2, 7) · s07 estimate · s10 mcq (256/32 ✓; 256/16; stop at 256). None has its answer on the board before it: the dimer and point, the ion equation, the π lines and x/S_8 all appear only after the answer (checked on the sheets).

## 4. Screens

Lesson content renders cleanly at all three sizes: stacked fractions, powers of ten, SO_4^{2−}, the arrow, the marks column, the dimer figure. No Devanagari, no raw markup, no option wraps badly, no answer early. The round-1 lesson fixes are visible.

Still present, all in the shared player (not lesson fixes):
1. [player] 360x640 `35_ask-s07.png`: "Lock my guess" is below the card's fold (only the pause button shows). At 390 and 1280 it is visible. `asks.js` `ASKX.estimate` `setSheet` without `sz:"l"`.
2. [player] 360x640 `36_after-s07.png`, `37_2-3-s07-far.png`: the far-guess bubble is headed "Correct!" while Sir says "Koi baat nahi, guess door chala gaya". `runtime.js` line 175 always uses `tone:"ok"`; use `tone: /_far$/.test(fin) ? "no" : "ok"`.
3. [player] "Earlier boards · N" tab covers the top line (360 `20_2-0-s04.png`, `51_3-2-end.png`; 1280 `42_3-2-end.png` over "Formula : M_2"). Already in KNOWN-ISSUES.md.
4. [player] 360x640 `00`–`03_0-0-s01.png`, 390 `00`–`02`: empty board while Sir speaks his first sentence; the question card appears late.

Items 1 and 2 are not yet in `pipeline/KNOWN-ISSUES.md`. They affect every estimate lesson and cannot be fixed in `lesson.json`. They do not change a fact, a number or a mark of this lesson, and the main path at 390 and 1280 (the video sizes) is clean.

## 5. Remaining problems for this lesson

None that blocks. Non-blocking, for the record:
- s02: the small part (i) Given stays until the validator lets a theory part come before the first numerical part (plan.md Needs).

For the orchestrator (not the writer): fix player items 1 and 2 in `pipeline/player/`, or add them to `pipeline/KNOWN-ISSUES.md`, before this lesson goes to video.

Final verdict: PASS
