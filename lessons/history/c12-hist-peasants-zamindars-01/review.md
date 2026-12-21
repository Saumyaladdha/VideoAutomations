
## Changes made (round 1)

Examiner: PASS, no fixes. Its optional note (drop the repeated `desert` underline in s02 at 3.5) was applied.

Content review:
1. s03 `say[0]` and the option-A nudge no longer say that (R) is "about desertion itself". Both now use the reviewer's text ("desertion se hi juda lagta hai" / "desertion se juda hai"), in hi, dev and en.
2. The Ask 1 options are now plain, with order, `v`, `ok` and nudges unchanged: "It failed, so (A) is true", "It worked, so (A) is true", "It worked, so (A) is false" (right), "It failed, so (A) is false".
3. Keeping the Assertion in view is [player], and I did not edit `pipeline/`, because the writer's rules forbid it for one lesson. It is recorded under "Needs" in plan.md for KNOWN-ISSUES.md. In the lesson, it is now handled by screen fix 1 (below). This goes against this fix's "do not copy (A)'s words into the prompt". My reasons: the card does not mark or highlight the word, so the examiner's give-away concern (highlighting `ineff` before the ask) does not apply. The prompt states what (A) claims, which is the question itself, and Sir reads "ineffective" aloud in s01. The student still has to judge from Check (R) that desertion worked. The `ineff` highlight still comes only at `ok:1.5`.
4. The A to D badges on a non-option ask are [player]. They are recorded under "Needs" in plan.md for KNOWN-ISSUES.md. The option order is kept as asked, and fix 2's wording lowers the risk.
5. The intro opener is now "Ek mark, do statements, chaar options: chalo dhyan se padhte hain." (no more "Ghabrao mat"). The end line is now "…yahan ek word, ineffective, ne poori baat ulat di." with dev and en to match.

Screen review:
1. The Ask 1 prompt is now "(A) calls desertion ineffective. Did it work? Is (A) true?" I left out the curly quotes around the word, so the card states the claim without spotlighting it. At 360 (`08_ask-s02`) and 390 (`07`, `08`) the card now shows what (A) says while the student judges it.
2. The `question` item in s01 now has `"label": "Assertion–Reason · teachers' bank"`; `source.label` is unchanged. "1 MARKS" now fits inside the card at 360, 390 and 1280. The [player] part (wrap the marks, and the plural "MARKS") is recorded under "Needs" in plan.md for KNOWN-ISSUES.md.
3. The "Earlier boards" pill is [player] and already known. No change here.

Also: compare.py newly warned that the praise opener "Ekdum sahi!" is in 2 of 3 lessons. Ask 2's praise now opens "Bilkul theek!", used in no other lesson.

Checks after the changes:
- validate: PASS, 0 errors, 1 warning ("1 sections", justified in plan.md's writer's notes).
- compare: PASS, 0 errors, 0 warnings.
- build: 16 clips.
- test.js: PASS at 390x844 (17 screens), 360x640 --wrong (22 screens, 4 asks) and 1280x720. All finished, with 0 errors, 0 overflow, 0 hidden and 0 size changes. I looked at the sheets myself.
- export_script: done.

## Round 1
- Examiner: PASS: all five model-answer lines are on the copy word for word, the mark sits on the option line, and the marks add up to 1 (review/round-1-examiner.md)
- Content: FIX: the s03 voice said (R) is "about desertion itself", Ask 1's options were vague, plus [player] notes and intro/end nits (review/round-1-content.md)
- Screens: FIX: the Assertion was off screen while Ask 1 asked about it at 360/390, and the marks badge was pushed out of the question card (review/round-1-screen.md)
Fixes for the writer:
1. s03 `say[0]` and the option-A nudge: "desertion se (hi) juda" instead of "desertion ki hi baat karta hai".
2. s02 Ask 1: plain options "It failed/worked, so (A) is true/false".
3. s02 Ask 1: put the Assertion's claim in the prompt; keep-in-view is [player].
4. Ask badges A to D on a non-option ask: [player], record it.
5. Intro opener without "Ghabrao mat"; end line "ek word, ineffective, ne poori baat ulat di".
6. s01: a shorter `question` label so the marks fit in the card; badge wrap and "MARKS" are [player].
Verdict: FIX

## Round 2
- Final review: PASS: every round-1 fix landed (the [player] items are recorded in plan.md "Needs"). validate PASS (1 justified warning), compare PASS 0/0, and the three fresh test runs are clean. All four copy lines equal the model answer word for word, the marks are 1 of 1, and the A–R logic gives only D (review/round-2-final.md)
Fixes for the writer: none.
Verdict: PASS

## Visual rework
Opening is now a picture of the situation (`fig_flight.py` → `figures.flight`, 400×178, five colours). It is drawn part by part while Sir tells the story in three short sentences. The village comes first, then the excessive revenue demand (a crimson sack over the huts), the panchayat with "no compromise", and the peasant walking away along a flowing path. Last come the uncultivated land and a landholder with a "Workers wanted!" sign. As Sir names "Deserting the village", "Uncultivated land…" and "competition over labour resources", he underlines them on the question card. Sir no longer reads the question aloud. Style changes: opening `real-scene-first`, hook `real-life` ("smart move or a mistake?"). The Neha/Rohan two-students hook is gone, because kinship-caste-class now opens with `two`.
- Visual anchors: (R) has the land and sign on the picture. (A) has a swap from the walking peasant to the same peasant farming the new land, plus an "It worked ✓" stamp, timed with the `ineffective` highlight and the "Check (A): false" block. The link has a pulse on the land and sign as Sir says "Reason … dikhata hai".
- Interactions (3 asks, 1 mark): new **pick** on the picture, "Competition over labour: who wants his work?". It replaces Sir's explanation of (R): Check (R) is written in its praise. Wrong taps on the land or the panchayat get a nudge each. Then the verdict on (A) as an mcq: the bet is dropped because the other History lessons already use the bet. Then the option mcq. The student acts at about 30 s, 50 s and 75 s of speech.
- Kept: all four copy blocks word for word (the heads still read "Check (R): true" and "Check (A): false"), the mark 1 on the option line, the ask options and their nudges. "Check (A): false" is now written at `ok:1.85`, still after the answer, so the view ends on it rather than on the card.
- Main path: before 108 s by word count (about 115 s as recorded); after 89 s by word count. Clips intro, s01, s01b, s02 and s02_ok need voice again: build plays them as subtitles until then.
- Checks: validate PASS (2 warnings: 1 section, which is justified; 3 asks for 1 mark, which visual-first.md allows). compare PASS (2 warnings: pick and where-on-figure are also in kinship. The tap on the picture is this lesson's game). build OK. test.js PASS at 390x844, 360x640 --wrong and 1280x720 (0 errors, 0 overflow, 0 hidden, 0 size changes). export_script done.

## Changes made (visual review)
Fixes from review/round-v1-visual.md:
1. **Done: s01b pick now needs reading the situation, not matching words.** fig_flight.py: `want` now has two teal landholders, a new one at x≈268 at the left edge of the land with his arm raised toward the peasant, plus the original one. Its transparent hit rect now covers both (x 244–392). The "Workers wanted!" sign (post, board and words) moved into a new part `wantlb`, which s01b shows at `ok:0.3`, so the words appear only after the tap. The prompt is now "Competition over labour: who is competing for the peasant? Tap them." The correct option's label is "The two landholders". The second line of the praise is now "Do-do log usse kaam par bulana chahte hain: yahi labour ki competition hai, isliye (R) true." (dev and en updated to match). The scene title is now "Who competes for him?". I reran `fig_flight.py --write`. The s03 pulse on `land` + `want` still works, and the copy and marks are unchanged.
2. **Recorded, not fixed here: [player] a wrongly tapped pick part stays faded.** CLAUDE.md forbids editing `pipeline/player/` during a one-lesson job, so the item and its one-line runtime.js fix are in pipeline/KNOWN-ISSUES.md for the next player pass.
- Checks: validate PASS (0 errors, the same 2 justified warnings). compare PASS (0 errors, the same 2 warnings about pick and where-on-figure). build OK (20 clips, 11 with audio). test.js PASS at 390x844, at 360x640 --wrong and at 1280x720 (0 errors, 0 overflow, 0 hidden, 0 size changes). export_script done. Length is unchanged (about 89 s main path, 3 asks).
- Voice: s01b, plus intro, s01, s02 and s02_ok, still need recording (`voice.py`). They play as subtitles until then.

## Visual rework check
Final checker (did not write or fix). Read review/round-v1-visual.md and "Changes made (visual review)". Reran validate.py: PASS, 0 errors, the same 2 justified warnings (1 section, 3 asks for 1 mark), about 3.2 min of speech. Test runs (18:36 to 18:38) are newer than index.html (18:35), so no rerun was needed. All three report.json files: finished, 0 errors, 0 overflow, 0 hidden, 0 size changes. Looked at the 390x844 sheets 0 and 1 and the 360x640-wrong sheet 0.
- Fix 1 landed: the `want` part now shows two teal landholders, one beckoning from the left edge of the land and the original one. During the ask (05/06 at 390, 05/06/09 at 360-wrong) the sign is blank. "Workers wanted!" (`wantlb`) appears only after the correct tap (07 at 390, 10 at 360-wrong). The prompt is "Competition over labour: who is competing for the peasant? Tap them." and the praise is "Two people both want him to work for them: that is competition over labour, so (R) is true." The answer is no longer given away by word-matching.
- Fix 2 [player]: recorded in pipeline/KNOWN-ISSUES.md as required (the wrongly tapped `land` stays pale in the 360-wrong run). This is a shared player item, not a lesson fault.
- Picture first: s01 builds the village, revenue sack, panchayat and the walking peasant while Sir tells the story. He does not read the question aloud.
- Student busy: 3 asks (pick, mcq, mcq) at about 30, 50 and 75 s on a main path of about 89 s.
- Copy and marks unchanged: Check (R), Check (A), Link and "Ans. D. (A) is false" with 1 mark match the model answer. The total is 1 mark. "It worked" stamp and farm swap come after the s02 answer.
- Screens: nothing is cut off or overlapping at 390 or 360. The end card is fine.
- Still open (not blocking): the clips s01b, intro, s01, s02 and s02_ok need voice and play as subtitles until then.
Verdict: PASS
