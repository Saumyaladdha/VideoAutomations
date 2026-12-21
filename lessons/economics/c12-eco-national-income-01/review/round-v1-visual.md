# Visual review, round v1: c12-eco-national-income-01 (Economics, 1 mark, assertion-reason)

Reviewer: fresh (did not write the lesson). Read: visual-first.md, figure-guide.md, schema.md, subjects/economics/guide.md, question.json, lesson.json, plan.md, review.md, fig_goods.py / fig_goods.svg; sheets at 390x844, 360x640-wrong, 1280x720.

## What I checked

**Opening (visual-first §1).** Intro is 2 short lines (~7 s). s01 is one story line ("Ek ghar me car aur fridge hai, ek firm ke paas bhi…") while the card highlights `hf` and `ask` and underlines (A) to (D). Sir does not read the question aloud. The `lightning` blitz in s02 starts about 7 s after the intro, so the lesson opens on a playable moment. PASS.

**Different from the other two Economics lessons.** -02 opens wrong-answer-first with `examine` (asks: examine, sort, pick, mcq, tiles, mcq). -03 opens given-first with an `mcq` and has `two`. This one opens recall-first with `lightning`, has the only `cell` grid in the chapter, and its own picture (`goods`). Hook, opening and ending all differ. PASS.

**Every main idea has something to see.**
- A is false (cars and fridges are durable): the `goods` figure is built part by part (house, car, fridge, firm, van, fridge, life bars, milk and bread, short bar), then "both durable" and "non-durable" after the verdict, with `nd` highlighted on the card at the matching words.
- R is true (durability is common, the end users differ): "Consumer durable" and "Capital good" labels, then a pulse on the bars and on the house and firm.
- A false, so (A), (B) and (C) are out: the 2x2 verdict grid.

No text-only stretch is longer than 20 s. PASS.

**Hands busy.** There are 3 asks (lightning, mcq, cell), which is inside visual-first's 2 to 3 for 1 mark. validate warns "expected 1 to 2" from the older profile; visual-first wins. On the main path the lightning comes at ~14 s, the A verdict at ~35 s and the cell at ~62 s. Gaps between asks are ~16 to 27 s of speech. No prop repeats in a row. PASS.

**Discovery.** The student recalls first (lightning), then judges A from the picture, then judges R and finds the option in the grid. The trap word `nd` is never marked before Ask 1. The picture shows life spans ("lasts many years"), not the verdict. This is the intended evidence for a misconception check where the mark is lost by misreading "non-durable", so it does not give the answer away. PASS.

**Correctness.**
- Copy: the "Check Assertion (A)" and "Check Reason (R)" point texts are word for word the model answer lines 2 and 3. The head "Check …" is the convention in subjects/economics/guide.md (line 39).
- The green answer line is "Answer: (D) Assertion (A) is false, but Reason (R) is true." with mark 1, as in the model answer.
- Economics: a car or fridge is durable whoever uses it. A household's is a consumer durable and a firm's van or fridge is a capital good. Milk and bread are non-durable. All correct per NCERT Macroeconomics ch. 2.
- Lightning truths are right. The cell grid is right: `ok [2,1]` = A false / R true = (D), and each wrong cell has its own nudge ending "phir socho".

PASS.

**Screens.** The test sheets (18:13:52, 18:14:39, 18:15:18) are newer than index.html (18:13:18). All three reports: finished, 0 errors, 0 overflow, 0 hidden, 0 size changes.
- 390: the question card with all four options is in view in s01. The figure is readable, and the bars, "both durable" bracket and labels do not overlap.
- 360 wrong-first: the lightning wrong reaction, the mcq nudge and the cell nudge are all readable.
- 1280: same column, figure crisp.

PASS.

**Length and voice.**
- Main path is 207 words, about 90 s, inside the 40 to 100 s for 1 mark. validate: PASS, 0 errors, 1 justified warning, about 2.6 min of speech counting every branch.
- The Hinglish is natural and uses everyday English words. The screen is English only.

PASS.

## Fixes

None blocking.

Optional polish (writer may skip; not required for PASS):
1. s01: Sir says "Ek ghar me car aur fridge hai, ek firm ke paas bhi" while only the text card is on the board. If it fits without pushing the options out of view at 360x640, pin `goods` in s01 showing only `house hcar hfridge firm fvan ffridge`, with no bars or milk, so the story is told over the picture. Otherwise leave it.
2. end `say[2]` ("Assertion false ho, to options A, B, C bahar, sirf D bachta hai.") nearly repeats s04 `ok_say[1]` from about 15 s earlier. It could be shortened to "A false, to sirf D." (with `dev` and `en` to match) to save about 4 s, keeping `remember_at[2]` on it.

Visual verdict: PASS
