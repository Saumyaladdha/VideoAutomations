# Content review, round 1: c12-hist-colonialism-countryside-01

Reviewer: content-reviewer (fresh agent, not the writer). There are no earlier rounds: `review.md` and `review/` held nothing before this file.

Read: `pipeline/rules/review-checklist.md`, `lesson-rules.md`, `exam-first.md`, `subjects/history/guide.md` (sections 1 to 7), `question.json`, the bank text (`data/sme-cbq/pages/history/text.txt`, lines 1260 to 1290), `lesson.json`, `script.md`, `analysis.md`, `plan.md`, `validate.json`, `compare.json`, the three `test/*/report.json` files, the 390×844 sheets 1 and 2, the 360×640 sheet 0, and the two other History lessons.

## Re-solving the question

- (5.1) The bank's sentence: "They reveal how helpless debt had made the peasant, who now had to pay hire for the same carts and bullocks that the peasant had once owned." On the board, `head` + `text` give it word for word. ✓
- (5.2) The rate is Rupees four a month, so 4 × 12 = **Rs 48** for one hire of the whole set. The reason comes from the box: "without animals he could not continue to cultivate". `head` + `text` match the bank word for word. ✓
- (5.3) (I) and (II) match the bank word for word. The analysis checked NCERT p. 253 to 254 for "enforced through the court" and "refused to give receipts": both come from the chapter, and neither is in the bank's box. ✓
- Checked in Python: `4*12 = 48`; the wrong option `4*4*12 = 192`; the marks on the lines 1 + 1 + 1 + 1 = 4, which matches the question's 4. In the voice, "attharah sau tihattar" is 1873 and "adtalis" is 48. ✓
- Wrong options in (5.3): "new bond every three years", "over Rs 2,000 interest on a loan of Rs 100" and "acquired the harvest at low prices" are all NCERT complaints (the analysis cites pp. 253 to 254). The claim "Deccan Riots Commission ne ryots ki petitions jama ki thi" follows NCERT p. 254 ("In petitions that the Deccan Riots Commission collected"). ✓
- Main path: about 657 spoken words, roughly 4.6 minutes. The limit for 4 marks is 200 to 320 s of speech. validate.py reports 0 errors and 0 warnings. ✓

## Checklist

### Blocking: correctness (History version)
- ✓ The final answer is correct and matches the bank's model answer.
- ✓ Every number on the board and in the voice is right: Rs 48, 4 × 12 = 48, Rs 2,000, Rs 100, 1873.
- ✓ Each wrong option is a real mistake from the analysis (mistakes 1, 2, 3, 4 and 6), and each nudge names its mistake without giving the answer. A weakness in s06 is listed under Important (fix 1).
- n/a Figures (there are none).
- ✓ All three parts are covered and written on the copy with their marks.

### Blocking: the student's experience
- ✓ No answer is visible before its ask. "helpless", "Rs 48" and "refused to give receipts" first appear after the right answer.
- ✓ Sir explains before each ask: s02 sets out the sold / very same contrast, s03 gives the caution and the possessions line, s04 explains the rate and "thereof", s06 explains the trap and the petitions.
- ✓ The student does 3 of the 4 mark-carrying lines, including the sum and the outside fact.
- ✓ No Devanagari on screen (subtitles use `hi`).
- ✓ Readable at 390×844 and 360×640 on the sheets I looked at. The reports show no overflow, hidden items or size changes. Layout details are left to the screen-reviewer.
- ✓ Nothing jumps (`sizeChanges` is empty in all three runs).
- ✓ All three runs finished with no errors.
- ✓ No invented year or source. The label is "Competency-based question · teachers' bank", and 1873 is in the source.

### History reviewer's list (guide section 7)
- ✓ 1: no BC or AD, "Rs 48" without a full stop, no "%".
- ✓ 2: NCERT spellings. "ryot" is voiced as रैयत, which follows NCERT's note that ryot is the British spelling of raiyat.
- ✗ 3: (5.3) (I) breaks the bank's sentence on screen. The `quote` renders between `head` "The peasant had agreed not to claim" and `text` "that the hire was paid…", so the copy reads head → quoted clause → text, which is not the bank's sentence. The guide also allows `quote` "only for a clue the student has just found in the source", and in s05 the student found nothing because there is no ask there. Scene s05; screens 390×844 `24_3-0-s05`, `25_3-1-s06` onward. → **Fix 2.**
- ✓ 4: careful words kept ("could", "can").
- n/a 5 (not an opinion or long answer).
- ✓ 6: every point carries a named text or fact.
- ✓ 7: (5.1) and (5.2) are answered from the box, and (5.3) (II) from the chapter. Sir says so in s06 ("chapter ek baat aur batata hai, box nahi").
- ✓ 8: the source is complete, with every "..." and "(this)" and the `from` line. The quote is word for word, but see item 3.
- ✓ 9 n/a. ✓ 10: no ask on a date, nothing asked that is already on the board, 4 asks. ✓ 11. ✓ 12. ✓ 13: "Sample split" is shown, and the marks add to 4. ✓ 14 n/a.

### Important: quality
- ✗ **Board as said.** In s02 the board is empty for all three sentences. Sir says "Do lines saath rakho: pehle, I have sold to you, phir, on hire, the very same" while the source has gone into "Earlier boards" (360×640 `09_1-0-s02`; 390×844 `08_1-0-s02`). The student is asked to compare two lines they cannot see. s05 has the same problem: for three sentences only "Sample split" is on the board while Sir reads "obtain a receipt in your own handwriting" and "contend" from a source that has scrolled away (390×844 `23_3-0-s05`, `24_3-0-s05`). → **Fixes 2 and 3.**
- ✗ **Hinglish.** Sir says "shart" five times (the `notown` nudge in s03; the hint, the right answer and the `int` nudge in s06) for what the question itself calls "the condition about receipts". A Hinglish teacher would say "condition", the word the student reads in (5.3). In the end lines, "saboot" twice would be "proof". The rest sounds like a teacher. → **Fix 6.**
- ✓ Each ask is the last sentence of a short scene, prompts are one line (at most 47 characters), and options are short.
- ✓ Praise is a word plus a reason, and every wrong nudge ends "phir socho".
- ✓ Ask kinds are mcq, catch, mcq, mcq, with no non-mcq kind repeated in a row. The right option sits at position 2, 3, 2, 1. There are 4 asks.
- ✓ A bridge follows every answer: s03 "Ab (5.2)", s04 "To reason mil gaya…", s05 "Ab (5.3)", then the end.
- ✗ **The trap is told once, in context.** The (5.3) trap is told in the hook, the intro, s05 sentence 1 ("ek point source se … aur ek chapter se") and again in s06. So the s06 bridge "Ab tum soch rahe hoge, doosra point bhi box me milega" pre-empts a doubt Sir removed 30 seconds earlier, and it sounds scripted. → **Fix 5.** (The copy has no red line. That fits the exam-copy board and the other History lessons, so I am not asking for one.)
- ✓ The copy shows the marking steps in order: (5.1) [1], (5.2) [1], (5.3) (I) [1], (II) [1], with "Sample split".
- ✓ The length fits the marks.
- ✗ **An ask that only checks reading (s06).** This is the trap ask and the last mark, but only one option contains the word "receipt", and Sir's own question says "is **receipt** wali shart". The hint even says "kaunsi complaint receipt ke baare me hai?". A student can match the word without knowing the chapter or seeing the trap. → **Fix 1.**
- ✗ (minor) In s02, two wrong options are the same mistake (mistake 4: "He owned carts and bullocks, so he was well off" and "He still owns two carriages and four bullocks"), and both nudges say the same thing ("I have sold to you"). → **Fix 7.**

### Important: variety
- ✓ `compare.json` has 0 errors and 0 warnings against the 2 History lessons.
- ✓ `style` is honest: the hook is examiner and the ending is a real-life link. The ask devices (next-step, trap-word, compute, why) describe what each ask does.
- ✓ The catch is on the source for (5.2), as the guide prescribes for this pattern. Part titles are named for this question.
- ✗ **The opening is copied.** Intro sentence 1, "Ghabrao mat, source lamba dikhta hai, … chalo saath me dekhte hain", repeats the frame of `c12-hist-kinship-caste-class-01` ("Ghabrao mat, answer lamba dikhta hai, … chalo ise saath me dekhte hain"). The chapters differ, but the library is meant to avoid a repeated opening sentence, and a History student watching both will hear the same lesson start twice. → **Fix 4.**
- ✓ The hook, the ending (real-life receipt) and the catch device differ from the other History lessons.

## Content verdict: FIX

No Blocking item fails, but the trap ask can be answered by matching one word, the copy breaks one bank sentence, and two scenes have Sir talking over an empty board. These should be fixed before voice is recorded.

1. **s06: make the trap ask need the trap, not a keyword.** Replace the option `crop` "They acquired the harvest at low prices" with mistake 5 from the analysis, the student who writes point (I) again: `{"v": "again", "t": "He agreed not to claim payment without a receipt"}`. Nudge: "Ye to deed ki apni line hai, yaani point (I) dobara." / "Question ryots ki complaint maangta hai, jo chapter me hai, phir socho." Keep `rcpt` in position 1. Rewrite the hint so it does not name receipts: "Point (I) box se aa chuka; ab chapter ki wo complaint dhundho jo isi condition ko peasant ke khilaaf kar de." Sentence 2 of s06 ("Jo bachcha point (I) ko hi dobara likh deta hai…") then sets up a real trap in the options.
2. **s05: remove the `quote` from point (5.3) (I), and show the clause on the source instead.** In `question.source.text`, tag `[[own|obtain a receipt in your own handwriting]]`. Board for s05: `{"type": "question", "label": "The deed, for (5.3)", "at": 0}`, then `{"type": "mark", "target": "own", "style": "underline", "at": 1.3}`, then `{"type": "mark", "target": "rcpt", "style": "underline", "at": 2.2}`. Move "Sample split: (I) 1 + (II) 1" to `0.7`, after the card. Leave the point at 3.4 with only `n`, `head`, `text` and `mark`, so the copy reads as the bank's sentence.
3. **s02: put the two lines on screen while Sir compares them.** Board: `{"type": "question", "label": "The deed, for (5.1)", "at": 0}`, then `{"type": "mark", "target": "sold", "style": "underline", "at": 1.2}`, then `{"type": "mark", "target": "same", "style": "highlight", "at": 1.7}`. Keep point (5.1) at `ok:1.4`. Check at 360×640 that both marked lines are visible above the card when it opens. If they are not, have the screen-reviewer confirm the card scrolls to `same`.
4. **Intro: a new opening.** Replace sentence 1 with: "Ek peasant ki attharah sau tihattar ki deed, teen parts, aur examiner ka hisaab simple: 1, 1 aur 2 marks." (en: "One peasant's deed of 1873, three parts, and a simple sum for the examiner: 1, 1 and 2 marks."). Drop "chalo saath me dekhte hain" from sentence 2. Do not say "apne hi" or "once owned" here, because that is the answer to ask 1.
5. **s05 sentence 1: let s06 reveal the split.** Change it to "Ab (5.3), do marks, yaani do points; pehla point deed ki isi condition se." (en: "Now (5.3), two marks, so two points; the first point from this very condition in the deed."). The s06 bridge "Ab tum soch rahe hoge, doosra point bhi box me milega…" then answers a real doubt. The intro may still mention the chapter in general terms.
6. **Use the question's word "condition".** Replace "shart" with "condition" in the s03 `notown` nudge ("Ye deed ki ek condition hai…"), and in the s06 hint, right-answer line 2 and `int` nudge. Change the s06 prompt to "Which complaint of the ryots fits this condition?" (47 characters). In the end lines, use "likha hua proof" and "wo proof" instead of "saboot". Update the `dev` and `en` lines to match.
7. **s02: two different mistakes, not one twice.** Replace `owns` "He still owns two carriages and four bullocks" with a misreading of "on hire" as a favour: `{"v": "kind", "t": "The moneylender kindly lent them back to him"}`. Nudge: "Tumne hire ko favour samajh liya." / "Deed kehti hai on hire, aur hire ke paise lagte hain, phir socho."

Content verdict: FIX
