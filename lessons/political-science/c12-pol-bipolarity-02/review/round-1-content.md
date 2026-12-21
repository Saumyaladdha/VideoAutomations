# Content review, round 1: c12-pol-bipolarity-02

Lesson: Shock Therapy: the best way? (Political Science, Class 12, The End of Bipolarity, teachers' bank Q3, 2 marks, opinion-or-evaluation, format `points`).
Read: review-checklist, lesson-rules, exam-first, subjects/political-science/guide.md (sections 1, 2, 7), question.json, lesson.json, script.md, analysis.md, plan.md, validate.json, compare.json, the sibling lessons -01 and -03, test reports and screens at 360×640 (s02 ask, s04 ask, s05).
Earlier rounds: none (no `review.md` or `review/` before this one).

## Re-solve and checks (Python)

- The verdict lines s03 joined = the bank's "Ans." line without the label: **True**.
- Point 1 text = bank text: **True**. Point 2 text = bank text: **True**. Headings "Economic collapse:", "Social hardship:" (2 words each, colon).
- Question card with the marks removed = question.json text: **True**.
- Point 1 split per guide: first sentence 124 characters, second sentence 97 characters (fits `point.text` 200 and `write wrap` 110). In the lesson the whole body (222 characters) sits in one `point` block.
- Years: December 1991 (s01, s04 wrong-answer line), 1999 below 1989 (NCERT: "The real GDP of Russia in 1999 was below what it was in 1989"): correct direction, said in full in voice.
- Marks: 1 + 1 = 2; no mark on the verdict lines. Matches CBSE's 1 + 1 split.
- Main path: 362 spoken words, about 157 s at 2.3 words/s (limit for 2 marks: 80 to 165 s). Asks: 2 (`two`, `mcq`), right option at positions 2 and 3.
- Tests: 1280×720, 390×844, 360×640-wrong all finished, no errors. validate: 0 errors, 0 warnings. compare: 0 errors, 3 variety warnings.

## Blocking: correctness

- ✓ The answer is the teachers' model answer: verdict "No", then the two headed points, words unchanged; quote marks kept on ‘the largest garage sale in history’; "ruble", "Russia’s".
- ✓ Every year in board and voice is correct (guide §7 item 1).
- ✓ Wrong options are real mistakes: Meera (the plan of Shock Therapy taken as proof it worked), Both (no side), "industries sold cheap + garage sale" (one idea twice), "stagnant Soviet economy + Gorbachev’s reforms" (the wrong period, before December 1991; "Soviet", not "Russia"). No nudge gives the answer.
- n/a Figures.
- n/a Multi-part.
- ✗ **The copy as the guide sets it for this very question (guide §2, Q3; §2 "a long one is split: the first sentence in the `point`, the rest as wrapped lines, the mark on the last line"; plan §1 blocks 3 and 4).** s05: point 1 carries all 222 characters in `point.text` (cap 200) with the mark on the point. The plan and the guide both put the ruble/GDP sentence on its own `write` + `wrap` line carrying the mark. validate.py did not catch the 222 > 200. → Fix 1.

## Blocking: the student's experience

- ✓ No ask has its answer on the board before it is asked (the verdict appears only inside Kabir's copy, as an option; s04 has no reason text on the board before the answer).
- ✓ Sir explains before each ask: s01 sets up "judgement = Yes or No" before ask A; s04 sets up "two marks, two reasons, not any two true facts" before ask B.
- ✓ The student makes both mark decisions (verdict, the pair of reasons). Sir dictates wording only (asking for it would test memory: guide §7 item 13).
- ✓ No Devanagari on screen (`dev` is voice only).
- ✓ Screens readable at 360×640 (s04 options fit on two lines each; s05 point fits). One timing issue in s02, see Important.
- ✓ Nothing vanishes; board only grows.
- ✓ All three test runs finished.
- ✓ No invented year or source: "Competency-based question · teachers' bank".

## Subject reviewer's list (guide §7)

1 ✓ years · 2 ✓ verdict first ("No, …") · 3 ✓ headings 2 words with colon · 4 ✓ two points · 5 ✓ 1 + 1, none on verdict · 6 ✗ sentences not reworded, but point 1 not split as the guide requires (Fix 1) · 7 n/a · 8 n/a · 9 ✓ the turn ("after the disintegration", "can it be called") is used in both asks · 10 ✓ USSR/Soviet before 1991; "Russia’s real GDP in 1999 … 1989" is NCERT's own wording · 11 ✓ quote marks kept · 12 ✓ nothing sharpened · 13 ✓ no memory-of-wording ask · 14 ✓ Sir takes no side of his own; the verdict is NCERT's and the teachers' · 15 ✓ not a map or cartoon; source label correct.

## Important: quality

- ✗ **What Sir says is written when he says it.** s05: the whole point 1, including "The value of the ruble fell sharply … 1999 … 1989", appears at 0.3 with the tick "1", while Sir reaches the ruble line only at sentence 2 ("Phir tumhari line: ruble sharply gira…"). "Phir tumhari line" then refers to a line already on the board. Fixed by Fix 1. (Point 2 in s06 is one block by the guide, accepted.)
- ✓ Sir's Hinglish mostly sounds like a teacher, with English for the scoring terms (verdict, judgement, transition, reasons, heading). One sentence reads translated: s04 sentence 1 "Par har do sach facts dono marks nahi dilaate." → Fix 4.
- ✓ Each ask is the last sentence of a short scene; prompts are one line; options short (s04 options 47 to 60 characters, two lines each at 360×640).
- ✗ (minor) s02: at 360×640 the ask card opens while Kabir's copy is still being written (test/360x640-wrong/09_ask-s02.png shows "Its results: rui…", "for the econo…"). Sir's scene is two short sentences, so the student is asked to judge before both copies are on the board. → Fix 5.
- ✓ Praise is a word plus the reason; every wrong nudge ends "phir socho". (minor) Both praise lines open with "Sahi" ("Sahi faisla!", "Sahi jodi chuni!"); the plan asked for two different openers. → Fix 6.
- ✓ 2 asks, kinds differ (`two`, `mcq`), right option at positions 2 and 3; 2 asks is the exam-first maximum for 2 marks.
- ✓ Bridging after answers: s03 banks Kabir's verdict into the copy; s04 next step "Explain"; s05/s06 take the reasons in the order of the right pair; end recalls both decisions.
- ✓ The trap (a definition in place of a judgement) is named in context at the read step (s01) and confirmed at the end; no red line needed in this format.
- ✓ The copy on the board shows the marks beside the two points (copy-on-board, no separate sheet).
- ✓ Length fits the marks (about 157 s main path).

## Important: variety

- ✗ **compare.json warnings not addressed in plan.md**, and the overlap with `c12-pol-bipolarity-03` is closer than the warnings say:
  - Ask A here = two students' copies side by side, options "Meera / Kabir / Both", device `compare-answers`. Lesson -03 s03 = two students' copies (Riya, Aman), options "Riya’s point / Aman’s point / Both points", device `compare-answers`, and its hook is built on the same two students.
  - Hook and intro tell the same story in both lessons: here "Every line true, and still no marks" / "ek student ne sirf sahi lines likhin, phir bhi dono marks kat gaye. Ghabrao mat, … chalo saath me dekhte hain."; in -03 "Both facts are in NCERT. Whose point scores?" / "Ghabrao mat, …" / "… marks sirf ek ko mile, chalo saath me dekhte hain kyon." Same chapter: never the same hook or opening (lesson rules; variety.md).
  - (The `why` warning is stale: -03 now uses `predict-then-see` and `next-step`, not `why`.)
  → Fix 2 and Fix 3.
- ✓ `style` and devices are honest (`compare-answers` is what ask A does; `why` is what ask B does).
- ✓ The special interaction (`two`) teaches: the guide names it for this pattern and "Both" is a real mistake here.
- ✓ The ending (`what-if-challenge`, "Explain any two consequences") differs from -01 (real-life-link) and -03 (next-topic-link).

## Content verdict: FIX

1. **[Blocking] s05, split point 1 as guide §2 (Q3) and plan §1 require.** Replace the single `point` with two items, nothing between them:
   - `{"at": 0.3, "type": "point", "n": "1.", "head": "Economic collapse:", "text": "The large state-controlled industries were sold at throwaway prices in what was called ‘the largest garage sale in history’."}` (no `mark`);
   - `{"at": 2.25, "type": "write", "wrap": true, "text": "The value of the ruble fell sharply, and Russia’s real GDP in 1999 was below what it was in 1989.", "mark": "1"}` (mid sentence 2, "Phir tumhari line: ruble sharply gira…").
   Words unchanged (joined, they equal the bank's text). Rerun validate, compare, build and the three tests; check that the subject check still counts point 1 as a marked point.
2. **[Important, variety] Change the hook text and intro so they no longer repeat -03's "true facts, but marks lost / ghabrao mat / chalo saath me dekhte hain" frame.** Keep `hook: surprise`. Suggested: hook text "You know what Shock Therapy was. This question does not ask that. Its first word decides both marks."; intro (2 sentences) "Is answer ka pehla word hi decide karta hai ki marks milenge ya nahi." / "Wo word kya hoga, aaj tum khud decide karoge." Then in s01 sentence 2 replace "Marks us student ke kate jisne bas likha ki Shock Therapy kya thi." with "Jo bas likhta hai ki Shock Therapy kya thi, uske marks yahin kat jaate hain." (update `dev` and `en` to match.)
3. **[Important, variety] Address the `compare-answers` overlap with -03 in plan.md §6:** either keep ask A as `two` (the guide names `two` for this pattern; -03's ask is an `mcq` on two points, this one judges two verdicts) and write that justification, or, if the orchestrator prefers one lesson to drop the device, switch ask A to the guide's other recommendation for opinion-or-evaluation: `mcq` with `bet` on the verdict (Yes / No / Both sides), keeping the same nudges. Coordinate with -03, which is being revised at the same time.
4. **[Minor, language] s04 sentence 1:** "Par har do sach facts dono marks nahi dilaate." → "Par koi bhi do sach facts likh do, to dono marks nahi milte." (`dev`: "पर कोई भी दो सच फ़ैक्ट्स लिख दो, तो दोनों मार्क्स नहीं मिलते।"; `en`: "But writing any two true facts does not earn both marks.").
5. **[Minor, timing] s02:** the ask opens before Kabir's copy finishes writing at 360×640. Move the `students` block to `"at": 0.1`, and add one sentence before the question: "Dono copies dhyaan se padho." (`dev`: "दोनों कॉपीज़ ध्यान से पढ़ो।", `en`: "Read both copies carefully."). The main path stays under 165 s (about 158 s).
6. **[Minor, praise variety] s04 right-answer line:** "Sahi jodi chuni!" → "Wah!" as its own entry (as the plan asked), keeping the two reason sentences after it.
