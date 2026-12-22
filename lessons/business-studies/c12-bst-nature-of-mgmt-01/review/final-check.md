# Final check: c12-bst-nature-of-mgmt-01 (1 mark, case MCQ: effective or efficient)

Checked: `lesson.json` of 21 Dec 2026, 18:35; screenshots of 19:02 (they match this lesson.json). Rules version 2. The checker did not write the lesson.

**Earlier review (`ask-review-1.md`): fixes 1, 2 and 3 were applied.** The tap-the-words ask is removed. Before the paper's MCQ the board holds only the two definitions; the proof lines, the figure and both stamps come after the answer. The nudges for (A) and (D) point to the case. Fix 4 was optional and not taken (one ask is right for 1 mark); fix 5 fell away with the removed ask.

**The owner's complaints on the old figure:** the "EFFECTIVE ✓" stamp is now beside the row of month boxes, not over it; there are no clip-art icons; the figure is two labelled rows (Time, Cost). One thing may still be called an empty box: see fix 3.

## The ask

| Scene | Kind | On the board and said before it | Verdict | Why |
|---|---|---|---|---|
| s01 | mcq, the paper's 4 options | Question card (case one tap away); the two definitions in the teachers' words. No verdict, no figure | pass, with two give-aways to remove | It is the paper's own question and the whole mark; applying two definitions to the case is the step. Letters, order and wording equal the paper; (C) equals the teachers' answer. But the hook reads the case for the student, and the nudge for (B) names the answer (fixes 1 and 2). |

I did not fail the order "definitions, then the MCQ": the earlier review asked for it, the definitions are the book's words, and the options' everyday meaning would let an outsider answer a cold MCQ just as well.

Checked: both definitions and both proof lines equal the teachers' answer; "₹ 2,00,000 more than the budget of ₹ 12,00,000" is the case's own figures, no sum is made; the extra box in the figure is 28 of 168 units wide, which is 2 ÷ 12 of the budget bar (Python: 0.1667 both ways). Praise 11 words with the option's letter and words; nudges 18 words or fewer, ending "phir socho"; no sentence over 16 words.

## The screens

Looked at: the contact sheets of `360x640-wrong` and `1280x720`, and single screens 03, 09, 10, 11 (360), 07 (390) and 07 (1280).

- `360x640-wrong/10_1-0-end.png`: the "Earlier boards · 2" tab covers the figure's label "Planned: 6 months" while the end is spoken (the figure is pinned at the top of the board, under the tab). It does not happen at 390x844 or 1280x720.
- `360x640-wrong/09_1-0-s02.png`: the pink box at the end of the budget bar is empty; its label "+ ₹ 2,00,000" sits below it. The old figure was called weird for an empty box.
- `360x640-wrong/03_ask-s01.png`: the four options are fully visible, the definitions stay above the card, the case is one tap away ("Full question").
- End (`360x640-wrong/11_end.png`): model answer "Answer: (C) Effective but not efficient", 1 of 1; three remember lines; nothing cut at the right edge. No Devanagari, no draft tag.

## The numbers

- `validate.py`: PASS, 0 errors, 1 warning ("the lesson should open with Sir talking": it does, with the two definitions). Voice 43 s of 75 s, 1 ask, first ask at 16 s, longest talk 27 s.
- `test/*/report.json` at the three sizes: finished, and errors, overflow, hidden, sizeChanges and figure are all empty.

## Fixes

1. **Nudge for (B) hands over the answer.** "Yahan dono terms swap ho gaye" leaves nothing to think about: swap (B) and it is (C). Replace both sentences with one: "Board par definitions dekho: on time kaam kis term ki definition me hai, phir socho." (Look at the definitions on the board: which term's definition is about work done on time; think again.) One clip to record again.
2. **The hook reads the case for the student.** "Delivered on time, but ₹ 2,00,000 over the budget" is the answer in other words once the definitions are on the board. New hook: "A one-mark case: a deadline, a budget and four options. Two NCERT terms decide the option." Text only, no voice.
3. **Figure (`fig_project.py`).** (a) Fill the extra-cost box solid (the pink of its border) so it reads as an over-run of the bar, and centre "+ ₹ 2,00,000" under it. (b) Add about 18 units of empty space above the "Planned: 6 months" label (start the viewBox at y = −18), so the "Earlier boards" tab does not sit on it at 360x640.

Verdict: FIX

## Re-check after the fixes

Re-checked by a fresh reviewer (did not write or review this lesson before). `lesson.json` of 21 Dec 2026, 19:25; screenshots of 19:26 to 19:27 (they match it). `s01_w1.mp4` is newly recorded (19:26).

**The three earlier fixes were applied.**

1. The nudge for (B) is now one sentence: "Board par definitions dekho: on time kaam kis term ki definition me hai, phir socho." It has 16 words and a clip of 6.97 s.
2. The hook is the new text.
3. The figure is fixed:
   - The extra-cost box is filled crimson. Its label "+ ₹ 2,00,000" is centred under it at x = 246, the middle of the box from 232 to 260.
   - The viewBox starts at y = −18.
   - "Planned: 6 months" is clear of the "Earlier boards" tab (`360x640-wrong/10_1-0-end.png`, `09_1-0-s02.png`).

**Numbers.**
- `validate.py`: PASS, 0 errors, and the same 1 warning as before ("open with Sir talking").
- Speech is about 1.1 min. Clips: intro 4.2 s, s01 13.0 s, s02 14.7 s, end 8.0 s; praise 6.95 s.
- All three `report.json` files are finished, and errors, overflow, hidden, sizeChanges and figure are all empty.

### The ask, judged fresh

| Scene | Kind | On the board and said before it | Verdict | Why |
|---|---|---|---|---|
| s01 | mcq, the paper's 4 options | The question card, then both definitions written and spoken: "Effectiveness means completing the given task (achieving the goal) **on time**" and "Efficiency means doing the task at **minimum cost** …". Then: "Now apply both to the case and tell me which option of the paper is right." | **fail** | The answer is on the screen before the ask (see below). |

Why the ask fails:

- **The outsider test.** The case says "completed its project **on time**" and "an **additional expense** of ₹ 2,00,000". With the two definitions written just above the card, a person who never opened the chapter only has to match words: "on time" sits in the effectiveness line and "cost" in the efficiency line, so the answer is (C). The one thing the mark tests, knowing which term is about the goal and time and which is about cost, is already written on the board. Recalling it is exactly where students lose this mark ((B), the swap, and item 4 of the subject guide's reviewer list: "efficient for effective").
- **Rule R7, give-away (1):** the ask "comes after Sir has … said the rule".
- **R7, give-away (3):** the nudge for (B), "Board par definitions dekho", points at the place where the answer is written.
- **The subject guide allows a cold ask here.** It allows "a gut call before anything is taught" only as "the prediction the lesson then proves". The paper's own MCQ, asked cold, is that prediction, and it is also exactly what the student meets in the exam, where no definitions are printed.
- **Why this differs from the earlier final check.** It kept "definitions, then the MCQ" because `ask-review-1.md` asked for that order, and because it judged that everyday English answers a cold MCQ just as well. I do not agree with the second point. The two words are commonly swapped, so the cold MCQ needs the chapter. With the definitions on the board, it needs nothing.

Checked and correct:
- Letters, order and wording are the paper's own; the key (C) equals the teachers' answer.
- The nudges for (A) and (D) point to the case and do not give the answer.
- The praise has 12 words, with the option's letter and words.
- No sentence is over 16 words.
- The proof lines and the answer line are the teachers' words.

### The screens

The `360x640-wrong` sheet, single screens 03, 09, 10 and 11 (360), the `1280x720` sheet and its `08_end.png`, and the `390x844` sheet.

**No screen fault.**
- The four options are fully visible.
- The case is one tap away ("Full question").
- The stamps sit in their own space.
- The end shows "MODEL ANSWER: Answer: (C) Effective but not efficient ✓ 1, Marks 1 of 1" with nothing cut at the right edge, at 360 and at 1280.
- There is no Devanagari and no draft tag.

One shared-player point, not this lesson: in `390x844/07_1-0-end.png` the "Earlier boards · 2" tab sits beside "THE ANSWER", on its rule line, while the board glides.

### Fixes

1. **s01: ask the paper's MCQ cold. The two definitions move to s02 and become the first line of each proof point, as in the teachers' answer.**
   - **s01 `say`** becomes two lines:
     - hi "Case padho: ek deadline, ek budget." / en "Read the case: a deadline and a budget."
     - hi "Effective aur efficient alag terms hain; paper ka kaunsa option sahi hai?" / en "Effective and efficient are two different terms; which option of the paper is right?"
   - **s01 `board`:** only the question card (`at` 0.05, sub "1 mark"). Delete the two definition `write` items from s01.
   - **The ask** keeps its prompt, its options with the paper's letters, the praise for (C), the nudges for (A) and (D) and the hint, unchanged.
   - **New nudge for (B)**, because the board no longer has definitions: hi "Kaam on time hua, par cost zyada lagi: kaunsa term time ka hai, kaunsa cost ka, phir socho." / en "The work was on time but cost more: which term is about time and which about cost? Think again." (18 words). It does not say "swap" and does not name either term's meaning.
   - **s02 `say`** becomes five lines:
     - (new) hi "Proof me pehle book ki definition: effectiveness matlab given task on time complete karna." / en "The proof starts with the book's definition: effectiveness means completing the given task on time."
     - (kept) hi "Target six months tha, kaam on time hua, isliye effective." / en "The target was six months and the work was done on time, so it was effective."
     - (moved from s01) hi "Efficiency matlab task minimum cost me karna, resources ke right use se." / en "Efficiency means doing the task at minimum cost, with the right use of resources."
     - (kept) hi "Budget barah lakh tha, do lakh zyada spend hue, isliye not efficient." / en "The budget was twelve lakh and two lakh more was spent, so it was not efficient."
     - (kept) hi "Phir answer line: option C ke poore words; mark isi par hai." / en "Then the answer line with the full words of option C, because the mark is on this line."
   - **s02 `board`**, in this order, with the `at` values re-timed to the five lines:
     1. fig `project`
     2. write "**Effectiveness** means completing the given task (achieving the goal) on time." (blue, wrap), during line 1
     3. show `flag`
     4. write "The team finished the software within six months, so it was **effective**."
     5. show `stE`
     6. write "**Efficiency** means doing the task at minimum cost, with the right use of resources." during line 3
     7. show `bud`, `out` and `extra`
     8. write "The team spent ₹ 2,00,000 more than the budget of ₹ 12,00,000, so it was **not efficient**."
     9. show `stN`
     10. write the green answer line with mark 1
   - **Clips to record again:** `s01`, `s01_w1` and `s02`, and nothing else. Then run `validate.py` and check that the first ask is within 20 s (about 4 s of intro plus about 5 s of s01) and that voice is within 75 s.
   - Then build, run the three screen tests and export `script.md` again.
   - **At 360x640, check:**
     - s01's ask opens with the question card in view or one tap away.
     - In s02 the answer line is not under the end card.
     - The figure's stamps are still clear.

Verdict: FIX

## Second re-check

Re-checked by a fresh reviewer (did not write or review this lesson before). `lesson.json` of 21 Dec 2026, 21:19; `script.md` 22:44; build and the three screen runs 22 Dec 2026, 11:16 to 11:17, so the screenshots match this `lesson.json`. Recordings: `s01`, `s01_w1` and `s02` are new (19:47). All 9 clip hashes in `voice-meta.json` equal the hashes of the lesson's words now (`voice.current_hashes`), and the speech check ran after the recording (0 wrong). The writer's notes say "22:15" and name a screenshot `14_end.png`; the files show 19:47 for the voice and 21:19 for `lesson.json`, and the current run has `11_end.png`. This does not change the verdict.

**The fix was applied as written.**
- **s01 `say`:** the two lines of the fix, word for word.
- **s01 `board`:** only the question card (`at` 0.05, "1 mark"). No definition is written and none is said before the ask.
- **The ask:** prompt, options (A) to (D), praise, the (A) and (D) nudges and the hint are unchanged.
- **The new (B) nudge:** the fix's words in two sentences, 8 + 10 = 18 words, ending "phir socho".
- **s02 `say`:** the five lines of the fix.
- **s02 `board`:** fig, then the Effectiveness definition (0.39), `flag`, "…so it was effective", `stE`, the Efficiency definition (2.1), `bud`, `out` and `extra`, "…so it was not efficient", `stN`, and the green answer line with mark 1 (4.2). The definitions and proof lines are the teachers' words in `question.json`.

### The ask, judged fresh

| Scene | Kind | On the board and said before it | Verdict | Why |
|---|---|---|---|---|
| s01 | mcq, the paper's 4 options | Hook "A one-mark case: a deadline, a budget and four options. Two NCERT terms decide the option."; intro "Ek mark ka case, aur do book terms."; "Case padho: ek deadline, ek budget." / "Effective aur efficient alag terms hain; paper ka kaunsa option sahi hai?" Board: the question card only. | pass | Nothing on screen or in Sir's words says which term is about time and which about cost. That link is the step the mark tests and the swap students make, and the student now makes it cold, as in the exam. |

- **Outsider test.** The case gives one good fact ("on time") and one bad fact ("additional expense"). An outsider can narrow it to (B) or (C) but cannot choose between them without the chapter's meaning of the two terms. (C) is not "the only sensible option": (B), the swap, is the real mistake, and (A) and (D) are the "read only half the case" mistakes.
- **`"focus": "time"` does not give the answer away.** On every screen (`360x640-wrong/01`, `02`, `03`–`06`, `1280x720/01`, `390x844/01`–`04`) the case window only scrolls to "…completed its project on time by outsourcing a part of the project, leading to an additional expense of ₹ 2,00,000". It shows the case's own words, plainly, with no highlight, colour or mark on "on time". These are words the paper itself prints beside the options. Neither term's meaning is on screen. The window is better with it: without the focus, at 360x640, those facts would sit under the four-option card. The first sentence ("within six months") is one tap away: "Full question" at 1280 and 390, and the header's "See the full question" button at every size.
- **Give-aways.** None.
  - The hook, the intro, the section title "Two terms", the scene title and the prompt "The software development team is:" name no option and no meaning.
  - The (A) nudge ("Task complete hua, sahi." / "Case me 'additional expense' padho: cost minimum rahi kya, phir socho.") and the (D) nudge point to the case and leave the term link to the student.
  - The new (B) nudge ("Kaam on time hua, par cost zyada lagi." / "Kaunsa term time ka hai, kaunsa cost ka, phir socho.") does not say "swap" and does not give either term's meaning. It asks for exactly the recall the student got wrong.
  - The hint ("Dono terms alag check karo: pehle task, phir cost.") names the two things to check, not which term goes with which.
- **One right answer.** Letters, order and wording equal the paper. The key (C) equals the teachers' answer. It agrees with NCERT: effectiveness is completing the task, the goal, on time; efficiency is doing it at minimum cost.
- **Wording and length.**
  - Praise: "Sahi!" + "On time, par cost zyada: option C, Effective but not efficient." That is 12 words, with the option's letter and words.
  - Nudges: (A) 15, (B) 18 and (D) 16 words. No sentence is over 16 words.
  - Recorded lengths: (A) 6.4 s, (B) 7.1 s and (D) 6.2 s of speech; praise 6.2 s. These are at the limits, and `validate.py` accepts them.
- **Earns the mark.** It is the paper's own 1-mark question. `ask-review-1.md` fixes 1 to 3 were applied earlier. Fix 1 (definitions before the MCQ) was overturned by the re-check for the reason recorded there, and I agree with that.

### The numbers

- `validate.py`: PASS. 0 errors and the same 1 warning ("open with Sir talking": the intro and two s01 lines are spoken before the ask opens).
  - Voice: 48 s of 75 s.
  - Asks: 1 (1 or 2 allowed).
  - First ask at 11 s (20 s allowed).
  - Longest talk: 37 s (45 s allowed).
- **The figure:** the extra box is 28 ÷ 168 = 0.1667 of the budget bar, and 2 ÷ 12 = 0.1667 (Python).
- **`test/*/report.json` (360x640-wrong, 390x844, 1280x720):** finished. errors, overflow, hidden, sizeChanges, figure and figcut are all empty.

### The screens

**360x640-wrong.** Every screen, looked at one by one (00 to 11).
- **`00_0-0-s01`:** the first frame of s01. The question card comes in at 0.05 of the first line, and the card is in place when the ask opens (`01`).
- **`01`–`06` (the ask, the wrong (A), the nudge, the retry, the praise):** all four options are fully visible. The case window shows the facts above the card. No highlight.
- **`08`, `09` (s02):** the figure is clean, and both stamps sit in their own column.
  - The definitions come before each proof line.
  - In `08` the EFFECTIVE stamp and in `09` the NOT EFFICIENT stamp are still fading in (the test runs at 3x).
  - Nothing is under Sir's subtitle bar.
- **`10_1-0-end`:** the end card covers the last proof line and the answer line. This is a frame of the glide to the end board. `scEnd` calls `setBoard(endBoard)` before the end card opens, and `setBoard` pages down to the new board (`engine.js` `pageDown`). The "Earlier boards · 2" tab in this frame shows the end board is already set. The same frame is at 390 and 1280 (`07_1-0-end`). It is the shared player, not this lesson's layout.
- **`11_end`:** "Two terms, checked separately".
  - The model answer reads "Answer: (C) Effective but not efficient ✓ 1, Marks: 1 of 1", followed by the three remember lines and "5 XP".
  - Nothing is cut at the right edge, and nothing is under the end card.
  - The tab "Earlier boards · 2" is clear of the board.

**1280x720.**
- `01` (the ask): four options fully visible, "Full question" in view.
- `08_end`: the model answer wraps onto two lines inside its block, with the mark and "Marks: 1 of 1". Nothing is cut. The three remember lines are visible.

**390x844** (sheet and `07_1-0-end`): clean. At 390 the green answer line is in view on the s02 board.

No Devanagari and no draft tag on any screen.

**Shared-player points, not this lesson** (no fix asked here):
- After the right answer, the answer card docks lower and the last option, (D), is half under the control bar (`360x640-wrong/07_0-0-ask.png`, `390x844/04_0-0-ask.png`). The card also still says "Tap to answer"; that label is already in `KNOWN-ISSUES.md`. The ask is over by then, so it misleads no one.
- The end-glide frame described above.

### Optional polish (does not mislead a student)

- The figure label "Done in 6 months: on time" could read "Done within 6 months: on time". The case says "on time", that is within six months, not exactly six. The proof line already says "within six months".

Verdict: PASS
