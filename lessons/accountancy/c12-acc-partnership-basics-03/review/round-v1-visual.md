# Visual-first review, round v1 · c12-acc-partnership-basics-03 (6 marks, two accounts)

Reviewer: fresh agent (did not write the lesson). Rule: `pipeline/rules/visual-first.md`.

## What I checked

- Read visual-first.md, figure-guide.md, schema.md, subjects/accountancy/guide.md (Q6 board form), question.json, lesson.json (via script.md), plan/review, fig_story.py and the four SVGs.
- `validate.py`: PASS, 0 errors, 1 warning (8 asks; profile says 4 to 6, visual-first allows 5 to 8 for 6 marks, and visual-first wins). About 11.9 min of speech in total. **Main path (right answers only) is about 490 s**: intro 18, s01 31, s02 12, s03 33, s04 42, s05 18, s06 46, s07 20, s08 35, s09 49, s10 35, s11 21, s12 40, s13 35, s14 22, end 33. That is inside 330 to 520 s.
- Time between asks on the main path (roughly): start to s02 53 s · s02 to s03 35 s · s03 to s04 40 s · s04 to s06 67 s · s06 to s08 60 s · s08 to s09 34 s · **s09 to s12 110 s** · s12 to s13 30 s · s13 to end 74 s. Average about 61 s, against the 20 to 30 s rule. The 8-ask cap means the rule can't be met exactly, but the 110 s gap is the 3-mark Appropriation Account being dictated with nothing for the student to do.
- Opening: the firm picture builds from sentence 0 of s01 (it is there within 10 s). The question card is not read aloud: Sir tells it as a short story and highlights "1st October", "is silent", "before" and the task. Good.
- Variety in the subject: lesson 01 opens with a flow figure and then `examine`. Lesson 02 opens with **the same kind of opening as this one**: a picture of the firm with its partners, their capital and the profit ("Abha and Babita's clay toy firm: capital…, profit"), then a tap. Lesson 03 repeats that opening (fig "firm": partners, capital bars, profit) and then a quick tap. This breaks §1 ("the lessons of a subject use different ones").
- Discovery (§0): there is no "try it" where the board answers what the student does, and there is no predict-then-surprise moment. The hook ("one line changes the net profit, the commission and every share") is announced in the intro and then never checked by the student.
- Correctness: the copy follows the guide's Q6 board form line for line (WN1 to WN4, Appropriation A/c, Capital A/cs, checks) with marks ½ (₹ 3,20,000) + ½ (₹ 1,200) + 3 (a1 total) + 2 (c1 total) = 6, the same as question.json. All figures are right. Timeline: month ticks run from 1st April; Aarav's 12 dots sit at the month ends; Kabir's bar starts at the S/O boundary (1st October) and runs 6 months. Capital bars are drawn 54 : 36 : 18 = 6 : 4 : 2 lakh. The split bar is 2 : 2 : 1 (147.2 : 147.2 : 73.6). The charge figure shows 3,23,000 → 3,000 to Aarav's Loan A/c and 3,20,000 to the Appropriation A/c. The s08 distractor ₹ 1,92,500 = 3,20,000 + 4,500 − 96,000 − 36,000 is right.
- Giveaways: s04, s06, s12 and s13 all reveal their rows or figure parts only after the answer. The exception is **s02**: the figure already labels the gold box "Loan · 1st Oct" apart from the capital bars, and Sir has just said "Aarav ne firm ko ek lakh aur diye". So "tap the money that is not capital" is answered on the board before it is asked.
- Every main idea has something to see:
  - WN1 has the charge figure.
  - WN2 and WN3 have the timeline, which is good and well paced.
  - WN4 (s08): the firm picture is pinned again. It does not show the three candidate profits, so the deciding idea (which profit) has nothing to see.
  - s09 has the split bar.
  - s10 to s14 are the account blocks filling row by row. The board changes often enough, but nothing is visual beyond the format.
- Hinglish is natural. Praise is a word plus a reason. Wrong answers end with "phir socho". No prop repeats back to back: catch, two, mcq, tiles, mcq, tiles, cell, tiles.
- Screens: the 390x844 test was rerun after index.html and passed (finished, 8 asks, 0 errors, 0 overflow, 0 hidden, 0 size changes; sheets 0 to 5 read). The 360x640-wrong and 1280x720 results are under "Screen results" below.

## Fixes

1. **s10 (with s09): give the student the 3-mark account. This is the most important fix.**
   - Open s10 with a `sort` ask: "Put each item on its side of the Appropriation A/c". The cards are:
     - By Profit and Loss A/c ₹ 3,20,000
     - Interest on capital ₹ 96,000
     - Zoya's salary ₹ 36,000
     - Kabir's commission ₹ 16,000
     - Interest on drawings ₹ 4,500
     - Interest on Aarav's loan ₹ 3,000
   - The bins are **Dr. · Cr. · Not in this account**.
   - Each card's rows write into `a1` as the sort resolves: cr0; dr0 to dr3; dr4; dr5; cr1 to cr3. The loan card goes to "Not in this account" and nothing is written for it.
   - Cut Sir's s10 say to one line of rule: "jo partners ko profit me se milta hai, debit; jo account me aata hai, credit". The reasons go into ok_say and the wrong-answer lines (loan interest is a charge, already taken out in WN1).
   - To stay at 8 asks, **remove the s09 `tiles` (add or deduct)**. Its decision lives in the sort now (interest on drawings → Cr.). In s09 Sir says the reason first ("drawings ka interest partners firm ko dete hain, firm ki income, isliye add") and then writes the divisible profit line.
   - Result: the 110 s gap becomes about 60 s + 70 s, and the lesson gets its "try it" on the account that carries 3 marks.
2. **Intro + s01 + s02: an opening that differs from lesson 02, with a prediction the lesson pays off.**
   - Replace the s02 `catch` with a `bet` within 10 s after the intro, on the firm picture showing only the house, the three partners and the loan arrow. Ask: "Aarav lends the firm ₹ 1,00,000. Does Zoya's share of profit change? Yes / No", then "How sure?".
   - Check the bet in s14 or the end scene with one line on the board (green):
     - "Without the loan interest: Zoya ₹ 35,870. With it: ₹ 35,300. Aarav's loan cost Zoya ₹ 570."
     - Verified: 3,23,000 + 4,500 − 96,000 − 36,000 − 16,150 = 1,79,350; ÷ 5 = 35,870.
     - Sir is surprised with the student: "Zoya ka loan se koi lena-dena nahi, phir bhi ₹ 570 kam!"
   - Change the intro line 2 and the question-screen hook so they no longer give the answer away. Today they say the line "changes every partner's share". Say instead: "ek line chhupi hai; guess karo, wo kisko nuksaan karti hai".
   - This also removes the s02 giveaway, where the "Loan" label sits on the picture before the catch.
   - Ask count stays at 8 (bet replaces catch; sort replaces s09 tiles).
3. **s08: give the commission decision a picture, and make it a tap on it.**
   - Instead of pinning the `firm` figure again, add a "profit ladder" figure to fig_story.py. Three stacked bars, to scale, from 3,23,000:
     - **3,23,000** "given (before loan interest)", green;
     - **− 3,000 loan interest (charge)**, gold, in the same colour as the charge figure;
     - **3,20,000 "Profit and Loss A/c shows"**, then **1,92,500 "after interest on capital and salary"**.
   - Keep the labels that say which bar is the P&L A/c figure hidden until the answer (hide the "P&L A/c shows" tag), so colour and label don't give it away.
   - Turn the `mcq` into a `pick` on the three bars (data-pick on each, options 3,23,000 / 3,20,000 / 1,92,500, with the same wrong-answer lines).
   - In s09, the same figure's next state shows the steps down to 1,76,500 before the split bar is drawn. This gives WN4 something to see and adds a kind that peer 01 doesn't use (02 uses pick, but not in its opening slot).
4. **s01: shorten to about 20 s once the bet opens the lesson.** Cut "Poocha hai do accounts: …". The board already writes "Asked: Appropriation A/c, Capital A/cs", and the intro has said it. That brings the first student action to about 25 s after the start.
5. **s12 / s13 (nit): tie the account columns to the story colours.** Tint the Aarav / Kabir / Zoya column headings of `c1` (and the partner sub-lines in `a1`) with the figure colours: Aarav 1 blue, Kabir 2 orange, Zoya 5 purple. The same three people then carry from the first picture to the last account (§0b "one character, carried through"). Colour is not the only cue, because the names stay.

## Screen results

I reran all three tests after index.html (18:57:18), one at a time. Each passed:

- **390x844**: finished, 8 asks, 0 errors, 0 overflow, 0 hidden, 0 size changes.
- **360x640-wrong**: finished, 16 asks, 0 errors, 0 overflow, 0 hidden, 0 size changes.
- **1280x720**: finished, 8 asks, 0 errors, 0 overflow, 0 hidden, 0 size changes.

What the sheets show:

- **Opening (s01 and s02).** The firm picture builds part by part and is clear at 390. The question card stays readable, and its highlights (1st October, is silent, before, the task) are visible.
- **Two-student cards (s03).** Riya and Mohit fit at 390.
- **Timeline (s05 to s07).** It is clean, and the 11 / 0 / 5½ labels are readable.
- **Charge figure (s04) and split bar (s09).** Both are readable.
- **Appropriation A/c and the partner-column Capital A/cs.** At 360 and 390 the type is small but legible. Nothing is cut off, and the Dr. side sits above the Cr. side on the phone.
- **Cell ask and the end card.** Both fit.
- **1280x720.** The lesson plays in the centred phone column as designed.

6. **s08 (screen).** At 360x640 the `firm` figure is pinned again at the top of section 4 (sheet5, frame 60). It renders at about 40% of its opening size. The partner names and the ₹ 6,00,000 / ₹ 4,00,000 / ₹ 2,00,000 labels are about 6 px, which can't be read, and at 390 they are hardly better. Fix 3 removes this by replacing the figure with the profit ladder pinned at full width. If fix 3 is not taken, do not pin `firm` again in s08: pulse the names in the question card instead.

Visual verdict: FIX
