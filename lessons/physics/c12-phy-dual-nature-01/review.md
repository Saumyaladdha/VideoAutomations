## Changes made (round 1)

Reviews read: review/round-1-examiner.md (PASS, two optional notes), review/round-1-content.md (FIX, 5), review/round-1-screen.md (FIX, 6).

**Examiner (optional notes)**
- Hook/intro "one word … decides two marks": changed to "One idea behind “brighter” in part (iii) decides two of these four marks. Do you know what it changes?", and intro sentence 2 to "Inme se do marks ek hi idea par tike hain, brighter light kya badalti hai; chalo dekhte hain." I did not use the suggested wording ("brighter light does not mean more energy per photon"), because it gives away the s05 answer before the ask.
- s02 speech skipped 0.516 × 10^{15} → 5.16 × 10^{14}: the praise now says "0.516 into 10 to the power 15, yaani 5.16 into 10 to the power 14" before "about 5.2 into 10 to the power 14 hertz".

**Content**
1. [Blocking] s02: the `order` ask is replaced by an `examine` (device `be-the-examiner`). Kabir's copy is `ν_{0} = {φ_{0}/h}` ✓ · `ν_{0} = {2.14 × 10^{−19}/6.63 × 10^{−34}}` ✗ (1.6 dropped) · `ν_{0} ≈ 3.2 × 10^{14} Hz` ✗. Each line has a nudge for a wrong judgment, ending "phir socho". On the right answer Sir writes the correct copy one operation per line (`ν_{0} = {φ_{0}/h}`, then two `indent` lines with the 2.14 × 1.6 and 3.42 fractions, then `ν_{0} ≈ 5.2 × 10^{14} Hz`), then `Answer: (B) 5.2 × 10^{14} Hz` [1]. The praise keeps the 3.42 / 0.516 / +15 arithmetic. Checked in Python: 2.14 × 10^{−19}/6.63 × 10^{−34} = 3.228 × 10^{14} Hz (Kabir), 3.424 × 10^{−19}/6.63 × 10^{−34} = 5.164 × 10^{14} Hz. The slots sheet is gone, so screen fix 2 no longer applies to this lesson. plan.md is updated (marks table, copy table, variety rows, a "Round 1 revision" section), and compare.py has been run again.
2. [Important] s02: added a blue `write eq` "(i) hν_{0} = φ_{0}" at 1.6 and a red `write sm` "φ_{0} is in eV, h is in J s" at 2.5. "isiliye case ne" is now "isiliye passage me 1 electron volt joule me diya hai".
3. [Important] s06: the device is now `what-if`, since the options are outcomes.
4. [Important] Hinglish: end "tay karti hai" → "decide karti hai"; end "Brightness sirf photons ki ginti hai" → "Brightness bas photons ka number hai"; s04 "kaatti hai" → "cut karti hai"; s05 sentence 3 → "Agar same frequency par light bright ho jaaye, to har photon ki energy ka kya hoga?". The `dev` and `en` lines match.
5. [Minor] s06 sentence 2 now reads "Passage me diya tha: caesium ka work function 2.14 electron volt hai…". A blue `write sm` "φ_{0} = 2.14 eV (caesium)" appears at 1.35, so both numbers are on the board before the ask.

**Screen**
1. [lesson + player] s01: the (iii) sentence comes before the (iv) sentence ("Aur last part (iv) me photon ki energy 1.77 electron volt di hai."). `bright` is highlighted at 3.5 and `e700` underlined at 4.65. At 360 and 390 the card now scrolls downward only, and the (iii) highlight stays in view with (iv) at the end of s01 (360 `04_0-0-ask`, 390 `03`, `04`). The player part (a `mark` scrolls its piece above the caption) is not mine to change and is listed under Needs in plan.md.
2. [player] The slots rules cut through fractions. This no longer applies here because the slots sheet is gone. The same thing happens in the `copy` block: the row rule touches the fractions of Kabir's rows 1 and 2 (390 `08_ask-s02`). Listed under Needs as a player fix. I kept the stacked fractions, as guide §3 asks.
3. [lesson] s04: the line is split into `This is a straight line (y = mx + c)` and an indented `with slope {h/e}.` at 1.6, so h/e no longer sits alone (390 `20`, `21`).
4. [lesson] s04: the red `status` "−φ_{0}/e is the intercept, not the slope" is removed. Sir says it while the `−φ_0/e` label appears. The lesson's red lines are now the unit caution in (i) and the trap in (iii).
5. [lesson] s02: `thr` is highlighted at 0.4, and the board is written at 1.6 and 2.5 (fix 2 above). There is no slots sheet any more.
6. [player] The "Earlier boards" pill covers text during glides. This is a player fix and is listed under Needs. I did not edit `pipeline/`.

**Found while testing**
- s05 tile "unchanged" broke as "unchange / d" in the 26 px tile and pushed the "more" tile below the card (test: hidden "card: more" at 360 and 1280). The tile is now "same". The praise now says "yaani har photon ki energy utni hi rehti hai".
- The `copy` item now appears at 3.8. When it was written earlier, the finished handwriting pen of copy row 1 (`.pen` at left 100%, rotated) stuck out of the row, and test.js counted it as overflow until the mark boxes appeared. This is listed under Needs.

**Checks (round 1)**
- validate.py: PASS, 0 errors, 0 warnings, 25 voice clips. The main path is about 319 s (734 words), inside 200 to 320 s.
- compare.py: PASS, 0 errors, 1 warning ("same ending as c12-tir-three-liquids-01", answered in plan.md's variety table).
- build.py: built.
- test.js: 390x844 PASS · 360x640 --wrong PASS · 1280x720 PASS (no errors, no overflow, nothing hidden, no size changes). I looked at every 390x844 sheet and the 360x640-wrong sheets 0 and 1.
- export_script.py: script.md written.

## Round 1
- Examiner: PASS: every model-answer line on the copy, marks 1+1+1+1 = 4, all numbers check; two optional wording notes (review/round-1-examiner.md)
- Content: FIX: (i) gave the student no real decision (order ask), key points of s02 not written, s06 device, a few Hindi words (review/round-1-content.md)
- Screens: FIX: (iii) highlight off screen in s01, slots rules through fractions, "h/e" alone on a line, red status above (ii), idle board in s02, "Earlier boards" pill (review/round-1-screen.md)
Fixes for the writer:
1. s02: replace the `order` ask with an `examine` of Kabir's copy (1.6 dropped); write the correct copy on the right answer.
2. s02: write "hν_{0} = φ_{0}" and the red "φ_{0} is in eV, h is in J s" as Sir says them; "passage" instead of "case".
3. s06: device `what-if`.
4. Hinglish: "decide karti hai", "photons ka number", "cut karti hai", s05 sentence 3.
5. s06: "Passage me diya tha"; write φ_{0} = 2.14 eV before the ask.
6. s01: (iii) sentence before (iv) so the card scrolls downward only [lesson]; `mark` scrolls its piece into view [player].
7. s04: split "with slope {h/e}." onto its own indented line; remove the red status above (ii).
8. s02: highlight `thr` early so the board is not idle.
9. [player] slots row height and the "Earlier boards" pill: KNOWN-ISSUES.md.
Verdict: FIX

## Round 2
- Final review: PASS: every round-1 fix landed (player items logged); validate 0/0, compare 0 errors 1 answered warning; 10 fresh sheets at 3 sizes clean; copy matches the model answer line for line, marks add to 4, every number rechecked (review/round-2-final.md)
Fixes for the writer: none.
Before the video (not lesson fixes): the recorded voice is the pre-round-1 text (13 clips changed, s02_w0 has no audio). Run `python3 pipeline/run.py c12-phy-dual-nature-01 --from voice --to test`, then `check_speech.py`. Check s01 at 1280×720 in the video (player scroll to the (iii) highlight).
Verdict: PASS

## Colour pass
Figure `v0nu` only (made again with `fig_v0nu.py --write`). Only the colours changed. The geometry, words, data-p parts and timing are the same as before.
- Axes, "V_0 (V)", "0", "ν (Hz)": navy `ln`/`lb`, unchanged.
- The line V_0 = (h/e)ν − φ_0/e, both the solid part (`line`) and the dashed part produced back (`ext`): blue `s1`. It used to be red. This is a graph line, not a ray.
- ν_0 dot and its labels "ν_0", "5.2 × 10^14 Hz": orange `t2`.
- Slope triangle and "slope = h/e": green `s3`/`t3`. Was blue `lb b`.
- Intercept dot and "−φ_0/e": purple `t5`.
No ask uses this figure as its answer, so the colours give nothing away (the slope ask, "divide every term by e", is about the equation). validate, build and test.js at 390x844, 360x640 --wrong and 1280x720 all PASS.

## Changes made (round 1)

This is the review run after the colour pass. Reviews read: review/round-1-examiner.md (PASS, no fixes), review/round-1-content.md (PASS, 1 fix, notes A and B), review/round-1-screen.md (FIX, 2 fixes).

**Examiner**
- No fixes. The optional colour note says the green slope triangle is close to the green answer lines. I left it unchanged: the examiner does not ask for a change, figure-guide.md puts graph lines on `s1`/`s2`/`s3`, and the green "slope = h/e" means the same thing as the green `Answer: (C) {h/e}`.

**Content**
1. [Important] s05: added `{"type": "write", "text": "One photon: E = hν, frees one electron", "color": "blue", "size": "sm", "at": 1.35}` straight after the `bright` highlight, as the reviewer wrote it. It appears while Sir says "ek photon ki energy h nu hai" (390 `22`, `23`; 360 `28`, `29`). It stays on the board during the tiles ask (390 `24`; 360 `30` to `34`) and above the red trap line and point (iii) on `ok` (390 `26`; 360 `35`). It does not give the tile away: the student still has to see that ν is unchanged. Nothing in the voice changed, so no clip needs recording again for this fix.
- Note A (voice) is for the orchestrator. See screen fix 2.
- Note B (figure CSS order): not changed. Replacing `ray s1` with `ln s1` would not remove the order dependence, because `.tank svg .ln` (navy) and `.tank svg .s1` have the same specificity. That is the same pattern figure-guide.md gives (`ln s1 f1`). The built page renders the line blue, the ν_0 dot orange and the intercept dot purple at all three sizes (390 `19` to `21`; 360 `25` to `27`), and `fig_v0nu.py`'s own checks look for these classes. If the order of player.css and blocks.css ever changes, every coloured figure is affected, so it belongs to the player.

**Screen**
1. [player] The s01 `bright` highlight is below the view at 360×640 and 1280×720. I confirmed it in the new run: 360 `02` and `03` show only the passage to (ii), and the view reaches (iii) only at `04_1-0-s02`. I did not edit anything: the fix is in `pipeline/player/engine.js` (`peek()`), and `pipeline/KNOWN-ISSUES.md` is in `pipeline/`, which a lesson writer must not edit. I extended the existing entry under Needs in plan.md with the screens, the missing KNOWN-ISSUES entry and the all-blocks case the reviewer asked for. The orchestrator should log it in KNOWN-ISSUES.md or fix the player. The lesson part is already right: (iii) is read before (iv).
2. [voice → test] I did not record the voice again. That is step 6, run by the orchestrator (`python3 pipeline/run.py c12-phy-dual-nature-01 --from voice --to test`, then `check_speech.py`), and it uses the Gemini quota. The build still reports 25 clips, 24 with audio, and 1 with no audio yet (`s02_w0`). After recording, look again at s01 at 360 and 1280, and at the order of the figure parts in s04.

**Checks (this round)**
- validate.py: PASS, 0 errors, 0 warnings, 25 voice clips.
- compare.py: PASS, 0 errors, 1 warning ("same ending as c12-tir-three-liquids-01", answered in plan.md's variety table).
- build.py: built (25 clips, 24 with audio).
- test.js: 390x844 PASS (36 screens) · 360x640 --wrong PASS (48 screens) · 1280x720 PASS (36 screens). All three show no errors, no overflow, nothing hidden and no size changes. I looked at all three 390x844 sheets and at 360x640-wrong sheets 0 and 2.
- export_script.py: script.md written; the new line is at s05 "sentence 1.35".

## Round 1
- Examiner: PASS: every model-answer line is on the coloured-figure copy, marks 1+1+1+1 = 4, and every number checks; one optional colour note (review/round-1-examiner.md)
- Content: PASS: everything Blocking passes and the colour pass is correct; one Important fix, write the photon idea in s05 (review/round-1-content.md)
- Screens: FIX: the s01 `bright` highlight is below the view at 360 and 1280 [player]; the voice is stale, so the runs are timed on old clips [voice] (review/round-1-screen.md)
Fixes for the writer:
1. s05: write "One photon: E = hν, frees one electron" (blue sm, at 1.35) as Sir says it.
2. [player] s01: `peek()` must bring a marked piece of a tall question card into view; log it in KNOWN-ISSUES.md until it is fixed.
3. [voice] Record the 13 stale clips and the missing `s02_w0` again, then test again.
Verdict: FIX

## Round 2
- Final review: PASS: content fix 1 landed (390 `22` to `26`, 360 `28` to `35`); the player and voice items are not lesson fixes. validate: 0 errors, 0 warnings. compare: 0 errors, 1 answered warning. I looked at all 10 sheets at the three sizes, all newer than index.html, and the coloured graph is clean with nothing given away. The copy matches the model answer line for line, the marks add up to 4, and every number was recomputed (review/round-2-final.md)
Fixes for the writer: none.
Before the video (not lesson fixes):
1. Log the s01 highlight issue (360 `02`, `03`; 1280 `03`) in `pipeline/KNOWN-ISSUES.md`, which still has no entry for it.
2. Run `python3 pipeline/run.py c12-phy-dual-nature-01 --from voice --to test`, then `check_speech.py`.
3. Check s01 at 360 and 1280 again, and the s04 figure order and the end card in the video.
Verdict: PASS

## Visual rework
- **Opening (its own game, `style.opening: predict-first`):** a quick challenge before any explaining. Two short sentences draw the street lamp with its caesium photocell part by part (new figure `street`). Then two torches appear, dim blue and bright red, and the student taps the one that keeps the lamp OFF (`pick`, about 9 s after the intro). Dim blue is right because a 450 nm photon has 2.76 eV, which is more than 2.14 eV. The answer comes back in part (iv): the bright red torch fails because 1.77 eV is less than 2.14 eV. Sir no longer reads the case aloud. s03 tells it in three short sentences and marks `wf`, `dusk` and `bright` as he says them.
- **Pictures (4 new, in `fig_scenes.py`; `fig_v0nu.py` edited):** `thr` is an energy ladder for (i), where the photon bar just reaches φ₀ = 2.14 eV, so hν₀ = φ₀. `photons` is a before and after for (iii): dim light, 2 photons free 2 electrons; brighter light, 4 photons free 4 electrons; each photon's hν is the same. `wall` is the same ladder for (iv): the 1.77 eV bar stops "0.37 eV short" of φ₀, which names the trap in option (A). On `v0nu`, ν₀, the slope triangle and the intercept can now be tapped. The "slope = h/e" label is a separate part (`trl`) and appears only when the student finds it. Each figure was rendered and checked at phone width.
- **Interactions:** 4 asks became 6, all quick, and no kind repeats twice in a row: pick (which torch) · examine (Kabir's copy) · mcq (divide by e) · pick (tap where h/e is on the graph; this replaces Sir's 33 s "read the line" talk) · tiles (photon energy) · mcq (part iv). Every mark-earning decision stayed. Sir's talk was cut everywhere else.
- **Kept:** the teachers' copy word for word, marks 1+1+1+1 = 4, and the four sections, one per part. "parts" was added (i to iv, 1 mark each, with a carry line for (ii)), so a student can play one part on its own, as visual-first.md section 4 requires.
- **Main path:** about 319 s before (734 words, recorded 318 s) and about 287 s after (661 words), against the 320 s limit for 4 marks.
- **Checks:** validate PASS (0 errors, 0 warnings). compare PASS (0 errors, 1 warning: pick is in 5 of 8 lessons). build done (35 clips, 34 need voice: run `python3 pipeline/run.py c12-phy-dual-nature-01 --from voice --to test`). test.js 390x844 PASS (38 screens), 360x640 --wrong PASS (59 screens), 1280x720 PASS (39 screens), with no errors, overflow, hidden items or size changes. export_script done.
- **Needs a fresh review round** (step 9), because the scene ids changed (now s01 to s08).

## Changes made (visual review)

Applied every numbered fix of review/round-v1-visual.md. The teachers' copy, marks (1 + 1 + 1 + 1 = 4) and options are unchanged.

1. s06 giveaway: the slope triangle `tri` is now shown at `"ans"` with `trl`. In `fig_v0nu.py` the solid line is the tap target: `<g data-pick="tri">` wraps `line` plus a 26 px transparent copy of its path; `tri` no longer carries `data-pick`. The script's checks were updated (pick order line/nu0/icpt, triangle not a tap target); all physics checks pass; rewritten with `--write`.
2. s04 giveaway: the red line "φ_{0} is in eV, h is in J s" moved from 1.75 to `ok:0.6`; say[1] is now "Yaani h nu naught equal to phi naught."
3. s04 ok_say cut from five sentences to the three given; copy writes retimed (red line ok:0.6, ν₀ = φ₀/h ok:0.85, 2.14 × 1.6 line ok:1.2, 3.42 line ok:1.7, 5.2 × 10¹⁴ Hz ok:2.5, Answer ok:2.8).
4. s02 ok: sentence 2 replaced by the teaser. The validator requires one sentence per entry, so it is two entries: "Par tez red kyun haar gayi?" / "Wo part (iv) me pakdenge."
5. s03: say[2] and the `mark` on `bright` removed.
6. s07 physics: board line "One photon (hν) frees at most one electron"; say[1] "…aur ek photon zyada se zyada ek hi electron nikal sakta hai."
7. s08 say[0]: "Part (iv): ab har photon me sirf 1.77 electron volt hai."
8. `fig_scenes.py`: "photocell", "caesium", "lamp" (street) and "energy of ONE photon" (thr, wall) are `lb` (19) instead of `lb sm`; "caesium" moved down 2 px and the ladder viewBox grew from 186 to 192 high to fit the larger label. Rendered: no crowding.
9. `end` now has `"figure": "street"`. Checked at 360 (56_end.png): the lamp and the two torches show above the remember lines. The end card draws the figure small, so its labels are small there. That comes from the shared player's end layout, not from this lesson.

Checks after the changes: validate PASS (0 errors, 0 warnings, about 6.9 min of speech counting every branch, 35 voice clips), compare PASS (1 warning: same ending as c12-tir-three-liquids-01), build OK, test.js 390x844 PASS, 360x640 --wrong PASS, 1280x720 PASS (0 errors, overflow, hidden or size changes), export_script.py wrote script.md. The voice is not recorded yet, so these changes cost no voice quota.

## Visual rework check

Fresh final checker (did not write or fix this lesson). Read review/round-v1-visual.md and "Changes made (visual review)"; checked lesson.json, fig_v0nu.py/.svg, and the test sheets (390x844 sheets 0 and 2, 360x640-wrong sheet 3 and 56_end; all made 18:40 to 18:44, newer than index.html at 18:39).

- validate.py: PASS, 0 errors, 0 warnings, pattern T A:pick T A:examine A:mcq A:pick A:tiles A:mcq, about 6.9 min, 35 clips. 360x640-wrong report: no errors, overflow, hidden or size changes.
- Fix 1 (s06 giveaway): `tri` and `trl` now show at "ans"; in the SVG the solid line is wrapped in `<g data-pick="tri">` with a 26 px transparent hit path, and the hidden `tri` group has no data-pick. "with slope h/e" is written at ok:0.6. Landed.
- Fix 2 (s04 giveaway): red "φ0 is in eV, h is in J s" at ok:0.6; say[1] is "Yaani h nu naught equal to phi naught." Landed.
- Fix 3 (s04 ok_say cut, writes retimed): landed.
- Fix 4 (s02 spoiler): teaser "Par tez red kyun haar gayi? / Wo part (iv) me pakdenge."; the old sentence is gone. Landed.
- Fix 5 (s03): the say[2] and the `bright` mark are gone; s03 is two short sentences that tell the case (no reading aloud). Landed.
- Fix 6 (s07 physics): board says "One photon (hν) frees at most one electron", and so does the voice. "frees one electron" no longer appears. Landed and correct.
- Fix 7 (s08 say[0] trimmed): landed.
- Fix 8 (label size): "photocell", "caesium", "lamp" and "energy of ONE photon" are readable at 390 and 360 and do not crowd.
- Fix 9 (end on the lamp): the end card at 360 shows the street figure with both torches above "1. Frequency sets the energy". Its labels are small there; this comes from the shared player's end layout, as noted, and is not a lesson fault.
- First thing on screen: the lamp is drawn part by part from the start, and the torch pick comes about 21 s in. Sir never reads the question. The student acts at 6 asks with different kinds, and the long talk stretches are cut.
- Copy and marks: unchanged (1+1+1+1 = 4; answer lines (B), (C), (B), (A)/no emission as before). Nothing on screen is cut off or overlapping in the sheets I looked at. No answer is given away before its ask.

Verdict: PASS
