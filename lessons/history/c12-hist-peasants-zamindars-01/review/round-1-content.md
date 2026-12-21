# Content review, round 1: c12-hist-peasants-zamindars-01

Reviewer: content-reviewer (fresh agent, not the writer). Round 1: there is no earlier `review.md` or `review/` file, so there are no earlier fixes to check.

Read: `pipeline/rules/review-checklist.md`, `exam-first.md`, `subjects/history/guide.md` (sections 1 to 7), `question.json`, `lesson.json`, `script.md`, `analysis.md`, `plan.md`, `validate.json`, `compare.json`, `test/*/report.json`, and the 390x844 contact sheets. I also read the other two History lessons, for variety.

## Re-solve

- (R): NCERT Theme 8, section 2.2 (p. 204) gives “The relatively easy availability of uncultivated land and the competition over labour resources”, so (R) is **true**.
- (A): NCERT says this “made this an effective weapon in the hands of cultivators”. (A) says “ineffective”, so it is **false**.
- In Python, the four options checked against (A) false and (R) true leave `['D']`. That matches the bank's key: **Ans. D. (A) is false, but (R) is true.**
- In Python, every sentence on the board (Check (R) text, the two sentences of Check (A), the Link, and the answer line) appears word for word in `question.json` `model_answer`. The order follows the bank's explanation: (R) first, then (A), then the summary sentence as the Link. No sentence is added and none is dropped.
- The only mark is the 1 on the answer line, which equals `marks`. The bank gives no finer split, so no "sample" label is needed.
- Main path: 244 words, about 106 s. The History 1-mark window is 45 to 110 s with 1 to 2 asks; the lesson has 2 asks.

## Checklist

### Blocking: correctness (History reading of the physics items)
- ✓ The final answer is correct and matches the teachers' answer (D).
- ✗ Every fact on the board and in the voice is correct. The board is correct. The voice twice says that (R) talks about desertion itself:
  - s03 `say[0]`: "Reason true hai aur desertion ki hi baat karta hai";
  - s03 option A nudge: "Reason desertion ki hi baat karta hai, **ye sahi hai**".

  (R) is about land and labour and never mentions desertion. It is the *condition* that made desertion effective. The nudge even confirms the wrong claim with "ye sahi hai". A History teacher who treats every statement as a witness would not misdescribe the statement on the card. **Fix 1.**
- ✓ Each wrong option is a real mistake (analysis section 6: mistakes 1 to 6). No nudge gives away the answer.
- n/a Figures (there are none, and none are needed).
- ✓ Every part is covered: both checks, the link and the option line are all on the copy.

### Blocking: the student's experience
- ✓ No ask has its answer on the board beforehand:
  - Check (A) and the `ineff` highlight appear only at Ask 1's answer.
  - The Link and the answer line appear only at Ask 2's answer.
  - Note on Ask 2: with "Check (A): false" visible, D can be worked out from the heads. The guide (section 4) requires this order for Assertion–Reason ("the checks, never the option first"; the final answer is the student's), and Sir voices the option-A lure before the ask. I accept it.
- ✓ Sir explains before each ask, and a bridge leads into each one: "To option baad me, pehle Reason" and "Ab link".
- ✓ The student makes the decisions: the verdict on (A), the bet, and the option line.
- ✓ No Devanagari on screen.
- (screen-reviewer) Readable at all sizes. One content concern, Fix 3: at 390x844 (`08_ask-s02.png`) the Assertion line is scrolled out of view when Ask 1 opens. This ask is entirely about reading the word “ineffective”.
- ✓ All three test runs finished with no errors.
- ✓ No invented year or source. The label is "Competency-based question · teachers' bank".

### Important: quality
- ✓ The board follows the voice:
  - The question marks fall on the phrases as Sir says them.
  - Check (R) appears in s02 at 0.85, as Sir says "(R) true".
  - The second sentence of Check (A) is said in the praise, so the board holds nothing Sir has not said.
- ✓ The Hinglish reads naturally, with English kept where a teacher would use it: Assertion, Reason, uncultivated land, labour, effective, weapon, compromise, revenue demands. No forced Hindi.
- ✗ Asks are short and their options are clear. The Ask 1 options "It failed, but (A) denies it: false" and "It worked, but (A) denies it: false" use a vague "it" with "denies". In option 4, "denies it" would mean (A) denies that it *failed*, which (A) does not do. The 2x2 is hard to read in the few seconds before a bet. **Fix 2.**
- ✓ Praise is a word plus a reason ("Kya baat hai!" and "Ekdum sahi!", then the reason). Every nudge ends "phir socho". `sure_say` names no mistake.
- ✓ There are 2 asks (mcq + bet, then a plain mcq). The correct options sit at positions 3 and 4 (Ask 2's order is fixed by the printed options).
- ✓ Bridging is in place:
  - After Ask 1, the praise names the panchayat condition (recall).
  - After Ask 2, the praise covers the copy format: write the whole option, not only the letter.
- ✓ The trap is told once, in context: “ineffective” is highlighted at the answer, and the end card has remember point 1.
- ✓ The exam copy is on the board in order: checks, link, answer line with mark 1.
- ✓ Length fits: about 106 s, inside History's 110 s.
- Guide section 7, items 1 to 14:
  - ✓ no BC/AD and no dates;
  - ✓ no names to spell;
  - ✓ the bank's sentences are word for word;
  - ✓ "relatively" is kept in the voice;
  - ✓ checks at `ans`, not the option first; with key D, Sir says that (R) is why (A) fails (s02 praise, s03 praise, Link);
  - ✓ no ask on a fact outside the question;
  - ✓ no judgement in today's words;
  - ✓ marks add up;
  - n/a 8-mark screens;
  - n/a source box.
- Nit: Ask 1's option badges are lettered A to D, and the correct badge is **C**, on a question whose answer is **D**. A student who skims could carry "C" into the copy. This is a player matter. **Fix 4.**

### Important: variety
- ✓ `compare.json` has no errors and no warnings. The validate warning "1 sections" is justified in the writer's notes: both checks stay above Ask 2's card.
- ✓ `style` and `device` are honest: the `two-students` hook does close ("Rohan sahi tha"), `confidence-bet` is a real bet, and `next-step` is the option line.
- ✓ The part title and scene titles are named for this question.
- ✓ The hook and ending differ from the other two History lessons (examiner/real-life-link and speed/what-if-challenge). Nit: all three History intros open with "Ghabrao mat" ("Theek hai, ghabrao mat…" here), which makes a subject-wide habit. **Fix 5.**
- ✓ The bet is chosen for this question: the Assertion is a half-remembered textbook line, so sure-and-wrong is the trap. The plan explains why `lightning` was rejected and `catch` left to the other lessons.

## Fixes

1. **[lesson, voice text] s03: stop saying that (R) is "about desertion itself".**
   - s03 `say[0]`:
     - hi: "Ab link: Reason true hai aur desertion se hi juda lagta hai, to kya ye correct explanation hai?"
     - dev: "अब लिंक, रीज़न ट्रू है और डेज़र्शन से ही जुड़ा लगता है, तो क्या ये करेक्ट एक्सप्लेनेशन है?"
     - en: "Now the link: the Reason is true and seems tied to desertion itself, so is it the correct explanation?"
   - s03 option A (`v: "A"`) `say[0]`:
     - hi: "Reason desertion se juda hai, ye sahi hai, par ye option dono statements ko true maanta hai."
     - dev: "रीज़न डेज़र्शन से जुड़ा है, ये सही है, पर ये ऑप्शन दोनों स्टेटमेंट्स को ट्रू मानता है।"
     - en: "The Reason is linked to desertion, that is right, but this option takes both statements as true."
   - Do this before voice is recorded.
2. **[lesson] s02 Ask 1: make the 2x2 options plain.** Keep the order, `v` values, `ok` and nudges, and change only `t`:
   - `failagree`: "It failed, so (A) is true"
   - `workagree`: "It worked, so (A) is true"
   - `workdeny` ✓: "It worked, so (A) is false"
   - `faildeny`: "It failed, so (A) is false"

   Each is 25 to 26 characters, with no vague "it" or "denies". The nudges still fit word for word.
3. **[player / screen-reviewer] Ask 1: keep the Assertion in view.** At 390x844 and 360x640, the Assertion scrolls above the view when the Ask 1 card opens (writer's "Needs", `08_ask-s02.png`). The player should keep the last `mark` target on the question card visible when an ask card opens. Until it does, record this in `pipeline/KNOWN-ISSUES.md`. Do not copy (A)'s words into the prompt.
4. **[player, KNOWN-ISSUES] Ask option badges A to D on an Assertion–Reason lesson.** In Ask 1, the ticked badge "C" can be mistaken for the question's option C. Add this to `KNOWN-ISSUES.md` (badges such as 1 to 4, or none, for asks that are not the printed options). Fix 2's wording reduces the risk now.
5. **[lesson, nits]** Do these before voice:
   - intro `say[0]`: change the opener so the three History lessons do not all start "Ghabrao mat". For example, hi: "Ek mark, do statements, chaar options: chalo dhyan se padhte hain." en: "One mark, two statements, four options: let's read carefully."
   - end `say[0]`: "yahan ek ineffective ne line ulat di" becomes "yahan ek word, ineffective, ne poori baat ulat di" (en: "here one word, ineffective, turned the whole statement around"). Update `dev` to match.

Content verdict: FIX
1. s03 voice and the option-A nudge wrongly say that (R) is "about desertion itself" (Fix 1).
2. Make Ask 1's options plain: "It worked, so (A) is false" (Fix 2).
3. Keep the Assertion in view when Ask 1 opens [player] (Fix 3).
4. Ask badge letters clash with the question's A to D [player, KNOWN-ISSUES] (Fix 4).
5. Nits on the intro opener and the end line (Fix 5).
