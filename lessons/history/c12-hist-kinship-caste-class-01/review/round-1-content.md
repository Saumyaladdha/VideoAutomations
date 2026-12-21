# Content review, round 1: c12-hist-kinship-caste-class-01

Reviewer: content-reviewer (fresh agent, did not write the lesson). Round 1: there is no earlier `review.md` or `review/` round to check.

Read: `pipeline/rules/review-checklist.md`, `lesson-rules.md`, `exam-first.md`, `subjects/history/guide.md`, `question.json`, `lesson.json`, `script.md`, `plan.md`, `validate.json` (0 errors, 0 warnings, 8.6 min of speech), `compare.json` (0 errors, 1 warning), `test/*/report.json` (all three finished, no errors).

## Re-solving and checking

I compared the copy with the bank in Python, joining `n + head + text` of every `point` and every `write`:
- All 17 bank sentences are on the board **word for word, in the bank's order, with the bank's numbers**: the 2-sentence opening, (I) to (XII), and the 3-sentence closing. Nothing is missing or reworded.
- Marks on the board: 1 (opening) + 12 × ½ + 1 (closing) = **8**. "sample split" is written once (s02).
- Point heads are 14 to 51 characters (none over 56). Each head is split at a comma or just before the verb. Opening and closing lines are 92 to 103 characters, with `wrap`.
- Counts the voice gives: 17 sentences ✓, twelve points ✓, "chaar points match" = (I) to (IV) ✓. "aath points rule ko toot-te ya challenge hote" (s11) is not quite right: see fix 4.
- Bank answer: 316 words by `split()` (304 without the numerals). "A 300-word answer" on the hook is fair.
- Facts against NCERT: Charudatta, a Brahmana merchant in the Mrichchhakatika ✓; Mandasor silk weavers' guild ✓; Satavahana queens' names from their father's gotra ✓; Shungas and Kanvas were Brahmanas, the immediate successors of the Mauryas ✓; Shakas as mlechchhas ✓; Matanga Jataka ✓; Xuan Zang's observation ✓.
- Spellings follow NCERT: Xuan Zang, Manusmriti, Mrichchhakatika, Mandasor, Satavahana, Shungas, Kanvas, Shakas, mlechchhas. The `dev` lines say them correctly (श्वेन ज़ांग, मृच्छकटिका, मंदसौर, सातवाहन, शुंग, कण्व, म्लेच्छ).

## Checklist

### Blocking: correctness (subject version of the physics block)
- ✓ The final answer matches the teachers' model answer exactly (all 17 sentences, checked in Python).
- ✗ **Every word and number in the voice is right.** In s04, sentence 2, the `dev` line writes "though" as **"दो"**. The same sentence opens "दो, मोस्ट रूलिंग…" ("Two, …"), so the voice will say "two" twice and the second one means nothing. → Fix 2.
- ✗ **Each wrong option is a real mistake, and its feedback names the mistake without giving the answer.** s06, option "endogamy": the nudge says "Endogamy to wo hai jo yahan hua, yaani group ke andar shaadi". With "patriliny" plainly about descent, this hands over "exogamy" (the opposite of what happened). → Fix 1. All other nudges (s03 cards, s05, s09, s11) name the mistake and keep the answer back ✓.
- n/a Figures (none).
- ✓ Every part is covered: both views, evidence, and the student's own conclusion.

### Blocking: the student's experience
- ✓ No ask has its answer visible first. (V), (VII), (XI) and the closing are written `at: "ans"`. The sort cards come before any of (II), (III), (VIII), (IX).
- ✓ Sir explains before each ask, and a bridge follows every answer: s04 "To pehle…", s06 "To turn ke baad…", s07 "Ab ek rule yaad karo…" (recall), s10 "Ab last evidence…", s11 "To last ek mark…".
- ✗ **The student does the deciding steps.** The guide's first ask for `opinion-or-evaluation` is "`catch` the strong word in the claim". The lesson's own first remember point is "Test the strong word in each claim". Yet in s01 Sir underlines "exactly" and "no connection" himself and tells the student to remember them. Meanwhile the s06 ask only checks a term ("exogamy") that Sir has just described in words, and that ask is not on the guide's list for 8 marks (two claims, side, turn, conclusion). → Fix 1.
- ✓ Nothing on screen is in Devanagari.
- n/a Screens at 390×844 and 360×640 are for the screen reviewer. All three `report.json` files are finished with no errors.
- n/a Motion.
- ✓ All three test runs reach the end.
- ✓ No exam year or source is invented ("Competency-based question · teachers' bank").

### Important: quality
- ✓ What Sir says is written as he says it. Mid-sentence `at` values throughout (1.35, 2.35, 0.3, 2.45, 1.6, 1.4, 1.55, 2.4, 1.45). Sir says the idea and the board holds the sentence.
- ✗ **Hinglish sounds like a teacher, with everyday English words.**
  - s01, sentence 1: "behes kar rahe hain". The question says "discussing", and a Hinglish teacher says "discuss kar rahe hain". The `en` line says "arguing", which also drifts from the question. → Fix 6.
  - The rest reads naturally ("Sahi pakda!", "Ab dhyan do", "phir socho").
- ✓ Each ask is the last sentence of a short scene. Prompts are one line, options are short.
- ✓ Praise is a word plus the reason, and every nudge ends "phir socho".
- ✓ The right option's place varies (2nd, 3rd, 1st, 2nd). There are 5 asks (3 to 7) and a signature `sort`. ✗ (minor) The kinds are sort + four mcq. This is fixed by Fix 1, which brings in a `catch`.
- ✓ Bridging after every answer.
- ✓ The trap is told in context. s01: "question ye nahi poochta ki in dono me kaun jeeta" names the one-sided answer before a line is written, and the s05 and s11 nudges confirm it. There is no red line, but `plan.md` §pen colours justifies that: a caution is not a line of the exam copy. Accepted.
- ✓ The copy shows the marking order with a sample split labelled "sample split".
- ✓ Length: within the 400 to 672 s main-path band for 8 marks; validate reports no length warning.

### History reviewer's list (guide §7)
1. ✓ No BC/AD, no century in figures, no dates at all (none are needed).
2. ✓ NCERT spellings on screen and in the voice.
3. ✓ Every point is the bank's sentence, word for word, in order, with its number.
4. ✗ (minor) A careful word is hardened in the voice:
   - s10, sentence 1: "khul kar challenge" ("openly") is not in the bank, which says only "such norms were also challenged".
   - s03, card "Kings shown rich", nudge: "Texts ke hisaab se wahi **sabse** rich" turns "rich" into "the richest", and the bank gives only a partial match ("partly matches").
   → Fix 5. On the board, "generally", "partly", "evidently", "suggests", "may have been" and "may have seemed" are all kept ✓.
5. ✓ Two openings, the turn in words at (V) ("The first view is also not correct,"), and a closing starting "Thus,".
6. ✓ Each point carries a name or text. No "etc.", and no point holds two ideas beyond the bank's own.
7. n/a (not a source question).
8. n/a (no source box).
9. n/a (not Assertion–Reason).
10. ✓ No ask on a date or a fact outside the question, and no ask whose answer is on the board. Only 4 of the 12 points become asks (sort cards excluded).
11. ✓ No judging the past in today's words. Caste terms stay as the bank has them.
12. ✓ No invented year or paper, and no map or picture.
13. ✓ "sample split", and 1 + 6 + 1 = 8.
14. ✓ The sections hold four points each: (I)–(IV), (V)–(VIII), (IX)–(XII). Layout is left to the screen reviewer.

### Important: variety
- ✓ `compare.json` has 0 errors. Its one warning (sort with `predict-then-see`) is justified in `plan.md` §6.
- ✗ (minor) `device` honesty: s06's `choose-formula` does not describe naming an ideal. This goes away with Fix 1. The other devices are acceptable.
- ✓ The hook ("speed": one question for 300 words), the opening and the ending (what-if challenge) differ from the two other History lessons (examiner / real-life-link; two-students / recap-trap). The ask sequence also differs from theirs (`T T A:mcq A:catch A:mcq T A:mcq`, `T A:mcq A:mcq`).
- ✓ The explanation device (one test, two piles, then the turn) is chosen for this question.

## Content verdict: FIX

1. **(Blocking) Give the strong-word test to the student, and drop the term-only s06 ask.**
   - **s01:** remove the two `mark` underlines on `exa` and `noc` at 1.7 and 2.6, because they would show the answer.
     - Change sentence 6 into the ask: "Har claim me ek word hai jo bahut bada daava karta hai. Pehle claim me wo word kaunsa hai?" (en: "Each claim has one word that claims too much. Which is that word in the first claim?").
     - Add a `catch` ask, device `trap-word`, prompt "Which word makes the first view too strong?".
     - Options are keys in the question markup: `[[tt|These texts]]` (nudge: "Texts to dono students ki baat hai, claim ka size kaunsa word batata hai, phir socho."), `[[exa|exactly]]` ok, `[[hpl|how people lived]]` (nudge: "Ye batata hai claim kis baare me hai, par kitna bada daava hai wo kaunsa word kehta hai, phir socho.").
     - Right-answer line: "Sahi pakda! Exactly ka matlab har cheez, bina kisi farak ke. Doosre claim me yahi kaam no connection karta hai, aur poora answer inhi do words ko test karega." Write the two underlines in that line (`ok:` timing).
   - **s06:** make it a told scene with no ask.
     - Replace sentence 4 ("Batao, isne kaunsa ideal toda?") with "Ye exogamy ke ideal ke against gaya, yaani gotra ke bahar shaadi ka rule." (en: "This went against the ideal of exogamy, the rule of marriage outside the gotra.").
     - Write point (VII) at about 3.4.
     - This removes the "endogamy" nudge that gives the answer and the dishonest `choose-formula` device. Asks stay at 5: catch, sort, mcq, mcq, mcq.
     - Rerun `compare.py` and check that the catch does not clash with the colonialism lesson's `trap-word` catch within the budget.
   - If the writer keeps the s06 mcq instead, the endogamy nudge must at least stop naming what happened: "Ye word ek practice ka naam hai, sawaal us ideal ka hai jo rule ne recommend kiya tha, phir socho." In that case the s01 catch is still required.
2. **(Blocking) s04, sentence 2, voice:** change hi to "Do, most ruling dynasties ne patriliny follow karne ka claim kiya, **halaanki** practice me variations the." and dev to "दो, मोस्ट रूलिंग डायनेस्टीज़ ने पैट्रिलिनी फ़ॉलो करने का क्लेम किया, **हालाँकि** प्रैक्टिस में वेरिएशन्स थे।" As written, "though" becomes "दो" and is heard as "two". Grep all `dev` lines for other English words written as Hindi homophones.
3. **s06, sentence 3, clarity:** "phir bhi inme se kuch queens same gotra ki thi" does not say same as whom, so the student cannot see why exogamy is broken. Say "phir bhi inme se kuch queens same gotra ki thi, yaani shaadi kin group ke andar hui" (NCERT's own gloss of endogamy). The board point (VII) stays the bank's sentence.
4. **s11, sentence 2:** "aath points rule ko toot-te ya challenge hote" counts (V) as a broken rule, but (V) is the turn. Say "aur baaki aath points pehle student ke exactly ko kaat-te hain" (en: "and the other eight cut down the first student's 'exactly'"). The "aath against chaar" nudge stays consistent.
5. **Careful words in the voice:**
   - s10, sentence 1: drop "khul kar". Say "Ab last evidence, kabhi kabhi norms ko challenge bhi kiya gaya."
   - s03, card "Kings shown rich", nudge 1: "Texts ke hisaab se wahi sabse rich." → "Brahmanical rules me wealth kiske paas honi thi, ye socho." and keep "Ab traditions dekho, phir socho."
6. **s01, sentence 1:** "behes kar rahe hain" → "discuss kar rahe hain" (dev "डिस्कस कर रहे हैं", en "Two students are discussing the Dharmasutras and Dharmashastras."), to match the question's own word.
7. **(Nit) s02:** sentence 4, "Aur yahi compare karna hamara poora kaam hai", follows the sample-split sentence, so "yahi" now points at the marks. Swap sentences 3 and 4, and move the "sample split" write to the new sentence 4 (about 4.35).

Content verdict: FIX
