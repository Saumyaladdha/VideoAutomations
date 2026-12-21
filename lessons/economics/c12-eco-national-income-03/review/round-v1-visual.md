# Visual review, round v1: c12-eco-national-income-03

Reviewer: fresh (did not write the lesson). Rule: pipeline/rules/visual-first.md.

## What I checked

- Read: visual-first.md, figure-guide.md (Colour), schema.md, subjects/economics/guide.md (Q6 shape), lesson.json, question.json, plan.md, review.md, fig_ni03.py; styles and ask kinds of -01 and -02.
- validate.py: PASS, 0 errors, 0 warnings; ask pattern tiles, mcq, mcq, catch, two, tiles, mcq+bet, lightning (8 asks, the top of the 5 to 8 range for 6 marks); about 9.1 min of speech counting wrong branches, main path about 335 s (inside 330 to 500 s).
- Opening: the desk picture (you, the officer; three bills; the leader's claim) is drawn from 0 s of s01, and the first tap is a "what would you do" role move. Differs from -01 (true/false blitz, recall-first) and -02 (spot the mistake). PASS.
- Sir does not read the question: s01 tells it as a story and marks Expenditure method / any two / Defend or refute / index of welfare as he says them. PASS.
- Every main idea has a picture: desk (role), chain (intermediate goods), Govt-teacher vs Govt-old person (transfers), share bars (population), village (distribution), lightning cards (non-monetary, externality). Discovery works: predict, see the figure answer back (counted twice, nothing in return, 0.98, the gold home), then the exam line. PASS, except fixes 1 and 2.
- Copy against question.json model_answer: all lines word for word; label (i), points 1) and 2) at 1½ each; "(ii) Refuted"; green verdict 1; population point + example 1; distribution point + "Also GDP ignores..." split over two lines, 1. Bracketed "other valid precautions" not written. Total 6. PASS.
- Numbers: 105 / 107 = 0.981 (about 2% less); ₹ 10,00,000 / 100 homes = ₹ 10,000. Lightning answers right (cooking F, new car T, barter F, smoke F). Teacher's salary counted, pension a transfer: right.
- Hands busy: estimated talk between taps: start to tap 1 about 40 s (intro 14 + s01 23 + s02 3); 1 to 2 about 32 s; 2 to 3 about 30 s; 3 to 4 about 34 s; 4 to 5 about 19 s; 5 to 6 about 32 s; 6 to 7 about 43 s; 7 to 8 about 18 s. Two gaps are well over 30 s (fixes 5 and 6). With 8 asks already at the cap, the cure is less talk, not more asks.
- Screens: sheets in test/390x844, test/360x640-wrong, test/1280x720 are newer than index.html (18:42 to 18:47 vs 18:40), all opened. Figures readable at all three sizes; nothing overlaps in the settled frames. Problems: s06 student copies not finished when the ask opens (fix 2). Minor, no fix asked: at 360x640 during the s08 ask, the village figure's top labels ("100 homes", "Village income") scroll above the view; the evidence ("99 homes: income the same", "+ ₹ 10,000") stays visible.
- Props in a row: s03 mcq then s04 mcq (fix 4). Hinglish natural; s01 "index of welfare ki tarah" slightly stiff but acceptable.
- Give-aways before an ask: two found (fixes 1 and 3).

## Fixes

1. s03 (fig `chain`, part `a2`): the label "car (tyres inside)" is shown at 2.8, before the ask "A car maker buys tyres for its cars. Counted?", and it states the right option B ("its value is already in the car"). In fig_ni03.py split the label out of `a2`: `a2` keeps the arrow and gets a child part `a2lbl` with the label "car"; add a part `a2in` with "car (tyres inside)" at the same place (hidden until shown). In s03 add `{"type": "swap", "hide": ["a2lbl"], "show": ["a2in"], "at": "ok:1.5"}`, together with `twice`. The student then sees "tyres inside" as the result of their answer.
2. s06 (`students` block at 0.75): Arjun's and Tanvi's lines are still being written when the ask opens (390 frame 29_2-1-ask: Tanvi blank; 360 frame 42_2-1-ask: Tanvi shows "("), so the student must judge a copy they cannot read. Set the block's `"at": 0.15` so both copies are complete before say 1 ends.
3. s01 (fig `desk`, bill `b_car`): the car bill is green (`s3 f3`, `t3`) while the other two are orange and purple; green means "correct" everywhere else on this board, so the answer to the s02 tiles stands out. In fig_ni03.py give the car bill a neutral colour (`s1 f1`/`t1` blue or `s6 f6`/`t6` teal) and keep green only for the `added` arrow shown at ok:1.5.
4. s04 ask: an `mcq` straight after s03's `mcq` (same prop twice in a row). Make it `tiles` with three short tiles, keeping each option's nudges, the ok praise and `device: "why"`: "Paid by govt" (v govt), "Too small" (v small), "Nothing in return" (v ok). The kind order becomes tiles, mcq, tiles, catch, two, tiles, mcq, lightning, with no repeat in a row. Rerun compare.py.
5. s08: about 28 s of talk before the ask, so the gap after s07's tap is about 43 s. Shorten say 0 to "Par agar GDP population se tez badhe, tab to statement sahi hai na?" and say 3 to "To batao, per head badha, phir bhi zyada tar ghar wahin ke wahin: kyun?" (the prompt on screen carries the rest). Keep the `pulse` on `homes` on the new say 3.
6. Intro + s01: about 40 s before the first tap. Intro sentence 2 ("Kya ginoge, kya chhodoge...") says the same as s01 say 0 and 1; drop it (keep intro sentence 1). The first tap then comes at about 30 s.

After the fixes: rebuild figures (fig_ni03.py), validate.py, compare.py, build.py and the three test.js runs; check 390 s03 before the ask shows "car" only, and s06 shows both full copies when the ask opens.

Visual verdict: FIX
