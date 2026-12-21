# Visual-first review, round v1: c12-eco-national-income-02

Reviewer: fresh (not the writer). Rule: pipeline/rules/visual-first.md, with figure-guide.md, schema.md, subjects/economics/guide.md.

## What I checked

- **Files read:** lesson.json, question.json, plan.md, review.md, script.md, fig_firms.py and the three SVGs (firms, bars, split).
- **validate.py:** PASS, 0 errors, 0 warnings. 6 asks: examine, sort, pick, mcq, tiles, mcq. The 6.3 min it prints counts every branch. Using the validator's own method (words/2.3, main path only), the main path is about **240 s**, inside 200 to 320 s for 4 marks.
- **Speech between student actions on the main path** (words/2.3):

  | Stretch | Seconds |
  |---|---|
  | intro + s01 + s02 prompt → examine | ~30 |
  | s02 ok + s03 + s04 → sort | **~51** |
  | sort ok + s05 → pick | ~23 |
  | s05 ok + s06 → mcq | **~39** |
  | s06 ok + s07 → tiles | ~33 |
  | s07 ok + s08 → mcq | ~24 |

  Two stretches are well over the 20 to 30 s rule. One is just over.
- **Opening:** spot-the-slip (`examine` on Kunal's Step 1), a playable moment. Sir does not read the question aloud: he highlights "equal values of GVA" and "Domestic Sales of both the firms" and underlines row (ii). Kunal's copy is written at s01 sentence 2.3, about 11 to 12 s after the intro. That is just over the 10 s limit.
- **Variety in the chapter:** -01 opens with lightning (recall-first), -03 with a real scene and tiles, this one with a wrong answer first (examine). All three openings differ. No prop repeats in a row.
- **Something to see for every idea:** the situation is the firms picture, built in 8 parts. Step 1 is a pick on the arrows of that picture. Step 2 is stacked bars to scale. Step 3 is the output-split bar to scale. Each idea has its own visual, built part by part as Sir names it. Good.
- **Correctness:**
  - The board lines are the teachers' model answer word for word. Formula lines are split from their figures lines, and the en dash is written as −.
  - The heading "Formulas used" is left off, as guide section 2 does. Earlier rounds accepted that.
  - The four [1] marks sit on 550, 750, 600 and 700. They total 4.
  - fig_firms.py asserts 550/750/600/700. The arrow directions are right: Y→X ₹ 200 cr (X's purchase), X→Y ₹ 150 cr (Y's purchase). Both arrows are the same purple, so colour does not say whose purchase is whose.
  - Bars to scale: GVA 550 = 110 px, IC 150 = 30, IC 200 = 40. The split bar is 288 + 48 + 24 = 360 for 750.
  - Economics is right throughout, including the 500 option's feedback (X is not outside the country).
- **Answer given away before an ask:**
  - The gxy glow appears only on the right pick.
  - X's total shows "Output ?" until the mcq, and X's home share shows "?" until the tiles.
  - The s06 stacked bar makes "GVA + IC" visible. That is the intended try-it, so it is acceptable.
  - I found no colour giveaway.
- **Screens (sheets newer than index.html: 18:41 to 18:44 vs 18:39):** I looked at all 390x844 sheets, 360x640-wrong sheets 1 and 2 (plus a full frame), and 1280x720 sheet 1.
  - Figures are readable. The smallest text is `lb sm` (15) on "exports", "stock", "equal GVA" and "Stock".
  - No overflow in any report.json.
  - One cut-off: in s06 the bars figure is 232 tall, so during the mcq the written lines "GVA of X = GVA of Y = ₹ 550 crore (given equal)." and the IC of X line sit under the ask card at 390 (23_ask-s06) and 360 (28 to 33). They show only as a sliced top row.
- **Hinglish:** natural, with short story sentences. Nudges end "phir socho" and do not give the answer away.

## Fixes

1. **s02 / s03 / s04: the student goes about 51 s without acting (the rule is 20 to 30 s).**
   - Move the `sort` ask from s04 to the end of s03, asked straight off the finished picture: "Picture se batao, kya kya firm X ne banaya, yaani X ke output ka hissa hai?" The existing hint ("ye maal kisne banaya?") already works without the formula.
   - Then s04 writes both formulas as the result of the sort. Sentence 1: "Jo tumne sort kiya, wahi doosra formula hai, output desh me bika, export hua, ya stock me raha." Write `Value of Output = Domestic Sales + Exports + Change in Stock` there, plus the GVA formula. This is the predict → try → exam-line order of visual-first section 0.
   - Cut s03 sentence 3 ("Yahi Given me likh lo…"). Write the Given block silently at about 1.9.
   - Shorten s02 ok sentence 3 to "Ab picture se sahi answer nikalte hain."
   - Target: examine → sort ≤ 30 s and sort → pick ≤ 30 s.
2. **s05 ok / s06: about 39 s between the pick and the mcq.**
   - Shorten s06 sentence 1 to "Y ka bar dekho, neeche GVA, upar intermediate consumption."
   - Merge s06 sentences 2 and 3: "GVA equal hai, to X ka green bar bhi paanch sau pachaas, aur upar do sau jo X ne Y se khareeda."
   - Keep the board timings attached to the right words: xg/GVA line on "green bar", xic/IC line on "do sau".
   - Target ≤ 30 s. Also check s06 ok + s07 (about 33 s) after this change, and trim s07 sentence 1 if needed.
3. **s01: Kunal's copy appears about 11 to 12 s after the intro (the limit is 10 s).**
   - Drop s01 sentence 1 ("Dono firms ka GVA equal hai…"). The intro already says it, and the card highlight does the work: put the "eq" and "ask" highlights on sentence 0 at 0.1 and 0.5.
   - Write Kunal's answer at about sentence 1.3, so the copy is up about 6 s in.
4. **s06 (screens): the two written lines are cut off under the mcq card at 390x844 and 360x640.**
   - In fig_firms.py `fig_bars`, lower the scale from 0.2 to about 0.16 px per ₹ crore and the canvas from H 232 to about 190. Keep the assert on scale and keep the label positions inside the bars.
   - Re-run `--write`, build and the three test.js runs.
   - Check 23_ask-s06 (390) and the s06 asks at 360: "GVA of X = GVA of Y = ₹ 550 crore (given equal)." and the IC of X line must sit whole above the ask card.

Not fixes (noted):
- The s05 pick is easy after s02's ok_say ("Do sau crore to X ne khareeda, wo X ki cost hai"). It still checks the arrow direction on the picture, so it stays.
- The s08 Y bar is unsegmented before the ask, and that matches the table, which has no Y rows. Fine.

Visual verdict: FIX
