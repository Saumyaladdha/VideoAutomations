# Content review, round 1: c12-acc-partnership-basics-02

Reviewer: content-reviewer (fresh agent, not the writer). Accountancy, Class 12, chapter 1, teachers' bank Q5 (case, 4 × 1 mark).
Read: review-checklist, lesson-rules, exam-first, `subjects/accountancy/guide.md` (sections 1 and 7), question.json, lesson.json, script.md, plan.md, validate.json, compare.json, the three `test/*/report.json`, the 360×640 contact sheets, and the lesson.json of basics-01 and basics-03. This is round 1: there are no earlier fixes to check.

## 1. Re-solve (Python)

| Item | Computed | Lesson | |
|---|---|---|---|
| Interest due: Abha, Babita, total | 50,000 · 1,00,000 · 1,50,000 | L2, L3, L4; "pachaas hazaar", "ek lakh", "dedh lakh" | ✓ |
| (i) Abha allowed = 90,000 × 50,000 / 1,50,000 | 30,000 → (D) | L6, L7 | ✓ |
| Rohan's line 3 = 90,000 × 2/3 | 60,000 (more than her due of 50,000) | copy line 3, marked ✗ | ✓ |
| (ii) Babita's interest; profit left after interest | 60,000; 0 → (C) Nil | L9, L10 | ✓ |
| (ii) tile ₹ 30,000 = 90,000 shared 2 : 1, Babita's 1/3 | 30,000 | nudge "direct 2 is to 1" | ✓ |
| (iii) remaining = 2,40,000 − 1,50,000; Babita 1/3 | 90,000; 30,000 → (B) | L12 to L15 | ✓ |
| (iii) distractors: 2,40,000 × 1/3; 90,000 × 2/3 | 80,000 (A); 60,000 (C) | options 1 and 2 | ✓ |
| (iv) loss year | Nil → (C) (B 10,000 and D 16,667 are "part of it" mistakes) | L18 | ✓ |
| End challenge: profit exactly 1,50,000 | Abha 50,000; Babita's share in profit Nil | not answered by Sir | ✓ |
| Main path (intro + scenes + right-answer lines + end) | 640 words, about 278 s at 2.3 words/s | limit 200 to 320 s | ✓ |
| Marks on lines | 1 + 1 + 1 + 1 = 4, each on an "Answer:" line, ≤ 40 characters | | ✓ |

Every amount Sir speaks matches the board (pachaas hazaar, saath hazaar, nabbe hazaar, tees hazaar, dedh lakh, do lakh chaalees hazaar, paanch lakh, das lakh). The answers match the teachers' model answer: (D), (C), (B), (C).

## 2. Checklist

### Blocking: correctness
- ✓ Final answers correct and equal to the model answer.
- ✓ Every number, ratio and amount on the board and in the voice; `2 : 1`, `1 : 2`, `₹ 2,40,000`, `−` used correctly.
- ✓ Each wrong option is a real mistake (stopped at the due; profit ratio for interest; interest taken as share; profit shared before interest; Abha's fraction; deed over the loss). No nudge states the answer.
- n/a Figures (none, by plan).
- ✓ All four parts are covered, each under its own heading with its own card and answer line.

### Blocking: the student's experience
- ✓ No ask has its answer on the board before it (part (iii) asks the working, part (iv) the decision, because ₹ 30,000 and Nil are already up: guide §7.12 handled).
- ✓ Sir explains before each ask.
- ✗ **The student does the step; Sir does not do it for them. s05** Sir's set-up does both decisions of part (ii) aloud before the tile:
  - "nabbe hazaar me se tees hazaar Abha ko gaye, **to baaki saath hazaar** Babita ka interest hai": with "baaki", the whole ₹ 90,000 is used up. That is the line the student should find.
  - "Par yahan Babita ka interest nahi, uska share in profit poocha hai": this answers the main distractor, the ₹ 60,000 tile, before it is offered.
  - The student is left choosing between Nil and ₹ 30,000, with the reasoning already spoken. The hint ("add karo, aur profit ke saamne rakho") asks for an addition Sir has already done. The device `compute` is not honest while Sir computes. **Fix 1.**
- ✓ Nothing on screen is in Devanagari.
- ✓ The 360×640 sheets I looked at (s04 to s07) show the card, copy and options whole. The screen-reviewer owns this item, and the "4 M" chip is a known player issue (plan, Needs 2).
- ✓ Nothing is wiped; the board only grows.
- ✓ All three test runs finished: no errors, overflow, hidden or size changes.
- ✓ No invented year or paper: the source label is "Competency-based question · teachers' bank"; 1st April, 2023 is from the case.

### Important: quality
- ✗ **What Sir says is written as he says it. s06** has three sentences with no line written, only the heading, card and underline (screen `test/360x640-wrong/30_3-0-s06.png`: the board is empty under the card). Sentences 1 and 2 hold the step "the profit is more than the full interest, so full interest is allowed". That step is a line in the **teachers' model answer** for (iii) ("Profit ₹ 2,40,000 is more than the full interest of ₹ 1,50,000, so full interest is allowed."). The model answer is the answer of record, and this is where the mark for (iii) starts, so it belongs on the copy. **Fix 3.**
- ✓ The other scenes write on the word: s02 L2 and L3, s03 L4, and every right-answer line, timed to its sentence.
- ✓ Hinglish sounds like a teacher ("Tanvi yahin ruk gayi…", "Kya use apne due se zyada allowed ho sakta hai"). English words are used where expected (profit, interest, share, due, allowed, last part, small questions). No textbook Hindi.
- ✓ Each ask is the last sentence of its scene; the prompts are one short line; the options are short (≤ 35 characters).
- ✓ Praise is a word plus a reason, and the four openers differ. Every nudge ends "phir socho".
- ✗ **An option gives itself away by echoing Sir. s08** sentence 0 says "is saal **profit hua hi nahi**", and the right option reads "None: **there is no profit** to pay it". Together with L4 ("cannot exceed the profit") on the board, the student matches the words instead of weighing the deed against the loss, which the plan calls "the real pull". **Fix 2.**
- ✓ Kinds vary (examine, tiles, mcq, mcq); the right positions are 2nd, 3rd and 1st; 4 asks is within 3 to 4 for 4 marks.
- ✓ Bridges: "To part (i)…", "Tanvi yahin ruk gayi" (caution), "Rohan ne ye baat pakad li thi" (pre-empts a doubt), "Ab part (ii)/(iii)/last part" (next step). The s07 praise also pre-empts the {1/3} confusion with part (i). Good.
- ✗ **The trap is told in context, in red, once.** The lesson has no red line. The trap of this question (interest due is not interest allowed; it cannot exceed the profit) is L4 in s03, written blue. Guide §3 says "red the trap line", and the chapter's peer basics-03 writes its trap line in red. **Fix 4.**
- ✓ The copy on the board is the exam answer, in the guide's Q5 order, with 1 mark beside each answer line.
- ✓ Length: about 4.6 minutes of voice on the main path.

### Important: variety
- ✓ compare.json has 2 peers, 0 errors and 0 warnings; validate.json has 0 errors and 0 warnings.
- ✓ `style` and devices are honest, except `compute` on s05 (see the s05 item above; Fix 1 makes it honest).
- ✓ The special interaction (examine) teaches here. Line 3 is visibly wrong from what Sir has just said ("allowed isse kam hoga"), and the student reasons back to line 2's ratio. The section titles are this question's own.
- ✓ Against the chapter: basics-01 is surprise / real-life-link / sort + mcq; basics-03 is examiner / next-topic-link / two + mcq + tiles. This lesson is two-students / what-if-challenge / examine + tiles + mcq + mcq. The hook, opening sentence, closing sentence and praise openers all differ.
- ✓ The device fits the question: no slider and no figure, which is right for three separate profit cases.

### Guide §7 (Accountancy reviewer's list)
1–3 n/a (no account or entry) · 4 ✓ (the deed's 10% used) · 5 n/a · 6 ✓ (interest capped at the profit; Nil in a loss) · 7–8 n/a · 9 ✓ (`2 : 1`, Indian commas, `Nil`) · 10 ✓ (1 mark per part, on the answer line) · 11 ✓ · 12 ✓ · 13 ✓ (no ask on addition or narration) · 14 n/a here (screen-reviewer) · 15 ✓.

## Content verdict: FIX

1. **[lesson] s05: give part (ii)'s decision back to the student (Blocking).** Replace `say[0]` and `say[1]`; keep `say[2]` ("To Babita ka share in profit kitna hoga?") and the ask as they are:
   - say[0]
     - hi "Ab part (ii): yahan Babita ka share in profit poocha hai."
     - dev "अब पार्ट टू, यहाँ बबीता का शेयर इन प्रॉफ़िट पूछा है।"
     - en "Now part (ii): here it asks for Babita's share in profit."
   - say[1]
     - hi "Appropriation me order ye hai: pehle interest on capital jaata hai, aur uske baad jo profit bachta hai, wahi 2 is to 1 me share hota hai."
     - dev "अप्रोप्रिएशन में ऑर्डर ये है, पहले इंटरेस्ट ऑन कैपिटल जाता है, और उसके बाद जो प्रॉफ़िट बचता है, वही टू इज़ टू वन में शेयर होता है।"
     - en "The order of appropriation is this: interest on capital goes first, and only the profit left after it is shared 2 : 1."
   - Move the `q2` highlight to `at` 0.6.
   - Why it works: neither "baaki saath hazaar" nor "interest nahi" is spoken, so the ₹ 60,000 tile stays a live mistake. The student finds on the board that all ₹ 90,000 went as interest (Rohan's line 1, ticked ✓, and L4).
   - Everything else stays: the ₹ 60,000 nudge, the right-answer line (which still speaks the bank's bracket), L9, L10 and the hint. Update script.md and plan.md §4 to match.
2. **[lesson] s08 say[0]: stop the right option echoing Sir.**
   - hi "Ab last part: maan lo is saal firm ko tees hazaar ka loss hua."
   - dev "अब लास्ट पार्ट, मान लो इस साल फ़र्म को तीस हज़ार का लॉस हुआ।"
   - en "Now the last part: suppose the firm made a loss of ₹ 30,000 this year."
   - Move the `p4` underline to about 0.8 (on "loss"). Keep the options as they are.
3. **[lesson] s06: write the bank's (iii) line as Sir says it.**
   - Add a board item: `{"type": "write", "wrap": true, "color": "blue", "at": 1.3, "text": "Profit ₹ 2,40,000 is more than the full interest of ₹ 1,50,000, so full interest is allowed."}`.
   - This is 93 characters, the model answer's own sentence. It gives away no option of s07: the choice between the whole and the remaining profit, and between 1/3 and 2/3, stays.
   - Note it in plan.md §2 as L11a, citing the model answer.
4. **[lesson] s03 L4: write the trap in red.** Set `"color": "red"` on the wrapped line "Total due ₹ 1,50,000, but the profit is only ₹ 90,000. Interest on capital cannot exceed the profit."
   - It is the one trap line of the lesson (guide §3 pen rule; basics-03 does the same).
   - No other line turns red.

After the fixes, rerun `validate.py`, `compare.py`, `build.py` and the three `test.js` runs. Then check that the main path stays within 200 to 320 s; the net change is about +10 words.
