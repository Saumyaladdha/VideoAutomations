# Content review, round 1: c12-eco-national-income-02 (Two firms, equal GVA)

Reviewer: content-reviewer (fresh agent, not the writer). Earlier rounds: none (no `review.md`, no earlier `review/` files).

Read: review-checklist, exam-first, economics `guide.md` (§1, §2 Q4, §3, §7), `question.json`, `lesson.json`, `script.md`, `plan.md`, `validate.json`, `compare.json`, `test/*/report.json`, the 360×640 contact sheet for s04 to s06, and the two peer lessons' `lesson.json`.

## Re-solve (Python)

| Quantity | Working | Result | Board / voice |
|---|---|---|---|
| GVA of Y | 700 − 150 | ₹ 550 crore | ✓ s05 L6, voice ✓ |
| GVA of X | = GVA of Y | ₹ 550 crore | ✓ s06 |
| Output of X | 550 + 200 | ₹ 750 crore | ✓ s07, voice ✓ |
| Domestic sales of X | 750 − 100 − 50 | ₹ 600 crore | ✓ s09, voice ✓ |
| Domestic sales of Y | 700 − 0 − 0 | ₹ 700 crore | ✓ s10, voice ✓ |
| Kunal's copy | 700 − 200 | ₹ 500 crore (the swapped-purchase slip) | ✓ |
| s09 distractors | 750 − 100 + 50 = 700; 750 − 100 = 650; 750 | all real slips | ✓ |
| s10 distractors | 550 (Y's GVA); 700 − 200 = 500; "cannot be found" | all real slips | ✓ |
| Hook "one row read wrongly costs three of the four marks" | swap rows (ii)/(iv): 500, 650, 500, Y still 700 | 3 of 4 wrong | ✓ true |

The answers match the teachers' model answer. The four marked lines carry 1 + 1 + 1 + 1 = 4 marks.

## Checklist

### Blocking: content
- ✓ The final answers match the bank (₹ 600 crore, ₹ 700 crore). Every step result was recomputed.
- ✗ Every number, unit and sign in the voice is correct, **but one relation is not.** In s08, sentence 2, Sir says "X ka output teen taraf gaya, desh me bika, sau crore export hua, **baaki stock me**". That makes the stock the remainder of the output. The stock is the given 50 crore. The remainder is domestic sales, the very quantity the student is about to compute in s09. This contradicts the formula on the board (Fix 2).
- ✗ Each wrong option is a real mistake, but **two of the examine's line nudges give the answer** (s05):
  - Line 1: a student who wrongly marks this line ✗ hears "Formula me galti nahi hai…". That states outright that line 1 is right.
  - Line 3: a student who wrongly marks this line ✓ hears "agar line two ka do sau galat hai…". That tells them line 2 is wrong. (Fix 1)
- n/a Figures: none, and none is needed (guide §6).
- ✓ Every part is covered: both firms, four results. The copy follows guide §2 Q4 line for line.

### Blocking: the student's experience
- ✓ No ask has its answer visible before it is asked.
  - ₹ 150 crore and ₹ 550 crore appear only after the examine.
  - The X output formula appears only after s07; the domestic-sales line only after s09; the Y line only after s10.
- ✓ Sir explains before each ask:
  - s04: the mill story and the red rule, before the examine;
  - s06: equal GVA and X's intermediate consumption, before s07;
  - s08: the three uses of output, before s09;
  - s10: no rows for Y, before the ask.
- ✓ The student does all four mark-carrying decisions. Sir writes only the routine lines.
- ✓ No Devanagari outside the `dev` fields (checked in Python).
- ✓ Readable at 390×844 and 360×640: `overflow: []` in all three reports. The contact sheet shows Kunal's copy line 1 fitting at 360×640.
- ✓ Nothing jumps or vanishes. The board only grows.
- ✓ All three test runs finished with no errors.
- ✓ No invented year or source. The source is "Competency-based question · teachers' bank".

### Economics reviewer's list (guide §7)
1. ✓ Each formula in words comes before its figures: s03 formulas, s07 and s09 formula lines, then the indented figures.
2. ✓ ₹ and crore on every Given item and every result. Bare numbers inside the figures lines.
3. n/a No GDP_MP or NNP_FC aggregate is used. GVA's full name is said at first use (s01, the card and the words list).
4. ✓ Signs: stock is subtracted (s09). No unneeded item is used.
5. ✓ The Given and To find block holds only the items used, as guide §2 Q4 prescribes.
6. n/a (not "defend or refute").
7. n/a (no chain).
8. n/a (no points).
9. n/a (not assertion–reason).
10. n/a (no statement table).
11. ✓ The lesson stays on the question. The end's GDP link is one sentence.
12. n/a (Section A).
13. ✓ The bank's lines are unchanged. "Domestic sales of Y = Output of Y = ₹ 700 crore" (47 characters) is over the 40-character limit for a marked line, but it is the bank's own line, written `wrap green` as guide §2 Q4 prescribes. Justified.
14. n/a

### Important: quality
- ✓ What Sir says is written on the board as he says it. s08 has only its heading over three sentences, but the scene is short and the next written lines are the answer to s09. Acceptable.
- ✗ Sir's Hinglish mostly sounds like a teacher. Two spots do not (Fixes 3, 4):
  - s01, sentence 2: "yahi firm X tak ka path hai" is a translation of "that is the path to firm X".
  - s03, sentence 2: "jo firm khud jodti hai" uses Hindi "jodti" where a commerce teacher says "add karti hai". It is "value **added**".
- ✓ Each ask is the last sentence of its scene. Prompts are one line and options are short.
- ✗ Praise is a word plus the reason ✓. But the s05 line 3 nudge ends "phir dekho", not "phir socho" (folded into Fix 1).
- ✓ Four ask kinds: examine, mcq, tiles, mcq. The right answer moves (2nd of 3, 3rd of 4, 1st of 4). Four asks for 4 marks is within exam-first's 3 to 4.
- ✓ A bridge follows every answer. s05→s06 banks the GVA; s07→s08 gives the next step; s09→s10 cautions "bahut bachche yahin ruk jaate hain".
- ✓ The trap is told in context, in red, once: "A purchase is the buyer's cost" (s04).
- ✓ The exam copy is on the board, with marks beside the four result lines. There is no separate sheet (exam-first).
- ✓ Length: the main path is about 734 words, roughly 280 to 335 s. That is inside 200 to 320 s plus the 12% allowance, and `validate.json` has no warnings. (The 7.3 min in `speech_minutes` counts every branch.)

### Important: variety
- ✓ `compare.json` shows 0 errors and 0 warnings.
- ✓ `style` and devices are honest. examine/be-the-examiner really is Kunal's copy. choose-formula, compute and next-step match their asks.
- ✓ The one special interaction (examine) teaches the question's named trap (guide §4: "X's purchases from Y taken as Y's cost"). Part titles are this question's own.
- ✓ Hook, opening and ending differ from the two peers:
  - this lesson: hook speed, ending real-life-link;
  - -01: hook examiner, ending recap-trap;
  - -03: hook real-life, ending what-if-challenge.
- ✓ Ask devices do not copy the peers. Neither peer uses examine or tiles-compute in this way.

## Content verdict: FIX

1. **s05, examine nudges: stop them giving the answer.** (Blocking)
   - Line 1 (`ok: true`; this nudge plays when the student marks it ✗). Replace the `say` with:
     - hi "Red line ko is formula se milao, GVA of Y me kiski purchases minus hoti hain, phir socho."
     - en "Match this formula with the red line: whose purchases are taken off in GVA of Y; think again."
   - Line 3 (`ok: false`). Replace the `say` with:
     - hi "Is subtraction ka do sau kahan se aaya, line two se, to pehle us number ko row se check karo, phir socho."
     - en "Where did this 200 come from? Line two. So check that number against its row first; think again."
     - This also makes the nudge end with "phir socho".
   - Update the `dev` fields to match.
2. **s08, sentence 2: the stock is not the remainder.** (Blocking: a wrong relation in the voice)
   - Replace with hi "Doosra formula dekho, X ka output teen jagah gaya, kuch desh me bika, sau crore export hua, aur kuch stock me raha."
   - en "Look at the second formula: X's output went three ways: some sold at home, 100 crore exported, and some kept in stock."
   - Sentence 3 then names the 50 crore.
3. **s01, sentence 2: translated phrasing.**
   - hi "Ek phrase yaad rakhna, dono ki Gross Value Added equal hai, isi se hum firm X tak pahunchenge."
   - en "Remember one phrase: the Gross Value Added of the two is equal; this is how we will reach firm X."
4. **s03, sentence 2: use the English word.** Change "jo firm khud jodti hai" to "jo firm khud add karti hai" (en unchanged), with `dev` to match.
5. After the edits, rerun `validate.py`, `compare.py`, `build.py` and the three `test.js` runs. In the next round, check that the new s05 nudges still fit the feedback bubble at 360×640.
