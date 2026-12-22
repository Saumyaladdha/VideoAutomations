# Writer notes

## 2026-12-21 (ask-review-1 check, rebuild, tests)

Checked every fix of review/ask-review-1.md against lesson.json on disk:
1. s01/s02: the "Row (ii) … = 200" and "Row (iv) … = 150" lines and "Table me do purchase rows hain" are off the board. Kunal's copy is in the book's term: "GVA = Output − Intermediate consumption" (right), "Intermediate consumption = ₹ 200 crore" (wrong), "GVA = 700 − 200 = ₹ 500 crore" (wrong). The line-2 nudge is the reviewer's. Deviation: the reviewer's longer lines ("GVA of Y = Value of Output − …", "… of Y = sales of Y to X = …") do not fit: copy lines never wrap, and the 38-character line already fills the width at 360 and 390. Adding "of Y" to line 3 made the copy taller and it was cut off at 360x640 (test 19:31), so the line went back. Firm Y is named in the ask prompt instead: "Mark each line of Kunal's Step 1 (GVA of firm Y)".
2. s06: Sir stops at "X ka output saat sau pachaas crore hai, par poora desh me nahi bika" and asks; the exports/stock sentence and the "From the table" line are gone; nudges point to the Value of Output formula. Already in.
3. Book's term: red note "A firm's purchases from other firms are its intermediate consumption", remember point and end line use the term. Already in. Changed now: scene title "The buyer's cost" -> "Y's intermediate consumption".
4. s02 praise "Sahi pakda! Do sau X ne khareeda: wo X ki intermediate consumption hai." Already in.
5. Answer line "Answer: Domestic sales of X = ₹ 600 crore, of Y = ₹ 700 crore." Already in; now also `"answer": true`, so it is in the end card's model answer.

Also changed (screen text only): hook text "Most students take the wrong firm's purchase here…" named the slip before the examine ask (R7, giveaway by the hook). Now "Kunal lost marks in Step 1. Mark each of his lines as the examiner would."

No spoken words changed: all 29 clips match their recordings.

"Too wide" at 390x844 (voice log 18:32): not in any run since (19:10, 19:28, and the last run). Copy lines are at the edge of the width; do not lengthen them.

After the last build (19:32): validate 0 errors (1 warning: no picture in the opening); compare 0/0; tests 390x844, 360x640 --wrong, 1280x720 all PASS (0 errors, overflow, hidden, size changes, figure). script.md exported.

## 2026-12-21 (final-check fixes)
1. s05: say 0 is now "Ab firm X: uska output table me diya hi nahi hai."; the line "GVA of X = GVA of Y = ₹ 550 crore (given equal)." moved to "ans", just before the "Intermediate consumption of X" line; option C nudge now "Question dobara padho: equal kya diya hai, output ya GVA, phir socho." Clips s05 and s05_w2 recorded again.
2. s02 nudge for line 1 no longer says the formula is right: "Line one me sirf formula hai; NCERT ka GVA formula yaad karo, phir socho." Clip s02_w0 recorded again.
3. Polish applied: `"answer": true` on the two formulas, both "Intermediate consumption of … = purchases from …" lines, "GVA of X = GVA of Y …" and "Firm Y has no exports …", so the end card's model answer holds every line of the teachers' answer.

Tests after these fixes (build 20:28): 390x844 PASS, 1280x720 PASS. 360x640 --wrong stalled five times while the machine was overloaded (load 15 to 32): it got stuck at s02, s04 or s05, each at a different place, and it passed in 52 s at 19:34. Several of those runs also reported "too wide" for Kunal's lines 1 and 2. I measured this at 360x640 in headless Chrome: with the "Caveat Brush" web font loaded, the lines are 262 and 247 px in a 300 px row. Before the font loads they are wider. So the flag comes from a font that loads late, not from the lesson. The same applies to the 18:32 run.

Final state 2026-12-22 01:10: 390x844 PASS (20:29), 1280x720 PASS (22:13). 360x640 --wrong is still not finished after 7 tries, stuck at a different step each time. About 11 other lessons that were tested after the runtime.js change at 19:44 get stuck the same way at 360x640 --wrong (chem-carbonyl, chem-solutions, acc-partnership-02/03, bio-biotech, hist-colonialism, hist-kinship, pol-bipolarity-02/03, math-determinants). Playing the page by hand from section 2 at 360x640, s04 plays through to the s05 ask. So this looks like the shared test or the machine, not this lesson.

## 22 December 2026, coordinator
Re-check fix 1 applied by the coordinator (no writer was running): removed `"answer": true` from the five board items the re-check named (the two formulas in s03, the two "Intermediate consumption of … = purchases from …" lines, "GVA of X = GVA of Y = ₹ 550 crore (given equal)."). No spoken word changed. Then validate, build and the three screen tests.
