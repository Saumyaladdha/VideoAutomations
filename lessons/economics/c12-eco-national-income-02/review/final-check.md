# Final check: c12-eco-national-income-02 (4 marks, two firms, equal GVA)

Checked: `lesson.json` of 21 Dec 2026, 19:32; `index.html` 19:32 (built after the shared player change of 19:22, so the end board glides back to the model answer); screenshots 19:33 to 19:35 (they match this `lesson.json`); `script.md` 19:37. Rules version 2. The checker neither wrote nor reviewed this lesson.

**Earlier review (`ask-review-1.md`).** Fix 1 applied, with a good reason for the shorter copy lines: the "Row (ii)/(iv)" lines and "Table me do purchase rows hain" are gone; Kunal's copy is in the book's term ("Intermediate consumption = ₹ 200 crore"); the longer wording did not fit the copy block at 360 and 390, so the prompt names firm Y ("Mark each line of Kunal's Step 1 (GVA of firm Y)"). The line-2 nudge is the reviewer's. Fix 2 applied: s06 stops at "…par poora desh me nahi bika" and asks; no "From the table" line. Fix 3 applied: red note "A firm's purchases from other firms are its intermediate consumption", the remember point and the end line use the term. Fix 4 applied. Fix 5 applied: "Answer: Domestic sales of X = ₹ 600 crore, of Y = ₹ 700 crore." is written and, with `answer: true`, is in the end card's model answer. The hook no longer names the slip.

## The asks

| Scene | Kind | On the board and said before it | Verdict | Why |
|---|---|---|---|---|
| s02 | examine, 3 lines of Kunal's Step 1 | Question card (the table is behind "Full question", one tap). Kunal's copy: "GVA = Output − Intermediate consumption" / "Intermediate consumption = ₹ 200 crore" / "GVA = 700 − 200 = ₹ 500 crore". Hook: "Kunal lost marks in Step 1." Sir: "Be the examiner: is each line right or wrong?" | **pass, but the line-1 nudge fails** | Judging line 2 needs the chapter: intermediate consumption is the firm's own purchases (Y bought ₹ 150 crore), not its sales to X; someone who never studied cannot tell row (ii) from row (iv). Line 3 follows. **But the nudge for a student who crosses line 1 hands over that line's verdict**: "Formula sahi hai: GVA equal Value of Output minus Intermediate consumption, phir socho." Fix 2. |
| s05 | mcq (4) | Heading "Step 2: Output of firm X" and the line "GVA of X = GVA of Y = ₹ 550 crore (given equal)." directly above the card; Sir: "The question says the GVA is equal, so X's GVA is also 550 crore. So how do we get the Output of X?" Above (scrolled off): Given, both formulas, the firms figure, the red note, Step 1 | **fail** | Sir says and writes the set-up of the step, the equal-GVA bridge that makes this question hard, before the ask. Then "Same as Y's output: ₹ 700 crore" is an option nobody would choose: the line just above the card says what is equal, and its own nudge points to that line ("Look at the first line of Step 2"). Left is the GVA formula turned round with X's own purchase, which the red note and the Step 1 line show. Fix 1. |
| s06 | tiles 700 / 650 / 600 / 750 | Heading "Step 3: Domestic sales", the bar "Firm X · Output: 750"; Sir: "X's output is 750 crore, but not all of it was sold at home. So what are X's domestic sales?" Formula 2 and the Given are above, scrolled off | pass | The student writes the next line of the method: which items come off the output and with which sign. Every wrong tile is a real mistake, computed: 750 − 100 + 50 = 700 (stock added), 750 − 100 = 650 (stock forgotten), 750 (nothing taken off). The X formula and the split bar appear only after the right answer. |
| s07 | mcq (4) | Split bar of X (600 / 100 / 50), the bar "Firm Y · Output: 700", the X formula; Sir: "the question asks for both the firms. So what will Y's domestic sales be?" | pass | Needs two things from the chapter and the exam: an item the table does not give is nil, and Y's sales to firm X are still domestic sales. A person who never studied is torn between ₹ 700 crore and "Cannot be found"; ₹ 500 crore (700 − 200) is the real slip. "Firm Y has no exports and no change in stock…" is written only after the answer. |

Numbers recomputed in Python: GVA of Y = 700 − 150 = 550; GVA of X = 550; Output of X = 550 + 200 = 750 (check 750 − 200 = 550); domestic sales of X = 750 − 100 − 50 = 600; of Y = 700. Wrong options: 550 − 200 = 350; 550 + 150 = 700; 750 − 100 + 50 = 700; 750 − 100 = 650; 750; Y's GVA 550; 700 − 200 = 500; Kunal 700 − 200 = 500. Split figure to scale (360 units for 750): 288 / 48 / 24, and 336 for 700: correct. Figure of the firms: Y → X ₹ 200 cr (X's purchase), X → Y ₹ 150 cr (Y's purchase), exports ₹ 100 cr, stock + ₹ 50 cr, Y's output ₹ 700 cr: all match the table. The four marked lines and the formulas equal the teachers' answer. Praise lines 10 to 13 words; nudges 13 to 16 words, all ending "phir socho"; no Devanagari on screen.

## The screens

Looked at: sheets 0–2 of `360x640-wrong`, sheets 0–1 of `1280x720`; singly `360x640-wrong/03_ask-s02.png`, `14_ask-s05.png`, `27_4-1-ask.png`, `32_after-s07.png`, `33_4-1-end.png`, `34_end.png`, and `1280x720/03_ask-s02.png`, `21_4-1-end.png`, `22_end.png`.

- Every ask card shows all its options or all three marking rows with tick and cross; the card says what to tap. Only the buttons look tappable.
- End (`360x640-wrong/34_end.png`, `1280x720/22_end.png`): the end board starts at the top: "Two firms: X ₹ 600 crore, Y ₹ 700 crore", the model answer with the four marked lines, the answer line for both firms and "Marks: 4 of 4", then the two remember points. Nothing cut at the right edge. Complete for the four marks.
- Passing frames only, not counted: `33_4-1-end.png` and `1280x720/21_4-1-end.png` catch the board while it moves to the end board (a tail "= ₹ 700 crore." under the pinned figure, the title half written); `32_after-s07.png` shows the top of "Firm Y has no exports…" just under the pinned figure as the board glides; `19_4-0-s06.png` has the "Earlier boards · 4" pill on the line "GVA of X = GVA of Y…" as the Step 3 heading comes in. The next screenshot of each is clean; the pill is the shared player's (`pipeline/KNOWN-ISSUES.md`).
- Figures clean (two firm boxes with flows, bars drawn to scale); no clip-art, no draft tag.

## The numbers

- `validate.py c12-eco-national-income-02`: PASS, 0 errors, 1 warning (no picture in the opening). Voice on the main path 92 s of 210 s; 4 asks (3 or 4 allowed); 2 choose-one (2 allowed); first ask at 13 s; longest talk 42 s.
- `test/*/report.json` (360x640-wrong, 390x844, 1280x720): finished; errors, overflow, hidden, sizeChanges, figure all empty; tapWarnings and figcut empty.

## Fixes

1. **s05: ask before the equal-GVA step is said or written.**
   - say 0 becomes: hi "Ab firm X: uska output table me diya hi nahi hai." / dev "अब फ़र्म एक्स: उसका आउटपुट टेबल में दिया ही नहीं है।" / en "Now firm X: its output is not given in the table at all." say 1 ("To Output of X kaise milega?") stays.
   - Board: move the item `{"type": "write", "text": "GVA of X = GVA of Y = ₹ 550 crore (given equal).", "wrap": true}` from `"at": 0.4` to `"at": "ans"`, and put it in the array just before the "Intermediate consumption of X = purchases from Y = ₹ 200 crore" item (also `"ans"`), so the working after the answer reads: GVA of X = 550 (given equal); IC of X = 200; Output of X = GVA + IC; Output of X = 550 + 200 = ₹ 750 crore ✓ 1.
   - Nudge of option C ("Same as Y's output: ₹ 700 crore"), which now points to a line that is not on the board: hi "Question dobara padho: equal kya diya hai, output ya GVA, phir socho." / dev "क्वेश्चन दोबारा पढ़ो: इक्वल क्या दिया है, आउटपुट या जी वी ए, फिर सोचो।" / en "Read the question again: what is given equal, output or GVA; think again." (12 words.)
   - Prompt, the four options, the praise, the other nudges and the hint stay. Now the student does the whole Step 2 line (X's GVA from "equal GVA", the formula turned round, X's own purchase), and "Same as Y's output" is the real slip of a student who reads "equal" as equal output.
   - Record again: `s05` and `s05_w2`.
2. **s02, the nudge for a student who crosses line 1 (`lines[0].say`, clip `s02_w0`).** Point, do not answer: hi "Line one me sirf formula hai; NCERT ka GVA formula yaad karo, phir socho." / dev "लाइन वन में सिर्फ़ फ़ॉर्मूला है; एन सी ई आर टी का जी वी ए फ़ॉर्मूला याद करो, फिर सोचो।" / en "Line one holds only the formula; recall the NCERT formula for GVA and think again." (14 words.) Record again: `s02_w0`.
3. After 1 and 2: `validate.py` (0 errors; C7 still clean, since the new say 0 has no number), `compare.py`, voice for the three changed clips only (`python3 pipeline/steps/step06_voice/voice.py c12-eco-national-income-02 --only s05,s05_w2,s02_w0 --verify`; their text changed, so they are recorded without `--force`), build, the three screen tests (check `14_ask-s05.png`: only the Step 2 heading above the card), and export `script.md` again.

Polish, not blocking: the end card's model answer holds the four marked lines and the answer but not the two formulas or the two "Intermediate consumption of … = purchases from …" lines of the teachers' answer (the Economics teacher liked the formula written before the numbers). If they are wanted there, mark those board lines `"answer": true` and check at 360x640 that the end board still starts at the model answer's top.

Verdict: FIX

## Re-check after the fixes

Checked on 22 Dec 2026 by a fresh checker (did not write, review or fix this lesson): `lesson.json` of 21 Dec 19:50; voice and speech check 20:28 (29 of 29 clips, 0 wrong, 0 without a current recording); `index.html` 20:28; screenshots 390x844 22 Dec 11:05, 360x640-wrong 11:05 and 1280x720 11:06 (all after the build, so they show this `lesson.json`; the 360x640 run the writer could not finish has now finished); `script.md` 21 Dec 22:44. The writer's account (`writer-notes.md`, "final-check fixes") was checked against the files, not taken on trust.

**The three fixes**

1. Applied. s05 say 0 is now "Ab firm X: uska output table me diya hi nahi hai." / "Now firm X: its output is not given in the table at all." The line "GVA of X = GVA of Y = ₹ 550 crore (given equal)." is at `"ans"`, just before "Intermediate consumption of X = purchases from Y = ₹ 200 crore". The option C nudge is "Question dobara padho: equal kya diya hai, output ya GVA, phir socho." (12 words). On screen (`360x640-wrong/14_ask-s05.png`) only "4 Across to firm X" and "Step 2: Output of firm X" are above the card. After the answer (`18_after-s05.png`, `19_3-0-ask.png`) the working reads: GVA of X (given equal), Intermediate consumption of X, the formula, then 550 + 200 = ₹ 750 crore ✓ 1. Clips `s05` and `s05_w2` were recorded again.
2. Applied. The `s02` line-1 nudge is "Line one me sirf formula hai; NCERT ka GVA formula yaad karo, phir socho." (14 words). It points the student to the formula and no longer says the line is right. Clip `s02_w0` was recorded again.
3. Done. `validate.py c12-eco-national-income-02`, run now: PASS, 0 errors, 1 warning (no picture in the opening, as before), pattern T A:examine T T A:mcq A:tiles A:mcq, about 3.2 min of speech. `compare`: 0 errors, 0 warnings. `test/*/report.json` at all three sizes: finished; errors, overflow, hidden, sizeChanges, figure, tapWarnings and figcut all empty. `script.md` carries the three new lines.

The writer also applied the first check's polish: `"answer": true` on six more lines (the two formulas in s03, "Intermediate consumption of Y = …" in s04, "GVA of X = GVA of Y …" and "Intermediate consumption of X = …" in s05, "Firm Y has no exports …" in s07). That polish asked for one check: that at 360x640 the end board still starts at the model answer's top. It does not; see the screen fault below.

**The asks, judged again**

| Scene | Kind | On the board and said before it | Verdict | Why |
|---|---|---|---|---|
| s02 | examine, Kunal's 3 lines | The question card (its table one tap away behind "Full question"). Kunal's copy: "GVA = Output − Intermediate consumption" / "Intermediate consumption = ₹ 200 crore" / "GVA = 700 − 200 = ₹ 500 crore". Hook: "Kunal lost marks in Step 1." Sir: "Be the examiner: is each of Kunal's lines right or wrong?" | pass | Line 2 needs the chapter: Y's intermediate consumption is its own purchases (row iv, 150), not its sales to X (row ii, 200). Line 3 follows from it. The key is ✓ ✗ ✗. Every nudge now points without answering: line 1 to the NCERT formula, line 2 to "a firm's own purchases", line 3 to "check line two first". Praise is 13 words. |
| s05 | mcq (4) | In view: only the section heading and "Step 2: Output of firm X". Above, scrolled off: Given (with "GVA of X = GVA of Y"), both formulas, the firms figure, the red note, "Intermediate consumption of Y = purchases from X = ₹ 150 crore", "GVA of Y = 700 − 150 = ₹ 550 crore ✓ 1". Sir: "Now firm X: its output is not given in the table at all. So how do we get the Output of X?" | pass | The student now does the whole Step 2 line. They read "equal" as equal GVA, not equal output (C, a real misreading). They turn the GVA formula round (A, 550 − 200 = 350, is the sign slip). They take X's own purchase, 200, not Y's 150 (D, the question's own trap). The key is B, ₹ 750 crore, as in the teachers' answer. Three options start with "550", which shows X's GVA, but the equality is stated in the question itself; the chapter steps are still the student's. Nudges are 12 to 14 words and end "phir socho". |
| s06 | tiles 700 / 650 / 600 / 750 | Heading "Step 3: Domestic sales" and the bar "Firm X · Output: 750". Sir: "X's output is 750 crore, but not all of it was sold at home. So what are X's domestic sales?" | pass | The student takes the Value of Output formula the other way round and chooses which items come off and with which sign. Each wrong tile is a computed real slip: 750 − 100 + 50 = 700 (stock added), 750 − 100 = 650 (stock forgotten), 750 (nothing taken off). The formula line and the split bar come only after the right answer. |
| s07 | mcq (4) | The split bar of X (600 / 100 / 50), the bar "Firm Y · Output: 700", and the X formula line. Sir: "…the question asks for both the firms. So what will Y's domestic sales be?" | pass | Two things are needed: an item the table does not give is nil, and Y's sales to firm X are still domestic sales. ₹ 500 crore (700 − 200) and "Cannot be found" are real slips, and ₹ 550 crore (Y's GVA) is a mix-up. The reason line "Firm Y has no exports…" is written only after the answer. |

Numbers recomputed in Python: GVA of Y = 700 − 150 = 550. GVA of X = 550. Output of X = 550 + 200 = 750 (check: 750 − 200 = 550). Domestic sales of X = 750 − 100 − 50 = 600 (check: 600 + 100 + 50 = 750). Domestic sales of Y = 700. Wrong options: 550 − 200 = 350; 550 + 150 = 700; 750 − 100 + 50 = 700; 750 − 100 = 650; 700 − 200 = 500; Kunal's 700 − 200 = 500. The split figure is to scale: 360 units for 750 gives 288 / 48 / 24, and 700 gives 336. All four marked lines and both formulas equal the teachers' answer in `question.json`. Praise lines are 11 to 13 words and nudges 12 to 16 words (Hinglish), all ending "phir socho". No Devanagari on screen, no draft tag.

**Screens looked at.** Sheets 0–2 of 360x640-wrong and 0–1 of 1280x720. Singly: `360x640-wrong/14_ask-s05.png`, `33_4-1-end.png`, `34_end.png`, `1280x720/22_end.png` and `390x844/22_end.png`. Every ask card shows all its options, or all three marking rows with ✓ and ✗, and says what to tap. Only the buttons look tappable. The firms and split figures are clean, with colours by firm and item.

**Screen fault**

- **End screen: the model answer no longer fits, and its top is out of view** (`360x640-wrong/34_end.png`, `1280x720/22_end.png`, `390x844/22_end.png`). With the six extra answer lines the block is 11 lines long, about 20 wrapped lines at 360x640. That is about 420 px of the roughly 325 px of board above the end card.
  - **At 360x640 and 1280x720:** the end title "Two firms: X ₹ 600 crore, Y ₹ 700 crore", the "Model answer" label, both formulas, "Intermediate consumption of Y …" and the first mark "GVA of Y = 700 − 150 = ₹ 550 crore ✓ 1" are all above the top edge. The first visible line, "GVA of X = GVA of Y = ₹ 550 crore (given …", is cut through by the edge. A teacher sees "Marks: 4 of 4" with only three ✓ 1 on screen.
  - **At 390x844:** the title and the "Model answer" label are above the edge.
  - **Before the polish** the first final check saw the whole end board, from the title to the remember points, in view at these sizes.
  - **The shared player is involved:** `ansTop` (KNOWN-ISSUES, "End board and the model answer") should glide the answer's top back into view. These shots are taken 3.5 s into the end, and other long-answer lessons built after the 19:44 runtime change show the same state (`c12-eco-national-income-03/test/360x640-wrong/40_end.png`, `c12-pol-bipolarity-02/test/360x640-wrong/20_end.png`).
  - **Why it still counts here:** even after that glide, a block this tall cannot be seen whole at 360x640 or 1280x720. Either its top or its last lines (the fourth ✓ 1, the Answer line, "Marks: 4 of 4") are under the end card. The lesson can avoid this, and the first check made the polish conditional on exactly this.
- Shared, not counted: the "45 XP in this question" chip is half under the end card at all three sizes (KNOWN-ISSUES). Passing frames while the board glides: `33_4-1-end.png` (the pill over the split figure's "sold at home: 600" as the figure leaves the view and the end title is half written), `19_3-0-ask.png` and `32_after-s07.png`.

**Fixes**

1. **Make the end card's model answer fit.** In `lesson.json` remove `"answer": true` from these five board items and change nothing else:
   - s03 `"GVA = Value of Output − Intermediate Consumption"`
   - s03 `"Value of Output = Domestic Sales + Exports + Change in Stock"`
   - s04 `"Intermediate consumption of Y = purchases from X = ₹ 150 crore"`
   - s05 `"GVA of X = GVA of Y = ₹ 550 crore (given equal)."`
   - s05 `"Intermediate consumption of X = purchases from Y = ₹ 200 crore"`

   Keep `"answer": true` on s07 "Firm Y has no exports and no change in stock, so all its output is sold at home." (the reason behind the fourth mark) and on the "Answer: Domestic sales of X = ₹ 600 crore, of Y = ₹ 700 crore." line. The model answer then reads:
   - GVA of Y = 700 − 150 = ₹ 550 crore ✓ 1
   - Output of X = 550 + 200 = ₹ 750 crore ✓ 1
   - Domestic sales of X = 750 − 100 − 50 = ₹ 600 crore ✓ 1
   - Firm Y has no exports … sold at home.
   - Domestic sales of Y = Output of Y = ₹ 700 crore ✓ 1
   - Answer: …
   - Marks: 4 of 4

   This is the block the first check saw fit, plus the line for Y. The formulas stay on the board in s03, written before the numbers as the teacher wants. No spoken words change, so no voice is needed.
2. **Check the end screens.** After fix 1 run `validate.py`, `compare.py`, `build.py` and the three screen tests (360x640 `--wrong`, 390x844, 1280x720), then export `script.md`. In the end screenshots (`*_end.png`) at 360x640 and 1280x720, everything must be in view above the end card: the title "Two firms: X ₹ 600 crore, Y ₹ 700 crore", the "Model answer" label, all four "✓ 1" lines, the Answer line and "Marks: 4 of 4". No line may be cut at the top edge. If anything is still above the edge at 360x640, also remove `"answer": true` from "Firm Y has no exports …" (that is exactly the state the first check saw fit), and rebuild and test again.

Verdict: FIX

## Re-check after the fixes

Checked on 22 Dec 2026 by a fresh checker (did not write, review or fix this lesson): `lesson.json` and `index.html` of 22 Dec 11:17; screenshots 390x844 11:18, 360x640-wrong 11:18–11:19, 1280x720 11:19–11:20 (all after the build, so they show this `lesson.json`). The end is judged from the new `*_end-answer.png` shots (about 5 s after the end card, after the board glides back to the model answer). The coordinator's account (`writer-notes.md`, "22 December 2026, coordinator") was checked against the files, not taken on trust.

**The fix**

1. Applied, and nothing else changed. In `lesson.json` only three items carry `"answer": true`: s07 "Firm Y has no exports and no change in stock, so all its output is sold at home.", s07 "Answer: Domestic sales of X = ₹ 600 crore, of Y = ₹ 700 crore." and `end`. The five lines named (the two s03 formulas, "Intermediate consumption of Y = purchases from X = ₹ 150 crore", "GVA of X = GVA of Y = ₹ 550 crore (given equal).", "Intermediate consumption of X = purchases from Y = ₹ 200 crore") are still on the board at the same times, without the flag. To check that nothing else moved, `script.md` was exported again from today's `lesson.json` into the scratchpad. It is byte-identical to the `script.md` of 21 Dec 22:44, so every spoken line, board line, time, prompt, option, praise, nudge and hint is the same. All 29 voice clips' hashes match the current words (0 stale), so no voice was needed.
2. Done. `validate.py c12-eco-national-income-02`, run now: PASS, 0 errors, 1 warning (no picture in the opening, as before), pattern T A:examine T T A:mcq A:tiles A:mcq, about 3.2 min of speech, 29 clips. `test/*/report.json` at 360x640-wrong (57 s, 8 taps with wrong first), 390x844 and 1280x720: finished, and errors, overflow, hidden, sizeChanges, figure, tapWarnings and figcut are all empty.

**The end model answer** (`360x640-wrong/35_end-answer.png`, `390x844/23_end-answer.png`, `1280x720/23_end-answer.png`; also `34_end.png`, `22_end.png`)

- At all three sizes the whole block is in view above the end card: the "Model answer" label; "GVA of Y = 700 − 150 = ₹ 550 crore ✓ 1"; "Output of X = 550 + 200 = ₹ 750 crore ✓ 1"; "Domestic sales of X = 750 − 100 − 50 = ₹ 600 crore ✓ 1"; "Firm Y has no exports and no change in stock, so all its output is sold at home."; "Domestic sales of Y = Output of Y = ₹ 700 crore ✓ 1"; "Answer: Domestic sales of X = ₹ 600 crore, of Y = ₹ 700 crore."; "Marks: 4 of 4". Both remember points sit under it, fully visible. No line is cut at the right edge; wrapped lines break between words and keep "₹ 600 crore" together. At 360x640 and 1280x720 the end title is in view in `*_end.png`; in `*_end-answer.png` it has glided above the block, as the player intends. At 390x844 it stays in view.
- **Complete for the marks.** Each of the teachers' four marked lines is there with its figures, and so is the reason line behind the fourth mark. The answer line names both firms with ₹ crore. A student who copies the block gets 4 of 4. The teachers' working lines (the two formulas, both "Intermediate consumption of … = purchases from …" lines, "GVA of X = GVA of Y (given equal)", and the formula words "= GVA + Intermediate consumption =" and "= Output − Exports − Change in stock =") are each written on the board before their numbers, in s03 to s06. That is the Economics teacher's "formula before the numbers". The end card is the short copy of the result lines. Putting those lines back in the card makes it too tall to fit (the first re-check's fault), so I do not ask for them.

**The asks, judged again.** No text changed since the first re-check (identical script, identical clip hashes), so its table stands. s02 examine: pass. Line 2 needs "intermediate consumption = the firm's own purchases" (150, not 200), and every nudge points without answering. s05 mcq: pass. Only "4 Across to firm X" and "Step 2: Output of firm X" are above the card (`360x640-wrong/14_ask-s05.png`, `16_3-0-ask.png`). The student reads "equal GVA" and turns the formula round with X's own purchase; A (350), C (equal output, 700) and D (Y's 150, 700) are real slips. s06 tiles: pass, with 700, 650 and 750 the computed slips. s07 mcq: pass. The reason line comes only after the answer. Numbers recomputed in Python: 700 − 150 = 550; 550 + 200 = 750 (750 − 200 = 550); 750 − 100 − 50 = 600 (600 + 100 + 50 = 750); Y = 700. Wrong options: 350, 700, 700, 650, 750, 550, 500. Split bars to scale: 288 / 48 / 24 and 336. Praise is 11 to 13 words and nudges 12 to 16 words, all ending "phir socho". No Devanagari and no draft tag on screen.

**Screens looked at.** Sheets 0–2 of 360x640-wrong and 0–1 of 1280x720. Singly: the three `*_end-answer.png`, `360x640-wrong/34_end.png` and `1280x720/22_end.png`. Every ask card shows all its options, or all three marking rows with ✓ and ✗, and says what to tap. Only buttons look tappable. The figures are clean. No screen fault in the lesson.

**Shared player, not counted (for `pipeline/KNOWN-ISSUES.md`):**
- `1280x720/23_end-answer.png`: after `ansTop` glides the block to 8 px below the top, the bottom few pixels of the end title's blue letters peek out at the top edge. It is the player's fixed margin, not lesson content. The full title is in `22_end.png`, and its words are in the Answer line.
- The "XP in this question" chip is half under the end card in `*_end.png` (already listed); it is fully visible in `*_end-answer.png`.

Verdict: PASS
