# Visual review, round v1: c12-phy-dual-nature-01 (Street-light photocell, 4 marks)

Fresh reviewer. I did not write this lesson. Read: visual-first.md, figure-guide.md, schema.md, subjects/physics/guide.md, lesson.json, question.json, plan.md, review.md, fig_scenes.py, fig_v0nu.py. Ran validate.py and compare.py. Looked at the sheets for 390x844 (0 to 3), 360x640-wrong (0 and 2) and 1280x720 (0 and 2), plus single screens 390 `05`, `29` and 360 `05`, `12`, `16`. All sheets are 18:28 to 18:32, which is newer than index.html (18:25).

## What I checked

**Validator:** PASS, 0 errors, 0 warnings. Pattern T A:pick T A:examine A:mcq A:pick A:tiles A:mcq, 6 asks (the table allows 4 to 6 for 4 marks), about 7.3 min of speech counting every branch. compare: PASS, 1 warning (same ending as c12-tir-three-liquids-01).

**Opening (visual-first 1):** good. The street lamp with its caesium photocell is drawn part by part from sentence 0 of s01. The first ask, a `pick` on two torches ("which keeps the lamp OFF?"), comes about 21 s from the start, roughly 13 s after the intro. That is a real predict-then-see moment. The other two Physics bank lessons open differently: electric-charges uses a real scene and `lightning`, and moving-charges uses wrong-answer-first and `two`. This lesson is its own game.

**Sir reads the question?** No. s03 tells the case in short sentences and marks it. Section 2 is a card only for about 16 s, which is under the 20 s limit.

**Something to see for every main idea:** yes. (i) has the energy ladder `thr`, where hν₀ just reaches φ₀. (ii) has the computed V₀–ν graph. (iii) has `photons`, the dim and bright before and after. (iv) has `wall`, the 1.77 eV bar under the 2.14 eV line. Every figure is built part by part.

**Physics, rechecked in Python:**
- 2.14 × 1.6 × 10⁻¹⁹ / 6.63 × 10⁻³⁴ = 5.16 × 10¹⁴ Hz.
- Kabir's wrong 2.14 × 10⁻¹⁹ / 6.63 × 10⁻³⁴ = 3.23 × 10¹⁴ Hz, which matches his copy.
- h/e = 4.14 × 10⁻¹⁵ V s.
- 450 nm gives 2.76 eV, which is more than 2.14 eV.
- 700 nm gives 1.77 eV. The shortfall is 0.37 eV.
- v0nu geometry: the solid line and the dashed line both have a pixel slope of 0.643, which equals 0.414 V per 10¹⁴ Hz at the chosen scales. The line meets the ν axis at ν₀ and the V₀ axis at −2.14 V. It is correct.
- One physics slip, s07 "frees one electron": see fix 6.

**Copy against the model answer:** word for word.
- (i) The three-"=" chain is split into indented lines, as the guide requires.
- (ii) "This is a straight line (y = mx + c)" / "with slope h/e." is the bank sentence on two lines.
- (iii) The point is the bank text.
- (iv) The point head "1.77 eV < 2.14 eV" plus its text is the bank sentence without "so". This is acceptable.
- Answer lines carry the letter and the option text. Marks are 1 + 1 + 1 + 1 = 4, each on the answer line.

**Length:** the main path is about 287 s, within 320 s for 4 marks.

**Hands busy (visual-first 3), measured main-path speech between asks** (661 words over 287 s, about 2.3 words a second):

| Stretch | Speech with no student action |
|---|---|
| start → s02 pick | about 21 s |
| s02 pick → s04 examine | **about 47 s** (s02 ok 10 + s03 16 + s04 21) |
| s04 examine → s05 mcq | **about 56 s** (s04 ok_say 37 + s05 19) |
| s05 mcq → s06 pick | about 36 s |
| s06 pick → s07 tiles | about 34 s |
| s07 tiles → s08 mcq | about 40 s |
| s08 → end | about 45 s (end card) |

The ask count is already at the maximum of 6, so the fix is to cut talk, not to add asks. The two stretches in bold break the rule badly. Fixes 2 to 5 and 7 cut them to about 30 to 35 s.

**Giveaways before an ask:** three problems.
- In s06 the slope triangle is drawn as Sir asks "where does h/e show?". The triangle is the answer tap.
- In s04 the red line "φ₀ is in eV, h is in J s" is written just before the student has to find Kabir's missing 1.6.
- In s02 the right-answer praise says outright that the bright red torch frees no electron. That is part (iv)'s answer, given before (iv) is asked.

**Screens:** nothing is cut off or overlapping at the three sizes, and test.js reports no errors, no overflow and no size changes. Two problems:
- At 360x640 and 1280x720, the s03 `bright` highlight is outside the collapsed card. This is the known `peek()` issue in the player (360 `12`). Sir points at a phrase the student cannot see.
- The `lb sm` (15 unit) labels in `street` ("photocell", "caesium", "lamp") and in `thr`/`wall` ("energy of ONE photon") show at only about 9 to 10 CSS px on a 360 phone, because these figures are drawn narrower than the board (360 `05`, `16`). That is below the 15 px floor in figure-guide.md.

**Hinglish:** natural, and there is no Devanagari on screen. No prop repeats in a row: pick, examine, mcq, pick, tiles, mcq.

**Story (visual-first 0b):** the lamp and the two torches set up a good hook, and the s08 praise calls back to the red torch. But the lamp never comes back on the board after s02, and the end has no picture.

## Fixes

1. **s06 (giveaway):** do not draw the triangle before the pick.
   - Change the board item `{"type":"show","ids":["tri"],"at":2.6}` to `"at":"ans"`, together with `trl`.
   - In `fig_v0nu.py`, make the solid line itself the tap target. Wrap `line` in `<g data-pick="tri">` with a transparent copy of the same path (`stroke="transparent" stroke-width="26"`), and take `data-pick` off the hidden `tri` group.
   - The student then taps the steepness of the line, `nu0` or `icpt`, and the triangle and "slope = h/e" appear as the reward.
   - Run `fig_v0nu.py --write` again and render it.
2. **s04 (giveaway):** remove `{"type":"write","text":"φ_{0} is in eV, h is in J s",…,"at":1.75}` before the ask, and cut "par phi naught electron volt me hai aur h joule second me" from say[1], so that say[1] = "Yaani h nu naught equal to phi naught." Write the red line at `"ok:0.6"` instead, as Sir praises the catch.
3. **s04 ok_say (too long, 37 s):** cut the five sentences to three of about 20 s, and retime the four copy writes to match:
   - (a) "Shabaash, Kabir ne 1.6 chhod diya, electron volt ko joule me badla hi nahi!"
   - (b) "Sahi copy: 2.14 into 1.6 se 3.42 into 10 to the power minus 19 joule, divide by 6.63 into 10 to the power minus 34."
   - (c) "Power plus 15 banti hai, to nu naught about 5.2 into 10 to the power 14 hertz, option B."
4. **s02 ok (spoils part iv):** replace sentence 2 ("Tez red se ek bhi electron nahi nikalta; kyun, wo part (iv) me pakdenge.") with a teaser that does not give the result: "Par tez red kyun haar gayi? Wo part (iv) me pakdenge." / en "But why did the bright red lose? We will catch that in part (iv)."
5. **s03 (pointing at what cannot be seen, and too much talk):** drop say[2] ("Aur part (iii) ka ye phrase…") and the `mark` on `bright` at 2.45. The phrase is highlighted again in s07 on the small card, where it is in view. This removes about 6 s from the 47 s stretch.
6. **s07 (physics):** "One photon: E = hν, frees one electron" is wrong as a general statement. A photon below threshold frees none, which is exactly part (iv).
   - Board: "One photon (hν) frees at most one electron".
   - say[1]: "…aur ek photon zyada se zyada ek hi electron nikal sakta hai." / en "…and one photon can free at most one electron."
7. **s08 say[0] (trim, the card already shows it):** change it to "Part (iv): ab har photon me sirf 1.77 electron volt hai." This brings the s07 to s08 stretch to about 35 s.
8. **Figures, readability:**
   - In `fig_scenes.py`, change "photocell", "caesium" and "lamp" in `street`, and "energy of ONE photon" in `thr` and `wall`, from `lb sm` to `lb` (19). If they then crowd, move "photocell"/"caesium" left of the cell.
   - Render the figures again and check them at 360.
9. **end (close the story):** add `"figure": "street"` to `end`, so the lesson ends on the lamp and the red torch the student met first, while Sir says "chaaron parts ek hi photon picture se nikle". Look at the end card at 360 after this change.

After the fixes, run validate, compare, build and the three test.js runs. The voice has not been recorded yet (34 clips), so these text changes cost no extra voice.

Visual verdict: FIX
