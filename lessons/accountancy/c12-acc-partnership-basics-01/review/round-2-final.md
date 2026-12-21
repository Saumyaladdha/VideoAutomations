# Final review, round 2: c12-acc-partnership-basics-01

Accountancy · Ch 1 Partnership: Basic Concepts · bank Q2 · Assertion–Reason · 1 mark.
Reviewer: fresh final reviewer (did not write or fix this lesson). Read: step 9 README, the examiner / content-reviewer / screen-reviewer briefs, `subjects/accountancy/guide.md` §2, §3, §7, `question.json`, `lesson.json`, `script.md`, `plan.md` (§6, Needs), `review/round-1-*.md`, `review.md`, `pipeline/KNOWN-ISSUES.md`.

## 1. Round-1 fixes: did they land?

| Round-1 fix | Status | Evidence |
|---|---|---|
| Content 1: give the (A)-or-(B) decision to the student | Landed | New `s03` "Does R explain A?" in section `claim`, no board items, `mcq` device `why`; wrong option "No: R is just another true fact" first (nudge ends "phir socho", names no answer), right option second with "Sahi pakda!" + reason; hint present. Sits before any Check is written, so the "so" of Check A and the Link line do not give it away. Old s03/s04 renumbered s04/s05; s05 is one sentence, Link at 0.3, answer (mark 1) at 0.65. Screens: 390 `09`–`12`, 360 `13`–`20` (wrong first, then right). |
| Content 2: s01 sentence 1 split R from the task | Landed | "…charge nahi; inme se sahi option chunna hai." `dev` and `en` match; `ask` mark at 1.8. |
| Content 3 / Screen 1: sort sheet at 360×640 cuts the second chip row [player] | Refused, good reason | The writer may not edit `pipeline/player/`; recorded in `plan.md` Needs. Still reported (`hidden: card: Interest on capital`). In `test/360x640-wrong/09_hidden.png` both lower chips' labels are fully legible and only their lower edge sits under the sheet's pause bar; the wrong-first run tapped them ("found": true) and finished. Not a lesson defect. **Not yet in `pipeline/KNOWN-ISSUES.md`** (see §4, orchestrator action). |
| Content 4: intro sentence 0 | Landed | "Ab tak jo bhi salary dekhi, wo Profit and Loss Account me expense thi." `dev`, `en` match. |
| Screen 2: short source chip | Landed | `"label": "CBQ · Teachers' bank"` on the s01 `question` item; the "1 MARKS" badge sits inside the card at 360, 390 and 1280. `source.label` unchanged. |
| Screen 3: question card re-wraps [player + lesson workaround] | Landed (lesson half) | `ask` mark now `"style": "underline"`. 360 `03`→`04` and 390 `04`→`05` keep the same wrapping; `sizeChanges` empty at all three sizes. The `.qcd p` frame-height half stays in the player (plan Needs). |
| Screen 4: "Earlier boards · N" pill covers the top board line [player] | Refused, good reason | Already in `KNOWN-ISSUES.md` (pill item). Still seen at 360 `22_2-0-end` (covers the middle of "Answer: (A) Bo…rect and" for a moment while the end board starts) and 1280 `14` (sits just above "Check A and Check R", no text covered). |
| Screen 5 (optional): option (A) on the final screen | Landed | `remember[2]` = "'A because R' reads true: option (A)", timed 2.3 on the "A because R" sentence; still 3 points. |
| Screen 6 (nit): "1 marks", broken wavy underline [player] | Refused, good reason | Player-only; in plan Needs, not yet in `KNOWN-ISSUES.md`. |

Examiner round 1 had 0 fixes; its advisory (a) is content fix 1, now done.

## 2. Checks run myself

- `validate.py`: PASS, 0 errors, 1 warning ("2 asks for 1 marks"), justified in `plan.md` §6 by `exam-first.md` (the final answer is the student's). Pattern `T A:sort A:mcq T T`, 16 clips.
- `compare.py`: PASS vs basics-02 and basics-03, 0 errors, 1 warning (device `why` on a sort), justified in `plan.md` §6.
- Freshness: `lesson.json` 18:25:58, `index.html` 18:26:00; sheets 390×844 18:26:50, 360×640-wrong 18:27:46, 1280×720 18:28:29–30. All newer than `index.html`; exactly the three runs in `test/`; no rebuild needed. `script.md` (18:28:30) is the export of the current `lesson.json`.
- Reports: all three `finished: true`, `errors: []`, `overflow: []`, `sizeChanges: []`. Only `hidden` is the 360 sort chip above (player).
- Python: question text (markup stripped) and the four options equal `question.json`; no Devanagari in any on-screen field; marks on the copy total 1 = question marks; main path 228 words (under 230).

Contact sheets looked at: `test/390x844/sheet0.png`, `sheet1.png`; `test/360x640-wrong/sheet0.png`, `sheet1.png`; `test/1280x720/sheet0.png`, `sheet1.png`; singles 360 `09_hidden`, 1280 `14_2-0-s05`, `15_2-0-end`, `16_end`.
- No answer visible before either ask: the sort cards and the mcq's link are not on the board; Check A / Check R / Link / "(A)" appear only after s03.
- Nothing cut off, overlapping or jumping beyond the player items listed in §1. Points wrap cleanly; the green answer line with ✓1 wraps on two lines, tick level (390 `15`, 360 `22`).
- End screens (390 `16`, 360 `23`, 1280 `16`): the remember tips are mid-write when "Lesson complete" opens, but above the card, not under it. This is the known end-card timing item in `KNOWN-ISSUES.md`; confirm in the video.

## 3. The copy marked against the teachers' model answer

| Model answer line | On the copy | Note |
|---|---|---|
| **Check A:** Salary to a partner is allowed only out of profits, so it is shown on the debit side of the Profit and Loss Appropriation Account, not in the Profit and Loss Account. A is correct. | s04 point "Check A: correct" | Body is a verbatim substring of the model line (Python, bold stripped), 166 chars; "A is correct." carried by the head. |
| **Check R:** An appropriation is a division of profit among the owners; a charge (like rent or interest on a partner's loan) must be paid whether there is profit or not. Partners' salary is an appropriation. R is correct. | s04 point "Check R: correct" | Verbatim, 194 chars; "R is correct." in the head. |
| **Link:** Salary goes to the Appropriation Account **because** it is an appropriation. So R correctly explains A. | s05 point "Link: R explains A" | Verbatim, 72 chars; bold **because** kept. |
| **Answer:** (A) [1] | s05 write, green, wrap, mark 1: "Answer: (A) Both A and R are correct and R is the correct explanation of A." | Exactly the guide §2 Q2 template; mark on the answer line. |

Order Check A → Check R → Link → Answer, as the bank and guide §2. Nothing extra on the copy. Marks: 1 of 1.

Numbers: the question and the copy contain no amounts, rates, ratios or dates, so there is nothing to recompute (confirmed: no digit on the copy other than the mark).

Facts (guide §7 items 3, 6, 15): partners' salary and interest on capital are appropriations, allowed only out of profit; rent to a partner and interest on a partner's loan are charges; staff salary in the end line is a charge. All correct and consistent with the model answer. Spoken lines match the board (s04 "A correct … Appropriation Account ke debit me", "R bhi correct"; s05 "option A").

Asks: s02 sort bins all right (rent → charge, salary → appropriation, interest on capital → appropriation, interest on loan → charge); each wrong drop is a real mistake with its own Socratic nudge. s03 mcq: right option "Yes: R is why A happens"; the wrong one is mistake 1 (option B), a real exam error; the nudge does not state the answer.

## 4. Remaining items (none blocks this lesson)

No wrong fact or number, no missing mark-earning line, no lesson-caused broken or cut-off screen, no answer given away.

Orchestrator / pipeline actions (not for the lesson-writer):
1. [player] Add to `pipeline/KNOWN-ISSUES.md`: the sort sheet at 360×640 with a nudge bubble open puts the second chip row's lower edge under the pause bar (`test.js` reports `hidden`); also hits `c12-hist-kinship-caste-class-01` and every 4-chip sort. Also "1 marks" for a 1-mark question (`srcSub` in `runtime.js`) and the `.qcd p` font size that follows the frame height.
2. [video check] s05 is a single short sentence: the green answer line (mark 1) is written at 0.65 and the end board replaces the page soon after (at 1280 no test screenshot catches the Link or the answer). In the video, confirm the answer line stays readable for about 2 s and the end tips finish before the end card covers them; if not, the video round can add a short s05 sentence after the answer.

Final verdict: PASS (0 fixes).
