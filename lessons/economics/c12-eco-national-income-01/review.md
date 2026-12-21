## Changes made (round 1)

Examiner: PASS, no fixes. Content: 3 fixes. Screen: 1 lesson fix, 1 player fix.

1. **Content 1 (s02, option `f-use` nudge):** replaced both lines with the reviewer's text ("Ye reason sirf ye batata hai ki use kaun karta hai, ghar ya firm." / "Par A khud kehta hai, households hon ya firms, farak nahi padta, to sirf user se A judge kaise hoga, phir socho."), `dev` written to match. The nudge no longer says "verdict theek hai" or points to the life of the goods. The `en` of line 2 is one sentence ("…so think again how the user alone could judge A."), because the validator needs one sentence per entry.
2. **Content 2 (s03 `ok_say[1]`, end `say[2]`):** "A" for the statement is now "Assertion", so spoken "A" is only ever the option: "Assertion false hai, to options A, B, C gaye, teeno Assertion ko true maante hain." and "Assertion false ho, to options A, B, C bahar, sirf D bachta hai." `dev` and `en` updated.
3. **Content 3 (end `say[0]`):** now "Yaad rakho, A ko word by word padho, cars aur fridges durable hain, non-durable nahi." (the reviewer's line without the opening "To", to stay inside the length limit; see below).
4. **Screen 1 (s01, option (D) never in view at 360x640 and 1280x720):** added pieces `[[oa|(A)]]` … `[[od|(D)]]` on the option letters (the bank's words are unchanged). Sir's last s01 line is now "Sahi option choose karna hai, neeche chaar options hain, A, B, C, D." The `ask` highlight moves to 2.2, then the four letters are underlined alike at 2.6, 2.7, 2.8, 2.9. No option and not `nd` is singled out before the ask. Checked: 360 `06_0-1-s02` and 1280 `05_0-1-s02` show all four options with (D) whole above the Sir bar, and the four letters underlined.
5. **Screen 2 (lightning reaction over the next card) [player]:** not applied. It is in the shared player (`pipeline/player/asks.js`) and the writer must not edit `pipeline/` for one lesson. Written under "Needs" in `plan.md` for the director, who can fix the player or add it to `pipeline/KNOWN-ISSUES.md`.

Length: fixes 2 to 4 added words and the main path reached 239 words (about 104 s, over the 100 s target for 1 mark). Trimmed with no change to meaning: intro line 2 "Wo do verdicts se banta hai, A aur R ke."; s02 line 1 drops "aur"; s02 line 2 "Jo kai saal chale, durable, jo jaldi khatam ho, jaise doodh ya bread, non-durable."; s02 praise line 3 "A me non-durable word opposite hai, yahin marks katte hain, to A false."; end line 1 drops "To". Main path is now 229 words, about 100 s.

Checks rerun:
- validate.py: PASS, 0 errors, 0 warnings (11 voice clips).
- compare.py: PASS, 0 errors, 2 warnings (device `why` shared with c12-eco-national-income-03; justified in plan.md, unchanged).
- build.py: built (no audio yet: voice comes after review).
- test.js: 390x844 PASS, 360x640 --wrong PASS, 1280x720 PASS (finished, 0 errors, 0 overflow, 0 hidden, 0 size changes). All sheets looked at.
- export_script.py: script.md rewritten.

## Round 1
- Examiner: PASS: the copy (Check A, Check R, Answer (D) with full text, 1 mark) matches the model answer word for word; no Link step (review/round-1-examiner.md)
- Content: FIX: the s02 `f-use` nudge gave the answer away; spoken "A" was ambiguous between the Assertion and option (A); the end line was a tautology (review/round-1-content.md)
- Screens: FIX: option (D) was never in view in s01 at 360x640 and 1280x720; the lightning reaction shows over the next card [player] (review/round-1-screen.md)
Fixes for the writer:
1. s02 `f-use` nudge: rewrite so it neither confirms the verdict nor points to the life of the goods.
2. s03 `ok_say[1]` and end `say[2]`: say "Assertion" for statement A.
3. End `say[0]`: "cars aur fridges durable hain, non-durable nahi".
4. s01: put pieces on the option letters and underline all four in turn so (D) comes into view before s02.
5. [player] Lightning reaction over the next card: fix in `pipeline/player/asks.js` or log in KNOWN-ISSUES.md.
Verdict: FIX

## Round 2
- Final review: PASS: lesson fixes 1 to 4 landed (s02 `f-use` nudge, "Assertion" in s03/end, end line 1, option letters underlined so (D) is in view at 1280 `05_0-1-s02` and 360 `06_0-1-s02`). Fix 5 [player] was correctly left out of the lesson but is still not in `pipeline/KNOWN-ISSUES.md` (director). validate: 0 errors, 0 warnings. compare: 0 errors, 2 justified warnings. Three test runs are newer than index.html and all pass. The copy matches the model answer word for word, marks 1 of 1. The green answer line was confirmed on screen at 360 (review/round-2-final.md)
Fixes for the writer:
None.
Verdict: PASS

## Visual rework

- **Opening (recall-first, its own game):** Sir no longer reads the question. s01 is one story line ("a home has a car and a fridge, a firm has them too") while the card highlights "regardless of whether they are used by households or firms" and "Choose the correct option" and underlines (A) to (D). Then, about 7 s after the intro, s02 is a 20-second true/false blitz (`lightning`, 5 cards: milk, fridge, bread, a firm's machine, end users). Hook is now `trap`, opening `recall-first` (peers: speed / real-life hooks, given-first openings).
- **New figure `goods`** (`fig_goods.py`, rendered and checked at 360 and 390): a blue household (car, fridge), an orange firm (van, fridge), green milk and bread, each with a life bar (many years against a few days), drawn part by part as Sir names them in s03. After the A verdict: "both durable" bracket and "non-durable". In section 2 the same picture gets "Consumer durable" and "Capital good" labels, and the life bars and the household/firm pulse for R's "common durability, different end users".
- **Asks (3):** s02 `lightning` (opening blitz), s03 `mcq` Judge A (unchanged options and nudges, the mark-earning verdict), s04 new `cell` 2×2 verdict grid (rows A true / A false, columns R true / R false): the student taps the cell for both verdicts and (D) appears. This replaces the old closing lightning, so the student judges R and lands on the option themselves. Each wrong cell has its own nudge.
- **Kept:** the teachers' copy word for word (Check A, Check R, green answer line with mark 1), the two sections, `nd` never marked before Ask 1.
- **Main path:** 229 words (about 100 s) before, 207 words (about 90 s) after.
- Checks: validate PASS (1 warning: 3 asks for 1 mark, the profile says 1 to 2; visual-first.md sets 2 to 3 and wins); compare PASS (2 old warnings on device `why`, unchanged); build OK; test.js 390x844, 360x640 --wrong, 1280x720 all PASS. Voice still to be recorded (17 clips).

## Visual rework check
Checker: fresh (did not write or fix the lesson). Read review/round-v1-visual.md (Visual verdict PASS, no blocking fixes; 2 optional polish items, not required) and "Visual rework" above.
- Tests: 390x844 (18:13:52), 360x640-wrong (18:14:41), 1280x720 (18:15:18) are all newer than index.html (18:13:18), so not rerun. All reports: finished, 0 errors, 0 overflow, 0 hidden, 0 size changes; every ask found (lightning, mcq, cell), and the wrong-first run hits a wrong reaction on each.
- validate.py rerun: PASS, 0 errors, 1 warning (3 asks for 1 mark; visual-first.md allows 2 to 3, justified).
- Opening: Sir tells one story line over the question card (no reading aloud), and the lightning blitz starts at s02, about 7 s in. Then the `goods` figure (household, firm, milk and bread, life bars) carries A and R, and the cell grid lets the student land on (D) themselves. Student busy: 3 asks in about 90 s.
- Copy and marks: "Answer: (D) Assertion (A) is false, but Reason (R) is true." (mark 1) and both model-answer lines for Check A and Check R are in lesson.json word for word. Question text and options unchanged.
- No giveaway: `nd` is not marked before Ask 1. The life bars show "lasts many years" and "lasts a few days" as evidence, not the verdict. The grid cells are blank until tapped.
- Screens: in the 390 and 360-wrong contact sheets, the figure, labels ("both durable", "non-durable", "Consumer durable", "Capital good"), the mcq options, the nudges and the 2x2 grid are readable with no overlap. Economics facts are correct.
Fixes: none.
Verdict: PASS
