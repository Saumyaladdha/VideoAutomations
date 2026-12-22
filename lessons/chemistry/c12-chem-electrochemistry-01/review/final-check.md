# Final check · c12-chem-electrochemistry-01

Class 12 Chemistry · Electrochemistry · 4 marks · case on the Zn–Cu (Daniell) cell, parts (a) 1, (b) 1, (c) 2 with an OR · bank id chem-ch02-q016 · CBSE 2024 Set 56/4/1 Q.30.
Checked: `lesson.json` saved 17:46 on 21 Dec 2026, `index.html` 17:47, screenshots 17:49 to 17:53 (rules version 2). Independent check; nothing was edited except this file.

**Result: 4 asks, all pass. 2 screen faults need a fix (one in the lesson, one in the shared player's card label). The chemistry and every number are right.**

## A. Every ask

| Scene | Kind | On the board and said before the ask opens | Verdict | Why |
|---|---|---|---|---|
| s02 | tiles: Zn (+), Cu (−), Zn (−), Cu (+) | The cell (rods, solutions, wire, voltmeter "V", salt bridge) and the two E° values under the half-cells. Sir: "the reduction potentials of both are in the data; which rod is the anode, and its sign?" No anode or cathode label, no electron arrow yet. | pass | Needs "lower reduction potential → oxidised → anode; the anode of a galvanic cell is negative". Nothing on screen says it; one chance in four by luck. Zn (+) and Cu (−) are the real slips. It is the first step of (c) and the lesson's opening decision (17 s). Answer Zn (−) is right. |
| s03 | pick, 3 marked spots: zinc sulphate solution, copper sulphate solution, the salt bridge | The same cell with "anode (−)", "cathode (+)" and the electron arrows from s02; the question card of (a). Sir: "the bridge holds a salt solution, its anions and cations can move; the cell is running: where will the anions go?" The ion marks and "Zn²⁺ builds up" appear only after the answer. | pass | Common sense ("negative ions go to the + side") gives the wrong beaker, so the chapter is needed: Zn²⁺ builds up at the anode. The third spot the first review asked for is there. Leads straight to the 1-mark line of (a). |
| s05 | cell grid 3 × 2: rows E_ext <, =, > E_cell; columns Zn dissolves, Cu dissolves | The cell with the source "− source : E_ext +" in place of the voltmeter; the question card of (b). Sir: "connect an external source that opposes the cell; when will the cell run backwards, and which rod will dissolve then?" The reversed arrows, "Zn deposits", "Cu dissolves" and the status line appear only after the answer. | pass | The row is the 1-mark line of (b) and holds the "=" trap; the column needs "in reverse, copper is oxidised", which common sense does not give. Six boxes, one right (row 3, column 2). Each of the five wrong boxes has its own true nudge. The hint does not hand over the answer. The card's small label is a screen fault: see fix 2. |
| s07 | mcq: −0.42 V stored / +1.10 V stored / +1.10 V cannot be stored / +0.42 V cannot be stored | The zinc pot with "zinc pot, Zn(s)" and "CuSO₄ solution, Cu²⁺(aq)"; the red note "OR in (c) : write only one. Here : zinc pot"; the formula E°cell = E°cathode − E°anode. No substitution, no value, no verdict anywhere before the ask (the title, hook and intro only ask the question). | pass | Sir writes only the formula; the student decides cathode and anode, keeps the sign and reads the result. All three wrong options are computed slips. The option "+1.10 V : it cannot be stored" is the answer of record. The data the student needs is off the screen on the small phone: see fix 1. |

Wording: every praise is a word and the reason, 11 to 14 words; every nudge is 14 to 16 words and ends "phir socho"; no sentence of Sir is over 16 words. The prompts can be understood without the voice. Sir's Hinglish uses the book's terms (reduction potential, oxidise, anode, spontaneous). On screen everything is English; no Devanagari outside the hidden `dev` fields.

Chemistry rules: no confidence step (`"bet"` is not in `lesson.json`, no Sure / Think so screen in any screenshot), no estimate or guessing ask. Four asks, one choose-one in four.

### The first review's fixes (`review/ask-review-1.md`)

1. s05 failed the outsider test → **applied**, as a 3 × 2 grid and not the four tiles. Judged below: accepted.
2. End card to give the answer → **applied** without the working. Accepted, polish noted.
3. Say which alternative of (c) is answered → **applied** (Sir's first line of s07 and the red note).
4. A third spot in s03 → **applied**.

### The writer's declared deviations, judged

- **s05 as a grid.** Accepted. The content is what the review asked for (when it reverses and which rod dissolves), with six boxes and not four, so luck is 1 in 6. What to tap is clear from the prompt ("Tap one box"), the six dashed boxes and the heads. The player's own small label under the prompt is not clear: fix 2.
- **End card without the calculation.** Accepted. The value is right (−0.76 − 0.34 = −1.10 V) and Sir speaks no calculation there, so R9 is not broken. Polish below.
- **The OR of (c) shown but not solved.** Accepted for this lesson. The paper lets the student write one alternative, the lesson says so on the board in red and in Sir's words, and the 4 marks are complete (1 + 1 + 2). The bank's answer for the OR (5 F, 2 F) is correct but appears nowhere in the lesson: worth a line on the end card once the validator counts an OR pair once (the plan records why it could not be added now).
- **Upper-case section headings "(A) THE SALT BRIDGE".** This is the shared player's heading style in every lesson, not this lesson's fault. The parts read "(a)", "(b)" in the question card and in the copy. No action here.
- **"ZnSO 4" on the pick card.** Gone: the pick options are now in words ("zinc sulphate solution"). I found no formula typeset wrongly on any screenshot: ZnSO₄, CuSO₄, Zn²⁺, Cu²⁺, e⁻, E°cell, E_ext, E_cell, E°(Zn²⁺/Zn), the question's E° data line and Cu²⁺(aq) all have their subscripts and charges. The OR lines (MnO₄⁻, Mn²⁺, H₂O, O₂) are not in any screenshot; put through the player's own typesetting function they come out right.

## The chemistry and the numbers (recomputed in Python, checked against NCERT Unit 2)

- E°cell = E°cathode − E°anode = 0.34 − (−0.76) = **+1.10 V**. NCERT: "E°cell = E°R − E°L = 0.34 V − (−0.76) V = 1.10 V".
- Wrong options: 0.34 − 0.76 = **−0.42 V** (sign dropped); its size **0.42 V**; +1.10 V read as "can be stored". All real.
- End card: ZnSO₄ in a copper pot, Cu + Zn²⁺ → Cu²⁺ + Zn, E°cell = −0.76 − 0.34 = **−1.10 V**, not spontaneous, can be stored. Right.
- OR (not taught): MnO₄⁻ → Mn²⁺ is +7 → +2, 5 F; 2H₂O → O₂ + 4H⁺ + 4e⁻, 2 F per mole of H₂O. The bank's answer is right.
- Zinc has the lower reduction potential, is oxidised, is the anode and the negative terminal; electrons flow Zn → Cu. NCERT: "the half-cell in which oxidation takes place is called anode and it has a negative potential ... electrons flow from negative electrode to positive electrode".
- Salt bridge: anions move to the zinc half-cell (Zn²⁺ builds up), cations to the copper half-cell (Cu²⁺ used up). Right. The copy line "allows the flow of ions ... maintains their electrical neutrality" is the bank's line.
- Opposing potential. NCERT: the reaction continues "till the opposing voltage reaches the value 1.1 V when the reaction stops altogether and no current flows", and "any further increase in the external potential again starts the reaction but in the opposite direction. It now functions as an electrolytic cell". With E_ext > E_cell (Fig. 2.2 c) electrons flow from Cu to Zn, zinc is deposited at the zinc electrode and **copper dissolves** at the copper electrode. The grid's answer, the status line, the labels "Zn deposits" and "Cu dissolves", and the red note "E_ext = E_cell : the reaction only stops" all agree. The source in the figure has its − end on the zinc side, which is the opposing connection.
- Zinc pot: Zn(s) + Cu²⁺(aq) → Zn²⁺(aq) + Cu(s) is balanced in atoms and charge; "E°cell is positive, so the reaction is spontaneous and CuSO₄ cannot be stored in a zinc pot" is the bank's line (NCERT Intext 2.2).
- Marks: (a) 1, (b) 1, (c) 1 + 1 = 4. The end card shows the model answer with "Marks: 4 of 4".

## B. Screen faults

1. **`test/360x640-wrong/28_ask-s07.png`, `31_ask-s07.png` and `test/1280x720/19_ask-s07.png`: the E° data is not on the screen at the ask that needs it.** Sir has just underlined the two values and said "put in the values of the data yourself". When the card settles, the board slides the question card under the pinned pot figure, and the pot figure itself carries no values. On the 360 × 640 phone the student sees the pot, the red OR note, the formula and four options, but not 0.34 V or −0.76 V. In the 1280 × 720 frame only a cut strip of that line (half letters and the blue underlines) shows under the figure. At 390 × 844 the line is visible (`test/390x844/19_ask-s07.png`). The line being used is covered at the moment it is used. Fix 1.
2. **`test/360x640-wrong/18_ask-s05.png`, `test/390x844/12_ask-s05.png`, `test/1280x720/12_ask-s05.png`: the small label on the grid card reads "Tap the empty cell where it goes".** Nothing is being placed, so "it" points at nothing; all six boxes are empty; and in this lesson "cell" on the line above means the galvanic cell ("the cell runs backwards"). The card also does not say how many boxes there are (R4). The label is fixed text in the shared player (`pipeline/player/asks.js`, line 263). The boxes themselves, the row heads and the column heads are clear and readable. Fix 2.

Known shared-player items seen here (already in `pipeline/KNOWN-ISSUES.md`, no action in this lesson):

- The "Earlier boards" pill sits over the section heading while the board glides: `test/360x640-wrong/08_1-0-s03.png`, `24_2-1-s06.png`, `test/1280x720/05_1-0-s03.png`.
- The XP pill is half under the end card: `test/360x640-wrong/35_end.png`, `test/1280x720/23_end.png`.

Small and not misleading (no action needed): in `test/360x640-wrong/10_ask-s03.png` the ring of the salt-bridge tap spot touches the bottom of the voltmeter circle; the dot is clearly on the bridge and nothing is hidden.

Everything else is clean at the three sizes: nothing cut or overflowing once a card has settled, all tiles, all six boxes and all four options fully visible, tap spots 102 × 56, 102 × 56 and 48 × 48 px with markers and the card naming the three choices, the figures are plain textbook apparatus with colours that carry meaning (zinc blue, copper orange, electrons red, bridge purple, source green), the answer never shows before its ask, each part ends with its line and marks, the end shows the model answer, no draft tag, no Devanagari.

## C. The numbers

- `python3 pipeline/steps/step05_validate/validate.py c12-chem-electrochemistry-01`: **PASS, 0 errors, 0 warnings** · pattern T A:tiles A:pick T A:cell T A:mcq T · 31 voice clips. Voice 117 s of 210 s allowed, first ask at 17 s, longest talk 35 s, 4 asks (3 or 4 allowed), 1 choose-one.
- `test/360x640-wrong/report.json`: finished, errors 0, overflow 0, hidden 0, sizeChanges 0, figure 0, tapWarnings 0, 36 screens. A wrong tap first and then the right one in all four asks.
- `test/390x844/report.json`: finished, all lists empty, 24 screens.
- `test/1280x720/report.json`: finished, all lists empty, 24 screens.
- Speech check: 0 wrong, 0 cut, 31 of 31 clips recorded.
- I did not run the screen tests or the voice step.

## Fixes

1. **[lesson] s07: put the two E° values on the pot figure, so they are on screen at the ask on every phone.** No words of Sir change, so no voice is recorded again.
   - In `fig_cell.py`, `fig_pot()`: add a part `e0`, hidden at the start, with the same two labels and classes as part `e0` of the cell figure: `text(104, 148, chem(E_ZN), 'lb sm t1')` and `text(296, 148, chem(E_CU), 'lb sm t2')`. They read "E°(Zn²⁺/Zn) = −0.76 V" in blue under the left of the pot and "E°(Cu²⁺/Cu) = +0.34 V" in orange under the right.
   - That is the space where "Zn dissolves" and "Cu deposits" (part `attack`) appear later, so one must leave as the other comes. In s08 replace `{"at": 1.2, "type": "show", "ids": ["attack"]}` with `{"at": 1.2, "type": "swap", "hide": ["e0"], "show": ["attack"]}`. By then both values are written in the E°cell line on the board.
   - In s07 add `{"at": 3.2, "type": "show", "ids": ["e0"]}` (the moment Sir says "put in the values of the data yourself", beside the two underlines already there).
   - Rebuild and run the three screen tests. Check on `360x640-wrong/…ask-s07.png` and `1280x720/…ask-s07.png` that both values can be read while the four options are open, and on the s08 screens that the values are gone before "Zn dissolves" and "Cu deposits" appear.
2. **[player, then lesson] s05: the grid card must say what to tap in words that fit this question.**
   - `pipeline/player/asks.js`, line 263: let the lesson give the label: `label: done ? "" : (A.label || "Tap the empty cell where it goes")`. Add `label`? to the `cell` row of `pipeline/rules/schema.md`. Other lessons keep today's text. Run `pipeline/tests/all-asks` at the three sizes after the change.
   - In this lesson's s05 ask add `"label": "Tap one of the 6 boxes"` and change the prompt to `"When does the cell run backwards, and which rod then dissolves?"` (the prompt is not spoken, so no voice changes).
   - If the shared player is not to be changed now: leave the prompt exactly as it is ("Tap one box: …", which already says what to do) and add the label to `pipeline/KNOWN-ISSUES.md` under [player].

Polish (does not mislead; apply with the fixes if convenient):

- End card: show the working once, on two lines if needed: "ZnSO₄ in a Cu pot : E°cell = −0.76 V − (+0.34 V) = −1.10 V : can be stored".
- The (b) point ends "E_ext > E_cell." and the full stop after the subscript looks like a stray mark in the handwriting font (`test/360x640-wrong/24_2-1-s06.png`, `test/1280x720/15_2-1-s06.png`): drop the final full stop.
- When the validator counts an OR pair once, add one line for the other alternative on the end card: "OR (c) : (i) 5 F (ii) 2 F".

Verdict: FIX

## Re-check after the fixes (21 December 2026, by the coordinator, who did not write the lesson)

Looked at the screens of the rebuilt lesson at 360x640 (wrong answers first) and 1280x720.

- Fix 1, done: at the s07 ask both E° values are readable under the pot while the four options are open (`28_ask-s07.png`, `31_ask-s07.png`); they are gone when "Zn dissolves" and "Cu deposits" appear (`34_3-1-s08.png`).
- Fix 2, done: the s05 card reads "When does the cell run backwards, and which rod then dissolves?" with the line "Tap one of the 6 boxes" (`18_ask-s05.png`). The shared player now reads a grid ask's own label.
- Polish, done: the end card shows the working, "E°cell = −0.76 V − (+0.34 V) = −1.10 V", on two lines and whole (`35_end.png`).
- No spoken words changed. validate.py: 0 errors, 0 warnings. The three screen tests on this build are clean.

Verdict: PASS

## Re-check after the fixes (independent check, 21 December 2026, 19:20)

By a fresh checker who neither wrote nor reviewed the lesson. Checked the build of 19:03 (`lesson.json`, `index.html`) on the screenshots of 19:05 to 19:07. Nothing was edited except this section. The screen tests and the voice step were not run.

**Both fixes and the polish are on the screens. One new fault came in with fix 1: the formula Sir has just written is now under the card at the s07 ask.**

### What is done

- **Fix 1, done.** At the s07 ask, "E°(Zn²⁺/Zn) = −0.76 V" (blue) and "E°(Cu²⁺/Cu) = +0.34 V" (orange) are readable under the pot while the four options are open: `test/360x640-wrong/28_ask-s07.png`, `31_ask-s07.png` (after the wrong tap), `test/1280x720/19_ask-s07.png`, `test/390x844/19_ask-s07.png`. In s08 they are still there while the working is written (`360x640-wrong/33_3-1-s08.png`, `1280x720/21_3-1-s08.png`) and gone when "Zn dissolves" and "Cu deposits" stand in the same row (`360x640-wrong/34_3-1-s08.png`, `1280x720/22_3-1-s08.png`). `lesson.json` does it in one step (`swap`, hide `e0`, show `attack`), so the two never share the row. Superscripts and signs are right.
- **Fix 2, done.** The s05 card reads "When does the cell run backwards, and which rod then dissolves?" with the small label "Tap one of the 6 boxes": `360x640-wrong/18_ask-s05.png`, `21_ask-s05.png`, `1280x720/12_ask-s05.png`. Six dashed boxes, row heads E_ext <, =, > E_cell and column heads "Zn dissolves", "Cu dissolves" with their subscripts, all whole.
- **Polish, done.** The working "ZnSO₄ in a Cu pot : E°cell = −0.76 V − (+0.34 V) = −1.10 V : can be stored" is whole, on two lines, on the board and in the end card: `360x640-wrong/35_end.png`, `390x844/23_end.png`. In `1280x720/23_end.png` it is whole on the board; the card's bubble at that moment shows Sir's sentence "E° cell is negative, it can be stored". The (b) point now ends "E_ext > E_cell" with no full stop (`360x640-wrong/24_2-1-s06.png`).
- **The asks are unchanged.** s02 tiles, right answer "Zn (−)"; s03 pick of 3 spots, right answer the zinc sulphate solution; s05 cell grid 3 × 2, right box row 3 column 2; s07 mcq, right answer "+1.10 V : it cannot be stored". Same wrong options and nudges as in the table above. No `"bet"` key, no Sure / Think so screen on any screenshot.
- **The numbers.** `validate.py`: PASS, 0 errors, 0 warnings, pattern T A:tiles A:pick T A:cell T A:mcq T, 31 voice clips. `report.json` at 360x640-wrong (36 screens), 390x844 (24) and 1280x720 (24): finished, and errors, overflow, hidden, sizeChanges, figure, tapWarnings all empty. The audio files and `dur.json` are still those of 17:46, so no voice changed.
- **Every other screen of the three sizes:** nothing else cut off, covered or wrongly typeset; tiles, tap spots, boxes and options are clear to tap. The two known shared-player items are still there and are not this lesson's: the "Earlier boards" pill over a heading while the board glides (`360x640-wrong/08_1-0-s03.png`, `24_2-1-s06.png`) and the XP pill half under the end card (`35_end.png`, `1280x720/23_end.png`).
- **Seen and not counted:** in `360x640-wrong/34_3-1-s08.png` the "p" of "in a zinc pot." has lost its tail. The same line is whole in `390x844/22_3-1-s08.png`, `1280x720/22_3-1-s08.png` and in the end card. A wrapped line is revealed from top to bottom in 0.7 s, so I read this as the picture taken in the last moment of that reveal. I did not confirm it on a live page.

### New fault

**s07 ask, all three sizes: the formula "E°cell = E°cathode − E°anode" and the red OR note are under the card while the student answers** (`360x640-wrong/28_ask-s07.png`, `31_ask-s07.png`, `1280x720/19_ask-s07.png`, `390x844/19_ask-s07.png`). Before the fix they were on screen at the ask (table A above, s07). Now the view goes back to the top of the part when the card opens: at 360x640 the strip between the pot and the card shows only the question card's header "CBSE 2024 · Q30 · 4 MARKS", cut through by the card. The student now has the two values but not the line they go into, which Sir wrote two seconds earlier.

Cause: the view follows the block that changed last. `{"at": 3.2, "type": "show", "ids": ["e0"]}` comes after the formula is written (2.4), and a `show` makes the figure that block (`pipeline/player/runtime.js` line 71, `ensure(box)`). When the card opens, the player keeps the figure in view (`engine.js`, `fitIn` → `ensure(LASTEL, true)`), which is the top of the part. The first review's own fix asked for 3.2, so this is not the writer's slip.

### Fix

1. **[lesson] s07: show the two values before the formula is written, so the formula stays the line the view follows.** In `make_lesson.py`, lines 302 to 304, change the order and the time to:
   - `{"at": 2.2, "type": "mark", "target": "val", "style": "highlight"},`
   - `{"at": 2.2, "type": "show", "ids": ["e0"]},`
   - `{"at": 2.4, "type": "write", "color": "blue", "text": LINE_F},`
   
   The two underlines at 3.2 and 3.4 stay as they are (a mark does not change what the view follows). No word of Sir changes, so no voice is recorded. Write `lesson.json` again, build, and run the three screen tests. On `360x640-wrong/…ask-s07.png` and `1280x720/…ask-s07.png` check that the pot with both values, the red OR note and the formula are all above the card while the four options are open, and that s08 still swaps the values for "Zn dissolves" and "Cu deposits".
   - If the formula does not fit above the card at 360x640 even so, leave the lesson as it is now and add the cause above to `pipeline/KNOWN-ISSUES.md` under [player] ("a `show` on the figure after the last written line sends the view back to the top of the part when an ask opens").

Verdict: FIX

## Re-check after the fixes (independent check, 21 December 2026, about 19:50)

By a fresh checker who neither wrote nor reviewed the lesson. Checked `lesson.json` (19:14), `index.html` (19:24, built after the shared player's last change, `runtime.js` 19:22) on the screenshots of 19:25 to 19:27, so the pictures show this build. `writer-notes.md` was checked, not trusted. Nothing was edited except this section. The screen tests and the voice step were not run.

**The fix is in `lesson.json` and on the screens. The four asks pass again, judged fresh. No screen fault of this lesson.**

### The fix

- **s07 order, done.** `lesson.json` s07 board: `mark val` at 2.2, `show e0` at 2.2, then the formula `E°_{cell} = E°_{cathode} − E°_{anode}` at 2.4; the underlines of `ecu` and `ezn` stay at 3.2 and 3.4. `make_lesson.py` lines 302 to 304 hold the same, with the reason in a comment. No word of Sir changed (`dur.json` and the audio are still those of 17:46).
- **On the screens:** when the card opens, the pot with "E°(Zn²⁺/Zn) = −0.76 V" and "E°(Cu²⁺/Cu) = +0.34 V", the red "OR in (c) : write only one. Here : zinc pot" and the formula are all above the card while the four options are open: `360x640-wrong/28_ask-s07.png`, `31_ask-s07.png` (after the wrong tap), `1280x720/19_ask-s07.png`. All four options are whole.
- **s08 still swaps:** the values stand while the working is written (`360x640-wrong/33_3-1-s08.png`) and are gone when "Zn dissolves" and "Cu deposits" appear in the same row (`34_3-1-s08.png`).

### The asks, judged fresh

| Scene | Kind | On the board and said before the ask opens | Verdict | Why |
|---|---|---|---|---|
| s02 | tiles: Zn (+), Cu (−), Zn (−), Cu (+) | The cell with both E° values under the half-cells; no anode or cathode label, no electron arrow. Sir: the reduction potentials are in the data; which rod is the anode, and its sign? | pass | Needs "lower reduction potential → oxidised → anode, negative in a galvanic cell"; nothing on screen says it. Each wrong tile is a real slip (sign of the anode, or anode and cathode swapped). Opening decision at 17 s. |
| s03 | pick, 3 marked spots | The cell now labelled anode (−), cathode (+), electron arrows; question (a). Sir: the bridge's anions and cations can move; where will the anions go? | pass | "Opposite charges attract" sends them to the + side, which is wrong; the chapter's reason (Zn²⁺ builds up at the anode) is needed to be sure. Third spot (they stay in the bridge) is the other real error. The ion marks and "Zn²⁺ builds up" come only after the answer. |
| s05 | cell grid 3 × 2, "Tap one of the 6 boxes" | The cell with "− source : E_ext +" opposing it; question (b). Sir: when will the cell run backwards, and which rod will dissolve then? | pass | Row: the 1-mark condition with the "=" trap; column: in reverse copper is oxidised. One right box of six; each wrong box has its own true nudge. The reversed arrows and labels come after the answer. |
| s07 | mcq: −0.42 V stored / +1.10 V stored / +1.10 V cannot be stored / +0.42 V cannot be stored | The pot with Zn(s) and Cu²⁺(aq) and both E° values; the red OR note; the formula only. No substitution, value or verdict before the ask. | pass | The student decides the cathode, keeps the sign and reads the verdict from the sign; "+1.10 V : it can be stored" catches a student who has the value but not the meaning, which common sense does not give. −0.42 V and +0.42 V are computed slips. Answer of record: +1.10 V, cannot be stored. |

- No `"bet"` key, no estimate ask, no "guess" line; one choose-one ask (s07) of four. Every nudge is 18 words or fewer and ends "phir socho"; every praise is 15 words or fewer. On screen everything is English; no Devanagari, no draft tag.
- `ask-review-1.md`: its four fixes are still applied (s05 as the grid, the end card with the answer, the OR line, the third spot in s03).

### Numbers, recomputed in Python

E°cell = 0.34 − (−0.76) = **+1.10 V**; slips 0.34 − 0.76 = −0.42 V and its size 0.42 V; end card −0.76 − 0.34 = −1.10 V (ZnSO₄ in a Cu pot, can be stored). All as on the board, on the end card and in `question.json`.

### Screens

Looked at the three sheets of `360x640-wrong` and the two of `1280x720`, and singly `360x640-wrong/28_ask-s07.png`, `35_end.png`, `1280x720/12_ask-s05.png`, `19_ask-s07.png`, `23_end.png`, `390x844/23_end.png`.

- Nothing of this lesson covers anything once a card has settled; tiles, the three tap spots, the six boxes and the four options are whole and clearly tappable; the question is on screen or one tap away (page icon) at each ask.
- End: the model answer starts at the top of the view at 360x640 and 1280x720 (the player's new glide), all three parts with their marks and "Marks: 4 of 4"; no line is cut at the right edge. The remember points and the "ZnSO₄ in a Cu pot" line are one swipe below, as the owner accepted.

Shared player, not this lesson (for `pipeline/KNOWN-ISSUES.md`, no lesson change):

1. **The end glide comes while Sir is still speaking the end card's line.** The card line is written at `card_at` 1.2 and the board glides up 1.4 s later, while the second end sentence (about 4.5 s of the 9.4 s clip) is still running. For those last 2 to 3 s the "ZnSO₄ in a Cu pot …" line is under the end card, and the bubble shows only the sentence's second half, "E° cell is negative, it can be stored.", next to a model answer that says positive / cannot be stored (`360x640-wrong/35_end.png`, `1280x720/23_end.png`). When the clip ends, the bubble shows the whole card, "ZnSO₄ in a Cu pot : E°cell = −0.76 V − (+0.34 V) = −1.10 V : can be stored" (`390x844/23_end.png`), and Sir's voice says "copper pot me zinc sulphate" just before, so a student who is listening is not misled. Suggested player change: in `endProg` (`runtime.js`), start `ansTop` only after the end clip has finished (or 1.4 s after the later of the last point and the end of the clip).
2. At 1280x720 the wavy underlines of the question's data line peek out under the bottom edge of the pinned pot figure at the s07 ask (`1280x720/19_ask-s07.png`); the values on the figure above them are clear.
3. Already known: the XP pill under the end card; the "Earlier boards" pill over a heading while the board glides.

Polish, not needed (does not mislead): to make the end bubble safe even mid-sentence, change only the subtitle (`en`) of the second end sentence, not the voice, to "In a copper pot, zinc sulphate can be stored, as E° cell is negative." so each half carries the pot.

### Checks

- `validate.py c12-chem-electrochemistry-01`: PASS, 0 errors, 0 warnings, pattern T A:tiles A:pick T A:cell T A:mcq T, 31 voice clips.
- `report.json` at 360x640-wrong (wrong answers first), 390x844 and 1280x720: finished; errors, overflow, hidden, sizeChanges, figure, figcut and tapWarnings all 0.

Verdict: PASS

## Final check, 22 December 2026 (after the teachers' second review)

By a fresh checker who neither wrote nor reviewed the lesson. Read: `lesson.json` (19:31), `script.md` (19:44), `question.json`, `make_lesson.py` (OR part), `review/ask-review-1.md`, `review/writer-notes.md`, `pipeline/rules/teacher-review.md` R4 to R13 and the checks, the last section of `subjects/chemistry/guide.md`. Nothing edited except this section. No screen test, voice step or `voice_ready.py` was run.

Test folders: the coordinator's queue re-ran them while I checked. At the end all four are from the build of 19:50:14 (`390x844` 19:51, `360x640-wrong` 19:52, `1280x720` 19:53, `copy-check` 19:54). The shared `runtime.js` changed again at 19:51:30, after that build; nothing in this lesson depends on it. The OR path is not in the three standard runs (a full run plays the zinc pot), so it was judged on the writer's own plays in `scratchpad/elec-look/` (19:36 to 19:43, the build before 19:50): `q-360x640-2.png`, `c2-360w-v2/` (sheets 3 and 4, `46_ask-s09.png`), `c2-1280/` (sheet 1, `23_end-answer.png`), `check-0-or.png`, `check-3.png`.

**The new part's chemistry and exam copy are right, and the copy check does what R13 asks. One ask fails: the options of s09 give the answer away by their pattern.**

### The new part, OR (c), checked first

- **Chemistry (Python).** Mn in MnO₄⁻: x + 4(−2) = −1, so +7; to Mn²⁺ (+2): 5 e⁻ per ion, **5 F** per mol. O: −2 in H₂O → 0 in O₂, one O per H₂O: 2 e⁻ per molecule, **2 F** per mol. MnO₄⁻ + 8H⁺ + 5e⁻ → Mn²⁺ + 4H₂O balances (Mn 1, O 4, H 8, charge +2 = +2); 2H₂O → O₂ + 4H⁺ + 4e⁻ balances (H 4, O 2, charge 0 = 0). Same as the teachers' answer in `question.json` ("OR (c) (i) 5F (ii) 2F") and as the worked solution in `data/pyq-bank/out/chemistry.json` (chemistry-ch02-q128: the same two half-equations, 5 F and 2 F).
- **Exam copy (s10).** (i) half-equation ½ · ∴ 1 mol MnO₄⁻ : 5 mol e⁻ = 5 F ½ · (ii) half-equation ½ · ∴ 1 mol H₂O : 4 ÷ 2 = 2 mol e⁻ = 2 F ½, then the red "(4 F is for 1 mol of O₂, not of H₂O)". Four lines of ½ = 2 marks; no line over 1; each spoken number is written (4 ÷ 2 is on the board). The main (c) is now formula ½, substitution ½, value ½, conclusion ½ = 2; with (a) 1 and (b) 1 each run adds to 4 (`1280x720/23_end.png`, `c2-1280/23_end-answer.png`: "Marks: 4 of 4").
- **No confidence or guessing step.** No `bet` key, no estimate ask, no "guess" line anywhere (scanned `lesson.json`). Asks: tiles, pick, cell, mcq, mcq.
- **Sir's Hinglish (s09, s10, the four feedback lines, the hint).** Clear, the book's terms (oxidation state, half-equation, faraday, reduction). Sentences 16 words or fewer; praise 15 words; nudges 16, 14, 16 words, each ending "phir socho". One word is a Hindi translation where the rule wants the everyday English word: "shuruaati" in the 7 F nudge (fix 2).
- **Outsider test on s09:** fails, see the table and fix 1.

### The asks

| Scene | Kind | On the board and said before the ask opens | Verdict | Why |
|---|---|---|---|---|
| s02 | tiles: Zn (+), Cu (−), Zn (−), Cu (+) | The cell with both E° values; no anode, cathode or electron arrow. Sir: the reduction potentials are in the data; which rod is the anode, and its sign? | pass | Unchanged since the last PASS. Needs "lower E° → oxidised → anode, negative"; each wrong tile is a real slip. |
| s03 | pick, 3 marked spots | The cell with anode (−), cathode (+), electron arrows; question (a). Sir: the bridge's ions can move; where will the anions go? | pass | Unchanged. Needs "Zn²⁺ builds up at the anode"; "opposite charges attract" sends a guesser the wrong way. |
| s05 | cell grid 3 × 2 | The cell with the opposing source; question (b) (behind the card at 360 wide, one tap away on the page icon). | pass | Unchanged. Row = the 1-mark condition with the "=" trap, column = which rod is oxidised in reverse. |
| s07 | mcq: −0.42 V stored / +1.10 V stored / +1.10 V cannot / +0.42 V cannot | The pot with both E° values, the red OR note, the formula (now marked ½). No substitution, value or verdict. | pass | Unchanged words. The formula line's new ½ is right (R13 T3); the value and the verdict still come only after the answer (`360x640-wrong/28_ask-s07.png`, `1280x720/19_ask-s07.png`). |
| s09 | mcq: (i) 7 F · (ii) 2 F / **(i) 5 F · (ii) 2 F** / (i) 5 F · (ii) 4 F / (i) 1 F · (ii) 1 F | The OR (c) card with (i) and (ii) underlined; "1 F = charge on 1 mol of e⁻"; "Faradays per mol = e⁻ per ion or molecule". Sir: the passage's rule, then how many faradays for each change? Nothing about Mn or O on the board (`c2-360w-v2/46_ask-s09.png`). | **fail** | Nothing written gives it away, and A and C are real slips (the +7 taken as electrons; the 4 e⁻ of one O₂ taken for one H₂O). But the four options give it away by their pattern: (i) reads 7, 5, 5, 1 and (ii) reads 2, 2, 4, 1, so 5 F and 2 F are each the value that appears twice, and the only option with both is B. D shares no value with any other option. After the board line "Faradays per mol = e⁻ per ion or molecule", hardly anyone would choose D. A person who has never studied the chapter drops D and picks the option in the middle: B, the answer. |

- `ask-review-1.md`: its four fixes are still in place (s05 grid, the answer on the end card, the OR line at s07, the third spot in s03).
- Feedback after each wrong option of s09 is true for that option; the hint ("oxidation state of Mn on both sides, then that of oxygen") points to the method, not the answer.

### Point 9: the copy check and the parts menu

- **The copy check asks which (c) first.** `test/copy-check/00_or-question.png` and `scratchpad/elec-look/check-0-or.png`: "(c) had an OR. Which one did you solve?" with "(c) The zinc pot" and "(c) Charge in faradays" (Step 1/6), before any line.
- **Every line has two choices.** Each line offers only "Yes, I wrote it" / "No, or it is wrong" (`06_line-6-line.png`; `check-3.png` for the MnO₄⁻ half-equation). No half is offered on any line (there is no MCQ or headed point). `report.json` runs: main all 4/4, none 0, half 4 (no half offered); c2 all 4/4, none 0, half 4. Score screens: `07_main-all-end.png`, `15_c2-all-end.png` (4/4, six lines, ½/½ each on the OR lines).
- **The parts menu offers the OR.** `q-360x640-2.png`: chips (a) 1 m, (b) 1 m, (c) 2 m, and "(c) 2 m OR".
- **The whole question is on screen.** The question card holds the whole passage, (a), (b), (c) with its data, OR and (c)(i)(ii) (`360x640-wrong/02_0-1-ask.png`, `00_or-question.png`).

### Screens

Looked at every sheet of `360x640-wrong` (4), `1280x720` (3) and `390x844/sheet1`, and on their own: `360x640-wrong/18_ask-s05.png`, `28_ask-s07.png`, `35_end.png`, `36_end-answer.png`, `1280x720/19_ask-s07.png`, `23_end.png`, `390x844/23_end.png`, the copy-check pictures named above, and the OR plays named above.

- **No fault in this lesson's screens.** Once a card has settled nothing is covered. Every option, tile, box and tap spot is whole and looks tappable. No subscript or charge shows raw, and there is no Devanagari or draft tag. Each part ends with its points and marks. The end shows the full model answer with "Marks: 4 of 4", and no line is cut at the right edge (main and OR runs).
- Shared player, already logged by the writer or known (no lesson change), for `pipeline/KNOWN-ISSUES.md`:
  1. When only OR (c) is chosen, the run still plays the shared opening (s01, and the s02 anode ask), then "does your answer match?" for (a), (b) and the zinc-pot (c), and it ends with the zinc pot's end lines, remember points and card (`c2-360w-v2/53_4-1-end.png`, `54_end.png`). The s02 ask earns nothing in OR (c) alone. The lesson cannot avoid this: the opening section has no part, because (a) to (c) all need it.
  2. The go button reads "Solve (c)" when the OR chip is chosen.
  3. In the end's model answer at phone width, the MnO₄⁻ half-equation wraps after "Mn²⁺ +" (`c2-1280/23_end-answer.png`). It is whole, not cut.
  4. The "Earlier boards" pill sits over the question card's text while the board glides (`c2-360w-v2/53_4-1-end.png`), as noted before.

### Numbers

- `python3 pipeline/steps/step05_validate/validate.py c12-chem-electrochemistry-01`: PASS, 0 errors, 0 warnings, pattern T A:tiles A:pick T A:cell T A:mcq T A:mcq T, 38 voice clips, alt_parts ["c2"], choose-one 1.
- `report.json`: `360x640-wrong`, `390x844`, `1280x720`: finished; errors, overflow, hidden, sizeChanges, figure, figcut and tapWarnings all empty. `copy-check`: finished, errors, overflow, hidden, sizeChanges and figure empty, six runs as above. The writer's OR plays (`c2-360w-v2`, `c2-1280`, `abc2-390`): finished, all lists empty.
- Voice (`dur.json`): s09 16.3 s, s10 19.0 s, s09_ok 6.8 s (15 words, in line with the other praises at 6.1 to 6.5 s).

### Fixes

1. **s09: make the four options balanced, so no option stands out by its pattern.** In `make_lesson.py`, replace the fourth option `{"v": "one", "t": f"(i) {SLIP_ONE} F · (ii) {SLIP_ONE} F", …}` with
   `{"v": "both", "t": f"(i) {SLIP_MN} F · (ii) {SLIP_O2} F", "say": [S("Seven Mn ka starting oxidation state hai; chaar electrons ek O2 ke hain; phir socho.", "सेवन एम एन का स्टार्टिंग ऑक्सिडेशन स्टेट है; चार इलेक्ट्रॉन्स एक ओ टू के हैं; फिर सोचो।", "Seven is the starting oxidation state of Mn; four electrons belong to one O₂; think again.")]}`.
   The options then read (i) 7 F · (ii) 2 F / (i) 5 F · (ii) 2 F / (i) 5 F · (ii) 4 F / (i) 7 F · (ii) 4 F. Each value appears exactly twice, and every wrong option is a computed real slip (the +7 taken as electrons, the O₂'s 4 e⁻ taken for one H₂O, or both). In the same file, drop `SLIP_ONE` from lines 49 to 51 (`assert len({SLIP_MN, E_MN}) == 2 and len({SLIP_O2, E_O}) == 2`) and change the comment at lines 384 and 385 ("…; both slips together (7 F, 4 F)") to match. The nudge is 15 words and one sentence under 16.
2. **s09, 7 F nudge: everyday English word.** "Seven to Mn ka shuruaati oxidation state hai; …" becomes "Seven to Mn ka starting oxidation state hai; Mn 2 plus tak kitna badla, phir socho." (dev: "सेवन तो एम एन का स्टार्टिंग ऑक्सिडेशन स्टेट है; एम एन टू प्लस तक कितना बदला, फिर सोचो।"; `en` unchanged).

After the fixes: run `make_lesson.py`, `validate.py` and `compare.py`. Voice only the clips `s09_w0` and the new fourth-option clip; the old `s09_w3` clip goes. Then build and run the three tests, the copy check and one OR (c) play at 360x640 wrong-first. Look at `ask-s09` with the new four options, and at the nudge card of the fourth option. Then a fresh check of s09 only.

Verdict: FIX

## Final check, 22 December 2026 (re-check after the s09 fixes)

By a fresh checker who neither wrote nor reviewed the lesson. Focus: what changed (s09) and the OR (c) runs. Read: `lesson.json` (19:57), `script.md` (20:03), `question.json`, `make_lesson.py` (lines 41 to 52 and 408 to 430), `review/writer-notes.md`, and the section above. I edited nothing but this section. I ran no screen test, copy check, voice step or `voice_ready.py`. I ran `validate.py` as asked; it rewrote its own `validate.json` and its line in `status.json` (21:20).

Build and tests: `index.html` was built at 20:03:32, and no player or chemistry file is newer. `390x844` 20:04, `360x640-wrong` 20:05, `1280x720` 20:06, `copy-check` 21:13, `360x640-or-c2` 21:15, `1280x720-or-c2` 21:16. All are after the build.

### The two fixes

1. Applied. The s09 options now read A (i) 7 F · (ii) 2 F, **B (i) 5 F · (ii) 2 F**, C (i) 5 F · (ii) 4 F, D (i) 7 F · (ii) 4 F (`lesson.json`, `script.md`, `index.html`). "(i) 1 F · (ii) 1 F" and `SLIP_ONE` are gone. D's nudge is the agreed one: 15 words, ending "phir socho".
2. Applied. "shuruaati" is gone from `lesson.json`, `script.md` and `index.html`. A's nudge says "starting" (hi and dev).

### Numbers (Python)

- Mn in MnO₄⁻: x + 4(−2) = −1, so x = +7. To Mn²⁺ (+2): 5 e⁻ per ion, so 5 F per mol.
- O: −2 in H₂O → 0 in O₂, one O per H₂O: 2 e⁻ per molecule, so 2 F per mol. One O₂ takes 4 e⁻ (the slip).
- MnO₄⁻ + 8H⁺ + 5e⁻ → Mn²⁺ + 4H₂O balances: charge +2 = +2, O 4, H 8. 2H₂O → O₂ + 4H⁺ + 4e⁻ balances: charge 0 = 0, H 4, O 2. 4 ÷ 2 = 2.
- Options: in (i), 7 appears twice and 5 twice; in (ii), 2 twice and 4 twice. Only B is (5, 2). This matches the answer of record ("OR (c) (i) 5F (ii) 2F").

### The ask

| Scene | Kind | On the board and said before it opens | Verdict | Why |
|---|---|---|---|---|
| s09 | mcq (compute) | The OR (c) card with (i) and (ii) underlined; "1 F = charge on 1 mol of e⁻"; "Faradays per mol = e⁻ per ion or molecule". Sir gives the passage's rule, then asks how many faradays each change needs. No oxidation state and no electron count is shown. | pass | The options form a balanced 2 × 2 grid, so no value or position stands out. To choose, one needs Mn's +7 and its change to +2, and oxygen's −2 → 0 per H₂O. Those are chapter steps. Someone who has not studied the chapter is left with a 1-in-4 guess. A, C and D are real slips: the +7 taken as electrons; one O₂'s 4 e⁻ taken for one H₂O; both together. |

- Nudges (Hinglish words): A 16, C 14, D 15. Each ends "phir socho" and names the slip, not a value. D's nudge names both slips, so after it only B is left. That is a second try after a wrong answer, and the nudge gives no number.
- Praise: "Bilkul! Mn plus 7 se plus 2: paanch electrons; oxygen minus 2 se zero: do." It is 15 words: a word and the reason.
- Hint: "First find the oxidation state of Mn on both sides, then that of oxygen." It gives the method only.
- Nothing before the ask names the answer. I scanned the hook, intro, title, part title and question. The Mn and O lines come only after the right answer ("ok:1.2", "ok:1.75").
- There is no Devanagari outside `dev`.

### Voice of the two re-recorded clips

- `current_hashes` (voice.py) against `voice-meta.json`: 38 clips, 0 mismatched. s09_w0 is `196e93b1b776` and s09_w3 is `d75cb51f1f92`, both recorded at 19:57:51.
- Speech check (`video/check/speech.json`, 19:58). s09_w0 was heard as "7 to Mn ka starting oxidation state hai. Mn2+ tak kitna badla? Phir socho." s09_w3 was heard as "7 Mn ka starting oxidation state hai. Char electrons ek O2 ke hain. Phir socho." Both score 1.0 with no diffs. `clipcheck.json` shows no errors, and neither clip is cut. They last 6.75 s and 6.84 s, like the other nudges.

### The OR (c) runs

- `360x640-or-c2` (wrong first; a, b, OR (c)):
  - `28_ask-s09.png`: the four options whole, the two rule lines above the card, no answer showing.
  - `29_after-s09.png`: A's nudge, with A struck.
  - `32_after-s09.png`: the praise, B ticked, the Mn line starting.
  - `34_4-1-s10.png`: the half-equations with ½.
  - `37_end-answer.png`: the end.
- `1280x720-or-c2`: `19_ask-s09.png`, `20_after-s09.png`, `22_4-1-s10.png`, `23_4-1-end.png` (all four ½ lines of s10), `25_end-answer.png`.
- D's nudge card is not in the test runs, because the run taps A first. I saw it in the writer's play `scratchpad/elec-look/nudge-360x640-after.png` (20:01, same words): D struck, the nudge in the bubble, all options whole. C's nudge words have not changed since the last check.
- Nothing is covered at the s09 ask or in s10. OR (c) has no figure. The pinned question card and the written lines stay clear of the ask card. Only the question card's source badge row is cut at the top edge as the board glides; the OR question text is whole.
- End: the model answer shows (a) 1 and (b) 1, then "(C) CHARGE IN FARADAYS · 2 MARKS" with four lines of ½ each, then "Marks: 4 of 4". It shows OR (c), not the zinc pot. No line is cut at the right edge.
- `report.json` for both runs: finished. errors, overflow, hidden, sizeChanges, figure, figcut and tapWarnings are all empty. The asks found are s02, s03, s05 and s09.

### Copy check (`test/copy-check/`, 21:13, newer than `index.html` at 20:03)

- `00_or-question.png`: "(c) had an OR. Which one did you solve?" comes first, with "(c) The zinc pot" and "(c) Charge in faradays".
- `09_c2-line-1.png` to `14_c2-line-6.png`: (a) 1, (b) 1, then the four OR (c) lines at ½ each, adding to 2. Each line offers only "Yes, I wrote it" and "No, or it is wrong". No half is offered anywhere. Subscripts and charges are readable, and both choices are in sight.
- `15_c2-all-end.png` shows 4/4 and `16_c2-none-end.png` shows 0/4.
- `report.json`: finished. errors, overflow, hidden, sizeChanges and figure are empty. Six runs: main and c2, each with all, none and half, giving 4, 0 and 4 as expected (no half is offered).

### Validate

`python3 pipeline/steps/step05_validate/validate.py c12-chem-electrochemistry-01`: PASS, 0 errors, 0 warnings. Pattern T A:tiles A:pick T A:cell T A:mcq T A:mcq T. 38 clips. alt_parts ["c2"].

### Small polish (does not mislead)

- The end's model answer heads the part "(c) Charge in faradays", but the answer of record says "OR (c)". The title tells the two apart. The heading comes from the shared player (label plus title).

### Shared player (not counted; for `pipeline/KNOWN-ISSUES.md`)

1. In the a, b, OR (c) run, the end line, remember points and end card are still the zinc pot's ("ZnSO₄ in a Cu pot … can be stored"; `360x640-or-c2/35_4-1-end.png`, `37_end-answer.png`). The entry at line 88 names only the OR-only run. Widen it to any run with OR (c).
2. The test plays at 3x, so the end card opens while s10's red note "(4 F is for 1 mol of O₂, not of H₂O)" is still being written. At 360x640 the card covers the last two s10 lines while Sir speaks the end lines (`35_4-1-end.png`). The note is timed at 3.8, inside the last sentence, so at normal speed it should be written while Sir says "4 F likha to mark gaya". It was not seen complete in these runs. It has no mark, so it is not in the model answer.
3. The "Earlier boards" pill sits over the question card's "OR" line (`360x640-or-c2/35_4-1-end.png`, `1280x720-or-c2/23_4-1-end.png`). This is line 91.
4. The MnO₄⁻ half-equation wraps after "Mn²⁺ +" in the model answer (`37_end-answer.png`, `25_end-answer.png`). This is line 89.
5. At 0/4 the copy check says "A few steps were missed" (`16_c2-none-end.png`). This is line 97.

### Fixes

None.

Verdict: PASS
