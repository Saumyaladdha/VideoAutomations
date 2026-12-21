# Content review, round 1: c12-bst-nature-of-mgmt-02

Business Studies, Class 12, Chapter 1. Teachers' bank Q3, 3 marks, identify-from-case, format `case`.
Read: review-checklist, lesson-rules, exam-first, subjects/business-studies/guide.md (§1, §2 Q3, §3, §7), question.json, lesson.json, script.md, analysis.md, plan.md, validate.json, compare.json, the other two lessons of the chapter, and the three test reports.

## Earlier fixes
None: this is round 1 (no `review.md` and no earlier `review/` files).

## 1. Re-solving the question

The case shows the three organisational objectives: survival (sentence 3, revenue covers costs), profit (sentences 6 and 7: "started making profits", "a big incentive ... for the continued successful operation"), growth (sentences 9 and 10: more capital, more employees, wider product line). This matches the teachers' model answer.

Checked in Python against `question.json`:
- The case on the card is identical to `question.source.text` once the `[[surv|...]]` markup is removed. Nothing renamed or shortened; 'Quick Solutions' kept in single quotes.
- The opening line and all three points (head, quote, text, mark) are copied word for word from the model answer. Every piece of every quote (split at "...") is found in the case word for word.
- Marked pieces: `obj` "the objectives of management", `ql` "Quoting lines", `surv` "was earning enough revenue to cover the costs": each occurs exactly once. `underline` and `highlight` only, no `circle`.
- The three options of ask C are word-for-word pieces of the case (70, 67, 67 characters), each occurring once. "Survival" is really the third sentence of the case, as Sir says in s02.
- Marks on the board: 1 + 1 + 1 = 3; the opening line carries no mark, as the guide's Q3 copy says.
- No ₹ amounts or figures in this case; nothing to compute.
- Main path (intro, s01, s02, s02_ok, s03, s04, s04_ok, s05, s05_ok, s06, end, from `dur.json`): 229.7 s, inside 165 to 255 s for 3 marks. Three asks (2 to 3 allowed).

## 2. Checklist

### Blocking: correctness (the physics block, read for this subject)
- ✓ The answer is correct and is the teachers' model answer, unchanged.
- ✓ Every word on the board and every quote is exact (above). No numbers to check.
- ✓ Each wrong option is a real mistake and its nudge names it without the answer: Profit for the survival line (guide §5's chapter trap; analysis mistake 4); Personal for the "Sana and Mihir" line (the names read as a personal objective); Survival for "continued operation"; a better product, and the design line, for growth. Every nudge ends "phir socho."
- n/a Figures: none, as guide §6 advises.
- ✓ Every part covered: the opening line and all three points are on the board with their marks.

### Blocking: the student's experience
- ✓ No ask has its answer on the board before it is asked. Ask A: the three names are only spoken; the opening line is written in s03, after the ask. Ask B: "profit" is in the opening line (validator warning), but the ask is whether the "It ..." line belongs to Profit or to Personal or Survival; the tempting answer, Personal, is not on the board. Accepted, as plan §9.1 says. Ask C: nothing about growth is written before it.
- ✓ Sir explains before every ask (story, then stop at the line; the story moves on and he reads the "It" line; the meaning of growth plus a caution), and every scene after an answer opens with a bridge ("To survival mil gaya", "Ab story aage chalti hai", "To do objectives ho gaye", "To ye line pakki").
- ✓ The student decides something in each of the three marked points (3 of 3), including the last.
- ✓ Nothing on screen in Devanagari: hook, prompts, options, board, remember and word cards are English.
- n/a Screen readability: the screen-reviewer's item. All three test runs finished.
- ✓ Nothing vanishes; the board only grows (two sections of points, no swaps).
- ✓ The lesson reaches the end in all three runs (`test/*/report.json`: finished, no errors).
- ✓ No invented exam year or source: "Competency-based question · teachers' bank".

### Important: quality
- ✓ What Sir says is written as he says it: opening line at s03 0.3, point 1 at 1.15 (while he dictates it), point 2 at ok:1.3, point 3 at s06 1.1. The NCERT list of three objectives in s02 is deliberately not written (it would give ask A away).
- ✓ with fixes 2 and 4 below: the Hinglish reads like a teacher; the plan's word rules are kept ("last hisse", "equal", "yahin par marks kat-te hain"). Minor: "doosra objective saaf hai" (s04) would be "clear hai" from most Hinglish teachers; not a fix.
- ✗ **s05:** the caution before ask C points to the wrong place in the story and towards the answer (fix 1).
- ✗ **s03, sentence 2:** a half-and-half split of the point's mark is stated as fact; the teachers' bank marks each point as a whole 1, and the split is not in any marking scheme we hold (fix 2).
- ✗ **s02, right-answer line (and the hint):** "upar kuch nahi bacha" adds a detail the case does not print (guide §1: never add to the story; §7 item 10) (fix 3).
- ✓ Each ask is the last sentence of a short scene (3 sentences each); prompts are one line.
- ✓ Praise is a word plus the reason; three different openers ("Sahi socha!", "Ye hui na baat!", "Kya baat hai!"), none of the library's over-used ones.
- ✓ Kinds mcq (with bet), tiles, mcq; never the same kind twice in a row; correct positions 2, 3, 1.
- ✓ The trap (covers costs = survival, not profit) is met in context at ask A, answered in its nudges and confirmed on the end card. Plan §1 keeps the copy free of a red line; for this subject that is acceptable.
- ✓ The copy on the board is the exam answer, in the teachers' order, with the bank's marks.
- ✓ Length fits (229.7 s).

### Important: variety
- ✓ `compare.json`: no errors, no warnings. Validator warnings are both answered in plan §9 and §10 (the catch was tried and refused by `compare.py` because lesson 01 has one).
- ✓ `style` and devices are honest: the bet really sits on the line students are sure is profit; the two `next-step` asks really choose where the next line of the copy goes.
- ✓ Hook (real-life cafe), opening ("Pehle case ki story sun lo"), and topic differ from lesson 01 (speed hook, effective/efficient) and lesson 03 (trap hook, characteristics).
- ✗ **End, sentence 0:** "Dekha, teeno objectives tumne case ki lines se khud pakde." is the library's stock closing: ten other lessons open their end with "Dekha, ...", and c12-geo-human-settlements-01 has almost the same sentence ("Dekha, teeno marks tumne table ki figures se khud nikale.") (fix 4).

### Subject guide, reviewer's list (§7)
- ✓ 1: headings are NCERT's terms (Survival, Profit, Growth), no full stops.
- ✓ 2: n/a as such for "quoting lines"; the opening line names the group, as the guide's Q3 copy does.
- ✓ 3: every point has its quote, word for word, with "..." where words are skipped.
- ✓ 4: no neighbour concept named; "efficiency"/"effectiveness" never said.
- ✓ 5: exactly three points, all organisational objectives.
- ✓ 6: each point has a heading, a quote and one sentence ("state").
- n/a 7, 8, 9, 12, 13.
- ✓ 10: names and company kept as printed; see fix 3 for the one added detail in the voice.
- ✓ 11: n/a (no sub-parts).
- ✓ 14: no "etc."; about 75 words of copy; the chapter is not taught.
- ✓ 15: no ask on a story detail; "within two years" is never worked on.

## 3. Fixes (none blocking)

The voice is already recorded (`status.json`), so each fix below re-records only the clips named: s05, s03, s02_ok (and s02_hint), end.

1. **s05, sentence 1: remove the cue to "the last part of the story".** The two wrong options come from sentences 2 and 5 of the case, the right one from sentence 9; "story ke last hisse me" is untrue of the tempting lines and sends the student straight to the answer.
   - `hi`: "Dhyan rakho, is story me kai achhi baatein hain, par har achhi baat growth nahi hoti."
   - `dev`: "ध्यान रखो, इस स्टोरी में कई अच्छी बातें हैं, पर हर अच्छी बात ग्रोथ नहीं होती।"
   - `en`: "Be careful: the story says many good things, but not every good thing is growth."
2. **s03, sentence 2: drop the invented half-and-half split.** The bank gives each point 1 mark as a whole (guide §2).
   - `hi`: "Ye poora point ek mark ka hai: objective, uski line aur ek sentence, teeno saath me chahiye."
   - `dev`: "ये पूरा पॉइंट एक मार्क का है, ऑब्जेक्टिव, उसकी लाइन और एक सेंटेंस, तीनों साथ में चाहिए।"
   - `en`: "This whole point is worth one mark: the objective, its line and one sentence are all needed together."
   - Keep point 1's `at` at 1.15 (sentence 1 is unchanged).
3. **s02, right-answer line (sentence 1) and the hint: say only what the case says.** The case says the revenue was "enough to cover the costs"; it never says nothing was left over.
   - Right answer `hi`: "Line sirf itna kehti hai ki revenue se costs cover ho rahi hain, profit ki koi baat nahi, to business bas chalta reh sakta hai, aur yahi survival hai."
   - `dev`: "लाइन सिर्फ़ इतना कहती है कि रेवेन्यू से कॉस्ट्स कवर हो रही हैं, प्रॉफ़िट की कोई बात नहीं, तो बिज़नेस बस चलता रह सकता है, और यही सर्वाइवल है।"
   - `en`: "The line only says that the revenue covers the costs, nothing about profit, so the business can just keep going, and that is survival."
   - Hint `hi`: "Line me dekho, kya ye costs ke baad bache hue paison ki baat karti hai?" `dev`: "लाइन में देखो, क्या ये कॉस्ट्स के बाद बचे हुए पैसों की बात करती है?" `en`: "Look at the line: does it talk about money left over after the costs?"
4. **End, sentence 0: replace the library's stock closing opener.**
   - `hi`: "Survival, profit aur growth, teeno ka saboot case ki apni lines me tha."
   - `dev`: "सर्वाइवल, प्रॉफ़िट और ग्रोथ, तीनों का सबूत केस की अपनी लाइन्स में था।"
   - `en`: "Survival, profit and growth: the proof of all three was in the case's own lines."
   - Keep `remember_at` [1.3, 2.25, 2.75]: sentences 1 and 2 are unchanged.

After the fixes, rerun `validate.py`, `compare.py`, `build.py` and the three test runs; the main path drops by a few seconds and stays inside 165 to 255 s.

Content verdict: PASS
