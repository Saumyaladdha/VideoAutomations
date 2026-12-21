# Visual review, round v1: c12-hist-peasants-zamindars-01 (History, 1 mark, Assertion–Reason)

Fresh reviewer. Read: visual-first.md, figure-guide.md, schema.md, formats.md (length), subjects/history/guide.md, lesson.json, question.json, plan.md, review.md, fig_flight.py; the two other History lessons' openings and asks. Ran validate.py. Looked at every sheet at 390x844, 360x640-wrong and 1280x720 (all newer than index.html: 18:24 / 18:25 / 18:26 vs 18:23).

## What I checked

- **Opening (visual-first §1):** OK. s01 pins `figures.flight` at 0 and builds it part by part (village, crimson revenue sack, panchayat "no compromise", peasant walking off) while Sir tells the story. Sir does not read the question. He underlines "Deserting the village", "Uncultivated land…" and "competition over labour resources" on the card as he names them.
- **Different from the other two History lessons:** OK for the opening (colonialism is `read-and-mark`, kinship is `two`, this one is `real-scene-first`). Its only signature ask is `pick` / `where-on-figure`, which kinship also uses (compare.py warns 2 of 3). That is acceptable only if the tap really teaches something (see fix 1).
- **Every main idea has a visual:** OK. (R) has the land and the landholder. (A) has the walk→farm swap and the "It worked ✓" stamp. The link has a pulse on land and want.
- **Hands busy:** 3 asks (pick, mcq, mcq), which fits visual-first's "1 mark: 2 to 3". The main path is about 89 s by word count (115 s before the rework), inside 40 to 100 s. The student acts at about 30, 50 and 75 s. validate: PASS, 0 errors, 2 justified warnings, "about 3.2 min of speech" including all nudges and hints.
- **Predict → see:** the s02 verdict ask comes before the swap to farming and the stamp, so the result shows after the guess. That is acceptable. The hook's "smart move or mistake?" is still only rhetorical (no tap), which is allowed within the 3-ask cap.
- **Correctness:** the copy matches the model answer word for word. Check (R) text = model line 3. Check (A) text = lines 4 + 5. Link text = line 2 (head "Link", as the history guide shows). `write` = line 1 with mark 1. Total 1 mark. The NCERT logic is right (panchayat compromise fails → desertion; abundant uncultivated land + competition for labour made it an effective weapon). The `ineffective` highlight, the stamp and the farm swap all come after the s02 answer, so there is no early give-away there.
- **Screens:** nothing is cut off or overlapping at 390, 360 or 1280. Figure labels use `lb sm` (15 px in the viewBox, which is the guide's minimum) and stay readable. The question card scrolls inside itself (player behaviour, already reviewed). The "It worked ✓" stamp sits just clear of the sign and the teal figure.
- **Hinglish:** natural, short, storyteller tone. No prop is repeated in a row. Clips intro, s01, s01b, s02 and s02_ok still need voice (known; they play as subtitles until then).

## Fixes

1. **s01b + fig_flight.py (part `want`): the pick is answered by word-matching, and the picture does not show "competition".** The prompt asks "who wants his work?" and the sign already reads "Workers wanted!", so the student matches words instead of reading the situation. Also, a single landholder shows demand, not *competition* over labour. Exact fix:
   - In fig_flight.py, draw a second landholder (teal, same `person()` helper) beckoning from another spot, for example a small figure at the left edge of the land near x≈262 with its arm raised toward the peasant. Put both landholders inside `data-pick="want"` (extend its transparent hit rect to cover both).
   - Take the words "Workers / wanted!" out of `want` into a new part `wantlb` (the sign board can stay empty or show a beckoning hand).
   - In s01b add `{"type":"show","ids":["wantlb"],"at":"ok:0.3"}`.
   - Change the prompt to "Competition over labour: who is competing for the peasant? Tap them."
   - Change the ok praise's second line to "Do-do log usse kaam par bulana chahte hain: yahi labour ki competition hai, isliye (R) true." (dev and en to match: "Two people both want him to work for them: that is competition over labour, so (R) is true.").
   - Rerun `fig_flight.py --write`, validate, build and the three test.js runs. Voice s01b.
2. **[player] After a wrong tap, the figure part stays faded at 45% for the rest of the lesson.** In the 360x640-wrong run, the wrong tap on `land` sets `.pth.no` (opacity .45). "Uncultivated land", which is half of (R), stays pale through s02 and s03, even while s03 pulses `land` as Sir says the Reason. Fix in the shared player: in runtime.js, clear the `no` / `pick` classes on the `[data-pick]` parts once the pick is solved. Until that is done, record it in pipeline/KNOWN-ISSUES.md. Do not edit the player for this lesson alone.

Visual verdict: FIX
