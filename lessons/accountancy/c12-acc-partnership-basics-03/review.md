# Review: c12-acc-partnership-basics-03

Round 1 reports: `review/round-1-examiner.md` (FIX, 4 fixes), `review/round-1-content.md` (FIX, 6 fixes), `review/round-1-screen.md` (FIX, 3 fixes).

## Changes made (round 1)

Where two reviewers disagreed, the examiner and the teachers' model answer won, as instructed.

### Examiner

1. **s12, period line on the Partners' Capital Accounts.** Added `"period": "for the year ended 31st March, 2025"` to account `c1`. It shows under the title at all three sizes. The content reviewer had accepted the missing period (the bank's page has none), but the examiner, guide §2 Q6 and §7 item 2 win.
2. **Hook, intro sentence 2, end sentence 1: the "every figure" claim.** Replaced with the examiner's texts: "One line of the question changes the net profit, the commission and every share" (hook); "Aur question ki ek hi line net profit, commission aur har partner ka share badal deti hai, chalo use saath me dhoondhte hain." (intro); "Dekha, 6 me se 5 marks do accounts par the, aur ek hi line ne net profit, commission aur har share badal diya." (end). `dev` and `en` match. These replace content fix 3, which covered the same three places with different wording.
3. **s08, distractor label.** The option is now "₹ 1,92,500: after other appropriations". It fits on one line at 390 × 844. **Content fix 4 (change it to "₹ 1,88,000: after interest, salary") was not applied**, because it conflicts with this fix and the examiner wins. Its concern, that ₹ 1,92,500 contains + ₹ 4,500 and so settles ask s09 early, is weak: the label does not say interest on drawings is added, and the student cannot see that without reverse-calculating. "After other appropriations" is the real mistake a student makes, and the existing nudges ("baaki appropriations ke baad") already name it.
4. **s14, check line.** Changed to "Checks: both accounts tally (Appropriation A/c ₹ 3,24,500). Loan interest ₹ 3,000 is in Aarav's Loan A/c." (green, wrap, three lines at 390).

### Content

1. **s08, nudge for "₹ 3,23,000: the profit given".** Sentence 1 now reads "Tumne question ka diya hua profit hi le liya, par wo kis account ka figure hai?" (`dev`/`en` as given). Sentence 2 is kept.
2. **s09, nudge for "Leave it out".** Both sentences are replaced by the one given: "Tumne ise sirf Capital Accounts ka item maana, par firm ke liye ye expense hai ya income, phir socho."
3. **"Every figure" claim.** Superseded by examiner fix 2 (same places, the examiner's wording).
4. **s08, ₹ 1,92,500 replaced by ₹ 1,88,000.** Not applied: it conflicts with examiner fix 3 (reason above).
5. **s07, written total.** Added `Total = ₹ 3,300 + ₹ 1,200 = ₹ 4,500` (blue, no mark) at 2.75, on "total saadhe chaar hazaar".
6. **s05, "ab" twice.** Sentence 0 is now "To net profit ready hai, ab deed ke clauses ek-ek karke." The `en` changed from "Now … now" to "So … now" to match.

### Screen

1. **Working Note 2 was never seen whole.** The partner sentence of s05 is split into "Aarav ka adtaalis hazaar." and "Kabir ka battis hazaar, aur Zoya ka solah hazaar." The writes are at 2.2 (Aarav), 3.05 (Kabir), 3.5 (Zoya) and 4.0 (Total, on "Teeno milake"). The s06 Working Note 3 heading moved from 0 to 0.3, after "drawings". On re-test, the first s06 screen shows all four lines of Working Note 2 at every size: complete at 390, and at 360 and 1280 with the last digit of the total just finishing. The glide comes later.
2. **"What is asked" was never in view.** The sentence moved from s01 to s02, before "Examiner sabse pehle …", as "Poocha hai do accounts: …". The `ask` highlight is now at s02 3.3, so the card marks run top to bottom (`fl`, `com`, `oct1`, `sil`, `eom`, `oct2`, `bef`, `ask`). This alone did not fix it. On re-test the highlighted sentence was still out of view at all three sizes, because the shared player sends a question card taller than the board back to its top whenever the layout changes (`ensure(…, relax)` in `engine.js`; written under "Needs" in `plan.md`). To work around it in the lesson, I added a short navy line under the card at s02 3.6: `Asked: Appropriation A/c, Capital A/cs` (wrap). The view now scrolls to it, and the whole highlighted "Prepare … 31st March, 2025." sentence sits above it and above Sir's bar at 360, 390 and 1280.
3. **Empty board at the start of s03.** Added `Loan ₹ 1,00,000 (1st October): not capital` (navy, wrap) at 1.3, on "Loan capital nahi hai". It gives neither 6% nor "charge". It wraps because navy handwriting overflowed by a few characters at 1280 × 720.

Not done here: the screen reviewer's player items P1 to P4 are for `pipeline/KNOWN-ISSUES.md`, and a lesson writer does not edit `pipeline/`. They are left for the orchestrator, together with the new tall-question-card item described in `plan.md` → Needs.

### Checks after the changes

- `validate.py`: PASS, 0 errors, 0 warnings, 41 voice clips.
- `compare.py`: PASS, 0 errors, 0 warnings.
- `build.py`: built, 41 clips, no audio yet.
- `test.js`: PASS at 390 × 844, at 360 × 640 with `--wrong`, and at 1280 × 720. No overflow, hidden items or size changes. All 6 asks found.
- `export_script.py`: `script.md` rewritten.
- Main path: 1,175 → 1,180 words (about 513 s, inside the profile's 520 s).

## Round 1
- Examiner: FIX: copy complete and every number right; Capital A/cs period missing, "every figure" claim false, s08 label inexact, check line without ₹ 3,24,500 (review/round-1-examiner.md)
- Content: FIX: two wrong-option nudges gave the answer, "every figure" claim, s08 distractor, s07 IoD total not written, "ab" twice (review/round-1-content.md)
- Screens: FIX: Working Note 2 never seen whole, "what is asked" out of view at 360, empty board at the start of s03 (review/round-1-screen.md)
Fixes for the writer: 4 examiner + 6 content + 3 screen (listed in the round-1 files; content 4 refused in favour of examiner 3)
Verdict: FIX

## Round 2
- Final review: FIX: all round-1 fixes landed (content 4 rightly refused); copy matches the model answer line for line, marks ½ + ½ + 3 + 2 = 6, every number recomputed and correct; validate and compare PASS; tests fresh and clean. One cut-off line remains (review/round-2-final.md)
Fixes for the writer:
1. s07: the new write `Total = ₹ 3,300 + ₹ 1,200 = ₹ 4,500` is cut off mid-write at 360, 390 and 1280 (`43`/`34`/`34_2-2-ask.png`) because part 4 opens right after it. Change its `"at"` from 2.75 to 2.35 (on "teen hazaar teen sau aur barah sau"), rebuild, rerun the three tests and confirm the line is seen complete at each size.
Verdict: FIX

## Round 3 (orchestrator check of the one round-2 fix)
- The fix asked for in round 2: s07 "Total = ₹ 3,300 + ₹ 1,200 = ₹ 4,500" moved from at 2.75 to 2.35. Applied in lesson.json; validate 0 errors, 0 warnings.
- test.js PASS at 390x844, 360x640 (wrong answers first) and 1280x720. A normal-speed run (--rate 1 --from 2) shows the line fully written while Sir says "total saadhe chaar hazaar", before part 4 opens (test/390x844/25_2-2-s07.png).
Verdict: PASS

## Visual rework

Done under `pipeline/rules/visual-first.md`. The copy, its marks (½ + ½ + 3 + 2) and every number are unchanged. The figures are made by `fig_story.py`, which computes every amount and checks it against the teachers' answer; `python3 fig_story.py --write` puts them into `lesson.json`.

**Opening (a picture of the situation, built part by part).** `style.opening` is now `real-scene-first`. Sir no longer reads the question. In s01 he tells it as a short story over a new pinned figure, `firm`: the GreenLeaf house, then Aarav, Kabir and Zoya, then their capital bars drawn to scale (6 : 4 : 2), then Aarav's gold loan note going into the firm, then the profit bag of ₹ 3,23,000. As he speaks he highlights the deciding phrases on the card: "1st October, 2024", "is silent", "before" and what is asked. In s02 the student finds, in the question card, the money that is not capital and taps it (`catch`; the right answer is "a loan of ₹ 1,00,000"; a tap on the capitals or on ₹ 3,23,000 gets its own nudge). On the right answer the loan glows in the picture. This scene replaces Sir saying "loan capital nahi hai", and it sets up the lesson's game: find the hidden charge. The new `[[cap|…]]`, `[[loan|…]]` and `[[np|…]]` keys only mark pieces of the card: its words are exactly those of `question.json` (checked). A `pick` on the picture was used first, but lesson 02, reworked at the same time, now also has a `pick`, and `compare.py` allows it only in every other lesson.

**Pictures added (4 figures):**
- `firm`: the pinned opening picture. It comes back small in section "share" (s08), where Zoya and then Kabir glow as Sir names the salary and commission clauses.
- `charge` (a `draw` after Working Note 1, at the s04 praise): ₹ 3,23,000 splits into the ₹ 3,000 charge (Aarav's Loan A/c) and ₹ 3,20,000 (Appropriation A/c). This is the before/after for the ½ mark.
- `timeline` (pinned in section "interest"): the year from April to March. Capital is in for all 12 months (Working Note 2). Aarav's 12 month-end withdrawals appear as coins; the first and last glow; "11", "0" and "average = 5½ months" appear only after the tiles answer. Kabir's ₹ 40,000 runs from 1st October for 6 months (Working Note 3, ½ mark).
- `split` (a `draw` after Working Note 4): ₹ 1,76,500 as one bar cut 2 : 2 : 1, in the partners' colours.

**Interactions:** 6 → 8 asks: catch (new, s02), two, mcq, tiles, mcq, tiles (s09, was mcq: same options and voice), cell (new, s12), tiles.
- s12: Sir no longer says where the commission goes. The student taps the cell for Kabir's ₹ 16,000 in a Dr./Cr. × Aarav/Kabir/Zoya grid, with nudges for the wrong side and the wrong partner.
- s09: a sort (four cards into Add / Deduct) was tried first. Its third card was cut off at 360 × 640, so it went back to the original add/deduct decision, now as tiles.
- Every mark-earning decision is kept.

**Talk cut to make room:**
- The read-aloud of the deed in s01/s02 is gone.
- s03 is shorter: the student has already found "not capital".
- The first ending line is shorter.
- s12, s13 and s14 board timings were spread, so nothing stays still for 10 s or more.

**Main path:** 1,180 words, about 513 s, before; 1,128 words, about 490 s, after (limit 520 s).

**Checks:**
- `validate.py`: PASS. One warning: "8 asks for 6 marks (expected 4 to 6)". The profile allows 4 to 6; visual-first.md asks for 5 to 8 and wins.
- `compare.py`: PASS, 0 warnings.
- `build.py`: built, 49 clips, no audio yet.
- `test.js`: PASS at 390 × 844, at 360 × 640 with wrong answers first, and at 1280 × 720.

**For the pipeline (not changed here):** a `draw` sits outside the `.tank` box, so the figure classes (`ln`, `lb`, `sN`, `fN`, `tN`) do not style it, and it renders black. `fig_story.py` works around this by writing the same styles inline (`inline()`). This belongs in `pipeline/KNOWN-ISSUES.md`.

## Changes made (visual review)

Fixes of `review/round-v1-visual.md`. None had landed before this pass (the lesson still had the s02 `catch`, the s09 `tiles` and the small `firm` picture in s08). The copy, its marks (½ + ½ + 3 + 2 = 6) and every figure of the teachers' answer are unchanged; the question card is word for word the same. The question has one task (two accounts, no sub-parts), so the lesson has no `parts`. Scenes were edited in `lesson.json` directly (the lesson has no `make_lesson.py`); the figures come from `fig_story.py --write`.

1. **Fix 1, s10 gives the student the 3-mark account: applied, with two changes forced by the screen.**
   - s10 is now a `sort` into **Dr. · Cr. · Not in this A/c**. Sir states the one rule (written as two navy lines: "Dr.: what partners get out of profit", "Cr.: what comes into this account"), writes the first row himself as the example (By Profit and Loss A/c ₹ 3,20,000), and the student places the other five items: Salary, Loan interest, Commission, Interest on capital, Interest on drawings. Loan interest goes to "Not in this A/c" and no row is written for it. The reasons are in `ok_say` and in each card's own nudge.
   - **Five cards with short names, not six with amounts.** With six cards (and with the amounts) the third row of cards was cut off at 360 × 640 (`test.js`: "cut off at the bottom: card: Interest on drawings"). The card holds two rows of cards under three boxes. Net profit became Sir's worked example, which also puts a taught example before the ask.
   - **Rows are written after the sort, not card by card.** The player writes board items only at the answer (`ans`) or during the praise (`ok:`), so dr0 to dr5 and cr1 to cr3 are written as Sir names them in the three praise sentences.
   - The s09 `tiles` (add or deduct) is removed. In s09 Sir gives the reason first ("partners firm ko dete hain, firm ki income, isliye add"), then the divisible profit line and the split are written. The longest stretch without an ask is now about 74 s (was 110 s).
2. **Fix 2, an opening that differs from lesson 02, with a prediction that is paid off: applied as an `mcq`, not a `bet`.**
   - s01 is the two-sentence story on the picture (house, three partners, the loan arrow only). s02 asks the guess: "Aarav's loan to the firm: does Zoya's share of profit change?" · No change / Yes, it falls / Yes, it rises. The capital bars, the profit bag, the "before" highlight and "Asked: …" now come after the guess, in the praise.
   - **Why not a `bet`:** lesson 02, the chapter's previous lesson, has a bet, and `compare.py` fails a lesson that repeats the previous lesson's signature kind ("use it in every other lesson at most"). The guess is a plain one-tap `mcq` (device `estimate-first`); only the "How sure?" row is lost. Three options instead of Yes / No, so a wrong tap's nudge does not hand over the answer.
   - The guess is written on the board ("Guess: Zoya's share falls. By how much?") and checked in s14 in green: "Your guess, checked: without the loan interest Zoya gets ₹ 35,870; with it ₹ 35,300." and "The loan cost her ₹ 570." Sir: "Zoya ka loan se koi lena-dena nahi, phir bhi use paanch sau sattar kam mile!" `fig_story.py` computes and asserts ₹ 1,79,350 ÷ 5 = ₹ 35,870 and the ₹ 570.
   - Hook and intro line 2 no longer say the line "changes every share": "One line of the question hides a catch: guess first whose share it touches." `style` is now hook `predict`, opening `predict-first` (lesson 01: surprise / wrong-answer-first; lesson 02: two-students / given-first).
   - The s02 giveaway is gone with the `catch`. "A loan is not capital" is now said in s03 as its line is written.
3. **Fix 3, a picture for the commission decision: figure applied; the ask stays an `mcq`, not a `pick`.**
   - New figure `ladder` in `fig_story.py`, pinned in section "share" in place of the small `firm`: three bars on one scale (₹ 3,23,000 given · ₹ 3,20,000 after loan interest, with the ₹ 3,000 charge as a gold sliver · ₹ 1,92,500 after other appropriations). All three bars are the same green, and the tag "the Profit and Loss A/c shows this one" appears only after the answer.
   - In s09 the same figure's next state builds: ₹ 3,20,000 + ₹ 4,500 is cut into interest on capital (teal), Zoya's salary (purple), Kabir's commission (orange), and what is left, ₹ 1,76,500, before the split bar is drawn.
   - **Why not a `pick`:** the same `compare.py` rule (lesson 02 has a pick; the first visual rework met this too). The bars carry `data-pick` (given / ok / after), so the ask can become a pick if lesson 02 ever drops its own.
   - The figure is 400 × 206: at 400 × 238 a 360 × 640 phone showed it at three-quarters width with labels of about 11 px.
4. **Fix 4, s01 shortened: applied.** "Poocha hai do accounts" is cut; s01 is about 14 s. The first student action comes about 36 s after the start (intro 16 s + s01 14 s + the question); the 25 s the review hoped for is not reachable with the two intro sentences.
5. **Fix 5, tint the partner columns: not applied.** The `account` block writes the partner headings as plain text and board text has no colour markup, so this needs a change in `subjects/accountancy/blocks.js` (shared, not edited for one lesson). The partners keep their colours in every figure, including the new ladder (Zoya's salary purple, Kabir's commission orange). For the orchestrator: a `colours` field on the partner-column account block would do it.
6. **Fix 6, the unreadable small `firm` in s08: done by fix 3** (the ladder replaces it, at full width).

**Also changed:** the s14 check line is written as its two sentences (same words), so the board is never still for 10 s.

**Checks:**
- `validate.py`: PASS, 0 errors, 1 warning ("8 asks for 6 marks (expected 4 to 6)": the profile's range; visual-first asks for 5 to 8 and wins). Asks: mcq, two, mcq, tiles, mcq, sort, cell, tiles.
- `compare.py`: PASS, 0 errors, 1 warning (sort is now in 2 of 3 Accountancy lessons; lesson 01 has the other. The guide names `sort` into Debit / Credit as the fit for this pattern).
- `build.py`: built, 52 clips, no audio yet.
- `test.js`: PASS at 390 × 844 (8 asks), 360 × 640 with wrong answers first (16 asks) and 1280 × 720 (8 asks): 0 errors, 0 overflow, 0 hidden, 0 size changes. Looked at: the opening and guess, the ladder in s08 and s09, the sort card at 360 and 1280, the s14 pay-off.
- `export_script.py`: `script.md` rewritten.
- Main path: 1,181 words, about 513 s (was 490 s; limit 520 s).

## Visual rework check

Final checker (did not write or fix the lesson). Read `visual-first.md`, `schema.md`, `figure-guide.md`, the Accountancy guide (Q6 board form), `question.json`, `lesson.json` (and `script.md`), `review/round-v1-visual.md`, "Changes made (visual review)" and `fig_story.py`'s output figures on screen.

**Checks run**
- `validate.py`: PASS, 0 errors, 1 warning ("8 asks for 6 marks (expected 4 to 6)"; visual-first allows 5 to 8 for 6 marks). Asks: mcq, two, mcq, tiles, mcq, sort, cell, tiles. `compare.json`: 0 errors, 1 warning (sort budget).
- Tests not rerun: the contact sheets (390x844 at 12:40, 360x640-wrong at 12:44, 1280x720 at 12:47) are newer than `lesson.json` and `index.html` (12:37). Reports: 390x844 finished, 8 asks; 360x640-wrong finished, 16 asks; both 0 errors, 0 overflow, 0 hidden, 0 size changes. Looked at all 6 sheets at 390x844 and sheets 0, 4, 5, 7 plus frame 56 at 360x640-wrong.

**Fixes of round-v1-visual: did they land?**
1. s10 `sort` into Dr. / Cr. / Not in this A/c: landed (five short cards, net profit as Sir's worked example; rows written in the praise; loan interest writes no row). The s09 `tiles` is gone. Both cards rows fit at 360x640.
2. Opening guess paid off: landed as a one-tap `mcq` (not a `bet`, for `compare.py`). s01 shows only the house, the three partners and the loan arrow; capital bars, profit bag and "Asked: ..." come after the guess. The guess is checked in s14 in green (₹ 35,870 against ₹ 35,300, ₹ 570). Hook and intro no longer say whose share changes. The old s02 `catch` giveaway is gone.
3. Profit ladder in s08 / s09: landed. Three bars in the same green; the tag "the Profit and Loss A/c shows this one" appears only after the right answer; s09 builds the cut into interest on capital, salary, commission and "left: ₹ 1,76,500". The ask stays an `mcq` (not a `pick`, for `compare.py`): accepted, the picture still carries the decision.
4. s01 shortened: landed (two sentences).
5. Tint of partner columns: not applied (needs the shared `blocks.js`); a nit, not a reason to FIX.
6. Small unreadable `firm` in s08: gone, the ladder is pinned at full width and reads at 360.

**Confirmed**
- Picture first: the firm scene builds from the first sentence of s01; the first tap is the guess in s02.
- Sir does not read the question: two story sentences, with "1st October", "a loan" and "is silent" marked on the card.
- Student busy: 8 asks on the main path, of 6 kinds, no kind twice in a row; the 3-mark account is now placed by the student.
- Copy and marks: the question card equals `question.json` word for word (after removing the highlight tags). Both accounts (`a1`, `c1`) equal the guide's Q6 board form and the bank's figures row by row; marks ½ (₹ 3,20,000) + ½ (₹ 1,200) + 3 (a1 total) + 2 (c1 total) = 6.
- Figures rechecked: 3,23,000 − 3,000 = 3,20,000; 96,000; 3,300 + 1,200 = 4,500; 36,000; 16,000; 1,76,500 → 70,600 / 70,600 / 35,300; totals 3,24,500; closing capitals 5,95,300 / 4,77,400 / 2,87,300; distractors 1,92,500, 5,98,300, 6,01,900; pay-off 5% of 3,23,000 = 16,150, 1,79,350 ÷ 5 = 35,870, difference 570.
- No answer before its ask: s04, s06, s08, s10, s12, s13 write their result only on or after the right answer; "By Commission" is not on the board before the cell ask; Balance c/d is written only after the tiles.
- Screens: nothing cut off, overlapping or unreadable on the sheets at 390 and 360; the wrong-answer cards fit; end card fits.

**Left as notes (not fixes)**
- Fix 5 (partner colours in the account columns) waits for a `colours` field in the shared account block.
- Longest stretch without an ask is still about 74 s (cap of 8 asks).
- No audio yet (52 clips, 0 recorded): voice, video and video check still to run.

Remaining fixes: none.

Verdict: PASS
