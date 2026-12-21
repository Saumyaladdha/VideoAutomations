# Content review, round 1: c12-geo-primary-activities-01

Reviewer: content-reviewer (fresh; did not write the lesson). Earlier rounds: none (`review.md` does not exist; `review/` holds only this round's examiner file).

Read: `pipeline/rules/review-checklist.md`, `lesson-rules.md`, `exam-first.md`, `subjects/geography/guide.md`, `question.json`, the bank page (`data/sme-cbq/pages/geography/ch04-text.txt`, Q4), `lesson.json`, `script.md`, `analysis.md`, `plan.md`, `validate.json`, `compare.json`, the three `test/*/report.json` and the contact sheets of 360×640 and 390×844.

## 1. Re-solve and checks run in Python

- Case 1 (seasonal plains to mountain pastures movement; animals give food, clothing, shelter): **nomadic herding (pastoral nomadism)**. The movement itself is transhumance, which NCERT describes inside "Nomadic Herding". Case 2 (only cattle, permanent farm, fenced parcels, meat packed and exported): **commercial livestock rearing (ranching)**. Matches the bank's answer.
- `lesson.json` table `t1`: `cols == answer_tables[0].cols` → True; `rows == answer_tables[0].rows` → True (no cell shortened; cells 64 to 113 characters).
- Naming lines joined = `model_answer[0].line` exactly.
- Case text and question text with the `[[id|…]]` pieces removed = `question.json` exactly.
- Marks on the board: `['1','1','1','1','1']`, sum 5 = the question's 5; naming line has no mark, as the bank's note "(Five points of comparison, 1 mark each)".
- Spoken claims: NCERT's commercial livestock list has 5 countries (NZ, Australia, Argentina, Uruguay, USA) ✓; nomadic areas as Sir says them ✓; grain-farming grasslands and dairy regions used as wrong options are NCERT's own lists of Ch 4 ✓; "sheep and cattle are in the cells of both sides" ✓ (row 3 both cells); "dono naam aur chaar rows tumne khud decide kiye" ✓ (rows Movement, Capital and method, Animals via the examine, Main areas via s07).
- `validate.json`: 0 errors, 0 warnings, 7.0 min main path (5-mark range 290 to 440 s). `compare.json`: 0 errors, 0 warnings. Test runs: finished, no errors, no overflow, no size changes at 1280×720, 390×844, 360×640 (wrong first).

## 2. Checklist

### Blocking: correctness (the subject's version of the physics block)

| Item | | Note |
|---|---|---|
| Final answer correct and matches the teachers' answer | ✓ | Both names and all ten cells are the bank's words. |
| Every number, unit and sign correct | ✓ | Only counts (five rows, five marks, five countries); all checked. |
| Each wrong option a real mistake; nudge names it without giving the answer | ✓ | Transhumance (movement for type), dairy/mixed (cattle on a farm), grain/dairy lists (neighbour lists). Shifting cultivation is weak but justified in analysis (the "subsistence" link). |
| Figures right | n/a | No figure. |
| Every part covered and on the copy | ✓ | Identify (two naming lines) + compare (five rows). |

### Blocking: the student's experience

| Item | | Note |
|---|---|---|
| No ask's answer visible before it is asked | ✓ | Naming lines, the export/fence underlines and row 4 all come after the right answer. |
| Sir explains before each ask; bridges between asks | ✓ | Every ask scene has set-up; every post-answer scene opens with "Ab…" / "To…". |
| The student does the deciding steps | ✓ | Both names and 4 of 5 rows are the student's. (But see fix 1: in s03 Sir's set-up rules out both wrong options, so that one ask is hollow.) |
| No Devanagari on screen | ✓ | |
| Readable at 390×844 and 360×640 | ✓ | Stacked compare table reads well; long s07 options fit. Detailed screens are the screen reviewer's. |
| Nothing jumps or vanishes | ✓ | `sizeChanges` empty in all runs. |
| Reaches the end in all three runs | ✓ | |
| No invented exam year or source | ✓ | "Competency-based question · teachers' bank". |

### Important: quality

| Item | | Note |
|---|---|---|
| What Sir says is written as he says it | ✗ | s04: three sentences (≈20 s) on an empty section; Kabir's copy appears only at 3.3 (screens 390x844 `25_1-0-s04`, `26_1-0-s04`). Fix 3. |
| Hinglish sounds like a teacher; English words where a teacher would use them | ✗ | s04 examine line-2 nudge "chalte **raaste** par" (lesson-rules table: raasta → path); s02 shifting nudge "**fasal ki kheti** hai, **jungle saaf karke**" and "**khet** hain ya **jaanwar**" sound translated next to the rest of the script; "NCERT kehti hai" (s01) vs "NCERT … ginata hai" (s07), one gender in one lesson. Fix 4. |
| Ask is the last sentence of a short scene; prompt one short line; options short | ✓ | s07 options are long (73 to 96 characters) but they are NCERT's lists and fit. |
| Praise = word + reason; nudges end "phir socho/dekho" | ✓ | |
| Ask kinds vary; correct position varies; 3 to 7 asks | ✓ | mcq · mcq · examine · mcq; right answer at C, B, A; 4 asks. |
| Bridging after answers | ✓ | |
| The trap told in context, in red, once | ✗ | There is no red item anywhere on the board. The trap the hook promises (sheep against cattle in the Animals row) is only spoken in s06 sentence 3. Fix 2. |
| Exam sheet shows the marking steps in order with marks | ✓ | The copy is the board: naming line, five rows with 1 each. (Ticks gather at the foot of the table, not beside each row: a player matter, see note A.) |
| Length fits the marks | ✓ | 7.0 min, inside the 5-mark range but near its top (7.3 min). Fix 5 trims a repeat. |
| Pointless asks banned (lesson-rules §3) | ✗ | s03: Sir's set-up (s03 sentences 1 to 2) says students wrongly write dairy, then defines dairy (milk) and mixed farming (crops + animals); with s01's "subsistence ya commercial", the two wrong options are ruled out before the card opens and the student only taps what is left. Fix 1. |
| A wrong nudge never gives the answer | ✓ | Examine nudges lean (line 5 "Variety kis side milegi") but leave the decision to the student. |
| s04 set-up says what really happens | ✗ | s04 sentence 2: "kahin **ek** jaana pehchaana word dekh kar decide kar diya" says Kabir slipped once, but three of his six lines are wrong. A student who finds one ✗ stops looking. Fix 3. |

### Important: variety

| Item | | Note |
|---|---|---|
| `compare.json` clean | ✓ | No other Ch 4 lesson yet; both geography peers differ in hook, ending, kinds and positions. |
| `style` and `device` honest | ✓ | `common-mistake` hook and `recap-trap` ending are what the lesson does; `be-the-examiner` is real. s07 `next-step` is a staple label for what is really choosing NCERT's list: acceptable. |
| Signature interaction chosen because it teaches | ✓ | The examine on Kabir's six phrases is the "which side" decision the marks depend on; the switch from the plan's `sort` is written up in `plan.md`. |
| Hook, opening, closing, real-life differ in the chapter | ✓ | First lesson of Ch 4. `recap-trap` is the most used ending in the library (8) but fits. |
| Explanation device chosen for this question | ✓ | |

### Geography reviewer's list (guide §7)

| # | | Note |
|---|---|---|
| 1 Map / pointing without figure | ✓ | No map; places are only named. |
| 2 Heading alone / no sentence about the case | n/a | Table format. |
| 3 Marks follow the bank's note | ✓ | 1 a row, naming line unmarked. |
| 4 "Any four" with a spare | n/a | "Any five", bank writes five. |
| 5 Comparison: table, Basis, no repeat, cells unshortened | ✓ | Stacked layout shows each basis as a band; cells equal the bank. |
| 6 `%` / per cent | n/a | |
| 7 Figures and commas | n/a | |
| 8 Names | ✓ | Eurasia, Madagascar, South-west Africa as the bank. |
| 9 Fact not NCERT's | ✓ | Word cards are glosses, not copy. |
| 10 MCQ answer line | n/a | |
| 11 Source-based | n/a | |
| 12 Two views | n/a | |
| 13 Diagram curve | n/a | |
| 14 Ask tests recall of a figure / Sir reads a table aloud cell by cell | ✓ | s07 is recall of a list, but its wrong options are the chapter's real neighbour lists. Sir paraphrases rows, does not read every cell. |

## 3. Notes (no lesson change)

A. [player] In a `stack` compare table the five "✓ 1" ticks pile up in one strip at the table's foot (360x640 `46_2-1-s06`, `50_2-2-s07`), not beside each row. Same note as the examiner; for KNOWN-ISSUES.md.
B. [guide] `subjects/geography/guide.md` §3 still says "a stacked layout for long cells is not built yet"; `schema.md` now has `"stack": true`. Refresh the guide.
C. Hook text "**Most** students write exactly that…": nothing backs "most". Optional: "**Many** students…".

Content verdict: FIX

1. **s03, the set-up gives the answer away (pointless ask).** Replace sentences 1 and 2 so Sir points at the clue without disposing of the options; the dairy and mixed definitions already sit in their wrong nudges.
   - say[1] → hi "Peter ke paas only cattle hain, aur wo bhi ek permanent farm par." · dev "पीटर के पास ओनली कैटल हैं, और वो भी एक परमानेंट फ़ार्म पर।" · en "Peter has only cattle, and that too on a permanent farm."
   - say[2] → hi "Par type cattle se decide nahi hota, dekho animals se kya banta hai aur wo kiske liye hai." · dev "पर टाइप कैटल से डिसाइड नहीं होता, देखो एनिमल्स से क्या बनता है, और वो किसके लिए है।" · en "But the type is not decided by the cattle; see what the animals give and whom it is for."
   - Keep say[0] and say[3]. Re-time the underlines: `c2one` at 1.35, `c2perm` at 1.75.
   - Optional: move the "bahut bachche dairy likh dete hain" warning into the dairy nudge's first line ("Only cattle dekh kar dairy? Dairy farming milk ke liye hoti hai.").
2. **s06, the trap is never on the board in red.** Add after the row-3 reveal: `{"type": "write", "wrap": true, "color": "red", "text": "Sheep and cattle appear on both sides, so 'sheep against cattle' is not a difference.", "at": 3.45}` (85 characters), timed to "sheep versus cattle likhne par" in sentence 3. Screen reviewer to confirm it lands under the table at 360×640 without pushing row 3 off screen.
3. **s04, misleading set-up and an empty board.** say[2] → hi "Kabir ne nomadic herding ke column ke liye chhe phrases chune, par kuch lines sirf ek jaana pehchaana word dekh kar daal di." · dev "कबीर ने नोमैडिक हर्डिंग के कॉलम के लिए छह फ़्रेज़ेज़ चुने, पर कुछ लाइन्स सिर्फ़ एक जाना पहचाना वर्ड देख कर डाल दीं।" · en "Kabir chose six phrases for the nomadic herding column, but he put some lines there only because of one familiar word." Move the `copy` item's `at` from 3.3 to 2.4 so Kabir's lines appear as Sir names him.
4. **Language (hi and dev both):**
   - s04 examine line 2 nudge say[1] → "Fence ek permanent place par lagti hai ya moving path par, phir socho." · "फ़ेंस एक परमानेंट प्लेस पर लगती है, या मूविंग पाथ पर, फिर सोचो।" · en "Is a fence put up at a permanent place or on a moving path; think again."
   - s02 option `shift` say[0] → "Shifting cultivation crops ki farming hai, forest clear karke." · "शिफ़्टिंग कल्टिवेशन क्रॉप्स की फ़ार्मिंग है, फ़ॉरेस्ट क्लियर करके।"; say[1] → "Tenzin ki family ke paas fields hain ya animals, phir dekho." · "तेनज़िन की फ़ैमिली के पास फ़ील्ड्स हैं या एनिमल्स, फिर देखो।"
   - s01 say[3] "NCERT kehti hai" → "NCERT kehta hai" (dev "एन सी ई आर टी कहता है"), to match s07's "ginata hai".
5. **s01, cut the repeat (length).** say[0] and say[1] retell both cases, and s02 and s03 tell them again with the underlines. Delete them; s01 then opens on "Question do kaam maangta hai…". Re-time the highlights: `typ` at 0.45, `five` at 0.8. Saves about 10 s of a main path that sits near the 5-mark ceiling.
6. **End, transhumance said twice.** Sentence 1 and the tail of sentence 3 both say it. Sentence 1 → hi "Pehla trap, transhumance movement hai, type nahi, copy par type ka naam likho, nomadic herding." (dev "पहला ट्रैप, ट्रांसह्यूमेंस मूवमेंट है, टाइप नहीं, कॉपी पर टाइप का नाम लिखो, नोमैडिक हर्डिंग।"). Sentence 3 → hi "Teesra, sheep aur cattle dono sides par hain, isliye fark variety aur only one type ka hai." (dev "तीसरा, शीप और कैटल दोनों साइड्स पर हैं, इसलिए फ़र्क़ वैरायटी और ओनली वन टाइप का है।"; en "Third: sheep and cattle are on both sides, so the difference is variety against only one type."). Set `card_at` to 1.35 and `remember_at` to [1.75, 2.45, 3.3].

After the fixes: rerun `validate.py`, `compare.py`, `build.py` and the three `test.js` runs.
