# Content review, round 1: c12-pol-bipolarity-01

Reviewer: content-reviewer (fresh agent; did not write the lesson). Earlier rounds: none (`review.md` and `review/` were empty).

Read: review-checklist, lesson-rules, exam-first, `subjects/political-science/guide.md` (sections 1 to 7), question.json, lesson.json, script.md, analysis.md, plan.md, validate.json, compare.json, the three test reports, the 360x640 contact sheet, and the first scenes and endings of lessons 02 and 03.

## Re-solve (Python)

- Events by date: (ii) 1917, (i) 1985, (iii) November 1989, (iv) December 1991. Sorted: (ii), (i), (iii), (iv).
- Options checked against that order: (A) no, **(B) yes**, (C) no, (D) no. Exactly one match, and it is the teachers' (B).
- Board line `1917 → 1985 → November 1989 → December 1991` and the voice ("unnees sau satrah ... December unnees sau ikyaanve") agree with the bank's reason line. Answer line `Answer: (B) (ii), (i), (iii), (iv)` has the full string, green, mark 1 (guide 7.7 ✓).
- Shuffle [2, 0, 3, 1] puts the cards as (iii), (ii), (iv), (i); no card is in its own place ✓.
- Main path (intro + scenes + right-answer lines + end): 229 words, about 100 s at 2.3 words/s. At the 1-mark limit, under the 112 s fail line.
- NCERT facts used: Wall broken 9 November 1989; the Soviet Union under Gorbachev did not intervene in East Europe; Russia took the USSR seat in the UN Security Council after December 1991. All correct.

## Checklist

### Blocking: correctness (the subject's equivalent of "physics")
- ✓ Final answer correct and matches the teachers' (B).
- ✓ Every year on the board and in the voice is correct (guide 7.1).
- ✗ Wrong options and nudges name the mistake without giving the answer: **s02** nudge for line (iii) hands over the deciding pair; **s03** nudge for (C) says the middle pair is swapped, which is the answer. Fixes 1 and 2.
- n/a Figures (none; the plan's reasons hold).
- ✓ The single part is covered; the copy is on the board.

### Blocking: the student's experience
- ✗ No ask has its answer visible before it is asked: the **USSR word card** (openable before Ask 1) says "Its birth and its disintegration are two of the four events", i.e. (ii) first and (iv) last. It is also loose: the Revolution of 1917 came before the USSR was formed. Fix 3.
- ✓ Sir explains before each ask; s03 opens with a bridge ("Ab order copy me hai, aur mark option ka hai").
- ✓ The student does the order and picks the option, the only mark step.
- ✓ No Devanagari on screen (contact sheets show Roman Hinglish subtitles and English board).
- ✓ Readable at 390x844 and 360x640 (report: no overflow, no hidden, no size changes; 360 sheet looked at). Detailed screen review is the screen-reviewer's.
- ✓ Nothing jumps or vanishes (sizeChanges empty).
- ✓ All three test runs finished, no errors.
- ✓ No invented exam year or source ("Competency-based question · teachers' bank").

### Important: quality
- ✓ What Sir says is written as he says it (marks on the card in s01, slots block at s02 sentence 0, years at `ok:2.1`, answer at `ans`).
- ✓ Hinglish sounds like a teacher; English words where a Hinglish teacher uses them (order, option, match, event, intervene). Years said in full.
- ✓ Each ask is the last sentence of a short scene; prompts are one line; options are the printed strings.
- ✓ Praise is a word plus the reason; nudges end "phir socho." / "phir dekho." (both allowed by lesson-rules line 78).
- ✓ Two asks, two kinds (order, mcq), allowed for 1 mark by the guide. The correct option stays at (B) because the options are printed in that order.
- ✓ Bridging after Ask 1 (bank: years line) and into Ask 2 (next step + caution).
- ✓ Trap told in context: "broken, not built" in s01; the B/C look-alike in s03. Spoken, no red line; acceptable here because the copy is four slot rows and an answer line, and the guide's Q1 copy has no red line.
- ✓ The copy shows the mark on the answer line only (CBSE: 1 mark on the answer).
- ✓ Length fits the marks (exam-first: about 100 s for 1 mark).
- ✗ Guide 7.6, teachers' words shortened: slot row `(i) Gorbachev became Gen. Secretary` cuts "General". The writer did it because a `slots` row cannot wrap (plan, Needs). Not fixable inside this lesson. Fix 4.

### Important: variety
- ✓ compare.json: 0 errors, 0 warnings.
- ✗ `style.hook: predict` is only half honest: the intro asks the student to guess an option and says "dekhte hain, guess tikta hai ya nahi", but no line ever returns to the guess. Fix 5.
- ✓ `order` fits: the question's own verb is "arrange", and the guide names `order` for the time-order MCQ. Part titles are named for this question.
- ✓ Hook, ending and special interaction differ from 02 (surprise, what-if-challenge, two) and 03 (two-students, next-topic-link, sort).
- Note: s01 opens "Question kehta hai, ..." and 02's first scene opens "Question kehta hai: ...". Different topics, so not a rule break; optional fix 6.

### Subject reviewer's list (guide section 7)
1 ✓ years · 2 n/a · 3 n/a · 4 n/a · 5 ✓ mark only on the answer line · 6 ✗ "Gen." (fix 4) · 7 ✓ full string · 8 n/a · 9 ✓ "became", "broken" read at s01 · 10 ✓ "Soviet Union"/"U-S-S-R" before 1991, "Russia" only after December 1991, no dots · 11 n/a · 12 n/a · 13 ✓ no year shown before Ask 1 (except the word-card leak of order, fix 3) · 14 ✓ no side taken · 15 ✓ not a map or cartoon.

## Fixes

1. **[Blocking] s02, Ask 1, nudge for line (iii) "fall of the Berlin Wall".** It says "Gorbachev ke time me Soviet Union ne intervene nahi kiya", which tells the student (i) comes before (iii): the one pair the question tests. Replace both sentences with:
   - hi: "Wall tabhi gir sakti thi, jab East Europe par Soviet control dheela pada." / en: "The Wall could fall only when Soviet control over East Europe loosened."
   - hi: "Wo dheel jis event se aayi, wo pehle aayega, phir socho." / en: "The event that brought that loosening comes first; think again."
   (Still true as a first tap and as a second tap. Keep `ok_say` sentence 1 as it is: the reason belongs there.)
2. **[Blocking] s03, Ask 2, nudge for (C).** "Dono ends sahi hain, par beech ka pair swap ho gaya hai" gives the answer (swap C's middle and you get B). Replace with:
   - hi: "Dono ends copy se match karte hain, par mark chaaron numbers ka hai." / en: "Both ends match the copy, but the mark needs all four numbers."
   - hi: "Is option ke beech ke do numbers, copy ki row two aur row three se milao, phir socho." / en: "Match this option's middle two numbers with rows two and three of the copy; think again."
3. **[Blocking] Word card "USSR", third field.** "Its birth and its disintegration are two of the four events" reveals first and last before Ask 1, and the Revolution (1917) is not strictly the USSR's birth. Replace with: "Event (iv) is its disintegration." (no order, no year).
4. **[Important, shared player] Slot row "(i) Gorbachev became Gen. Secretary".** Teachers' words shortened (guide 7.6) because `slots` rows cannot wrap. Do not change the lesson now; add an entry to `pipeline/KNOWN-ISSUES.md` ("slots rows need wrap or a smaller hand for rows over about 35 characters; c12-pol-bipolarity-01 uses 'Gen.' for 'General'") and restore "General Secretary" when the player supports it.
5. **[Important] Pay off the `predict` hook.** s03, option (B) praise, sentence 1: replace "B aur C sirf beech ke pair me alag hain, aur hamare order me event one, three se pehle hai." with "Guess C tha? Wahi trap tha: B aur C sirf beech me alag hain, aur hamare order me event one, three se pehle hai." (en: "Did you guess C? That was the trap: B and C differ only in the middle, and in our order event one comes before three."). About +4 words on the main path; stays under the 112 s fail line. Rerun validate to confirm.
6. **[Optional] s01 sentence 0** opens like 02's first scene ("Question kehta hai"). If desired: "Command do hissoon me hai: chaar events chronological order me arrange karo, aur correct option choose karo." (keep the `ord` and `opt` mark timings).

After fixes 1, 2, 3 and 5: rerun `validate.py`, `compare.py`, `build.py` and the three `test.js` runs (the new (C) nudge is longer; check the 360x640 nudge bubble).

Content verdict: FIX
1. s02 (iii) nudge gives away Gorbachev-before-Wall: rewrite (fix 1).
2. s03 (C) nudge says "middle pair swapped": rewrite (fix 2).
3. USSR word card leaks first and last event: rewrite (fix 3).
4. Log the slots-wrap limit ("Gen.") in KNOWN-ISSUES.md (fix 4).
5. Pay off the predict hook in the (B) praise (fix 5).
6. Optional: vary the s01 opening (fix 6).
