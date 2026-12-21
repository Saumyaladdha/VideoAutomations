# Content review · round 1 · c12-phy-dual-nature-01

Reviewer: content-reviewer (fresh agent, did not write the lesson). Round 1, so there are no earlier fixes to check.

Read: review-checklist.md, lesson-rules.md, exam-first.md, subjects/physics/guide.md (sections 1 and 7), question.json, lesson.json, script.md, analysis.md, plan.md, validate.json (0 errors, 0 warnings), compare.json (0 errors, 1 warning), test/*/report.json, and the 360×640-wrong contact sheets 0 to 3.

## Re-solve (Python, the passage's constants h = 6.63 × 10^{−34} J s, 1 eV = 1.6 × 10^{−19} J)

| Line | Computed | Board / voice | OK |
|---|---|---|---|
| 2.14 × 1.6 | 3.424 | 3.42 | ✓ |
| 3.42 ÷ 6.63 | 0.5158 | "0.516" (voice) | ✓ |
| −19 − (−34) | +15 | "plus 15" (voice) | ✓ |
| ν_0 = φ_0/h | 5.164 × 10^{14} Hz | ≈ 5.2 × 10^{14} Hz, (B) | ✓ |
| slope h/e | 4.14 × 10^{−15} V s | h/e, (C) | ✓ |
| V_0 at ν = 0 | −2.14 V | −φ_0/e (label) | ✓ |
| 2.14 − 1.77 | 0.37 | distractor "0.37 eV" | ✓ |
| 1240/700 | 1.771 eV | 1.77 eV (given, not recomputed) | ✓ |
| Figure | ν_0 at x = 221.77 → 5.164 × 10^{14} Hz; 10^{15} Hz at x = 362.0; V_0 = −2.14 V at y = 210.3 (45 px/V); triangle 7 → 9 × 10^{14} Hz, rise 0.761 → 1.589 V | matches the equation; `fig_v0nu.py` checks pass | ✓ |

Answers (B), (C), (B), (C) equal the teachers' model answer. Marks 1 + 1 + 1 + 1 = 4.

## Checklist

### Blocking: physics
- ✓ Final answers correct, equal to the bank's.
- ✓ Every number, unit and sign on the board and in the voice (table above). eV_0 said "e into V naught"; ν said "nu".
- ✓ Wrong options are real mistakes; nudges name them without giving the answer (s03 "divide by h" / "slope is h"; s05 "more" / "less"; s06 "0.37 eV" / "if it is bright").
- ✓ Figure physically right and agrees with the numbers; solid only for ν ≥ ν_0, dashed extension to the intercept.
- ✓ All four sub-parts covered, each with its answer line and [1] on the copy.

### Blocking: the student's experience
- ✓ No ask answer visible before asking (s03: line 8 and the "slope = h/e" label hidden until after; s05/s06: point and answer lines written only on the answer).
- ✓ Sir explains before each ask; s04 (tell) sits between s03 and s05.
- ✗ **The student does the calculation steps: not in (i)** (s02). The order ask hands the student all four finished lines, including the 1.6 factor and the result 5.2 × 10^{14} Hz. The order is self-evident (no numbers → numbers → simplified → result; the hint even says "the line with no number in it"), and Sir then does all the arithmetic himself in the praise (3.42, 0.516, +15, 5.2). The mark of (i) is lost at the eV → J change and at the powers of ten (analysis mistakes 1 to 3, "where marks are won or lost"), and the student never meets either decision. exam-first.md: "a line where students usually go wrong → an ask whose wrong options are those exact mistakes". The plan admits this limit; it is the deciding line of the sub-part, so it cannot be waived.
- ✓ Nothing in Devanagari on screen (checked every non-`dev` string in lesson.json).
- ✓ Readable at 390×844 and 360×640 on the sheets I checked; no overflow in any report (the screen-reviewer owns the detail).
- ✓ Nothing jumps; figure built by `show` parts; board only grows.
- ✓ All three test runs finished, no errors.
- ✓ No invented year or source ("Competency-based question · teachers' bank").

### Important: quality
- ✗ **Write what Sir says** (s02). Sentences 0 to 2 (definition of threshold, "h nu naught = phi naught", the eV/J clash) are said over a board holding only the 1-mark card for (i), about 20 s. The unit caution is the key point of (i) and is never written. (The passage is not on screen in section 2, so "case ne 1 electron volt joule me diya hai" points at nothing visible.)
- ✗ **Hinglish like a teacher**, a few words: end sentence 3 "photons ki ginti" (say "photons ka number"); end sentence 2 "tay karti hai" (say "decide karti hai"); s04 sentence 3 "kaatti hai" (say "cut karti hai"); s05 sentence 3 has two "to" ("To same frequency par light bright hui, to har photon…"). s06 sentence 2 says "Case me wapas dekho" while section 5 shows only the (iv) card, so the passage is not on screen.
- ✓ Each ask is the last sentence; prompts one short line; options short.
- ✓ Praise = word + reason (Shabaash / Sahi pakda / Bilkul / Ekdum sahi); every wrong nudge ends "phir socho".
- ✓ Kinds order → mcq → tiles → mcq; correct position 3rd, 2nd, 1st; 4 asks.
- ✓ Bridges: s02 "To pehle part (i)", s03 "Ab part (ii)", s04 "Ab ye straight line dekho", s05 "Ab wahi phrase jo shuru me mark kiya tha", s06 "Ab isi idea ko part (iv) me lagao".
- ✓ Trap in context, red, once ("Brighter ≠ more energy per photon" in s05; the separate red status in s04 is the (ii) slip, not a repeat).
- ✓ Copy on board shows the marking steps in order with [1] on each answer line.
- ✓ Length: main path 693 words ≈ 301 s, inside 200 to 320 s for 4 marks.

### Important: variety
- ✓ compare.json: no errors; the "same ending as c12-tir-three-liquids-01" warning is answered in plan.md.
- ✗ **Device honesty** (s06): `device: "why"` means "chooses the reason", but the s06 mcq asks "what happens?" and its options are outcomes, not reasons.
- ✓ The order ask is there for the one sub-part with a real line order, and the part titles are named for this question. (Its weakness is the Blocking item above, not variety.)
- ✓ Hook (trap), opening, closing and real-life frame differ from the other Chapter 11/Physics lessons (no other Chapter 11 lesson exists; c10-electricity-parallel-01 shares only the hook id, c12-tir-three-liquids-01 only the ending id).
- ✓ Devices chosen for this question (next-step on the rearrangement, what-if on brightness).

### Guide section 7
Unit ✓ · sign ✓ · powers of ten ✓ (recomputed) · what stays constant ✓ (frequency in (iii), said before the ask) · direction n/a · derivation n/a · symbol clash ✓ (eV_0 against eV; ν against v) · eV and J ✓ in line 2 (but see fix 2: it is never said on the board where Sir warns about it) · graph ✓ (axes named with units, intercepts and slope as stated, ν_0 label = the copy's value) · no calculator ✓ · MCQ answer lines carry letter and words ✓ · marks ✓ · circuit n/a · trap ✓ · bank doubts n/a.

## Notes (no fix asked)
- s05 lets the student decide "energy per photon unchanged", and Sir then gives (B) against (D) "nothing changes" himself. Acceptable, because "unchanged" is the trap decision. If fix 1 takes option B below, (iii) becomes the student's fully.
- The s04 status "−φ_{0}/e is the intercept, not the slope" and the spoken "option D yahi galti hai" say the same thing twice within 2 s; fine, but it is the first cut if the voice runs long.

Content verdict: FIX

1. **[Blocking] s02, the student must make the (i) decision.** Replace the `order` ask with an `examine` ask (device `be-the-examiner`, not yet used in any lesson): a student's copy of (i) with the common slip, e.g. `ν_{0} = {φ_{0}/h}` (ok) · `ν_{0} = {2.14 × 10^{−19}/6.63 × 10^{−34}}` (not ok: 1.6 dropped, analysis mistake 2) · `ν_{0} ≈ 3.2 × 10^{14} Hz` (not ok, follows from it). Nudges name each misjudged line and end "phir socho". On "Done", Sir writes the correct copy one operation per line (the four lines of the analysis's section 3) and the student's slip stays visible above it as the "not this" copy; the praise keeps the 3.42 / 0.516 / +15 arithmetic. Check all four distractor numbers in Python (3.228 × 10^{14} Hz for the dropped 1.6). Alternative if the writer prefers to keep the order idea out entirely: make s02 an `mcq` (device `units-or-sign`) on the numerator, "φ_0 in joule is…": ✓ "2.14 × 1.6 × 10^{−19} J" · "2.14 × 10^{−19} J" · "2.14 J (no change)", Sir writes the four lines, and move the signature interaction to (iii) as a `sort` (changes / does not change: saturation current, stopping potential, threshold frequency, energy of each photon), which also makes the (iii) answer the student's. Either way, update `plan.md` and rerun compare.py.
2. **[Important] s02, write the key points as Sir says them.** Add a blue `write` `"eq": true` "hν_{0} = φ_{0}" at about 1.6 (sentence 1, "h nu naught … equal"), and a red `write` `"size": "sm"` "φ_{0} is in eV, h is in J s" at about 2.5 (sentence 2). Neither answers the s02 ask under fix 1 (the ask is to judge whether the change was made). Change "isiliye case ne 1 electron volt joule me diya hai" to "isiliye passage me 1 electron volt joule me diya hai", or, better, show the `ev` piece of the card: the passage is not on screen in section 2.
3. **[Important] s06, honest device.** Change `device: "why"` to `"what-if"` (one value changed: only 700 nm light), or keep `why` and reword the options as reasons: ✓ "One photon (1.77 eV) is less than φ_0 (2.14 eV)" · "K = 2.14 − 1.77 = 0.37 eV" · "Bright light adds the photons' energies".
4. **[Important] Hinglish words.** End sentence 2: "tay karti hai" → "decide karti hai". End sentence 3: "Brightness sirf photons ki ginti hai" → "Brightness bas photons ka number hai". s04 sentence 3: "kaatti hai" → "cut karti hai". s05 sentence 3: "To same frequency par light bright hui, to har photon ki energy ka kya hua?" → "Agar same frequency par light bright ho jaaye, to har photon ki energy ka kya hoga?". Update `dev` and `en` to match.
5. **[Minor] s06 sentence 2.** "Case me wapas dekho: caesium ka work function 2.14 electron volt hai…" points at a passage that is not on screen in section 5. Say "Passage me diya tha: caesium ka work function 2.14 electron volt hai…" (the number is also in the card prompt), or add a blue `write` `"size": "sm"` "φ_{0} = 2.14 eV" at about 1.4 so the comparison has both numbers on the board before the ask (1.77 eV is already underlined on the card).
