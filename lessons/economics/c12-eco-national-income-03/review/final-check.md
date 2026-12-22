# Final check: c12-eco-national-income-03 (6 marks, two precautions + defend or refute)

Checked: `lesson.json` of 21 Dec 2026, 17:53; screenshots of 17:59 to 18:06 (they match this lesson.json). Rules version 2. The checker did not write the lesson.

**Earlier review (`ask-review-1.md`): all 7 fixes were applied.** The old s06 ask is gone (Sir writes 105 ÷ 107 himself), s04 and s08 carry the new questions, the verdict is asked before the formula, the s02 prompt names the method, "₹ 10,00,000 ÷ 100 homes = ₹ 10,000" is written, the s05 praise is reworded. Two of the new asks still fail as they stand now (below).

`script.md` is older than the lesson (17:28) and still shows the old asks. It must be exported again before a teacher reads it.

## The asks

| Scene | Kind | On the board and said before it | Verdict | Why |
|---|---|---|---|---|
| s02 | sort, 4 cards, 2 boxes | Question card; note "Expenditure method: only final expenditure is counted (consumption, investment, government and net exports)" | pass | An outsider counts the pension (the government spends it) and the tyres (a firm buys them). The two "not counted" cards are the two precautions. |
| s04 | tiles (Doctor's salary / Used car / Scholarship) | Sir has said "Old-age pension ke badle kuch nahi milta, isliye wo count nahi hoti". The figure shows "classes" coming back for the salary and "nothing in return" under the pension | **fail** | The reason is spoken and drawn before the ask. What is left is "which of these brings nothing in return?", which is common sense: a doctor gives a service, a used car is a car, a scholarship is a gift. The student should supply the reason. |
| s06 | mcq (defended / refuted / partly true) | Part (ii) on the question card, "Defend or refute" highlighted. No formula, no verdict | pass | The verdict line carries 1 mark; "partly true" is the real hedge. Asked before the proof, as the earlier review wanted. |
| s08 | mcq (polluting factory / mother teaching her child / old-age pension) | Empty board under the heading "(ii) GDP and welfare"; Sir only reads the question | **fail** | "…but can lower welfare" leaves one sensible option: only the polluting factory harms anybody. Nobody has to know what GDP counts. The right answer is also the first option. |

Numbers recomputed in Python: 105 ÷ 107 = 0.9813 (board: ≈ 0.98 < 1); ₹ 10,00,000 ÷ 100 = ₹ 10,000; challenge 107 ÷ 105 = 1.019 (per head rises). Facts checked against the teachers' answer: tyres bought by a car maker are intermediate goods; a government teacher's or doctor's salary is counted; old-age pension and scholarship are transfer payments; a second-hand car is left out because no new output is made. The five marked lines on the board equal the teachers' answer (1½ + 1½ + 1 + 1 + 1). Nudges are 18 words or fewer and end "phir socho"; praise 15 words or fewer; no sentence over 16 words.

## The screens

Looked at: all four contact sheets of `360x640-wrong`, sheets 1 and 2 of `1280x720`, and single screens 14, 28, 38, 40 (360), 28 (390) and 28 (1280).

- `360x640-wrong/14_ask-s04.png`: the labels "classes" and "nothing in return" are on the figure when the ask opens. This is the s04 fault above, not a layout fault.
- No overlap, nothing cut off, all options of every card visible, no Devanagari, no draft tag. Figures are clean (chain of three boxes, two bar pairs, 100 homes).
- End screens (`360x640-wrong/40_end.png`, `390x844/28_end.png`, `1280x720/28_end.png`): the model answer block is complete (both precautions, verdict, two reasons, "Marks: 6 of 6"); no end line is cut at the right edge. All three were captured while the last line was still being written.
- Small, not blocking: figure labels such as "nothing in return" and "car (tyres inside)" are about 10 px on a 360 px screen.

## The numbers

- `validate.py`: PASS, 0 errors, 3 warnings (s02 prompt long; s04 tiles 0 and 2 long). Voice 144 s of 300 s, 4 asks (4 or 5 allowed), first ask at 18 s, longest talk 43 s.
- `test/*/report.json` at 360x640-wrong, 390x844 and 1280x720: finished, and errors, overflow, hidden, sizeChanges and figure are all empty.

## Fixes

1. **s04: ask before the reason.** Sir shows the two payments and says which is counted, not why.
   - say 0: "Government ke do payments dekho: teacher ko salary, aur old person ko old-age pension." (Look at two payments by the government: a salary to a teacher, and an old-age pension to an old person.)
   - say 1: "Salary count hoti hai, old-age pension nahi." (The salary is counted, the old-age pension is not.)
   - say 2: "Pension wale reason se hi kaunsa payment bahar rahega?" (Which payment is left out for the same reason as the pension?)
   - Board: `govt`, `teacher`, `sal`, `old`, `pen` appear during say 0. Move `cls` to `ok:1.1` and `none` to `ok:1.4`, so "classes" and "nothing in return" appear with the praise.
   - Praise: "Ekdum sahi! Teacher classes deta hai; pension aur scholarship ke badle kuch nahi milta."
   - Nudge for Doctor's salary: "Doctor ki salary figure ki teacher jaisi hai, aur wo count hoti hai; phir socho." The Used car nudge stays.
   - Hint: "Socho: salary ke badle government ko kya milta hai, aur pension ke badle?"
   - Prompt and tiles stay.
2. **s08: replace the ask with one where the wrong option is sensible too.**
   - say 0: "Ab welfare: ek factory ka output badha, par uska waste river ko pollute karta hai." (Now welfare: a factory's output rose, but its waste pollutes a river.)
   - say 1: "GDP me kya judega, aur kya minus hoga?" (What is added to GDP, and what is taken off?)
   - Prompt: "A factory's output rises; its waste pollutes a river. In GDP:"
   - Options, in this order: "The output is added, then the harm is deducted" (wrong) / "The output is added; the harm is not deducted" (right) / "Nothing is added, because welfare has not risen" (wrong).
   - Nudge for the first: "GDP sirf market me bika output jodta hai; river ke harm ka price nahi, phir socho."
   - Nudge for the third: "GDP welfare nahi, market me bike output ka total hai; phir socho."
   - Praise: "Kamaal! Output GDP me juda, par pollution ka harm minus nahi hota: harmful externality."
   - Hint: "Socho: river ke harm ka koi market price hai kya?"
   - The line written after the answer stays: "Pollution: a harmful externality, not deducted from GDP".
3. **Export `script.md` again** (`python3 pipeline/steps/step09_review/export_script.py c12-eco-national-income-03`) after fixes 1 and 2.

Polish, not blocking: the hook says "two must stay out", which tells the student the sort is two and two. "Four items of spending: which does the expenditure method count? Decide, then write why." keeps the count hidden.

Verdict: FIX

## Re-check after the fixes

Checked: `lesson.json` of 21 Dec 2026, 19:25; `script.md` of 19:32 (exported again, matches); screenshots of 19:26 to 19:30 (they match this `lesson.json`: the new s04 and s08 asks are on them). A fresh checker who neither wrote nor reviewed the lesson.

**The earlier fixes.** Fix 1 (s04): applied as written. Before the ask the figure shows only Govt, "₹ salary" → Teacher and "₹ old-age pension" → Old person (`360x640-wrong/12_1-1-s04.png`, `14_ask-s04.png`); "classes" and "nothing in return" now appear with the praise (`18_after-s04.png`). Fix 2 (s08): applied as written (`31_ask-s08.png`). Fix 3: `script.md` exported again. Polish: the hook no longer gives the count. **But `writer-notes.md` says "Validate: 0 errors"; `validate.py` now gives 1 error** (below).

### The asks, judged again

| Scene | Kind | On the board and said before it | Verdict | Why |
|---|---|---|---|---|
| s02 | sort, 4 cards, 2 boxes | Question card; note "Only final expenditure is counted (consumption, investment, government and net exports)" | pass | An outsider reads "government" in the note and counts the pension; the tyres need "intermediate". The two "not counted" cards are the two precautions. |
| s04 | tiles (Doctor's salary / Used car / Scholarship) | Figure: Govt pays a salary to a teacher and an old-age pension to an old person. Sir: "The salary is counted, the old-age pension is not." | **fail** | "Doctor's salary" is a wrong option nobody would choose: Sir has just said a salary is counted, and its own nudge says so. "Used car" is not a government payment like the two on the figure. Left is "which is like the pension?", and a person who never studied picks the scholarship by likeness (both are money the government gives). The chapter's step, "nothing is given in return", is never needed. |
| s06 | mcq (defended / refuted / partly true) | Part (ii) on the card, "Defend or refute" highlighted; no formula, no verdict | pass | The verdict line is 1 mark and the trap of the question ("partly true" is the hedge students write; a layman who equates GDP with prosperity defends). Asked before the proof. |
| s08 | mcq (harm deducted / harm not deducted / nothing added) | Heading "(ii) GDP and welfare", nothing written; Sir describes the factory and asks what is added and what is taken off | pass | Needs the chapter: GDP takes no account of harmful externalities. "The harm is deducted" is the real mistake (and a person who never studied is torn between A and B). Right answer B checked against the teachers' point 3 and NCERT ("GDP ignores … harmful externalities"). The line "Pollution: a harmful externality, not deducted from GDP" is written only after the answer. |

Numbers recomputed in Python: 105 ÷ 107 = 0.981 (board: ≈ 0.98 < 1); ₹ 10,00,000 ÷ 100 = ₹ 10,000; challenge 107 ÷ 105 = 1.019. Marks on the board 1½ + 1½ + 1 + 1 + 1 = 6, as the teachers' answer. Nudges 18 words or fewer, ending "phir socho"; no Devanagari on screen.

### The screens

Looked at: all four sheets of `360x640-wrong`, sheets 0 and 1 of `1280x720`, sheet 1 of `390x844`; singly `360x640-wrong/03_ask-s02.png`, `12_1-1-s04.png`, `14_ask-s04.png`, `31_ask-s08.png`, `36_5-0-s09.png`, `40_end.png`, and `1280x720/27_end.png`.

- No overlap, nothing cut off; every option of every card is visible; the figure is clean (chain of three boxes, two payments, bar pairs, 100 homes). No draft tag, no Devanagari.
- End screens: the model answer block is complete (both precautions with reasons, the verdict line, population growth with the 5% / 7% example, distribution of GDP, "Marks: 6 of 6"); no end line is cut at the right edge (`360x640-wrong/40_end.png`, `1280x720/27_end.png`).
- Shared player, not this lesson (not counted against it): while the board glides, the "Earlier boards" pill sits over the top part heading, e.g. "(II) GDP AN…" in `360x640-wrong/36_5-0-s09.png` and "(I) COUNTED OR NOT?" in `08_1-0-s03.png`. Worth a line in `pipeline/KNOWN-ISSUES.md`.

### The numbers

- `validate.py`: **FAIL, 1 error**: "praise: C11 … Too long (1): s08_ok 14 words, 7.2 s" (the recorded s08 praise is over the 6 s limit). 3 warnings as before (s02 prompt long; s04 tiles 0 and 2 long). Voice 152 s of 300 s, 4 asks (4 or 5 allowed), first ask at 18 s, longest talk 43 s.
- `test/*/report.json` at 360x640-wrong, 390x844 and 1280x720: finished; errors, overflow, hidden, sizeChanges and figure all empty.

### Fixes

1. **s04: replace the "Doctor's salary" tile with a government payment that an outsider would think is left out, but is counted.** Keep the say lines, the figure, the prompt ("Which payment is left out for the same reason as the old-age pension?"), the order of the tiles, the Used car tile and its nudge, the Scholarship tile and its praise, and the hint.
   - Tile 0: `{"v": "med", "t": "Govt’s free medicines"}` in place of `{"v": "doc", "t": "Doctor’s salary"}`.
   - Its nudge: hi "Government medicines khareedti hai, yaani ek good ke badle payment; ye count hota hai, phir socho." / en "The government buys the medicines, a payment in return for a good; it is counted; think again." (16 words.)
   - Why it is right: medicines the government buys and gives free are government final consumption expenditure (counted); a scholarship, like the pension, is a transfer payment. A person who never studied is now torn between "free medicines" and "scholarship" (both are free to the person who gets them); only the reason "nothing is given in return" separates them, and "Used car" stays the trap for a student who knows it is left out but not why.
   - Record again: `s04_w0` only.
2. **s08 praise: under 6 s (validate C11 error).** `ok` say line 1: hi "Pollution ka harm GDP se minus nahi hota." / en "The harm of pollution is not taken off GDP." Line 0 stays "Kamaal!". (9 words with the praise word; the board line "Pollution: a harmful externality, not deducted from GDP" stays at `ok:1.3` and names the term.) Record again: `s08_ok` only (`voice.py c12-eco-national-income-03 --only s08_ok --force --batch 1`), then confirm `validate.py` shows 0 errors.
3. After 1 and 2: build, the three screen tests (check at 360x640 that "Govt’s free medicines" fits its tile in at most two lines), and export `script.md` again.

Verdict: FIX

## Second re-check

Checked on 22 Dec 2026, 11:15: `lesson.json`, `index.html` and the clips `s04_w0`, `s08_ok` of 21 Dec, 19:47; `script.md` of 21:19 (matches `lesson.json`: the medicines tile and the new s08 praise are in it); screenshots of 22 Dec, 11:11 to 11:13 (newer than the lesson, and they show the current asks). A fresh checker who did not write the lesson and did not review it before.

**The writer's account, checked.** Fix 1: tile 0 is `{"v": "med", "t": "Govt’s free medicines"}` with the nudge as written (16 words hi, 17 en, ends "phir socho"); say lines, figure, prompt, tile order, Used car, Scholarship and hint are unchanged. Clip `s04_w0` is 6.87 s (nudge limit 7 s). Fix 2: the s08 praise is "Kamaal! / Pollution ka harm GDP se minus nahi hota." (9 words); clip `s08_ok` is 4.74 s (was 7.2 s; limit 6 s). Fix 3: built, tested, `script.md` exported again; "Govt’s free medicines" fits its tile in two lines at 360x640 (`14_ask-s04.png`) and at 1280x720 (`11_ask-s04.png`). `validate.py` run again now: 0 errors. One slip in `writer-notes.md`: its heading says 22:15, but the files it describes are from 19:47 (the speech check of 19:47 covers the two new clips). That does not change the lesson.

### The asks, judged fresh

| Scene | Kind | On the board and said before it | Verdict | Why |
|---|---|---|---|---|
| s02 | sort, 4 cards, 2 boxes | Question card; note "Only final expenditure is counted (consumption, investment, government and net exports)". Sir has said the same. | pass | An outsider puts the tyres (a firm buys them) and the pension (the government spends it) in Counted. Sorting them out needs "intermediate good" and "transfer payment": the two precautions, 1½ + 1½. |
| s04 | tiles (Govt’s free medicines / Used car / Scholarship) | Figure: Govt → "₹ salary" → Teacher, Govt → "₹ old-age pension" → Old person. Sir: "The salary is counted, the old-age pension is not. Which payment is left out for the same reason?" "classes" and "nothing in return" are not on the figure until the praise (`14_ask-s04.png`, `18_after-s04.png`). | pass | Every tile is one a real student picks: "free medicines" is the "free means a transfer" mistake (the government buys a good, so it is government final consumption expenditure and is counted); "Used car" is left out but for another reason (no new output). An outsider sees two free things from the government and has no way to choose; only "nothing is given in return" picks the scholarship. The reason is not on the screen, in the hint (it asks what the government gets back) or in a nudge. Answer checked against the teachers' point 2 ("old-age pensions, scholarships … not made in return for any good or service"). |
| s06 | mcq (defended / refuted / partly true) | Part (ii) on the card, "Defend or refute" highlighted; no formula, no verdict | pass | The verdict line is 1 mark and the trap: "defended" is what a student who equates GDP with welfare writes, "partly true" is the hedge that loses the mark. Asked before the proof; the formula comes after it. |
| s08 | mcq (harm deducted / harm not deducted / nothing added) | Heading "(ii) GDP and welfare", nothing written under it. Sir: a factory's output rose, its waste pollutes a river; what is added to GDP, what is taken off? | pass | Needs the chapter: GDP takes no account of harmful externalities. A is the real mistake, and Sir's "what is taken off?" makes it tempting rather than giving the answer away. The right answer is B, not the first. The line "Pollution: a harmful externality, not deducted from GDP" appears only with the praise (`35_after-s08.png`, `36_4-0-ask.png`). It is part of the teachers' third point (1 mark). |

Numbers recomputed in Python: 105 ÷ 107 = 0.9813 (board: "≈ 0.98 < 1"); ₹ 10,00,000 ÷ 100 = ₹ 10,000; challenge 107 ÷ 105 = 1.019 (per head rises, so "defend" is right there); marks 1½ + 1½ + 1 + 1 + 1 = 6, as the teachers' answer. Word counts: s04 nudge 16 / 17 (hi / en), s04 praise 14, s08 praise 9 (hi) / 10 (en). Choose-one asks: 2 of 4 (the validator allows ceil(4/3) = 2).

### The screens

Looked at: all four sheets of `360x640-wrong` and all three of `1280x720`. Singly: `360x640-wrong/03_ask-s02.png`, `14_ask-s04.png`, `15_after-s04.png` (wrong tap on the medicines), `18_after-s04.png`, `22_ask-s06.png`, `31_ask-s08.png`, `35_after-s08.png`, `40_end.png`; `1280x720/11_ask-s04.png`, `28_end.png`; `390x844/28_end.png`.

- No lesson fault. Nothing covers the figure or the lines; every tile and option is fully visible (`13_1-1-ask.png` cuts the tiles only while the card is still sliding up; `14_ask-s04.png` is the open card); only the tiles and options look tappable; no draft tag, no Devanagari. The question is one tap away (the question button in the top bar) during s04 and s08, and on the board during s02 and s06.
- End screens: the model answer is complete (part (i) with both precautions and their reasons; part (ii) with the verdict line, population growth with the 5% / 7% example, distribution of GDP with externalities; "Marks: 6 of 6"). No end line is cut at the right edge (`360x640-wrong/40_end.png`, `390x844/28_end.png`, `1280x720/28_end.png`).
- Shared player, not this lesson, both already in `pipeline/KNOWN-ISSUES.md`: the "N XP in this question" chip is half under the end card at all three sizes; the "Earlier boards" pill sits over the part heading for a moment while the board glides (`360x640-wrong/08_1-0-s03.png`).

### The numbers

- `validate.py`: PASS, 0 errors, 3 warnings (s02 prompt long; s04 tiles 0 and 2 long; both tiles fit in two lines on screen). Voice 148 s of 300 s, 4 asks (4 or 5 allowed), first ask at 18 s, longest talk 40 s.
- `test/*/report.json` at 360x640-wrong, 390x844 and 1280x720: finished; errors, overflow, hidden, sizeChanges and figure are all empty. The wrong-first run tapped "med" in s04 and "deduct" in s08 and got the nudges.

### Polish (not blocking)

1. The s08 praise repeats the right option instead of giving the reason; the board line written at the same moment names "harmful externality". If the clip is recorded again some day: "Kamaal! Harm ka market price nahi, isliye GDP se minus nahi hota." (12 words; check it stays under 6 s.)
2. The s04 prompt would be clearer without Sir as "Which payment is left out of national income for the same reason as the old-age pension?" (screen only, no voice).
3. Figure labels such as "₹ old-age pension" and "nothing in return" are about 10 px on a 360 px screen (noted before).

Verdict: PASS
