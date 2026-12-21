# Content review, round 1: c12-chem-d-block-01 "Yellow turned orange"

Reviewer: content-reviewer (did not write this lesson). First round: no earlier `review.md` or `review/` files to check.

Read: `pipeline/rules/review-checklist.md`, `lesson-rules.md`, `exam-first.md`, `subjects/chemistry/guide.md` (sections 1 to 7), `question.json`, `lesson.json`, `script.md`, `analysis.md`, `plan.md`, `validate.json`, `compare.json`, `test/*/report.json`, and both 360×640 contact sheets (wrong-first run).

## My own solution (re-solved, checked in Python)

Yellow K_2CrO_4 gives CrO_4^{2−}; it turns orange only when H^{+} converts it to Cr_2O_7^{2−} (NCERT Ch 4: interconvertible with pH). Of the four liquids only HCl solution supplies H^{+}: NaOH is a base, NaHCO_3 solution is mildly basic (pH about 8.3), methyl orange is an indicator (and is in its yellow form in the basic chromate solution). **Answer : (D) HCl solution**, matching the teachers' model answer.

Python check of the board equation 2CrO_4^{2−} + 2H^{+} → Cr_2O_7^{2−} + H_2O:
- atoms left Cr 2, O 8, H 2; right Cr 2, O 8, H 2 ✓
- charge left −2, right −2 ✓
- Cr is +6 in both ions (not a redox change) ✓

Main path length: 222 Hinglish words, about 97 s at 2.3 words/s (limit 40 to 100 s, fail above 112 s) ✓. One ask (1-mark rule) ✓. Marks on the copy: one line, [1] = question marks ✓.

## Blocking: correctness (chemistry in place of the physics rows)

| Item | | Note |
|---|---|---|
| Final answer correct, matches `question.json` | ✓ | (D) HCl solution; L1 to L4 are the teachers' lines word for word |
| Every formula, charge, colour on the board and in the voice correct | ✗ | Board and figure are right (chromate yellow, dichromate orange, charges, subscripts render on the screenshots). **Voice is wrong in the dye nudge (s02)**: "Kuch drops poori tube ko turant colour nahi karti" / "A few drops cannot colour a whole tube at once". This is false: an indicator is used in drops precisely because a few drops colour a whole flask. A student who knows titration will notice the teacher saying something untrue. Fix 1 |
| Each wrong option a real mistake; feedback names it correctly, without the answer | ✗ | OH^{−} option (mistakes 2 and 3 of the analysis, options A and C) and dye option (mistake 1, the trap, option B) are real. The OH^{−} nudge is correct and does not give the answer. The dye nudge names the mistake with a wrong reason (above). Fix 1 |
| Figure right and agrees with the numbers | ✓ | One tube, yellow + CrO_4^{2−} before the ask; orange + Cr_2O_7^{2−} + H^{+} only after the right answer. On the wrong-first run the tube stays yellow after the wrong tap (frames 09 to 11) and turns orange only at 12 ✓ |
| Every part covered | n/a | Single-part MCQ |
| Equation balanced (guide 7.2) | ✓ | Python above |
| Colours right (guide 7.8) | ✓ | |
| Nothing shows the answer before its ask (guide 7.11) | ✓ | Before the ask: drops, red "?", yellow, CrO_4^{2−}. No "acid", H^{+}, orange or Cr_2O_7^{2−}. Word cards answer nothing |

## Blocking: the student's experience

| Item | | Note |
|---|---|---|
| No ask has its answer visible before it is asked | ✓ | |
| Sir explains before the ask; bridges | ✓ | s01 reads with underlines; s02 turns the story into the figure ("yaani C r O four, two minus ion"), says the drops were the only other thing, then asks |
| Student does the deciding step | ✓ | The only decision behind the mark (what the drops supplied) is the student's; Sir writes the routine equation, as exam-first allows |
| No Devanagari on screen | ✓ | Contact sheets checked |
| Readable at 390×844 and 360×640 | ✓ (content view) | `overflow`, `hidden`, `sizeChanges` empty in all three reports; the screen-reviewer owns the detail |
| Nothing jumps or vanishes | ✓ | Colour change by `swap` in place; "?" swapped for H^{+} in the same position |
| Reaches the end in all three runs | ✓ | finished, no errors (1280×720, 390×844, 360×640 wrong-first) |
| No invented exam year or source | ✓ | "Competency-based question · teachers' bank" |

## Important: quality

| Item | | Note |
|---|---|---|
| What Sir says is written as he says it | ✓ | s01 marks on the words; s02 figure parts timed to "yellow potassium chromate" (0.45) and the ion (0.75); praise: H^{+} at ok:1.15, L1 at ok:1.25, Cr_2O_7^{2−} at ok:1.7; s03 L2 at 0.3, answer line at 2.45; end points at 0.6 and 1.4. (L3 at 1.4 lands a little after "H plus dena hi tha" has been said; 1.1 would sit on the words. Optional) |
| Hinglish sounds like a teacher | ✗ (minor) | s03 s0 "...plus two H plus, **dete hain** C r two O seven two minus..." is a translation of "give"; a Hinglish teacher says "...se **banta hai**...". s02 s0 "aur **unpar aaya** yellow potassium chromate" is stiff; "aur unke upar daala yellow potassium chromate" is how a teacher says it. Fix 4 |
| Ask is the last sentence; prompt one short line; options short | ✓ | "What did the few drops give?"; three parallel options, none gives itself away |
| Praise word + reason; nudges end "phir socho" | ✓ | "Waah, sahi socha!" + the H^{+} reason; both nudges end "phir socho" |
| Ask kinds / correct position / count | ✓ | 1 ask (exam-first, 1 mark); right option second of three |
| Bridging after the answer | ✓ | "Ab ise equation me likho" (next step); end "Yaad rakho" (caution) |
| Trap told in context, in red, once | ✗ | The methyl-orange trap is never written in red. A student on the main path (right first time) meets it only in the end's spoken line and the blue remember point. The analysis (part 3, line 48) proposed one red line outside the copy; the plan dropped it for length without saying so in the variety/length notes. Fix 3 |
| Option (A) mistake handled | ✗ | Analysis mistake 3 (reads "hydrogen" in sodium hydrogen carbonate as "gives H^{+}"; pH about 8.3) was to get "one spoken sentence" in s03 (analysis line 95). The script never says it: a student who maps NaHCO_3 to "acid" taps "H^{+} ions : an acid", is praised, then hears "only HCl is an acid" with no reason. Fix 2 |
| Exam copy in order with marks | ✓ | L1 → L2 → L3 → L4 [1], teachers' order (answer line last, as the guide says for MCQ) |
| Length fits the marks | ✓ | about 97 s, inside 40 to 100 s. Fixes 2 and 3 add words: trim elsewhere (see the fixes) to stay under 100 s |

## Important: variety

| Item | | Note |
|---|---|---|
| `compare.json` clean | ✓ | 0 errors, 0 warnings (peer: c12-chem-carbonyl-01) |
| `style` and `device` honest | ✓ | `predict` hook is true (guess the liquid); `predict-then-see` is what happens (predict, then the tube turns orange with the ion named); bet is real |
| Special interaction chosen for this question | ✓ | Bet fits: the trap option feels certain by its name. First bet in Chemistry |
| Hook, opening, closing differ in the subject | ✓ | carbonyl-01: `surprise` hook, `two`/`mcq`/`tiles`, `next-topic-link` ending, different first and last lines |
| Explanation device chosen for this question | ✓ | Two-state tube figure for a colour clue, as guide section 6 asks |

## Content verdict: FIX

Fixes, most important first:

1. **[Blocking] s02, option `dye`, nudge: the reason is chemically false.** Replace the `hi` / `dev` / `en` with a true reason that still does not give the answer, e.g.
   - hi: "Methyl orange sirf ek indicator hai, ye chromate ion ko kisi doosre ion me nahi badalta, aur naam se chemistry nahi badalti; yellow chromate ke saath kya hua, wo dekho, phir socho."
   - en: "Methyl orange is only an indicator; it does not turn the chromate ion into another ion, and a name does not change the chemistry; look at what happened to the yellow chromate, and think again."
   - dev to match (मिथाइल ऑरेंज सिर्फ़ एक इंडिकेटर है, …). Do not mention acid, H plus or dichromate.
2. **[Important] s03, sentence 1: give option (A) its one sentence** (analysis mistake 3). E.g. "To liquid ko H plus dena hi tha; NaOH aur sodium hydrogen carbonate dono basic hain, to acid sirf H C l solution hai." (Both names are printed on the question card, so guide section 1 is kept.) Update `dev` and `en`; keep L3 on the words "H plus dena hi tha" (about 1.1).
3. **[Important] Name the trap once in red.** Add one red `write` in s03, after L4 (so it is outside the teachers' copy and does not sit between L1 and L4), e.g. `Not (B) : methyl orange gives no H^{+}` (36 characters), timed to a short clause Sir says, and drop the end's second spoken sentence or shorten it so the trap is not told twice in full (the remember point can stay). If the writer keeps the trap out of the board, justify it in `plan.md` against the checklist line and guide section 1 ("names the trap once, in one red line").
4. **[Minor] Hinglish wording.** s03 s0: "...plus two H plus se banta hai C r two O seven two minus, plus H two O." s02 s0: "...aur unke upar daala yellow potassium chromate, yaani C r O four, two minus ion." Re-time board `at` values if sentence lengths change.
5. **[Length] Keep the main path at or under 100 s after fixes 2 and 3.** Budget: about 230 words. Cut from s01 sentence 0 (e.g. drop "coloured", it is on the card) and from the intro, never from a line of the copy; re-run `validate.py`, `compare.py`, `build.py` and the three tests.
