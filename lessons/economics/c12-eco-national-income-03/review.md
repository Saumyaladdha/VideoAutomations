# Review: c12-eco-national-income-03

## Changes made (round 1)

Reviews read: review/round-1-examiner.md (PASS, 2 optional), round-1-content.md (FIX, 5), round-1-screen.md (FIX, 5).

Examiner
1. s03 heading "Second precaution" (splits points 1) and 2)): removed. Speech unchanged. "Reason 1: more people" kept; "Reason 2" renamed under screen fix 5.
2. s03 praise "bank ne old-age pension likha hai": now "Dhyan do, answer me old-age pension likha hai; …" (the examiner's wording, preferred over content fix 3 where the two differ). `dev` updated.

Content
1. s06: sentence 1 no longer names the factor. Now: "Tab bhi ek gaon socho: saal bhar me gaon ki income das lakh rupaye badh gayi, par sau me se ninyanve gharon ki income wahi rahi." ("rupaye" added: guide section 1, never a figure without its unit). The ask is now an mcq with `"bet": true`, `device: "confidence-bet"`, with a `sure_say` that names no mistake. Prompt, options and ok lines are unchanged.
2. End s0: now "Dekha, chhe me se paanch marks tumhare apne faislon se aaye." (hi/dev/en).
3. s03 ok line 3: applied in the examiner's wording (see examiner 2).
4. s02: the mill and wheat chain is replaced by a car maker that buys tyres. Sentences 2 and 3, the prompt ("A car maker buys tyres for its cars. Counted?"), option B ("Not counted: its value is already in the car"), option C ("Counted: a tyre is a final good", v "final") and its nudges, the "firm" nudge, the praise and the hint were all rewritten. Point 1)'s text (the teachers' words) is unchanged.
5. s01 s0: "Theek hai, ghabrao mat:" dropped. Now "Is question me do alag parts hain, …". Mark timings are indexed by sentence, so none moved.

Screen
1. s03 title "Money with nothing in return" (gave the answer away): renamed "Pensions and scholarships".
2. Both `question` items (s01, s04) now have `"label": "CBQ · Teachers' bank"`. "6 MARKS" now sits inside the card at 360, 390 and 1280.
3. s05 empty board: Sir's ratio appears at 2.4 as a sticky `note` ("The ratio · GDP per head = {GDP/Population}") rather than as a `write` line. A note keeps Sir's rough work apart from the copy, so the copy stays the teachers' words (examiner section 2: no answer text that the model answer does not have). It does not give away "Falls". The optional data line was skipped because the ask prompt already shows +5% / +7%.
4. s03 empty board: two notes, as Sir says them: "Teacher's salary · Paid for a service: her classes" (1.55) and "Transfer payments · Old-age pension / Scholarship / Unemployment allowance" (2.75). They are notes, not `write` lines, for the same reason as fix 3 and because examiner fix 1 asked to keep part (i)'s list unbroken. The second note was split into three lines because one 54-character note line overflowed at every size on the first test run.
5. s06 heading "Reason 2: who gets it": renamed "Reason 2: per head is an average". Say 1 is replaced as content fix 1 asks, which removes the clue. A note "One village, one year · Income: up by ₹ 10 lakh / 99 of 100 homes: income the same" (1.45) writes what Sir says, so the board is not empty before the ask.

Checks after the changes
- validate.py: PASS, 0 errors, 0 warnings, 31 voice clips (about 8.9 min of speech, including wrong-answer branches).
- compare.py: PASS, 0 errors, 2 warnings (device `why` shared with -01). Justified in plan.md: s03's `why` is the reason behind 1½ marks. The other repeat (s06) was removed.
- build.py: built, 31 clips, no audio yet.
- test.js 390x844 PASS (53 screens), 360x640 --wrong PASS (68), 1280x720 PASS (53): 0 errors, 0 overflow, 0 hidden, 0 size changes, 5 asks. Sheets 390 0, 1 and 3 and 360-wrong 2 checked by eye: badge inside the card, notes readable, bet row "Sure ×2 XP" shown in s06.
- export_script.py: script.md rewritten.

## Round 1
- Examiner: PASS: every mark-earning line on the copy in the teachers' words, marks 1½ + 1½ + 1 + 1 + 1 = 6; two optional fixes (s03 heading splits part (i); "bank" in the s03 praise) (review/round-1-examiner.md)
- Content: FIX: s06 said the answer before the ask and was mislabelled; end line "all six marks" untrue; s02 mill/wheat and s01 opening copied from -02; "bank" jargon in s03 (review/round-1-content.md)
- Screens: FIX: s03 title gave the answer away; 6-marks badge clipped/hidden; empty board in s03 and s05; s06 heading pointed at option B (review/round-1-screen.md)
Fixes for the writer:
1. s06: new say 1 (village) with no clue; ask as mcq with bet, device confidence-bet.
2. End s0: "chhe me se paanch marks tumhare apne faislon se aaye".
3. s03 ok line 3: "answer me old-age pension likha hai" (drop "bank").
4. s02: replace the mill/wheat chain with a car maker buying tyres (prompt, options, nudges, praise, hint).
5. s01 s0: drop "Theek hai, ghabrao mat".
6. s03: remove the heading "Second precaution"; rename the scene title to "Pensions and scholarships".
7. s01, s04 question items: `"label": "CBQ · Teachers' bank"`.
8. s05: write the ratio GDP per head = {GDP/Population} at about 2.4.
9. s03: write the teacher's salary and transfer payments as Sir says them.
10. s06: rename the heading "Reason 2: who gets it".
Verdict: FIX

## Round 2
- Final review: PASS: all ten round-1 fixes landed; validate PASS (0 errors, 0 warnings), compare PASS (2 `why` warnings, justified in plan.md); three fresh test runs clean (0 errors/overflow/hidden/size changes, 5 asks found), every sheet newer than index.html and checked by eye; copy matches the model answer line for line, marks 6, every number recomputed (1.05 ÷ 1.07 = 0.981, 1.07 ÷ 1.05 = 1.019) (review/round-2-final.md)
Fixes for the writer:
- None required. Optional nit: the `words` glossary examples still use the mill and wheat that s02 no longer uses; change them to the car maker's tyres.
Verdict: PASS

## Visual rework

Rule: pipeline/rules/visual-first.md. Opening: "what would you do". The student is the national income officer. The other two lessons of the chapter open with a true/false blitz (-01) and spot-the-mistake (-02).

Pictures (all from `fig_ni03.py`, which checks the numbers and writes `figures`; drawn part by part as Sir names each part):
- `desk` (section 1, at 0 s of s01): you, the officer; three colour bills (family buys a car, car maker buys tyres, old-age pension); the ledger "Total spending"; a leader's bubble "GDP is up, so everyone has more goods!". After the first ask, a green arrow takes the car bill into the total.
- `chain` (part (i)): tyre maker → car maker → family, with "counted twice ✗" added after ask 2. Below it: Govt ⇄ teacher (salary for classes) and Govt → old person (pension), with "nothing in return" added after ask 3. The two notes from round 1 are gone because the figure shows the same things.
- `share` (reason 1): bars for this year (GDP 100, people 100, each gets 1) and next year (105 at +5%, 107 at +7%, "Each gets ?"). After the answer, "Each gets ?" swaps to "105 ÷ 107 ≈ 0.98 ↓" (checked in the script: 0.981). This replaces the "ratio" note.
- `village` (reason 2): 100 homes, village income + ₹ 10 lakh, average per home + ₹ 10,000 (checked), 99 homes the same; after the answer one home turns gold: "1 home got all ₹ 10 lakh". This replaces the village note.

Opening: Sir no longer reads the question. He tells the situation in three sentences over the desk picture and marks Expenditure method, any two precautions, Defend or refute and index of welfare on the card as he says them.

Interactions: 8 asks, up from 5 (6 marks: 5 to 8).
1. s02 `tiles`: "You are the officer: which bill goes straight in?" (new, the role move: New car / Tyres / Pension).
2. s03 `mcq`: tyres counted? Kept: 1½ marks.
3. s04 `mcq`: why a pension is left out. Kept: 1½ marks.
4. s05 `catch`: tap the word that one counter-case breaks ("always"). New: it replaces Sir explaining "always".
5. s06 `two`: Arjun / Tanvi / Neither. Kept: the verdict, 1 mark.
6. s07 `tiles`: GDP +5%, population +7% → Falls. Kept: 1 mark.
7. s08 `mcq` + bet: who got the extra. Kept.
8. s09 `lightning`: four true/false cards on what GDP counts (cooking, a new car, barter, factory smoke). New: it replaces Sir's told s07 and leads to the welfare line, 1 mark.

Kept unchanged: the copy, word for word (all 10 blocks), the marks 1½ + 1½ + 1 + 1 + 1 = 6, the part labels and the order of the parts. Pick and sort were tried, but compare.py does not allow them because -02 (the chapter's previous lesson) now uses both. Style: opening `real-scene-first` (was `given-first`). The words glossary now uses the car maker's tyres in place of the mill and wheat (round-2 nit).

Main path: about 374 s before, 335 s after (target 330 to 500 s). Sir talks less, so the eight asks fit in a shorter lesson. Sections: 5 (was 4). Nine scenes, and every one has something new on the board within each 10 s of talk.

Checks: validate PASS (0 errors, 0 warnings); compare PASS (0 errors, 4 variety warnings: `lightning`/`quick-recall` and `why` are shared with -01); build: 42 clips, no audio yet; test 390x844 PASS (52 screens, 8 asks), 360x640 --wrong PASS (76 screens), 1280x720 PASS (53 screens), with 0 errors, 0 overflow, 0 hidden and 0 size changes. The 390 contact sheets were checked by eye. script.md was exported again.
Needs: a fresh review round and voice, because the speech changed.

## Changes made (visual review)

Applied review/round-v1-visual.md (fixes 1 to 6); teachers' copy, marks (6) and point order unchanged.

1. s03 / fig `chain`: in fig_ni03.py `a2` now holds the arrow and a child part `a2lbl` ("car"); new part `a2in` ("car (tyres inside)") at the same place. s03 shows `a2` + `a2lbl` at 2.8, and `{"type": "swap", "hide": ["a2lbl"], "show": ["a2in"], "at": "ok:1.5"}` sits beside `twice`. Checked at 390 (frame 15_1-0-ask): only "car" before the ask.
2. s06: `students` block moved earlier. The suggested 0.15 still left Tanvi's last line unfinished at the ask in the 3x test run (handwriting does not speed up with the test rate), so it is at 0: both copies start writing as Sir starts speaking.
3. fig `desk`: the car bill is now teal (`s6 f6`, `t6`, icon `s6`); green stays only for the `added` arrow at ok:1.5.
4. s04: ask is now `tiles` (device `why`, nudges, praise and hint kept). Tile texts are "By govt", "Too small", "No return" rather than the suggested "Paid by govt" / "Nothing in return": validate.py warns on tile text over 9 characters. Kind order: tiles, mcq, tiles, catch, two, tiles, mcq+bet, lightning. compare.py warns that "why" usually suits an mcq; kept as the review asked.
5. s08: say 0 is now "Par agar GDP population se tez badhe, tab to statement sahi hai na?"; say 3 is "To batao, per head badha, phir bhi zyada tar ghar wahin ke wahin: kyun?" (`pulse` on `homes` still at 3.45).
6. Intro: sentence 2 ("Kya ginoge, kya chhodoge...") dropped.

Length: after fixes 5 and 6 the main path fell to about 5.4 min, under the 5.5 to 8.3 min target for 6 marks. One recap line was added to the end, after the per-head line, so the recap covers all three reasons: "Aur per head bas ek average hai: gaon me ek ghar sab le gaya, baaki ninyanve ghar wahin ke wahin." (`card_at` 4.4 → 5.4.) This comes after the last tap, so the gaps between taps are not touched. Main path is now about 5.5 min; validate 0 errors, 0 warnings.

Checks rerun: fig_ni03.py --write, validate.py PASS, compare.py PASS (0 errors, 5 variety warnings), build.py, test.js at 390x844, 360x640 --wrong and 1280x720, export_script.py.
Results: 390x844 PASS (8 asks, 51 screens), 360x640 --wrong PASS (62 screens), 1280x720 PASS (8 asks, 37 screens); 0 errors, 0 overflow, 0 hidden, 0 size changes. Some runs first failed with "detached frame" or a timeout while about 20 other test runs were going on the machine (load about 40); each passed on a rerun with no change to the lesson. At the 3x test rate Tanvi's last line was nearly finished when the ask opened (390 frame 32_2-1-ask); at normal speed say 0 lasts about 10 s, so both copies are done before the ask.
Needs: a fresh review round and voice, because the speech changed.

## Visual rework check

Checker: fresh (did not write or fix the lesson). Read review/round-v1-visual.md and "Changes made (visual review)".

- validate.py (rerun): PASS, 0 errors, 0 warnings; kinds tiles, mcq, tiles, catch, two, tiles, mcq+bet, lightning (no repeat in a row).
- Test sheets 390x844 (19:20), 360x640-wrong (19:32), 1280x720 (19:26) are newer than index.html (19:00); reports: finished, 0 errors, 0 overflow, 0 hidden, 0 size changes, every ask found.
- Fix 1 landed: 390 frame 14_1-0-ask shows "car" only over the arrow; "car (tyres inside)" appears after the right answer (16, 17).
- Fix 2 landed: s06 students block at 0; at 3x test rate Tanvi's line is still finishing at 29_2-1-ask but is full at 30_ask-s06; at normal speed done before the ask.
- Fix 3 landed: car bill teal; green only on the right tile after the tap.
- Fix 4 landed: s04 is tiles "By govt / Too small / No return", right answer shown only after the tap.
- Fixes 5 and 6 landed: intro sentence 2 gone (no "Kya ginoge"); s08 shorter lead-in.
- Opening: desk picture (you, the officer, three bills, the leader's claim) and a role tap first; Sir tells it as a story, does not read the question. Every part has a picture the student predicts against (chain, Govt flows, GDP/people bars 105/107 -> 0.98, 100 homes with one gold home).
- Copy and marks: model-answer lines appear word for word on the board; 1½ + 1½ + 1 + 1 + 1 = 6; marks 6.
- No give-aways seen before any ask; numbers right (105/107 = 0.98; ₹10 lakh / 100 = ₹10,000).
- Minor, no fix: at 360x640 during the s06 ask (35_2-1-ask) the ask card covers the third line of the two copies; the verdict words ("Defended", "Partly true") stay readable. At 360 the village labels scroll partly above the view in s08 (noted in round v1).
- Speech changed (intro, s08, end recap): needs voice before video, as review.md already says.

Verdict: PASS
