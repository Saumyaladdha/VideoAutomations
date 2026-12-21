
## Changes made (round 1)

Reviews applied: `review/round-1-examiner.md`, `review/round-1-content.md`, `review/round-1-screen.md`.

**Examiner**
1. s02, the part (i) `given`: **not applied.** In the `numerical` format, `validate.py` makes it an error for the first `given` to come after the first marked line, and part (i)'s `point` carries [1]. The writer may not edit `pipeline/`. The block stays as a small, unmarked Given that adds no fact. It is logged under Needs in `plan.md` as a validator change, so it can go once part (i) may open with its point (guide §2, Ch 1 Q5).
2. s07 `ok_say[1]` and `far_say[1]`: now "about 4.8 × 10^{−3}, and the exact working gives 4.89 × 10^{−3} atm", in hi, dev and en.

**Content**
1. s07: every `ऐटम` in `dev` is now `ए टी एम` (`say[2]`, `ok_say[1]`, `ok_say[2]`, `far_say[1]`).
2. s07: the rounded product is 4.8; see examiner 2. The value line moves to `ok:1.88` to match the longer sentence.
3. s03 `say[1]` now gives the right reason: benzene has no O–H and no O whose lone pair could take an H-bond. The `solv` nudge is rewritten as asked and ends "phir socho". The board line is unchanged and moved to 1.3.
4. s04 and s08: both open with "Ab part (ii) padho…" / "Ab part (iii), aur isme kya poocha hai…". s04's narration sentence ("Copy me heading likho, phir Given…") is removed. **The asked timings (heading at 0.1 and 0.15) were not used.** A `heading` sets the board's lowest scroll point (LIVEMIN in `engine.js` `ensure`), and `peek()` cannot move above it. Every underline Sir makes on the card after the heading would therefore be off screen, which is what the screen review found in s05 and s10. Instead, the card is read and marked first: about 13 s, which is the 10 to 15 s read of exam-first.md. Then the heading and the Given are written as Sir says them:
   - s04 `say[3]` "Given me T kelvin me likho: 25 plus 273, yaani 298 K": heading 3.05, Given 3.8.
   - s08 `say[3]` "…S_x, yaani x kitna hai": heading 3.55, Given 3.85.
   - s08 `say[4]` is shortened to "Yaad rakho, molar mass nahi, formula poocha hai." The red line is written at 4.4.
5. s09 `say[4]` is now "Ye line half mark ki hai.". The s08 red line is now "Asked : formula S_x, not just molar mass" (39 characters), so M_2 is not named early.
6. s10 `say[1]` is now "…sulphur ka atomic mass bhi deta hai, yaani ek mole sulphur atoms ka mass." The `z` nudge is now "16 sulphur ka atomic number hai, atomic mass nahi." / "Question me atomic mass diya hai, use dekho, phir socho." (hi, dev and en).
7. s01 `say[1]` and `say[2]` are reworded as asked. Sir no longer says "then the formula", so the board line is now "Count the particles first" (at 1.65).
8. Riya and Aman are now Neha and Kabir in `hook.text`, `intro[0]`, s05 `say[0]`, the `two` nudge and the `three` praise.
- Nit: the s09 `say[1]` subtitle now reads "w_1 gram me hai".
- For the orchestrator: content's note on the estimate "Correct!" title is a player issue, listed under Needs.

**Screen**
1. The part (i) `point` is moved out of s03's `ok:` timings into a new one-sentence scene `s03b` ("Ab copy me part (i) ka answer aise likho…", point at 0.45), after the answer card closes. Checked at 360x640 (`18_2-0-s04.png`): the head "Ethanoic acid forms dimers in benzene" and its ✓1 are fully visible below the dimer.
2. [player] The "Correct!" title on the estimate's far path: not a lesson fix; listed under Needs in `plan.md`.
3. [player] "Lock my guess" below the fold at 360x640: listed under Needs.
4. [player] The "Earlier boards" tab covers the board's top line: listed under Needs.
5. [player] The s01 card label: the lesson stopgap is applied (`"label": "CBQ · Teachers' bank"` on the s01 `question` item). "5 MARKS" now fits at 390 (`03_0-0-s01.png`). The late card at 360 is listed under Needs.
6. The s04 Given now has no-break spaces inside "L atm K^{−1} mol^{−1}". The only break is after "0.082", and the unit fits the half-width box at 360 and 390.
7. s10: the off-screen `mark` on `am` is removed. A blue line "Atomic mass of S = 32 g mol^{−1}" is written as Sir says it (1.45), before the ask, so the `z` nudge points at something on screen. Checked at 360x640 (`51_3-2-end.png`): "For S_x : 32 × x = 256", "x = 256/32 = 8" and "∴ Molecular formula of sulphur = S_8 ✓1" are all visible.
- Also: s05's highlight of `diss` is removed. It fell after the s04 heading, so it was never seen (content's note for the screen reviewer).

**Checks after the fixes**
- `validate.py`: PASS, 0 errors, 2 warnings (part ii / iii "leans on the part before"; justified in `plan.md`: the bridges were asked for and each names its own part), 27 voice clips.
- `compare.py`: PASS, 0 errors, 0 warnings.
- `build.py`: built.
- `test.js` 390x844: PASS (asks=4, errors=0, overflow=0, hidden=0, sizeChanges=0).
- `test.js` 360x640 --wrong: PASS (asks=7, errors=0, overflow=0, hidden=0, sizeChanges=0).
- `test.js` 1280x720: PASS (asks=4, errors=0, overflow=0, hidden=0, sizeChanges=0).
- Contact sheets were checked at all three sizes.
- `export_script.py`: `script.md` written.

## Round 1
- Examiner: PASS: every mark-earning line of the model answer is on the copy, marks add to 5, all numbers correct; two non-blocking notes (s02 Given in part (i), s07 spoken 2 × 10^{−4} × 24 called 4.89) (review/round-1-examiner.md)
- Content: FIX: board correct; voice had "ऐटम" for atm and the 4.8/4.89 slip, wrong reason in the benzene nudge, late heading/Given in s04/s08, trap said three times, s10 "atom mass" wording, s01 over-promise, repeated student names (review/round-1-content.md)
- Screens: FIX: part (i) point hidden under the dimer at 360 [lesson]; R's unit split; off-screen s10 mark; player issues (far guess "Correct!", "Lock my guess" below the fold at 360, "Earlier boards" tab, late s01 card) (review/round-1-screen.md)
Fixes for the writer:
1. s07: atm as "ए टी एम" in dev; say "about 4.8 × 10^{−3}, exactly 4.89 × 10^{−3} atm".
2. s03: right reason benzene cannot H-bond (no O with a lone pair); rewrite the `solv` nudge.
3. s04, s08: bridge "Ab part…", write heading and Given as Sir says them; drop the narration sentence.
4. s08/s09: say the (iii) trap once; red line without M_2.
5. s10: "atomic mass" wording; nudge points at something visible; replace the off-screen `am` mark.
6. s01: no promise of a formula and ∴ line for every part.
7. Rename Riya/Aman.
8. s03: write the part (i) point after the answer card closes.
9. s04 Given: no-break spaces in "L atm K^{−1} mol^{−1}".
10. (examiner, optional) s02: drop the part (i) Given.
Verdict: FIX

## Round 2
- Final review: PASS: every round-1 lesson fix landed; examiner 1 (part (i) Given) refused for a valid validator reason and logged in plan.md Needs. validate PASS (0 errors, 2 bridge warnings), compare PASS, three fresh test runs clean, all 13 contact sheets checked. Copy matches the model answer line by line, marks 1 + 2 + 2 = 5, every number recomputed (174; 1.333 × 10^{−4}; 6.67 × 10^{−5}; 4.89 × 10^{−3} atm; 256 g mol^{−1}; x = 8, S_8). (review/round-2-final.md)
- For the orchestrator, not the writer: [player] "Lock my guess" below the fold at 360x640 (`asks.js` `ASKX.estimate`) and "Correct!" on the estimate's far path (`runtime.js` `runAsk`) are still open and not yet in KNOWN-ISSUES.md; fix or log them before video.
Fixes for the writer: none.
Verdict: PASS

## Colour pass
Figure `dimer` (fig_dimer.py, colours only; geometry, words, timing and data-p unchanged):
- m1, left ethanoic acid molecule: blue (`s1` bonds, `t1` atoms)
- m2, right ethanoic acid molecule: orange (`s2` bonds, `t2` atoms)
- hb, the two dotted hydrogen bonds: purple (`s5`; was a hard-coded blue stroke)
- lbl, "2 molecules → 1 particle": green (`t3`, was `lb g`)
The figure appears only after the praise of ask s03, so no colour gives the answer away. validate, build and the three test.js runs pass.

## Visual rework
Rule: `pipeline/rules/visual-first.md`. The lesson had no generator script, so `lesson.json` was edited directly. The three new figures are made by `fig_visual.py`; run `python3 fig_visual.py --write` to check them and write them back into `lesson.json`. `fig_dimer.py` is unchanged apart from its docstring.

**Opening (spot the mistake, its own game in Chemistry):** `style.opening` is now `wrong-answer-first` and `style.hook` is now `common-mistake`. The carbonyl and d-block lessons both open `given-first`.
- s01: the new figure `bench` shows the question's three vessels, drawn one at a time as Sir tells the situation in three short sentences:
  - (i) a teal flask of ethanoic acid in benzene;
  - (ii) a blue 2-litre beaker of K_2SO_4 with a thermometer at 25 °C;
  - (iii) a gold beaker of sulphur in benzene, with a thermometer showing the 0.512 K drop.
- Sir no longer reads the card. As he names them, he marks "2 L of solution", "25 °C" and "lowered by 0.512 K" on it.
- s01b: Neha's copy has four lines. The student marks each one ✓ or ✗ (`examine`):
  - T = 298 K ✓
  - C = w/M without dividing by 2 L ✗
  - ΔT_f = 0.512 + 273 ✗
  - K_f ✓
- Both slips come back later: the C slip at the s06 pick, the 273 slip in s08.

**Pictures (one visual anchor per main idea):**
- `dimer` (part i) is now pinned from the start of part (i). One acid molecule (m1) appears as Sir names ethanoic acid and glows on "–COOH". The second molecule, the H-bonds and "2 molecules → 1 particle" still appear only after the s03 ask, so nothing gives the answer away.
- `ions` (part ii) is new: the 2-litre beaker, one K_2SO_4 unit, and a thermometer label that swaps from 25 °C to 298 K as Sir converts. After the tiles ask, the unit swaps into 2 K^+ (orange) and 1 SO_4^{2−} (green), with "3 particles, i = 3". The status line shows "n = w/M" and then "C = n ÷ ?".
- `s8` (part iii) is new: the gold sulphur beaker with its 0.512 K drop. s10 zooms in on one molecule ("S_x = 256"). After the ask, that label swaps into the S_8 crown of 8 atoms, with "8 × 32 = 256 : S_8".
- A sticky note "Why 1000?" (s09) and a few glow/status items fill the stretches where nothing new appeared for more than 10 s.

**Interactions:** 4 asks became 8 (limit for 5 marks: 5 to 8). The kinds run examine · tiles · mcq · tiles · pick · estimate · catch · mcq, with no special kind twice in a row.
- New, s02 `tiles`: "i ≈ 0.5: the particles have… doubled / halved / same". It replaces two sentences of Sir explaining.
- New, s06 `pick`: "To get C, n is divided by what? Tap it." The student taps 2 litres, 298 K or the ions on the beaker. This replaces "Dhyan do, ye n hai, C nahi…".
- New, s08 `catch`: tap the words on the card that say what part (iii) asks for (molecular formula of sulphur (S_x)). This replaces Sir's highlight and his "Yaad rakho" sentence. The heading, the Given and the red "Asked" line are now written at the praise.
- Kept: the s03 reason mcq, the s05 particle tiles, the s07 estimate and the s10 next-line mcq. All copy lines, their marks (1 + 2 + 2 = 5) and every number are unchanged. The Neha/Kabir framing is gone (hook, intro, s05).
- Parts (ii) and (iii) no longer open with "Ab…", so each part stands on its own. That clears the two bridge warnings.

**Length:** main path before 362 s, after 360 s (limit 440 s for 5 marks).

**Not done in the lesson (player, for the orchestrator):** two `[player]` issues.
- In `setBoard` (`engine.js`), the "carried figure" logic shows the next section's figure box at once even when it is a different figure. A section whose `fig` came at `ok:` therefore got an empty box flagged as hidden. Workaround: every section's figure now sits at the start of its section.
- A `draw` block gets no palette colours, because `.s1…`, `.f1…` and `.ln` are scoped to `.tank svg` in `blocks.css`.

**Checks:**
- validate: PASS, 0 errors, 0 warnings.
- compare: PASS, 0 errors, 3 variety warnings:
  - pick in 2 of 3 Chemistry lessons;
  - device "why" in 2 of 3;
  - device "where-on-figure" in 2 of 3.
- build: built.
- test 390x844: PASS (asks=8, errors=0, overflow=0, hidden=0, sizeChanges=0).
- test 360x640 --wrong: PASS (asks=15).
- test 1280x720: PASS (asks=8).
- The 390 and 360 contact sheets were checked.
- `script.md` re-exported.
- No voice yet. This needs a fresh review round before voice.

## Changes made (visual review)

Applied every fix of `review/round-v1-visual.md`. The teachers' copy lines, marks (1 + 2 + 2 = 5) and every number are unchanged.

1. **s01b praise no longer gives away the s06 pick.** The `ok_say` is now "Zabardast, dono galat lines pakdi!" / "Kyun galat hain, wo apni copy likhte waqt tum khud dekhoge." (hi/dev/en). The per-line nudges are kept.
2. **s04: Sir no longer reads the data.** `say[0]` and `say[2]` are replaced by one story line: "Is 2 litre beaker me chammach bhar se bhi kam K_2SO_4 ghula hai, itne se salt se kitna osmotic pressure banega?". The marks w2/vol/mm are at 0.3/0.5/0.7 and op at 0.9. diss stays at 1.2. rr (2.05) and temp (2.15) are on the kelvin line (now `say[2]`). The heading is at 2.3, the swap to K at 2.5 and the Given at 2.7.
   - Timing note: every question-card mark now comes before the part heading, and the swap comes before the Given. With the marks after the heading, or the swap after the Given, the 360 board stopped gliding in s06: the "n = …" line stayed under the subtitles. The player's view logic causes this; no player change was made.
3. **s02 and s08 no longer re-read the question.**
   - s02 `say[0]`: "Pehla flask: benzene me ethanoic acid, aur i aaya sirf 0.5." It adds a pulse of m1 at 0.5.
   - s08 `say[0]`: "Teesra beaker: sulphur benzene me, aur thermometer bas 0.512 K neeche gaya."
   - s08 `say[1]` now ends "…isliye isme 273 nahi jodte, Neha yahin chooki thi." Its longer line left about 11 s with nothing new on the board (validate warning), so it adds a pulse of `drop` at 1.45.
4. **s09 has something to look at.** It pulses `drop` at 2.3 and adds the status "Small drop → few particles → heavy molecule" (blue). The status is at 3.85, just after "= 256 g mol^{−1}" is written at 3.75, instead of the suggested 3.5, so it follows the 256 line rather than coming before it. `say[4]` ("Ye line half mark ki hai.") is dropped.
5. **Daily-life analogy.** `fig_dimer.py` has a new part `pair`: two gold shoes (s7/f7) in a green dashed loop, labelled "2 shoes → 1 pair" (t3, 19 px).
   - To make room, the figure is now 400 × 196 and the ring was moved up. The script's checks pass; the giveaway-word check skips only the analogy part.
   - The s03 praise is now four lines: "Sahi pakda!" / "Do molecules do hydrogen bonds se judkar dimer bante hain." / "Jaise do joote milkar ek jodi gine jaate hain." / "Lagbhag saare pair ban jaate hain, isliye particles nearly half aur i close to 0.5."
   - "Sahi pakda!" is its own entry because validate needs one sentence per entry.
   - The board timings are m2 ok:1.3, hb ok:1.6, lbl ok:1.85 and pair ok:2.2, so the shoes appear on the analogy sentence.
6. **Long talk trimmed.**
   - s07 `ok_say` is down to two sentences, and its writes are re-timed to ok:0.6/0.9/1.3/1.8.
   - `end.say[1]` is now "Exam tip: har part me Given, Formula, aur unit ke saath therefore line." (`card_at` 1.3, `remember_at` 2.15/2.65/3.4).
   - `end.say[0]` closes Neha's story with "Dekho, Neha ki dono galtiyan tumne pakdi, aur teeno answers khud nikale." This is reworded from the suggested "Neha ke do marks tumne bacha liye": each slip costs more than one mark (a wrong C loses the ½ C line and the 1-mark ∴ line), so "two marks" would be inexact.
7. **s03b point is word for word the model answer.** The text is "Ethanoic acid molecules associate in benzene to form dimers through hydrogen bonding, so the number of solute particles is reduced to nearly half. Hence, the van't Hoff factor is close to 0.5." The head is "Association (dimer formation)" and the mark is 1.
   - Sir's line now says "head me association, phir dimers through hydrogen bonding".
   - The point appears at 0.15 so the board glides at once: at 0.45 it left the previous line under the 360 subtitles.
8. **`bench` is pinned with `"size": "s"`** in s01. At 360x640 the "Neha's answer" header and all four copy lines with their ✓/✗ boxes are fully visible while the examine is open (`test/360x640-wrong/06_ask-s01b.png`, `08_ask-s01b.png`).

**Length:** the main path is about 760 words, about 330 s (limit 290 to 440 s for 5 marks). There are still 8 asks, in the same kinds and order.

**Checks:**
- validate: PASS, 0 errors, 0 warnings.
- compare: PASS, 0 errors, 1 variety warning (device "why" in 2 of 3).
- build: built.
- test 390x844: PASS (asks=8, hidden=0).
- test 360x640 --wrong: PASS (asks=15, hidden=0).
- test 1280x720: PASS (asks=8).
- `script.md` re-exported.
- Earlier test runs failed only because the machine was overloaded (load average up to 125, Chrome "detached frame" errors). The final runs above are clean.

**Still open (player, for the orchestrator):** the items from the visual review: "Lock my guess" sits below the fold at 360 (s07); the "Earlier boards" tab covers the top label of a pinned figure; the question card is clipped mid-line while it scrolls. A new one: at 360 the board stops gliding when a question-card mark follows the part heading. The lesson works around it.

## Visual rework check

Final checker (did not write or fix the lesson). Read `visual-first.md`, `schema.md`, `figure-guide.md`, the Chemistry guide, `lesson.json`, `question.json`, `review/round-v1-visual.md`, `fig_dimer.py` and `fig_visual.py`.

**The 8 fixes of `round-v1-visual.md`: all landed in `lesson.json`.**
1. s01b praise is "Zabardast, dono galat lines pakdi!" / "Kyun galat hain, wo … tum khud dekhoge."; it no longer names the 2 litres or the 273.
2. s04 opens with the "chammach bhar se bhi kam K_2SO_4" story line; Sir no longer reads the data. Marks w2/vol/mm/op at 0.3/0.5/0.7/0.9, heading 2.3, swap to K 2.5, Given 2.7.
3. s02 and s08 open with "Pehla flask…" and "Teesra beaker…"; s08 ties the 273 slip back to Neha.
4. s09 pulses `drop` and shows the status "Small drop → few particles → heavy molecule" after 256 is written; "Ye line half mark ki hai" is gone.
5. The `pair` part (two shoes, "2 shoes → 1 pair") is in `dimer` and appears at `ok:2.2` on the analogy sentence.
6. s07 praise is two sentences; the end tip is shortened and closes Neha's story.
7. The s03b point is word for word the model answer; head "Association (dimer formation)", mark 1.
8. `bench` is pinned with size "s"; at 360x640 the "Neha's answer" header and all four lines with their boxes are fully visible during the examine (`test/360x640-wrong/07` to `09`).

**Checks run now**
- `validate.py`: PASS, 0 errors, 0 warnings, 8 asks (examine · tiles · mcq · tiles · pick · estimate · catch · mcq).
- The four figures in `lesson.json` are identical to `fig_dimer.svg`, `fig_bench.svg`, `fig_ions.svg`, `fig_s8.svg`.
- `index.html` (19:23) and the three test runs (19:27 to 19:34) are newer than `lesson.json` (19:23), so nothing was rebuilt. The three `report.json` files: finished, errors 0, overflow 0, hidden 0, sizeChanges 0 (asks 8 / 15 / 8).
- Looked at all 4 sheets at 390x844 and all 5 at 360x640-wrong, and the full 360 frame `23_after-s03.png`.

**Confirmed**
- Picture first: the three vessels are drawn one by one in s01, and the first playable moment is the examine of Neha's copy.
- Sir does not read the question in s01, s02, s04 or s08; he tells the situation and marks the deciding phrases.
- The student is busy: 8 asks of different kinds, none twice in a row; every main idea has its picture (dimer, ions, S_8 ring).
- Copy and marks match `question.json` line by line: (i) 1; (ii) i = 3 line, Formula ½, n and C ½, π line, ∴ 4.89 × 10^{−3} atm 1; (iii) Formula ½, M_2 = 256 g mol^{−1} ½, 32 × x = 256, x = 8, ∴ S_8 1. Total 5. Numbers and figures (two H-bonds O–H···O=C, 2K^{+} + SO_4^{2−}, ring of 8) are right.
- No answer before its ask: the second molecule, H-bonds, labels and shoes come at `ok:`; the ions and "3 particles, i = 3" at `ok:`; the C line, the π lines, the "Asked" line and the S_8 ring at `ok:`; "S_x = 256" only after 256 is written.
- Nothing broken on screen at 390 or 360.

**Not lesson fixes (player, for the orchestrator)**
- "Lock my guess" is below the fold at 360x640 (`38_ask-s07.png`); not yet in KNOWN-ISSUES.md.
- The estimate's far path is titled "Correct!" (`40_2-3-s07-far.png`).
- The "Earlier boards" tab covers the top of a pinned figure for a moment (390 `30_after-s08.png`); already in KNOWN-ISSUES.md.

**Status:** no voice is recorded yet (build: 46 clips, 0 with audio). The script is ready for voice.

Fixes for the writer: none.

Verdict: PASS
