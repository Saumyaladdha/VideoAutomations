# Content review, round 1: c12-bst-nature-of-mgmt-01

Reviewer: content-reviewer (did not write this lesson). Business Studies, Class 12, Chapter 1, teachers' bank Q1, 1 mark, `situation-application`, format `mcq`.

Read: `pipeline/rules/review-checklist.md`, `lesson-rules.md`, `exam-first.md`, `subjects/business-studies/guide.md`, `question.json`, `analysis.md`, `plan.md`, `lesson.json`, `script.md`, `validate.json`, `compare.json`, `dur.json`, `video/check/speech.json`, `video/*.record.json`, all three `test/*/report.json` and contact sheets, two frames from the recorded video (84 s and 87 s), and the two other lessons of the chapter (`-02`, `-03`).

Earlier rounds: none. There is no `review.md` and no `review/` folder before this file, so there are no earlier fixes to check.

## 1. Re-solve (Python)

- Effective: the task was "to be completed within six months" and it was "completed ... on time", so it is effective. Efficient: spent = ₹ 12,00,000 + ₹ 2,00,000 > budget, so the cost was not the minimum and it is not efficient. Truth table: A False, B False, **C True**, D False. This matches the teachers' answer `(C) Effective but not efficient` and the past-year bank.
- Board copy against the model answer: L1 + L2 = model line 1, L3 + L4 = model line 2, L5 = model line 3 (with `**` removed). All are True. Lengths are 75, 70, 81, 87 and 39 characters: wrapped lines are 110 or less, and the marked line is 40 or less. Marks on the copy: 1 = question marks.
- Question card against `question.json` with the `[[..]]` tags removed: identical. The options are identical.
- ₹ on screen: only `₹ 12,00,000` and `₹ 2,00,000`. There is no Rs., INR, million, ₹ 14,00,000 or percentage anywhere. Sir says "barah lakh" and "do lakh", never a sum.
- Devanagari only in `dev` fields.
- Main path (intro + s01 + s02 + s03 + s03_ok + s04 + s04_ok + end) is **93.1 s**. The limit for a 1-mark lesson is 100 s, and validate fails it at 112 s.

## 2. Checklist

### Blocking: correctness
- ✓ The final answer is correct and matches `question.json`: (C), with the option's full words on the green line, mark 1.
- ✓ Every figure on the board and in the voice is right (₹ 12,00,000 / barah lakh; ₹ 2,00,000 / do lakh; six months / chhe mahine). The ₹ figures are quoted as clues, not added.
- ✓ Each wrong option is a real mistake, and its nudge names it without giving the answer. Catch: `bud` takes the plan for the result, `time` swaps the words, `out` takes the method for the result. Option: (A) ignores "additional", (B) swaps the words, (D) lets the budget decide the goal. Every nudge ends "phir socho." or "phir dekho.". The `out` nudge ("us method se cost ka kya hua") points near the answer but does not name it, which is acceptable.
- n/a Figures (none, as the guide says).
- n/a Multi-part (single 1-mark item).

### Blocking: the student's experience
- ✓ No ask has its answer visible first. At the catch, card 2 carries no underline, and L4 and "not efficient" are not written. At the option, L4 and L5 are not written and option (C) has no tick (390 frame 10, 360 frame 14).
- ✓ Sir explains before each ask. s02 shows the method (target, then result, then verdict) on the first word, and s03 writes the efficiency definition before the catch. s04 opens with a bridge ("To do baatein pakki hain ...").
- ✓ The student does the mark-winning decisions: the cost clue, the efficiency verdict and the option. Sir does only the easy half (on time, so effective), which the analysis allows.
- ✓ Nothing on screen is in Devanagari.
- ✓ Readable at 390×844 and 360×640 in every frame I looked at (content view only; the screen reviewer owns this). See note B about the answer line.
- ✓ Nothing jumps. Card 2 is a new card, not a redraw, and the board only grows.
- ✓ All three test runs finished with no errors, overflow, hidden items or size changes.
- ✓ There is no invented year or source. The label is "Competency-based question · teachers' bank", as in `question.json`.

### Important: quality
- ✓ The board follows the voice: L1 at 0.35, L2 at 2.3, L3 at 1.3, L4 at ok:1.2, L5 at ok:2.4, and the card marks fall on the words. Every key point Sir explains is written.
- ✗ **s01, sentence 3** misstates the question: "Poocha hai, team efficient hai ya effective?" ("is the team efficient *or* effective?"). The paper asks the team to be judged on both words (four combinations). An either/or framing seeds the very trap of the item (one clue decides both, or one word only). The intro says "do words alag rakhne hain", but this line contradicts it. **Fix 1.**
- ✓ Each ask is the last sentence of a short scene. The prompts are one short line.
- ✓ Praise is a word plus the reason ("Sahi pakda!", "Perfect!"), and the nudges end "phir socho / phir dekho".
- ✓ 2 asks, the profile's maximum for 1 mark. The kinds differ (catch, tiles), and the correct position is 2nd, then 3rd.
- ✓ Bridges: s02 "Pehla word" (next step), s03 "Ab doosre word ke liye" (next step), s04 "To do baatein pakki hain" (bank and point ahead), end "Yaad rakho" (caution).
- ✗ **The trap is told in context, once.** On the main path (every answer right) the student never hears the item's main trap: that crossing the budget does not make the team "not effective" (option D), and that the two words must not be swapped (B). That idea lives only in the (B) and (D) nudges, which a student who answers right never hears. The ₹-as-a-sum trap is said once, in the end, which is good. **Fix 2.** No red line is needed: the guide's Q1 copy is the exam copy and has no red line, so a spoken caution is enough.
- ✓ The exam sheet is the copy on the board (`copy-on-board`). The mark sits on the answer line as the bank marks it.
- ✓ Length: 93.1 s on the main path.

### Important: variety
- ✓ `compare.json` and `validate.json` have 0 errors and 0 warnings.
- ✗ **The ask 2 kind changed from the plan without a reason.** `plan.md` sets ask 2 as an `mcq` with "the four options as printed". `lesson.json` has a `tiles` ask with the letters only, "(A)" to "(D)". There are two problems:
  1. A letter-only choice trains the habit the lesson's own end tip and guide item 7 warn against ("never the letter alone; write the option's full words"). The trap of this item (B against C) also sits in the words, not the letters.
  2. It now matches lesson `-02` at the same scene position, with the same kind and the same device (s04, `tiles`, `next-step`).
  
  **Fix 3.**
- ✓ The `style` is honest. The hook (`speed`), ending (`exam-tip`), opening line and closing line differ from `-02` (real-life / recap-trap) and `-03` (trap / real-life-link). The praise words are not repeated across the chapter.
- ✓ The catch teaches here: the two result phrases sit in one sentence and students match them to the wrong word. The guide names exactly this ask for the pattern.

## 3. Subject guide, section 7 (reviewer's list)

1 n/a (no headed points) · 2 n/a · 3 n/a · 4 ✓ no neighbour concept named wrongly · 5 ✓ · 6 n/a · 7 ✓ answer line "Answer: (C) Effective but not efficient", the option's full words · 8 n/a · 9 ✓ · 10 ✓ name, figures and "six months" as printed; s01 retells without adding a detail · 11 n/a · 12 n/a · 13 n/a · 14 ✓ no "etc.", copy 60 words · 15 ✓ no ask on a story detail, no sum.

## 4. Script, read as a student would hear it

The Hinglish sounds natural and teacher-like ("Sahi pakda!", "To do baatein pakki hain", "Budget to plan tha, uske baad kya hua, wo dhundho"). Everyday English words are used (task, cost, budget, target, position, finish, minimum). I found no textbook Hindi. "adhoora" in the (D) nudge is natural. I found no robotic or translated lines, apart from the meaning issue in Fix 1.

## 5. Notes for other reviewers (not fixes for the writer)

- A. **Voice:** `speech.json` hears s01 as "Carotic Solutions" for 'CARO Tech Solutions'. This may be the recogniser joining the words. The video reviewer should listen. If the name is really blurred, re-record s01 with a pause: `कैरो, टेक सॉल्यूशन्स`. s01 is re-voiced anyway under Fix 1.
- B. **Screen/video:** the green answer line (the only marked line) is on screen for only about 2 s (video, about 84 to 86 s) before the end board replaces the copy. None of the three test contact sheets shows it uncovered. The screen reviewer should judge it. Writing L5 at `ok:2.1` (the start of the last praise sentence) would hold it a little longer.

## Content verdict: FIX

1. **s01, sentence 3 (meaning error).** Replace it with:
   - hi: "Poocha hai, team efficient hai ya nahi, aur effective hai ya nahi?"
   - dev: "पूछा है, टीम एफ़िशिएंट है या नहीं, और इफ़ेक्टिव है या नहीं?"
   - en: "It asks: is the team efficient or not, and is it effective or not?"
   
   Keep the `ask` highlight at 2.3. Re-voice s01 only.
2. **s04 right-answer line (trap on the main path).** Replace its third sentence "Par task on time complete hua, isliye effective: option C." with:
   - hi: "Par budget cross hone se task adhoora nahi hota; task on time complete hua, isliye effective: option C."
   - dev: "पर बजट क्रॉस होने से टास्क अधूरा नहीं होता, टास्क ऑन टाइम कम्प्लीट हुआ, इसलिए इफ़ेक्टिव, ऑप्शन सी।"
   - en: "But crossing the budget does not leave the task unfinished; the task was completed on time, so effective: option C."
   
   Move L5 from `ok:2.4` to about `ok:2.75`, so that it is still written as Sir says "option C". This adds about 3 to 4 s, which keeps the main path near 97 s, under 100 s. Re-voice s04_ok only.
3. **s04 ask kind (plan deviation and repeated habit).** Make ask 2 an `mcq` as `plan.md` specifies. Its options' `t` must be the four options exactly as printed ("(A) Efficient and Effective" ... "(D) Neither efficient nor effective"), keeping the same `v`, nudges, hint and device. If the writer keeps `tiles` for a screen reason, `plan.md` must say why, and the tiles must still carry the option's words, not the letter alone. Then rerun `validate.py`, `compare.py`, `build.py` and the three tests.
