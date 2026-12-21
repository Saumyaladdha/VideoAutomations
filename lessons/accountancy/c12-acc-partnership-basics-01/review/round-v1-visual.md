# Visual review v1: c12-acc-partnership-basics-01 (Accountancy, 1 mark, assertion-reason)

Fresh reviewer (did not write the lesson). Read: pipeline/rules/visual-first.md, figure-guide.md, schema.md, subjects/accountancy/guide.md; the lesson's lesson.json, question.json, plan.md, review.md, fig_flow.py; peers -02 and -03 (scene and ask lists).

## What I checked

**validate.py**: PASS, 0 errors, 0 warnings. Pattern `T A:examine A:sort A:mcq T T`, about 3.4 min of speech in total including feedback, 22 clips (none voiced yet). compare.json: 0 errors, 4 variety warnings (sort in 2 of 3 lessons; "why" on a sort; praise openers "Shabaash!" and "Sahi pakda!" repeat across the chapter). These were justified earlier and are not blocking.

**Timing on the main path** (229 words, about 100 s):
intro 0-8 s · s01 8-20 s (talk over the question card) · s02 examine at about 25 s · s03 sort at about 50 s · s04 mcq at about 66 s · s05 + s06 + end 66-95 s.
- Asks: 3. That is the top of the 1-mark range (2 to 3). The gaps are 25 s, 16 s and then 30 s to the end. The cadence is fine.
- Length: about 100 s, which is at the 1-mark limit (40 to 100 s), so any fix must not add words.
- No prop repeats in a row (examine, sort, mcq), and there is no slider.

**Opening (visual-first §1, 0b)**: FAIL. After the intro, s01 shows only the text question card. For about 12 s Sir says "A kehta hai unki salary Appropriation me debit hoti, P and L me nahi. R kehta hai wo appropriation hai, charge nahi." That is A and R read aloud as a Hindi paraphrase, not a story, and there is no picture. On the 390 and 1280 sheets the first 2 to 3 frames are an empty board while Sir talks. The first playable moment (s02 examine) comes about 17 s after the intro, and the first picture (flow) only at s03, about 42 s in. The examine opener is different from the peers (-02 opens with a picture and a what-if mcq, -03 with a picture and a pick), so the lesson keeps its own game. The problem is the 12 s of reading in front of it.

**Every main idea has something to see**
- Charge vs appropriation: good. The flow figure is built part by part, the loss-year swap is a real "try it" with a surprise (the arrow to the partners is crossed out but the charges still go out), and the items appear in their boxes after the sort.
- Link: good. "A because R ?" is written and the Appropriation box pulses.
- Check A and Check R (s05): FAIL. Section 3 starts a new board, so the figure has scrolled off ("Earlier boards · 2"). The screen is two dense text points (about 65 words) with nothing to look at (390 frame 15, 360 frame 26). Together with s06 this is about 15 s of text only. That is under 20 s, but the two mark-earning checks have no visual anchor.

**Correctness**
- The copy matches the Q2 template in subjects/accountancy/guide.md, which is the model answer in this subject's board form.
  - Check A and Check R are word for word, with the "correct" verdicts in the heads.
  - The Link sentence is word for word.
  - "Answer: (A)" carries the option's words and the [1] mark sits on the Answer line, as the guide prescribes.
- The flow figure's accounts are right:
  - income goes into the P&L A/c;
  - charges (rent, loan interest) go out even in a loss year;
  - net profit goes to the P&L Appropriation A/c, then partners' salary and interest on capital, then the partners.
- The sort bins are correct: rent and interest on a partner's loan are charges; salary and interest on capital are appropriations.
- No answer is given away early.
  - "chgitems" and "appitems" appear only on `ok:`.
  - Option colours are neutral.
  - Rohan's copy does not reveal which line is wrong.
  - The loss-year picture is the intended hint for the sort, not a giveaway.

**Hinglish**: natural on the whole. Small slips:
- s01 "debit hoti" is missing "hai". This goes away with fix 1.
- In the s04 mcq, the wrong-option nudge suddenly brings in "Deed", which the lesson never mentioned (fix 4).
- The analogy (landlord, bank, shop) is only spoken in the nudges and the end. Advisory: no picture of it, and there is no room within 100 s.

**Screens** (sheets 18:17-18:20, newer than index.html 18:17:39; reports finished at all three sizes):
- 390×844 and 1280×720: nothing cut off or overlapping. Section heads wrap to two lines ("Charge or appropriation? · Does R explain A?"), which is acceptable.
- 360×640 wrong-first: the examine and sort sheets fit, and the wrong nudges show. On ask frame 12 the sort chip row is briefly clipped before the sheet settles (known player issue).
- Figure readability at 360: FAIL. The figure renders about 265 px wide, so the `lb sm` labels (15 units) come out at about 10 px. These are "expenses", "Net profit", "Partners' salary", "Int. on capital" and "Rent · Loan interest", and the last three are exactly the answer of the sort. figure-guide.md asks for 15 px as the smallest text on a phone.
- The end card covers the answer line soon after it is written (390 frame 16). This was already noted for the video check.

## Fixes

1. **s01: tell the story over a picture; do not read A and R** (visual-first §1, §0b).
   - Replace the two `say` lines with these, 27 words or fewer (the main path stays within 100 s):
     - "Do partners firm me roz kaam karte hain, aur har mahine salary lete hain."
     - "Rohan kehta hai: salary hai, to P and L me hi jaayegi. Kya wo sahi hai?"
     - Update `dev` and `en` to match.
   - Board:
     - At 0.05 pin `fig` `flow`.
     - At 0.15 `show` ["partners"], the two partners only. Nothing else, so no boxes and no hint.
     - Then the `question` card (label "CBQ · Teachers' bank") at about 0.6, for the student to read.
     - Keep one underline, `notpl` at about 1.5, on "P and L".
     - Drop the `dr`, `app` and `notchg` underlines from s01, since Sir no longer says those phrases.
   - s03 keeps its own `fig` `flow` at 0.05, as peer -02 re-pins a figure in each section, so the part-by-part build still runs there.
   - Re-test 360×640 to confirm the pinned figure, the card and Rohan's copy do not crowd the board. If they do, put the card first and pin the figure from s02.
2. **s05: give Check A and Check R something to see.**
   - Add `{"at":0.05,"type":"fig","fig":"flow"}` with every profit-year part shown (inc, inflow, pl, chg, chgitems, np, app, appitems, share, partners).
   - Then `pulse` ["appitems"] at about 0.4, with Check A, on "Appropriation ke debit me".
   - Then `pulse` ["chg","chgitems"] at about 1.3, with Check R.
   - Keep the two `point` items as they are, and do not add words.
3. **fig_flow.py: labels readable on a 360 phone.**
   - Change `chgitems`, `appitems` and the "Net / profit" labels from `lb sm` to `lb` (19 units).
   - Drop the "expenses" sub-label in the P&L box, because it adds nothing.
   - Make the Appropriation box taller (about 104) and spread its lines (for example y 80/102/126/148) so that "Partners' salary" and "Int. on capital" fit inside at 19 units.
   - Keep every label 8 units inside the viewBox (the script's check).
   - Run `python3 fig_flow.py --write`, rebuild, and look at 360×640 ask frames 17-18: the sort answer must read at 13 px or more on screen.
4. **s04 mcq, wrong option "fact": the nudge talks about the deed, which the lesson never introduced.** Replace its two lines with:
   - "Agar R sirf ek alag sach hota, to wo A ka 'kyun' nahi batata."
   - "Salary Appropriation me kyun jaati hai, aur R kya keh raha hai, phir socho."
   - Update `dev` and `en` to match.

After the fixes: run validate, compare, build and the three test.js runs (390×844, 360×640 --wrong, 1280×720), then export_script.py. Voice is still to be recorded (22 clips, 0 with audio).

Visual verdict: FIX
