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

## Final check, 22 December 2026 (the whole 4-mark case)

Fresh checker: I did not write or review this lesson before. What I judged: `lesson.json` of 19:52 and `question.json` of 19:39. `index.html` was rebuilt at 19:59. The coordinator's queue re-ran the tests while I worked: `390x844` at 19:59–20:00, `360x640-wrong` at 20:00–20:01, `1280x720` at 20:01, `copy-check` at 20:01–20:03. All of these runs came after the last change to `lesson.json`. A few contact sheets and copy-check pictures I opened came from the 19:53–19:56 run, made from the same `lesson.json`.

### The question and the marks
- The question on screen is exactly the bank's Case Based Q3 (`data/sme-cbq/raw/maths.recovered.txt`, Chapter 10). I compared it in Python, case text and all five part lines ((i), (ii), (iii) (a), OR, (iii) (b)): both identical. `question.json` has the bank's model answer line for line. The marks come from `marks_note` (the bank prints none).
- Marks, ½ a line, no line over 1:
  - (i) = 1: PQ⃗ = q⃗ − p⃗ ½, then 3î−3ĵ+6k̂ ½.
  - (ii) = 1: Position vector of M = (p⃗+q⃗)/2 ½, then the answer ½.
  - (iii) (a) = 2: formula ½, ((8î−2ĵ+10k̂)+(î+2ĵ−k̂))/3 ½, (9î+0ĵ+9k̂)/3 ½, 3î+3k̂ ½.
  - (iii) (b) = 2: formula ½, (8î−2ĵ+10k̂)−(î+2ĵ−k̂) ½, the added (8−1)î+(−2−2)ĵ+(10+1)k̂ ½, 7î−4ĵ+11k̂ ½.
  - Total: 1 + 1 + 2 = 4, or 4 with (b) in place of (a). The middle steps carry marks, which answers the teacher's "first or last step". In the copy check every working line is "Yes, I wrote it / No, or it is wrong", with no half anywhere.
- Every number, recomputed in Python with fractions: p⃗ = (1, 2, −1), q⃗ = (4, −1, 5).
  - PQ⃗ = (3, −3, 6); its reverse is (−3, 3, −6); p⃗+q⃗ = (5, 1, 4).
  - M = (5/2, 1/2, 2); (q⃗−p⃗)/2 = (3/2, −3/2, 3).
  - 2q⃗ = (8, −2, 10); 2q⃗+p⃗ = (9, 0, 9); R = (3, 0, 3).
  - Wrong options: (2p⃗+q⃗)/3 = (2, 1, 1); ⅔ PQ⃗ = (2, −2, 4).
  - S = 2q⃗ − p⃗ = (7, −4, 11). Check: PS = 14.70 = 2 × QS (7.35), and PR : RQ = 2.
  - The end's "ratio 1:2" gives (2, 1, 1).
  - Every option, nudge and board number agrees. The formulas (mb⃗+na⃗)/(m+n) and (mb⃗−na⃗)/(m−n) are as in NCERT.

### A. The asks

| Scene | Kind | On the board, and said, before it opens | Verdict | Why |
|---|---|---|---|---|
| s01a (i) | tiles, 3: "Find PQ⃗ on paper, then tap it (one of 3)" | The figure (P, Q, O; p⃗, q⃗; the arrow on PQ, no values); "(given : p⃗ = …, q⃗ = …)"; Sir: "find vector PQ in your copy". No relation written. | pass | The student does the chapter step that earns the mark, PQ⃗ = q⃗ − p⃗ and not p⃗ − q⃗ or p⃗ + q⃗, then the components. Both wrong tiles are computed real mistakes (the reverse; the sum). One right answer. Praise "Right direction! PQ means Q's vector minus P's." (7 words). The nudges are 10 words or fewer and end "phir socho". |
| (ii) | no ask | — | right | An ask on M would fail the outsider test: anyone averages two points. The main run already has 3 asks, the minimum for 4 marks (R6: 3 or 4). Sir names the trap: "(not (q⃗−p⃗)/2 : that is half of PQ⃗)" is written. |
| s02 (iii)(a) | mcq, 4: "Find R on paper, then tap its position vector (one of 4)" | The figure with R, "2 parts / 1 part"; the given line. (i) and (ii) are folded above as "Earlier boards". No section formula yet. | pass | The section formula is the student's step. No option repeats a board line: PQ⃗ and M are not options. Each wrong option is a computed mistake: A, the 2 on p⃗; B, ⅔ PQ⃗ without p⃗ added; D, external division. The answer, r⃗ = 3î+3k̂ on the figure, appears only after the right tap. |
| s03 (iii)(a) | examine, 3 lines, ✓ and ✗ on each | The above plus r⃗ = 3î+3k̂; the right formula is not on the board yet. | pass | This is the trap of the question: 2p⃗+1·q⃗ looks natural to an outsider, and lines 1 and 2 are chapter claims. The idle hint (15 s) names no line. ask-review-1 fixes 1, 3 and 4, and the earlier final-check fixes 1 to 3, are all still in. |
| s07 (iii)(b) | cell, 3 × 2: "S's formula: row = top of the fraction, column = bottom" · "Tap one of the 6 boxes" | The `ext` figure (S beyond Q, "1 part" over QS, "2 parts" under PS); the given line. Sir: "S is outside PQ, beyond Q: PS is 2 parts, QS is 1 part." In an OR run, (iii)(a) and its "(internal division, so + above and below)" are skipped (`app.js` 196), so no formula is on the board. | pass (data); screens not seen | An outsider cannot tell the signs or which vector takes the 2. All five wrong boxes are real mistakes, each with its own nudge: R's formula, two sign mixes, and the 2 on p⃗ twice. The idle hint ("which end is S near, inside or outside?") restates facts Sir has already said, not the formula. Praise: "Formula locked! External: minus above, and minus below too." This ask has never been shown on a screen (see B). |

- **R6.** The main run has 3 asks for 4 marks. Voice on the main path is about 119 s (limit 210). The first ask comes at 17 s by `validate.py`. The longest talk is 43 s (s04 to the end).
- **Feedback times.** Praise lasts 3.6 to 4.9 s, nudges at most 6.9 s, and the end 8.8 s.
- **Choose-one asks.** 1 of 3 (the mcq). Tiles with short values is not counted as choose-one (`schema.md`).
- **Panel asks.** One per run: examine on the main run, cell on the OR run.
- **Sir's Hinglish.** Everyday English words and the book's terms (triangle law, position vector, section formula, internally/externally). No sentence is over 16 words. The screen is all English, with no Devanagari and no draft tag.

### B. The screens
I opened every contact sheet of `360x640-wrong`, `390x844` and `1280x720`. Singly I opened `360x640-wrong` `01_0-0-ask`, `24_after-s03`, `29_end` and `30_end-answer`; `1280x720` `03_ask-s01a`, `20_end` and `21_end-answer`; and in `copy-check`, `00_or-question`, `01_line-1-line`, `08_line-8-line`, `09_main-all-end`, `18_iiib-line-8` and `19_iiib-all-end`.

What is right:
- Every option and every ✓/✗ row is whole above the card at 360x640.
- The question is one tap away ("Full question ▾", and the header icon).
- The figure is clean and nothing covers anything.
- Nothing is cut off at the right edge.
- The main-run model answer is complete and in order: Let …, then (i), (ii) and (iii) (a), each with its ½ marks, then "Marks: 4 of 4".
- The copy check asks "(iii) had an OR. Which one did you solve?" first, offering "(iii) (a) R divides PQ internally" and "(iii) (b) S divides PQ externally". It scores 4 / 0 / 4 on both runs.
- From the code and the built page (`app.js` 22; the part `"alt": "iiia"` is in `index.html`), the parts menu lists "(iii) (b) 2 m OR". No screenshot shows the menu, because `test.js` opens at `@0`.

Faults:
1. `copy-check/01_line-1-line.png`, `09_main-all-end.png`, `18_iiib-line-8.png`, `19_iiib-all-end.png`: the "Check your copy" list has no part labels. Line 4 is M's answer, "= 5/2 î + 1/2 ĵ + 2k̂". Line 5 follows straight on: "= (2q⃗+1·p⃗)/(2+1)", or in the OR run "= (2q⃗−1·p⃗)/(2−1)". The list reads as one "=" chain from M into R (or S). A Maths teacher reading the copy check will see M = (2q⃗+p⃗)/3, or a line that begins with "=" with nothing before it. The earlier check failed the same fault in the model answer.
2. Not seen at all: the (iii) (b) run. `test.js` plays only the main run, and `copycheck.js` shows only the check list. So no picture exists of:
   - the s07 cell ask (open, after a wrong box, after the right one);
   - the s08 board;
   - the new `ext` figure (C13, "nothing covered", has never run on it);
   - the OR run's end and model answer, which by the code should read (i), (ii), (iii) (b), Marks 4 of 4.

   This is what the Maths teacher will open after "(iii) (b) choose karne ka option". I cannot pass a part that no one has looked at.

### C. The numbers
- `python3 pipeline/steps/step05_validate/validate.py c12-math-vectors-01`: PASS, 0 errors, 4 warnings:
  - two bracketed side notes with three "=" each (s01c, s05);
  - C8: 16 lines for (iii) (a) and 11 for (iii) (b), each for 2 marks. Both are expected, because the teacher asked for every step.
- `report.json` at `360x640-wrong` (31 screens), `390x844` (22) and `1280x720` (22): finished true. errors, overflow, hidden, sizeChanges, figure, figureNotes, tapWarnings and figcut are all empty. The examine taps are 48 × 48.
- `copy-check/report.json` (20:03): finished true; errors, overflow, hidden, sizeChanges and figure are empty. The runs main all/none/half score 4/0/4 and iiib all/none/half score 4/0/4, 8 steps each.
- Speech check: 34 of 34 clips, 0 wrong.

### Fixes
1. Copy check, data only, no voice. Give the first line of (iii) (a) and of (iii) (b) its left side in the check:
   - s04 board item `"= {2\vec{q}+1⋅\vec{p}/2+1}"`: set `"check_text": "Position vector of R = {2\vec{q}+1⋅\vec{p}/2+1}"`.
   - s08 board item `"= {2\vec{q}−1⋅\vec{p}/2−1}"`: set `"check_text": "Position vector of S = {2\vec{q}−1⋅\vec{p}/2−1}"`.

   The board lines stay as they are. Rebuild, then run `copycheck.js` and `validate.py`. In `copy-check/01_line-1-line.png` and `11_iiib-line-1.png`, line 5 must start "Position vector of R =" (or "of S =") and fit on one row, like line 3 ("Position vector of M = …").
2. The (iii) (b) run on screen, with no lesson change unless the pictures show a fault. Run:
   - `node pipeline/steps/step08_test/test.js c12-math-vectors-01 --size 360x640 --wrong --from part=i,ii,iiib --out lessons/maths/c12-math-vectors-01/test/360x640-or-wrong`
   - the same with `--size 1280x720` and `--out …/test/1280x720-or` (no `--wrong`).

   `@part=i,ii,iiib` plays (i), (ii) and (iii) (b) and skips (iii) (a) (`app.js` 190–196), with no "does your answer match?" card. Both `report.json` files must be clean, figure included. A fresh checker then looks at:
   - s07 open: all 6 boxes and the row and column headings whole at 360 wide, the `ext` figure visible above the card;
   - each wrong box and its nudge;
   - s08: the "=" chain reads straight down; S is not covered; "1 part" and "2 parts" clear of P, Q and S;
   - the end: the model answer shows (iii) (b), not (iii) (a), with "Marks: 4 of 4".

### Polish (does not mislead a student; apply if convenient)
- a. Hook (screen only, no voice): "Four parts, one route" is not how the paper counts it: (iii) is one part with an internal choice, and there is one mark lost, not several. Suggested: "(i), (ii), then (iii) (a) or (b): one route. Find each answer yourself, then the line where Aman lost his mark."
- b. (iii) (b): the added line "(8−1)î+(−2−2)ĵ+(10+1)k̂" carries ½. This spreads the marks as the teacher asked. But a student who copied the bank's own answer, which has no such line, scores 1½ of 2 in the check. Say so in the note to the Maths teacher, and change it if they disagree: either formula ½, substitution ½, answer 1, or keep the line unmarked.
- c. Vector arrows are tiny in the end card's remember points at 1280x720 (`1280x720/20_end.png`): "PQ = q−p" and "mq+np / m+n" show almost no arrows. The cause is the same as KNOWN-ISSUES "Vector arrows in the copy check's list are tiny" (shared CSS, `.vc::after` at .58em); extend that entry to `.erem`. The hats in the copy-check list are faint as well (`copy-check/01_line-1-line.png`, lines 6 to 8).
- d. Shared player, for KNOWN-ISSUES: the "Check your copy" list could show each part's label ("(i)", "(ii)", "(iii) (a)") above its lines, which would fix fault 1 for every lesson.
- e. Pipeline, so that this does not happen again: the test step should also play each OR alternative (`test.js --from part=<every non-alt key>,<alt key> --out test/<size>-or-<key>`). At present every OR lesson ships with its OR asks, figures and end never seen on a screen.
- f. Sir's words: "Do position vectors jodne se …" (`s01a_w1`) and "wo aadha PQ hai" (`s01c`). The everyday English words are "add karne" and "half". Change them only if those clips are recorded again for another reason.
- g. The s01a hint ("What must be added to vector p to give vector q?") states the method. The tiles and mcq player never plays it at the moment (no idle hint, and every wrong tile has its own nudge). A neutral form, if it is ever used: "Pehle PQ ko vector p aur vector q me likho; phir har component nikalo." / "First write PQ in terms of vector p and vector q; then work out each component."
- h. The s02 praise has no reason ("Perfect! Now see where Aman lost his mark."). This is deliberate: a reason would give away s03.
- i. Known and logged, not judged here: part headings in capitals ("(III) (A)"), and an OR-only run ends with the main part's closing points (R, "ratio 1:2").

Verdict: FIX

## Final check, 22 December 2026 (re-check after the copy-check and OR-run fixes)

Fresh checker: I did not write or review this lesson before. I judged `make_lesson.py` and `lesson.json` of 21:13:07 and `index.html` of 21:13:46. Every report is newer than `index.html`: `390x844` 21:14, `360x640-wrong` 21:15, `1280x720` 21:16, `360x640-or-iiib` 21:17, `1280x720-or-iiib` 21:18, `copy-check` 21:19. So the screens are this lesson. I ran no screen test, no copy check and no voice step.

### What changed, and what I saw

**1. Copy check, line 5: not fixed.**
- `make_lesson.py` lines 350 and 490 now set the two `check_text` values ("Position vector of R = …", "Position vector of S = …").
- But the loop at lines 572–576 runs later. It sets `check_text` again on every marked line that starts with "=", so it overwrites both values with the plain board text.
- So `lesson.json` has `"check_text": "= {2\vec{q}+1⋅\vec{p}/2+1}"` (s04) and `"check_text": "= {2\vec{q}−1⋅\vec{p}/2−1}"` (s08). `index.html` has neither "Position vector of R =" nor "Position vector of S =".
- On screen nothing changed. `copy-check/05_line-5-line.png`, `09_main-all-end.png`, `15_iiib-line-5.png` and `18_iiib-all-end.png` still show line 5 as "= (2q⃗+1·p⃗)/(2+1)" (or "= (2q⃗−1·p⃗)/(2−1)"), straight after M's "= 5/2 î+1/2 ĵ+2k̂". The list still reads as M = (2q⃗+p⃗)/3. This is the earlier fault 1, unchanged.

**2. The (iii) (b) marks: right.**
- `lesson.json` s08: formula "= (2q⃗−1·p⃗)/(2−1)" ½, "= (8î−2ĵ+10k̂)−(î+2ĵ−k̂)" ½, the added "= (8−1)î+(−2−2)ĵ+(10+1)k̂" no mark, "= 7î−4ĵ+11k̂" 1. The Hence line has no mark.
- The teachers' model answer for (iii) (b) is the heading line, the formula, the substitution and the answer. A student who wrote exactly that scores ½ + ½ + 1 = 2 of 2. `copy-check/18_iiib-all-end.png` shows 7 lines: ½ six times, then 1/1. Total 4 / 4. The unmarked added line is not in the check.
- Formula ½, substitution ½, answer 1 is a fair CBSE split for a 2-mark part, the usual pattern of a CBSE marking scheme. Every line carries at most 1. The script's assert (line 595) checks this.
- Sir speaks no mark in s07 or s08. I searched every `hi` and `en` line in the lesson for "mark", "aadha", "half" and "½". The hits are only the intro ("4 marks"), s01c ("aadha PQ", about the vector) and the s02 praise ("Aman lost his mark"). None names a mark of (iii) (b).

**3. Copy check, the rest (main run and iiib run): right.**
- The OR card comes first: "(iii) had an OR. Which one did you solve?" offers (iii) (a) and (iii) (b) (`00_or-question.png`). The question above it is the whole case.
- Every line offers only "Yes, I wrote it" and "No, or it is wrong". There is no half anywhere. Each step label matches its mark: "Step 5/8 · ½ mark" (`05_line-5-line.png`), "Step 7/7 · 1 mark" (`17_iiib-line-7.png`).
- The marks add up to 4 in each run: main ½ × 8; iiib ½ × 6 + 1.
- At 360x640 both choices are whole below the line card.
- `copy-check/report.json`: finished true. errors, overflow, hidden, sizeChanges and figure are empty. main all/none/half score 4/0/4 (8 steps), iiib all/none/half score 4/0/4 (7 steps).

**4. The OR run on screen: right.** I opened every contact sheet of `360x640-or-iiib` and `1280x720-or-iiib`. Singly I opened `360x640-or-iiib` `15_ask-s07`, `16_after-s07`, `19_after-s07`, `21_5-1-s08`, `22_5-1-end`, `23_end` and `24_end-answer`, and `1280x720-or-iiib` `12_ask-s07` and `17_end`.
- s07 opens at 360 wide with all 6 boxes whole. The row headings (2q⃗+1·p⃗, 2q⃗−1·p⃗, 2p⃗−1·q⃗) and the column headings (÷ (2+1), ÷ (2−1)) are whole. The `ext` figure and the given line are in view above the card (`15_ask-s07.png`).
- Before the ask, the board holds only the figure, the "(III) (B)" heading and the given line. In an OR run no formula is on it. Outsider test: pass. The signs and which vector takes the 2 need the chapter.
- The wrong box: the test taps one, the R formula (row 1, column 1). The box turns red and the nudge is "This is R's formula, for internal division; where is S; think again." (`16_after-s07.png`, `17_5-0-ask.png`). The other four nudges I checked in the data only. Each is 13 words or fewer, ends "phir socho", and names the slip without giving the box.
- After the right box: "Formula locked! External: minus above, and minus below too." (`19_after-s07.png`).
- The `ext` figure: P, Q and S are clear. "1 part" sits over QS and "2 parts" under PS, touching no letter or dot. Q is the mid-point of PS, as 2 : 1 external needs. Nothing is covered at either size.
- The s08 board: the "=" chain reads straight down. The side notes are in brackets. The marks sit at the right edge, and the added line shows no tick (`21_5-1-s08.png`, `22_5-1-end.png`).
- The end: the model answer shows Let …, then (i) and (ii), then "(III) (B) S DIVIDES PQ EXTERNALLY · 2 MARKS". After the heading it shows the formula ½, the substitution ½, "= 7î−4ĵ+11k̂" 1 and the Hence line, then "Marks: 4 of 4". It does not show (iii) (a) (`23_end.png`, `24_end-answer.png`, `1280x720-or-iiib/17_end.png`). Nothing is cut at the right edge. The closing points about R are the logged OR-only issue, not counted.
- Both OR `report.json` files: finished true. errors, overflow, hidden, sizeChanges, figure, figureNotes, tapWarnings and figcut are all empty.

**5. The hook: right in the data, but not seen on a screen.**
- `lesson.json` hook text: "(i), (ii), then (iii) (a) or (b): one route. Find each answer yourself, then the line where Aman lost his mark." It is English, names no answer and no line, and counts the parts the way the paper does.
- It shows only on the question screen (`app.js` 17, `scQues`). No test takes a picture of that screen. `test.js` opens at `@0`, and `copycheck.js` opens the question screen (line 40) but takes no picture until after "I solved it". The first screens of `360x640-wrong` and `360x640-or-iiib` (`00_0-0-s01.png`) show the s01 board, not the hook. I could not check it at 360x640.

**6. The main runs.** `360x640-wrong`, `390x844` and `1280x720` `report.json`: finished true, and all lists are empty. The examine taps are 48 × 48. Only the hook (question screen) and the s08 marks changed, and neither is in these runs.

### The numbers
- `python3 pipeline/steps/step05_validate/validate.py c12-math-vectors-01`: PASS, 0 errors, 4 warnings. The warnings are the same four as before: two bracketed notes with three "="; C8, 16 and 11 lines for 2 marks. Pattern: T A:tiles T T A:mcq A:examine T T T A:cell T; 34 voice clips. The run itself rewrote `validate.json` and the `validate` entry of `status.json` (21:21), with the same result.
- Recomputed in Python with fractions, p⃗ = (1, 2, −1), q⃗ = (4, −1, 5):
  - PQ⃗ = (3, −3, 6); M = (5/2, 1/2, 2); 2q⃗ = (8, −2, 10); R = (9, 0, 9)/3 = (3, 0, 3).
  - S = 2q⃗ − p⃗ = (8−1, −2−2, 10+1) = (7, −4, 11). PS = 14.70 = 2 × QS (7.35), and S lies beyond Q.
  - The six boxes give: (2q⃗+p⃗)/3 = (3, 0, 3), R's point; (2q⃗+p⃗)/1 = (9, 0, 9); (2q⃗−p⃗)/3 = (7/3, −4/3, 11/3); (2q⃗−p⃗)/1 = (7, −4, 11), the one right box; (2p⃗−q⃗)/3 = (−2/3, 5/3, −7/3); (2p⃗−q⃗)/1 = (−2, 5, −7).
  - Marks: main ½ × 8 = 4. OR run ½ × 6 + 1 = 4.

### Fixes
1. **Copy check, line 5 (`make_lesson.py`, no voice, no board change).** The loop at line 575 must not overwrite a `check_text` that is already set. Change line 575 to:
   `if it.get("mark") and it["type"] == "write" and it["text"].startswith("=") and "check_text" not in it:`
   - No other marked "=" line in the script sets its own `check_text`, so only s04 and s08 change. (i)'s "PQ⃗ = 3î−3ĵ+6k̂" still comes from the loop.
   - Run `make_lesson.py`. Then check `lesson.json`: the s04 item at 0.55 must have `"check_text": "Position vector of R = {2\vec{q}+1⋅\vec{p}/2+1}"`, and the s08 item at 0.45 `"check_text": "Position vector of S = {2\vec{q}−1⋅\vec{p}/2−1}"`. Check also that both strings are in the rebuilt `index.html`.
   - Run `build.py`, `copycheck.js` and `validate.py`. In `copy-check/05_line-5-line.png` and `15_iiib-line-5.png`, line 5 must start "Position vector of R =" (or "of S =") on one row, like line 3. The board does not change, so `test.js` need not run again.
2. **One picture of the question screen at 360x640.** Take it during the same re-test, so the next checker can see the hook and the parts menu ("(iii) (b) 2 m OR"):
   `cd /Users/saumyaladdha/newFlow/physics && node -e "const p=require('./pipeline/node_modules/puppeteer-core');(async()=>{const b=await p.launch({executablePath:'/Applications/Google Chrome.app/Contents/MacOS/Google Chrome',headless:'new',args:['--mute-audio']});const g=await b.newPage();await g.setViewport({width:360,height:640,deviceScaleFactor:2});await g.goto('file://'+process.cwd()+'/lessons/maths/c12-math-vectors-01/index.html#c12-math-vectors-01',{waitUntil:'load'});await new Promise(r=>setTimeout(r,1500));await g.screenshot({path:'lessons/maths/c12-math-vectors-01/test/copy-check/question-screen.png'});await b.close();})()"`
   - The hook must be whole and readable, with nothing cut at the right edge, above "I solved it" and "Solve all parts with Sir".
3. **The marks note (`question.json`, data only, nothing on screen).** `marks_note` still says the added line is there "so that its 2 marks sit on four lines like (iii) (a)". That is no longer true, and a Maths teacher who reads the record would be misled. New text:
   `"The bank prints no marks. The marks on the last line of each part are the CBSE case split, 1 + 1 + 2 (OR 2). The lesson spreads them over the working (teachers' second review, 22 Dec 2026, T3): ½ a line in (i), (ii) and (iii) (a); in (iii) (b) the formula ½, the substitution ½ and the answer 1. In (iii) (b) the lesson also writes one line the bank does not print, \"= (8−1)\\hat{i}+(−2−2)\\hat{j}+(10+1)\\hat{k}\"; it carries no mark, so the bank's own answer scores 2 of 2."`
   - Also change the stale comment at `make_lesson.py` line 400, "2 marks, ½ a line", to "2 marks: formula ½, substitution ½, answer 1".

### Polish (misleads no student)
- a. Shared pipeline: `copycheck.js` line 40 already opens the question screen. A screenshot there (`00_question.png`) would show every lesson's hook and parts menu, and fix 2 would never need doing by hand.
- b. The OR test taps one wrong box. The other four nudges are seen in the data only. They use the same card, and each is shorter than the one seen.
- c. The (iii) (a) answer line carries ½ and the (iii) (b) answer line carries 1. Both are fair, and both give the teachers' answer full marks. Mention it in the note to the Maths teacher.

Verdict: FIX

## Final check, 23 December 2026 (re-check after the check-text fix)

Fresh checker: I did not write or review this lesson before. I judged `make_lesson.py`, `lesson.json` and `question.json` of 21:25:13, and `index.html` of 21:25:26. Every test run is newer than `index.html`: `390x844` 21:26, `360x640-wrong` 21:27, `1280x720` 21:28, `360x640-or-iiib` 21:29, `1280x720-or-iiib` 21:29, and `copy-check` 21:29–21:31 (`question.png` at 21:29:48). I ran no screen test, no copy check and no voice step.

### 1. The check texts: fixed
- `make_lesson.py` line 575: the loop now skips any line that already has its own `check_text`. Only two lines set one: line 350 (s04) and line 490 (s08).
- `lesson.json`, s04: the board line "= {2\vec{q}+1⋅\vec{p}/2+1}" has `"check_text": "Position vector of R = {2\vec{q}+1⋅\vec{p}/2+1}"`.
- `lesson.json`, s08: the board line "= {2\vec{q}−1⋅\vec{p}/2−1}" has `"check_text": "Position vector of S = {2\vec{q}−1⋅\vec{p}/2−1}"`.
- Each of the two strings appears once in `lesson.json` and once in `index.html`.
- The other marked lines that start with "=" keep what the loop gives them. (i)'s answer shows as "PQ⃗ = 3î−3ĵ+6k̂". The rest show exactly as they are written on the board.
- Two marked lines do not start with "=": "PQ⃗ = q⃗−p⃗" and "Position vector of M = …". They have no check text and show as written.
- Nothing else changed.

### 2. The copy check on screen: right
- `05_line-5-line.png`: line 5 reads "Position vector of R = (2q⃗+1·p⃗)/(2+1)". It fits on one row, both in the list and in the line card.
- `15_iiib-line-5.png`: line 5 reads "Position vector of S = (2q⃗−1·p⃗)/(2−1)". It also fits on one row.
- So the list no longer reads as "M = (2q⃗+p⃗)/3".
- The step labels are right:
  - main run: Step 1/8 to Step 8/8, each "½ mark" (`01`, `05`, `08`);
  - iiib run: Step 6/7 "½ mark" (`16`) and Step 7/7 "1 mark" (`17`).
- Every line offers only "Yes, I wrote it" and "No, or it is wrong". There is no half anywhere. At 360x640 both choices are whole below the line card.
- The ends:
  - `09_main-all-end.png`: 4/4 (½ × 8);
  - `18_iiib-all-end.png`: 4/4 (½ × 6, then 1/1);
  - `10_main-none-end.png` and `19_iiib-none-end.png`: 0/4.
- The OR card comes first (`00_or-question.png`) and offers both (iii) (a) and (iii) (b).
- `copy-check/report.json`:
  - finished is true;
  - errors, overflow, hidden, sizeChanges and figure are empty;
  - main all/none/half score 4/0/4 (8 steps), and iiib all/none/half score 4/0/4 (7 steps).

### 3. The question screen (`copy-check/question.png`): right
- The hook is whole and readable: "(i), (ii), then (iii) (a) or (b): one route. Find each answer yourself, then the line where Aman lost his mark." It sits under "CLASS 12 · VECTOR ALGEBRA · 4 MARKS". Nothing is cut at the right edge.
- Under "I solved it" and "Solve all parts with Sir", the parts menu offers (i) 1 m, (ii) 1 m, (iii) (a) 2 m and "(iii) (b) 2 m OR".
- The question card holds the whole case. The script asserts that it matches the bank word for word: the case text, (i) to (iii) (b), and the OR line.
- At 360x640, the sheet covers all but the first four lines of the card. The student reaches the rest by scrolling the board, or with one tap on the header's question icon ("Full question"). `00_or-question.png` shows the case down to (iii) (a) and OR.
- This is how the shared player draws the question screen in every lesson with a parts menu. I list it as a shared-player note below, not as a fault of this lesson.

### 4. question.json: right
- I compared it with `data/picks/maths.json`, picks[2]. These fields are identical: `question` (the case text and all five part lines), `model_answer`, `marks`, `pages`, `figure_needs`, `type`, `pattern`, `format`, `qno`, `why_picked` and `challenge`. `text` equals the question's text. `marks_note` is not in the pick; it is the lesson's own note.
- The new `marks_note` is true:
  - "½ a line in (i), (ii) and (iii) (a)" matches `lesson.json`: 2, 2 and 4 marked lines of ½.
  - In (iii) (b), `lesson.json` gives the formula ½, the substitution ½ and the answer 1.
  - The expanded line "= (8−1)î+(−2−2)ĵ+(10+1)k̂" is on the s08 board and carries no mark.
  - So the bank's own (iii) (b) lines score ½ + ½ + 1 = 2 of 2.
- The comment at `make_lesson.py` line 400 now reads "2 marks: formula ½, substitution ½, answer 1". The header (lines 9–11) says the same.

### 5. The runs
- All five test `report.json` files report finished true. errors, overflow, hidden, sizeChanges, figure, figureNotes, tapWarnings and figcut are all empty.
- Screens per run: `390x844` 23, `360x640-wrong` 32, `1280x720` 23, `360x640-or-iiib` 25, `1280x720-or-iiib` 19. The examine taps are 48 × 48.
- The board did not change; only the copy check reads `check_text`.
- I opened `360x640-wrong/sheet2.png` and `360x640-or-iiib/sheet1.png`. They match the last check:
  - the s07 cell ask, with its wrong box and nudge;
  - the `ext` figure, with nothing covered;
  - the s08 board;
  - the OR end, with (iii) (b) and "Marks: 4 of 4".

### The numbers
- `python3 pipeline/steps/step05_validate/validate.py c12-math-vectors-01`: PASS, 0 errors, 4 warnings. These are the same four as before: two bracketed notes with three "=" (s01c, s05), and C8 (16 and 11 lines for 2 marks).
  - Pattern: T A:tiles T T A:mcq A:examine T T T A:cell T; 34 voice clips.
  - The run rewrote `validate.json` and the `validate` entry of `status.json` (01:08), with the same result.
- Recomputed in Python with p⃗ = (1, 2, −1) and q⃗ = (4, −1, 5):
  - PQ⃗ = (3, −3, 6);
  - M = (5/2, 1/2, 2);
  - R = (2q⃗+p⃗)/3 = (3, 0, 3);
  - S = 2q⃗−p⃗ = (7, −4, 11).
  - All four agree with the board and the copy check.

### Fixes
None.

### Shared player notes (for KNOWN-ISSUES; this lesson needs no change)
- a. The question screen at 360x640 (`copy-check/question.png`) leaves only about 110 px for the question card. A long case shows four lines, and the hidden scroll bar gives no sign that there is more. In question mode, the card could show its "Full question ▾" button, or the sheet could fold.
- b. In `copy-check/10_main-none-end.png`, the "Back to the question" link under "Solve with Sir" sits half below the card's bottom edge at 360x640. It can be scrolled into view, and it is whole in `19_iiib-none-end.png`.
- c. Still open from earlier checks:
  - The vector arrows and hats in the copy-check list are tiny. This is already in KNOWN-ISSUES.
  - The copy-check list has no part labels.
  - An OR-only run ends with the main part's closing points ("Try it: ratio 1:2. Where is R now?"), as in `360x640-or-iiib/23_end.png`.

Verdict: PASS
