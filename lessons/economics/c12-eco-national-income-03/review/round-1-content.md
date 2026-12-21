# Content review, round 1: c12-eco-national-income-03

Reviewer: content-reviewer (fresh agent, not the writer). Read: review-checklist, lesson-rules, exam-first, subjects/economics/guide.md (sections 1, 2 Q6, 3, 7), question.json, lesson.json, script.md, analysis.md, plan.md, validate.json, compare.json, the peers c12-eco-national-income-01 and -02, the three test reports and the 360×640 contact sheets. No earlier round exists.

## Re-solve (Python checked)

- (i) Two precautions of the expenditure method: intermediate expenditure not included (double counting); transfer payments not included (nothing given in return). 1½ + 1½.
- (ii) Verdict: **refuted** (1). Population growth, with the example GDP +5%, population +7%: 1.05 ÷ 1.07 = 0.9813, so per head falls by about 1.87% ("lagbhag do percent kam" is right; "+2%" is the sign flip) (1). Distribution of GDP, plus non-monetary exchanges and externalities, so not a perfect index of welfare (1). End challenge: 1.07 ÷ 1.05 = 1.019 (per head rises), right.
- Marks on the board: 1½ + 1½ + 1 + 1 + 1 = 6. Right.
- Each board text was checked against `question.json` `model_answer`, word for word: point 1), point 2), "(ii) Refuted", verdict line, Population growth, Example, Distribution of GDP, the two s07 lines. All match. Only "Per" and "If" are capitalised. The bracketed "Other valid precautions" line is left out, as the guide says.

## Blocking: correctness

- ✓ Final answer matches the teachers' model answer.
- ✓ Every number and word in the voice and on the board is right (105 ÷ 107, "about two percent less", 5% and 7%).
- ✓ Wrong options are real mistakes, and the nudges name them without giving the answer: "spending by a firm", "consumer good", "paid by government", "too small", Arjun (the word "always" missed), Tanvi (a hedged verdict), "+5%" (the division forgotten), "+2%" (direction reversed), "Same".
- n/a Figures: there are none, and none is needed.
- ✓ Both parts are covered, with their labels "(i)" and "(ii) Refuted" and the marks 1½ / 1½ / 1 / 1 / 1.

## Blocking: the student's experience

- ✓ No ask has its answer on the board before it is asked. Blocks 2, 3, 4, 5, 6, 7 and 8 all land at `ok:`.
- ✓ Sir explains before every ask, and there is a bridge between asks.
- ✓ The student decides 4 of the 5 marked lines. s07's mark is Sir's, which the plan allows.
- ✓ Nothing on screen is in Devanagari. Devanagari appears only in the `dev` voice fields.
- ✓ The screens read cleanly at 360×640, 390×844 and 1280×720. The reports show no overflow, hidden items or size changes. Sheets 3 and 5 at 360×640 were checked by eye.
- ✓ Nothing jumps or vanishes.
- ✓ All three test runs finish with no errors.
- ✓ No invented year or source.

## Subject reviewer's list (guide section 7)

- ✓ 6: the verdict comes first, on its own green line with 1 mark, before any reason.
- ✓ 8: exactly two precautions, each with its reason and heading; part (ii) has two headed reasons.
- ✓ 13: no name, word or figure of the bank is changed, and the 216-character point is split into two lines without losing any words.
- ✓ 1: the per-capita formula is said before the figures in s04 s0 and s05 s2. It is written inside the point only at `ok:`, because the point also holds the ask's answer. This follows the guide's Q6 board, so it is accepted.
- n/a 2–5, 9, 10, 14.

## Important: quality

- ✗ **s06: Sir gives the answer before the ask, and the device label is wrong.** Sentence 1, "Tab bhi dekho ki badha hua GDP kiske paas jaata hai", names the factor that the right option ("The extra GDP went mainly to a few rich people") turns into the answer, so the ask is a formality. The prompt ends "Why?" and the student chooses a reason, so the device is `why`, not `next-step` (variety.md: next-step = "chooses the next step"). See fix 1.
- ✗ **End s0 is not true.** "Dekha, chhe ke chhe marks tumhare faislon se aaye." The s07 mark ("so it is not a perfect index of welfare") was written by Sir with no ask. See fix 2.
- ✗ **s03, ok line 3: pipeline jargon in the voice.** "Dhyan do, bank ne old-age pension likha hai" – a student hears "bank" as a money bank. See fix 3.
- ✓ Sir's Hinglish sounds natural, with everyday English terms (final spending, double counting, transfer payments, ratio, average).
- ✓ Each ask is the last sentence of its scene, and the prompts are one short line.
- ✓ Praise is a word plus a reason, and every wrong nudge ends "phir socho".
- ✓ Ask kinds: mcq, mcq, two, tiles, mcq. Right positions: 2, 3, 3, 1, 2. There are 5 asks.
- ✓ Each answer has a bridge: s03 "ek precaution … ab doosri"; s04 "part (i) ke 3 marks ho gaye"; s05 "verdict ka 1 mark copy me hai"; s06 pre-empts a doubt; s07 "welfare tak le chalte hain".
- ✓ The trap (the word "always", hedging, double counting) is named in context.
- ✓ The copy on the board shows the marks in order.
- ✓ Length: validate reports no length warning, so the main path is inside 330–500 s for 6 marks. The 8.7 min figure includes the wrong-answer branches.
- ✓ (note) The words Sir says are mostly written as he says them. In s07, sentence 1 (non-monetary exchanges) runs about 7 s before the line lands at 2.55. This is acceptable.
- ✓ (note) The headings "Second precaution", "Reason 1: more people" and "Reason 2: who gets it" are not bank lines, but they keep s03, s05 and s06 from long talk with nothing new on the board. plan.md justifies where they are placed. They are kept.

## Important: variety

- ✗ **`style`/`device` honesty:** s06 is labelled `next-step` but is a `why` ask (see above). This also hides the real repeat that compare.json flags: `why` is used in -01 and in s03 here.
- ✗ **The explanation device is copied from a peer in the same chapter.** In s02 the mill buys wheat to make flour. c12-eco-national-income-02 (script lines 85–88) uses the same chain ("mill farmer se wheat khareed ke atta banati hai") to explain intermediate consumption. See fix 4.
- ✗ **The opening line repeats a peer's.** s01 s0 opens "Theek hai, ghabrao mat: …". c12-eco-national-income-02's intro opens "Theek hai, ghabrao mat, …". It is also filler: nothing has been said that would worry the student. See fix 5.
- ✓ The hook (real-life family), the ending (what-if challenge) and the special interaction (`two`, answer "Neither") differ from -01 (examiner / recap-trap / lightning) and -02 (speed / real-life-link / examine).
- ✓ compare.json shows no errors. The `why` warning is justified in plan.md for s03, and it stays justified once fix 1 lands.

## Fixes

Content verdict: FIX

No Blocking item fails. These fixes change only the voice text and one ask, and the voice has not been recorded yet, so they cost little now.

1. **s06 (main fix): stop giving the answer before the ask, and label the ask honestly.**
   - Replace sentence 1 with: "Tab bhi ek gaon socho: saal bhar me gaon ki income das lakh badh gayi, par sau me se ninyanve gharon ki income wahi rahi." (`en`: "Even then, picture a village: its income rose by ten lakh in a year, but the income of ninety-nine of its hundred homes stayed the same.") Keep the heading at 0.6.
   - Keep the prompt, the options and the ok lines as they are.
   - Change `device` to `confidence-bet` and set the mcq's bet (rules/schema.md), so the "why" repeat does not grow.
   - If the bet does not fit, set `device: "why"` and add a line to plan.md section 6 justifying `why` twice in this lesson.
2. **End, s0:** replace it with "Dekha, chhe me se paanch marks tumhare apne faislon se aaye." (`en`: "See, five of the six marks came from your own decisions.") Update `dev` to match.
3. **s03, ok-line 3:** replace it with "Dhyan do, yahan baat old-age pension ki hai; retired employee ki pension pichle kaam ka payment hai, wo alag cheez hai." (`en`: "Note: this is about old-age pension; a retired employee's pension is payment for past work, which is a different thing.") Update `dev` to match.
4. **s02: use a chain not used in -02.**
   - Sentence 2: "Ek car company tyre khareedti hai, unhe car me lagati hai, aur family car khareedti hai, jiske price me tyre ki value pehle se baithi hai."
   - Sentence 3: "To batao, company ne tyres par jo spending ki, wo count hogi ya nahi?"
   - Prompt: "A car maker buys tyres for its cars. Counted?"
   - Options: "Counted: it is spending by a firm" · **"Not counted: its value is already in the car"** ✓ · "Counted: a tyre is a final good".
   - Rewrite the nudges, praise and hint to match, for example: "Company tyre ka kya karti hai, khud use karti hai ya car me laga ke bechti hai, phir socho." / praise: "Tyre ki value car me hai, to company ki tyre spending bhi jodi to tyre do baar gina jayega, yani double counting." / hint: "Family car ke liye jo price deti hai, us price ke andar kya kya chhupa hai?"
   - Leave the board's point 1) text as it is (it is the bank's).
5. **s01, s0:** drop "Theek hai, ghabrao mat:" and start with "Is question me do alag parts hain, dono 3 marks ke, aur copy me dono ka apna label hoga." Shift the mark timings in s01 by the shorter sentence if needed. Update `dev` to match.
