
## Changes made (round 1)

Examiner: PASS, 0 fixes. Its advisory (a) is the same point as content fix 1, which I applied.

**Content review**
1. **The student now makes the (A)-or-(B) decision.** I added a new scene `s03` "Does R explain A?" in section `claim`, after the sort and before any check is written. It has no board items. Sir says two sentences: "To R correct hai, aur A bhi." / "Ab yahin marks kat-te hain: A ke baad because lagao aur R padho, kya R hi A ki wajah hai?"
   - The ask is an `mcq` with device `why` and the prompt "Read 'A because R'. Does R explain A?". The wrong option comes first: "No: R is just another true fact", with the deed nudge ending "phir socho". The right option is second: "Yes: R is why A happens", praised with "Sahi pakda!" plus the reason. The hint is as given.
   - Old s03 is now `s04`. Its board and timings are unchanged; sentence 1 is now "R bhi correct: yahi tumne sort kiya."
   - Old s04 is now `s05` (section title "Link and answer"). It is one sentence: "Copy me Link, aur answer option A, option ke words ke saath." The Link point is written at 0.3 and the answer line (mark 1) at 0.65.
   - I cut the end to 3 short sentences (36 words) and re-timed `remember_at`.
   - The main path is now 228 words, under 230.
   - In `plan.md` §6, the 2-asks-for-1-mark warning is justified by `exam-first.md`.
2. **s01 sentence 1** is now "…charge nahi; inme se sahi option chunna hai." I updated `dev` and `en` to match. The `ask` mark is at 1.8.
3. **Sort sheet at 360×640 [player]: not fixed, because it is in the shared player.** The writer must not edit `pipeline/`. The issue is recorded under "Needs" in `plan.md`, and it still needs an entry in `pipeline/KNOWN-ISSUES.md` from whoever owns `pipeline/`. The 360×640 wrong-first test still FAILs on it, with `hidden: card: Interest on capital`. Everything else in that run is clean.
4. **Intro sentence 0** is now "Ab tak jo bhi salary dekhi, wo Profit and Loss Account me expense thi." I matched `dev` and `en`.

**Screen review**
1. **Sort sheet at 360×640 [player]:** as in content fix 3. It is not a lesson change and is logged in the `plan.md` Needs.
2. **Short chip:** I set `"label": "CBQ · Teachers' bank"` on the s01 `question` board item and left `source.label` unchanged. The marks badge now sits inside the card at 360, 390 and 1280.
3. **Card re-wrap [player]:** the shared part is logged in the `plan.md` Needs. I applied the lesson workaround: the `ask` mark now uses `"style": "underline"`, not `"highlight"`, which removes the `.hl` collision. At 360 the card no longer re-wraps between 03 and 04 (`sizeChanges=0` at all sizes).
4. **"Earlier boards" pill [player]:** logged in the `plan.md` Needs. There is no lesson change.
5. **(Optional) The answer on the last screen:** the third `remember` point is now "'A because R' reads true: option (A)", so it is still 3 points. It is timed at 2.3, on "A because R" in the last end sentence.
6. **(Nit) [player]:** "1 marks" and the broken wavy underline are logged in the `plan.md` Needs. There is no lesson change.

**Checks after the changes**
- `validate.py`: PASS, 0 errors, 1 warning (2 asks for 1 mark, justified in plan §6). There are 16 voice clips.
- `compare.py`: PASS, 0 errors, 1 warning (device `why` on a sort, already justified in plan §6).
- `build.py`: OK.
- `test.js` 390×844: PASS. 1280×720: PASS.
- `test.js --wrong 360×640`: FAIL, only from the player's sort sheet (screen fix 1). I looked at all the sheets at the three sizes: the new mcq card, the badge, and the end screen are all fine.
- `export_script.py`: `script.md` rewritten.

## Round 1
- Examiner: PASS: the copy (Check A, Check R, Link, Answer with option words, [1]) matches the teachers' model answer line for line; no numbers; advisory that the student never picks (A) or (B) (review/round-1-examiner.md)
- Content: FIX: the student must make the (A)-or-(B) decision; s01 sentence 1 and the intro line sounded off; sort sheet at 360×640 is a player issue (review/round-1-content.md)
- Screens: FIX: sort sheet hides the second chip row at 360×640 [player]; long source chip pushes the marks badge off the card; question card re-wraps [player]; "Earlier boards" pill covers text [player]; optional option (A) on the last screen (review/round-1-screen.md)
Fixes for the writer:
1. Add an s03 mcq "Does R explain A?" before the checks; renumber s04, s05; cut the end to pay for it.
2. s01 sentence 1: separate R from the task.
3. Short chip label "CBQ · Teachers' bank" on the s01 question item.
4. `ask` mark as underline, not highlight.
5. Intro sentence 0 reworded.
6. (Optional) third remember point carries option (A).
Player items (sort sheet at 360, card re-wrap, pill, "1 marks") go to the shared player / KNOWN-ISSUES.md, not the writer.
Verdict: FIX

## Round 2
- Final review: PASS: every round-1 lesson fix landed (s03 mcq, s01 line, intro, chip label, underline, remember (A)); player items refused with reason; validate and compare PASS with justified warnings; sheets at all three sizes fresh and clean apart from known player items; copy matches the model answer verbatim, 1 mark on the answer line, no numbers to recompute (review/round-2-final.md)
Fixes for the writer: none.
Orchestrator: log the 360×640 sort-sheet chip row, "1 marks" and the `.qcd p` font size in pipeline/KNOWN-ISSUES.md; in the video check, confirm the s05 answer line stays on screen about 2 s before the end board.
Verdict: PASS

## Visual rework
- **Opening (its own game): spot the mistake.** Sir no longer reads A and R aloud. He tells the situation in two short sentences (partners work in the firm; A says their salary goes to the Appropriation, R says it is an appropriation, not a charge) and underlines the four deciding phrases on the card as he says them. Then Rohan's copy appears and the student is the examiner (`examine`, s02): "Staff salary is debited to P&L A/c." ✓ · "Partners' salary: also P&L A/c." ✗ · "So A and R are wrong. Answer: (D)" ✗. Each misjudged line has its own nudge. Neither of the other two Accountancy lessons opens with a copy to mark.
- **New figure `flow`** (`fig_flow.py`, written into `lesson.json` by `python3 fig_flow.py --write`; render-checked at phone width): Income (gold coins) → P&L A/c (blue) → Charges paid out (orange) | Net profit (green) → P&L Appropriation A/c (green) → the two Partners (purple). It is built part by part as Sir names each part (s03). Then a **before/after**: a swap to "A year of loss: no profit" (net-profit arrow crossed out, nothing flowing to the partners, the charges still going out), and the student sorts the four payments. After the sort, "Rent · Loan interest" appears under Charges and "Partners' salary · Int. on capital" appears in the Appropriation box. In s04 the figure swaps back to the profit year, "A because R ?" is written, and the Appropriation box pulses before the mcq.
- **Asks (3, the top of the 1-mark range in visual-first.md):** examine (opening) → sort (charge or appropriation, the Check R decision, kept) → mcq "Does R explain A?" (the (A)-or-(B) decision, kept). No two of the same kind in a row, and no slider. The Check A, Check R, Link and Answer copy is word for word as before, with the 1 mark on the Answer line. The sections are now: Rohan's copy · Charge or appropriation? · Check A and Check R · Link and answer.
- **Main path:** about 96 s before → about 100 s after (229 words; the 1-mark limit is 100 s). Talk was cut to make room: a shorter intro, no reading of A and R, and a shorter end.
- **Checks:** validate PASS (0 warnings) · compare PASS (4 variety warnings: examine is also in 02 with the same device, as the task asks for this opening; "why" on a sort and the opener counts were already there) · build OK · test 390×844 PASS · 360×640 wrong-first PASS (the old sort-sheet chip-row failure no longer shows) · 1280×720 PASS. I looked at the 390×844 sheets. The voice has to be recorded again (22 clips, 0 with audio).

## Changes made (visual review)

Applied review/round-v1-visual.md, fixes 1 to 4:

1. **s01: a story over a picture instead of reading A and R.** Sir now says "Do partners firm me roz kaam karte hain, aur har mahine salary lete hain." and "Rohan kehta hai: salary hai, to P and L me jaayegi, sahi hai na?" (26 words; was 27). One change from the review's wording: the second line is a single sentence ("..., sahi hai na?") because validate.py rejects two sentences in one entry. `dev` and `en` match. Board: `fig flow` at 0.05, `show partners` at 0.15 (no boxes, no hint), the question card at 0.6, one underline on `notpl` at 1.5. The `dr`, `app` and `notchg` underlines are gone. s03 keeps its own `fig flow`, so the part-by-part build still runs there. The partners stay visible from s01 because figure state carries over. At 360×640 the figure, the card and Rohan's copy do not crowd the board (frames 00-05).
2. **s05: Check A and Check R have something to see.** Added `fig flow` at 0.05 with every profit-year part shown (inc, inflow, pl, chg, chgitems, np, app, appitems, share, partners), `pulse appitems` at 0.4 (Check A) and `pulse chg, chgitems` at 1.3 (Check R). The two points and their words are unchanged.
3. **fig_flow.py: labels readable at 360.** `chgitems`, `appitems` and "Net / profit" changed from `lb sm` to `lb`. Dropped "expenses" and re-centred "P&L A/c". The Appropriation box is now 104 tall, with lines at y 80/102/126/148. The share arrows and partners moved down 8 and the viewBox is now 400×228. The script's checks pass, and the figure was written with `--write`. At 360×640 the sort answer labels render at about 13 px (frames 17-18).
4. **s04 mcq, wrong option "fact".** The deed nudge is replaced with "Agar R sirf ek alag sach hota, to wo A ka 'kyun' nahi batata." / "Salary Appropriation me kyun jaati hai, aur R kya keh raha hai, phir socho." `dev` and `en` match.

The teachers' copy, the marks and the four checks are unchanged.

Checks:
- validate.py PASS (0 errors, 0 warnings; about 3.4 min of speech, 22 clips).
- compare.py PASS (0 errors, 2 variety warnings, the same ones as before).
- build.py OK.
- test.js PASS at 390×844, at 360×640 --wrong and at 1280×720.
- export_script.py rerun.

The voice for the changed clips (s01 ×2, s04 "fact" ×2) is still to be recorded.

## Visual rework check

Fresh checker (did not write or fix the lesson). Read review/round-v1-visual.md, "Changes made (visual review)", lesson.json, the question and the test sheets.

- validate.py rerun: PASS, 0 errors, 0 warnings. Pattern `T A:examine A:sort A:mcq T T`, about 3.4 min of speech, 22 clips.
- Tests (18:28-18:29) are newer than index.html (18:28), so no rerun was needed. report.json shows finished at 390x844, 360x640 --wrong and 1280x720, with 0 errors, 0 overflow, 0 hidden and no size changes.
- Fix 1 landed. s01 tells the partners' story ("Do partners firm me roz kaam karte hain...", then Rohan's claim) over the pinned `flow` figure, which shows only the partners. Sir no longer reads A and R aloud. The question card comes at 0.6 for the student to read, with one underline, on `notpl`. The first playable moment (examine) follows at once.
- Fix 2 landed. s05 re-pins the full profit-year figure and pulses appitems for Check A and chg/chgitems for Check R. The 360 frame 25 shows the figure above both checks.
- Fix 3 landed. In fig_flow.py, "Partners' salary", "Int. on capital", "Rent · Loan interest" and "Net profit" are now `lb`. "expenses" is gone and the Appropriation box is taller. All of them are legible at 360 (frames 18-25).
- Fix 4 landed. The s04 "fact" nudge no longer mentions the deed and ends "phir socho". `dev` and `en` match.
- The student is busy: examine (tick or cross Rohan's three lines), sort (four cards, loss year) and mcq ("A because R"). There is a picture on every section, including the loss-year swap with its crossed-out arrow.
- Copy and marks are unchanged. The question text and options are as in the bank. The Check A, Check R and Link points and "Answer: (A) Both A and R are correct and R is the correct explanation of A." [1] match the Q2 template.
- No answer is given away. chgitems and appitems appear only on `ok:`, and Rohan's copy stays neutral until it is marked.
- Screens: nothing cut off or overlapping at 390 or 360. The question card scrolls inside its frame ("Full question"). Known, non-blocking: the end card covers the answer line soon after it is written, which is left for the video check. The voice for the changed clips (s01 x2, s04 "fact" x2) is still to be recorded.

Verdict: PASS
