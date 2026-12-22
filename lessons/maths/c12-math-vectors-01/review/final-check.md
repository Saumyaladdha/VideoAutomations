# Final check: c12-math-vectors-01 (2 marks, section formula)

Checked 21 Dec 2026, 19:10. `lesson.json` of 17:54, `index.html` rebuilt 19:07, all three screen runs redone 19:08 to 19:09 while this check was running (the lesson file did not change; the screens judged are the same lesson). The reviewer did not write the lesson.

## A. The asks

| Scene | Kind | On the board and said before it | Verdict | Why |
|---|---|---|---|---|
| s02 | mcq (4), "Find R on paper, then tap its position vector (one of 4)" | The route figure (P, Q, O, R at 2 parts : 1 part, the arrows p⃗ and q⃗, no numbers on the vectors) and "Let p⃗ = î+2ĵ−k̂ and q⃗ = 4î−ĵ+5k̂." No formula, no set-up. Sir: find R in your copy with the section formula. | pass | The owner's complaint is answered: the student now does the whole calculation, first, before any formula is written. An outsider cannot get it from the screen. All four options are computed mistakes (see below), the right one is 3î+3k̂. The praise ("Now see where Aman lost his mark") does not state the formula. The hint ("which end is R near?") does not give the answer. |
| s03 | examine (3 lines of Aman's copy, ✓ / ✗ on every line) | The same figure plus r⃗ = 3î+3k̂; still no formula on the board. Aman: "m : n = PR : RQ = 2 : 1", "internal division, so +", "r⃗ = (2p⃗+1·q⃗)/(2+1)". | fail (the idle hint only) | The ask itself is good: it is the trap of the question, 2p⃗+1·q⃗ looks natural to an outsider, and the right formula is not yet on the board. Hook and intro are now neutral. But the idle hint says "Line 3 dekho: 2 kis vector par laga hai?": it names the wrong line and the slip before the student has tried. That is the same give-away the earlier review removed from the hook. |

After the asks Sir writes s04 to s06 with no further ask; no "divide by 3" ask is left.

Every step written (the Maths teacher's complaint): yes. s04: the lead-in line, "= (2q⃗+1·p⃗)/(2+1)" [1], "(section formula : (mq⃗+np⃗)/(m+n), m = 2, n = 1)", "(internal division, so + above and below)", "(R is nearer Q, so 2 goes with q⃗)". s05: the substitution line, 2q⃗ = 2(4î−ĵ+5k̂) = 8î−2ĵ+10k̂, 1·p⃗ = î+2ĵ−k̂, the line over 3, "(below : 2+1 = 3)", î : 8+1 = 9, ĵ : −2+2 = 0, k̂ : 10−1 = 9, (9î+0ĵ+9k̂)/3, "(9/3 = 3, 0/3 = 0 : 0ĵ is not written)", 3î+3k̂. s06: the Hence line [1]. Every number Sir speaks is on the board in the same scene.

Numbers (plain Python with fractions; sympy is not installed): 2q⃗ = (8, −2, 10); 2q⃗+p⃗ = (9, 0, 9); R = (3, 0, 3) = 3î+3k̂, as the teachers' answer. Option "2 on p⃗": (2p⃗+q⃗)/3 = 2î+ĵ+k̂. Mid-point: (5/2)î+(1/2)ĵ+2k̂. External 2:1: 2q⃗−p⃗ = 7î−4ĵ+11k̂. The end card's "ratio 1:2" gives 2î+ĵ+k̂. Marks 1 + 1 = 2.

Wording: praise is a word and the reason (7 and 11 words); nudges at most 15 words, all end "phir socho"; no sentence over 16 words; screen text is English, no Devanagari.

`ask-review-1.md`: fix 1 applied (the calculation is the first ask, four computed options, before any formula; praise does not state the formula). Fix 2 not needed. Fix 3 applied (hook "Find R yourself first. Then find the line where Aman lost a mark."; intro "pehle R khud nikalo"). Fix 4 applied (line 1 nudge ends "phir socho").

## B. The screens

All 20 + 14 + 13 screens looked at on the contact sheets; both asks, s04, s05 and the end opened singly at 360x640 and 1280x720. The figure is a clean textbook figure, colours carry meaning, no label touches another. At 360x640 the "Let p⃗ = …, q⃗ = …" line stays readable above the option card (`03_ask-s02.png`); all four options and all three ✓/✗ rows are fully visible; nothing is cut at the right edge; no draft tag.

Screen faults:

1. `test/360x640-wrong/19_end.png`, `test/1280x720/15_end.png`, `test/390x844/13_end.png`: the Model answer block is two lines: "= (2q⃗+1·p⃗)/(2+1)" and "Hence, R's position vector is 3î+3k̂." The first line starts with "=" with nothing before it, and there is no substitution and no working. A student who copies this block does not have the 2-mark answer; a Maths teacher will see a line that begins with "=".
2. `test/360x640-wrong/16_1-1-s05.png`, `17_1-2-s06.png` (same at the other sizes): the side workings are written as plain lines inside the "=" chain. As it stands the board reads "1·p⃗ = î+2ĵ−k̂" and on the next line "= ((8î−2ĵ+10k̂)+(î+2ĵ−k̂))/3", and "k̂ : 10−1 = 9" followed by "= (9î+0ĵ+9k̂)/3": a scalar line running into a vector line. Every other note on this board, and every side working in the integrals lesson, is in brackets.
3. (polish, shared player, not this lesson) `test/1280x720/11_1-1-s05.png`: the part heading shows as "(III) (A)"; the paper's label is "(iii) (a)".

## C. The numbers

- `validate.py c12-math-vectors-01`: PASS, 0 errors, 1 warning (C8: 19 lines on the copy for 2 marks; expected, the teacher asked for every step). Pattern T A:mcq A:examine T T T.
- `test/360x640-wrong`, `test/390x844`, `test/1280x720` `report.json` (all of 19:08 to 19:09): finished true; errors, overflow, hidden, sizeChanges, figure, figureNotes, tapWarnings, figcut all empty; the examine tap spots are 48 × 48.
- Note only: `status.json` voice says "speed far off: intro" (8 words in 4.6 s, about 1.7 words a second); the speech check reports 0 wrong. Listen once; no change asked.

## Fixes

1. s03 ask, `hint` (one voice clip, `s03_hint`): replace with a hint that does not name the line.
   - hi: "Teeno lines figure se milao: ratio, sign, aur number kis vector par hai?"
   - dev: "तीनों लाइन्स फ़िगर से मिलाओ: रेशियो, साइन, और नंबर किस वेक्टर पर है?"
   - en: "Check all three lines against the figure: the ratio, the sign, and which vector each number is on."
   Record only that clip (`voice.py c12-math-vectors-01 --only s03_hint --force --batch 1`).
2. End Model answer (board flags only, no voice): add `"answer": true` to these board lines so the block is the teachers' full answer, in order: s01 "Let p⃗ = î+2ĵ−k̂ and q⃗ = 4î−ĵ+5k̂."; s04 "Position vector of R, dividing PQ internally in the ratio 2:1,"; s05 "= {2(4î−ĵ+5k̂)+1(î+2ĵ−k̂)/2+1}", "= {(8î−2ĵ+10k̂)+(î+2ĵ−k̂)/3}", "= {9î+0ĵ+9k̂/3}" and "= 3î+3k̂". The two marked lines stay as they are. Check the end screen at 360x640: the block must start with "Let p⃗ …" and no line may start the block with "=".
3. s05 side workings (board text only, no voice): put each in brackets as one small note, like the other notes, keeping the `at` of its first line:
   - "(2\vec{q} = 2(4\hat{i}−\hat{j}+5\hat{k}) = 8\hat{i}−2\hat{j}+10\hat{k})" in place of the two lines "2q⃗ = 2(4î−ĵ+5k̂)" and "= 8î−2ĵ+10k̂";
   - "(1⋅\vec{p} = \hat{i}+2\hat{j}−\hat{k})";
   - "(\hat{i} : 8+1 = 9, \hat{j} : −2+2 = 0, \hat{k} : 10−1 = 9)" in place of the three component lines.
   The "=" chain then reads straight down: formula, substitution, over 3, (9î+0ĵ+9k̂)/3, 3î+3k̂. Rebuild, run the three screen tests and `validate.py` (C7 must still find every spoken number).

Verdict: FIX

## Final check, round 2 (21 Dec 2026, after fixes)

Fresh reviewer (did not write or earlier review this lesson). Judged: `lesson.json` and `index.html` of 19:37:44; all three screen runs of 19:38 to 19:39 (after the lesson file, so the screens are this lesson); voice of 19:13, speech check 0 wrong.

### Round-1 fixes

1. s03 idle hint: applied. Now "Check all three lines against the figure: the ratio, the sign, and which vector each number is on." It names no line and no slip.
2. End model answer: applied. The block reads Let p⃗ = …, Position vector of R …, = (2q⃗+1·p⃗)/(2+1) [1], the substitution line, the line over 3, (9î+0ĵ+9k̂)/3, = 3î+3k̂, Hence … [1], Marks 2 of 2 (`test/1280x720/13_end.png`, `test/390x844/13_end.png`). This is the teachers' whole answer, plus one substitution line. No line starts the block with "=".
3. s05 side workings: applied. All three are bracketed notes now: (2q⃗ = 2(4î−ĵ+5k̂) = 8î−2ĵ+10k̂), (1·p⃗ = î+2ĵ−k̂), (î : 8+1 = 9, ĵ : −2+2 = 0, k̂ : 10−1 = 9). The "=" chain reads straight down (`test/360x640-wrong/16_1-1-s05.png`, `18_1-2-end.png`).

The fixes in `ask-review-1.md` stay in: fix 1 is the s02 calculation ask; fix 3 is the neutral hook and intro; fix 4 is the line 1 nudge ending "phir socho".

### The asks

| Scene | Kind | On the board and said before it | Verdict | Why |
|---|---|---|---|---|
| s02 | mcq, 4 options: "Find R on paper, then tap its position vector (one of 4)" | The figure: P, Q, O, R marked "2 parts / 1 part", p⃗ and q⃗, no values on the vectors. The line "Let p⃗ = î+2ĵ−k̂ and q⃗ = 4î−ĵ+5k̂." Sir: "R divides PQ internally in 2:1", "find R with the section formula". No formula and no set-up on the board. | pass | The student does the whole section-formula step, the mark-winning step, before anything is set up. An outsider cannot pick an option without the vector step: C−P = ⅔(Q−P), A−P = ⅓(Q−P). Each wrong option is a computed real mistake: A is the 2 put on p⃗, B is the mid-point, D is external division. There is one right answer, C 3î+3k̂, the teachers' answer. The hint ("which end is R near?") and the nudges do not hand over the answer. |
| s03 | examine: 3 lines of Aman's copy, a ✓ and a ✗ on every line | Above, plus r⃗ = 3î+3k̂ on the figure (the student's own s02 answer). Aman: "m : n = PR : RQ = 2 : 1", "internal division, so +", "r⃗ = (2p⃗+1·q⃗)/(2+1)". The right formula is not on the board yet. | pass | This is the trap of the question (guide: "which vector takes the 2"). To an outsider, 2p⃗+1·q⃗ looks natural, and lines 1 and 2 are chapter claims an outsider cannot settle. The verdict appears only on the right answer: the status line, the 2q⃗ / 1·p⃗ labels. The hook, intro, prompt and hint name no line. |

There is no other ask. s04 to s06 are written by Sir, so no "divide by 3" ask is left. The main path, from `dur.json`, is about 75 s (limit 120 s for 2 marks), with 2 asks. The first ask opens at about 18.7 s. Praise takes 3.6 s and 4.6 s. The longest nudge is 6.9 s. The end is 8.8 s.

**Numbers** (recomputed with Python fractions):
- p⃗ = (1, 2, −1), q⃗ = (4, −1, 5).
- 2q⃗ = (8, −2, 10), so 2q⃗+p⃗ = (9, 0, 9), and R = (3, 0, 3) = 3î+3k̂.
- 2 on p⃗: (2, 1, 1).
- Mid-point: (5/2, 1/2, 2).
- External 2:1, (2q⃗−p⃗)/1: (7, −4, 11).
- The end's "ratio 1:2" gives (2, 1, 1). It is only asked, so no answer is shown, and that is right.
- Formula (mq⃗+np⃗)/(m+n), with R nearer Q and q⃗ taking the 2: correct, as in NCERT.

**Every step written:**
- s04: the formula line [1], "(section formula : …, m = 2, n = 1)", "(internal division, so + above and below)", "(R is nearer Q, so 2 goes with q⃗)".
- s05: every number Sir speaks (8, −2, 10; 1·p⃗; 2+1 = 3; 9, 0, 9; 9/3, 0/3, 0ĵ dropped).
- s06: the Hence line [1].

**Wording.** Every nudge is at most 15 words and ends "phir socho". The prompts can be followed without Sir. All screen text is English, with no Devanagari and no draft tag.

### The screens

I looked at both `360x640-wrong` sheets and both `1280x720` sheets, and at the `390x844` sheet 0 and its end. Singly, at 360x640: `03_ask-s02`, `09_ask-s03`, `13_after-s03`, `16_1-1-s05`, `18_1-2-end`, `19_end`. At 1280x720: `03_ask-s02`, `06_ask-s03`, `13_end`.

- All four options and all three ✓/✗ rows are whole above the card.
- The question is one tap away ("Full question ▾", and the header icon).
- Nothing covers anything in the figure. Taps are 48 × 48.
- Nothing is cut at the right edge.

No screen fault is in this lesson's own files.

Polish, which misleads no student (all of it is the shared player, not this lesson):
- a. `test/1280x720/13_end.png`, `test/390x844/13_end.png`: the small "MODEL ANSWER" label sits tight on the caps and arrows of the first line, touching them but not covering them. The player's end block wants a few px more top padding.
- b. `test/360x640-wrong/19_end.png`: at rest, the end board is scrolled so far that the "Let p⃗ …" line is half above the board's top edge, and the "MODEL ANSWER" label is out of view. A drag up shows it. The player could scroll the end so the model answer's top is in view.
- c. The part heading renders "(III) (A)" in capitals (`test/360x640-wrong/15_1-1-s05.png`).
- d. In the remember point 1, the arrow over q is so small it reads like an accent.
- e. The s02 praise ("Perfect! Now see where Aman lost his mark.") is a word and a bridge, with no reason. This is deliberate (ask-review-1 fix 1): a reason would give away the s03 examine.

### The numbers

- `validate.py c12-math-vectors-01`: PASS, 0 errors, 2 warnings:
  - s05: three "=" on one line in the bracketed component note. This note is the round-1 reviewer's own form and reads clearly.
  - C8: 16 lines for 2 marks. This is expected, because the teacher asked for every step.
- `report.json` at 360x640-wrong, 390x844 and 1280x720: finished true. errors, overflow, hidden, sizeChanges, figure, figureNotes, tapWarnings and figcut are all empty.

### Fixes

None.

Verdict: PASS
