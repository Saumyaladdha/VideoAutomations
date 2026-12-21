# Visual review, round v1: c12-pol-bipolarity-01 (1 mark, time-order MCQ)

Fresh reviewer (did not write the lesson). Read: pipeline/rules/visual-first.md, figure-guide.md, schema.md, subjects/political-science/guide.md, lesson.json, question.json, plan.md, review.md, fig_wall.py / fig_wall.svg / fig_hung.svg. Compared with c12-pol-bipolarity-02 and -03.

## What I checked

**Opening (visual-first 1).** Intro is 2 short sentences (17 words, about 7 s) that set a role: "Aaj tum ek museum ke curator ho." Then s01 draws the empty wall with hooks 1 to 4 at 0 s, and the crate with four photos pops in one by one. So there is a picture of the situation within 10 s, and the student is someone (the curator). Sir does NOT read the question aloud. He gives the job in two sentences while "chronological order" is highlighted and "choose the correct option" underlined. PASS.

**Each lesson its own.** 01 = role / curator's wall (pick, order, mcq). 02 = surprise + `two` + `lightning`. 03 = two-students predict + catch / examine / sort. The openings, hooks and props all differ. compare.py: 0 errors, 1 warning (pick used in 2 of 3 lessons). Here the pick is the role decision on the photos, so it really teaches. Acceptable.

**Discovery (visual-first 0).** Predict: s02 `pick`, Gorbachev or the Wall first (the trap of the question, option C). Try it: s03 `order`; the photos swap onto the hooks and the years appear under them. Surprise / reason: the teal "control loosens" arrow from (i) to (iii). Then the exam line: the green answer line in s04. PASS.

**Every main idea has something to see.** Order = hooks. Why Gorbachev comes before the Wall = arrow. Years = labels under the photos. Option match = `hung` figure with the end pair and then the middle pair pulsing. No text-only stretch over 20 s. validate gives no frozen-board warning. PASS, with one breach: the years are written as a line of text with arrows (fix 1).

**Hands busy.** validate: PASS, 0 errors, 1 warning ("3 asks for 1 marks (expected 1 to 2)"). visual-first allows 2 to 3 asks for 1 mark and wins, so the warning is fine. 3.1 min of speech includes all branches. Main path, counted from lesson.json: 225 words, about 98 s (limit 100 s for 1 mark). Asks fall at about 27 s (pick), +18 s (order) and +25 s (mcq). The tail to the end is about 28 s. Every gap is within 20 to 30 s. PASS.

**Level-up (3b).** This is the "order four famous events" case. The trap layer is the Gorbachev-or-Wall pick plus the B/C middle-pair warning. With 98 s of 100 used there is no room for another ask, so I accept the pick as the trap version. The memory hook "Gorbachev 1985 → the Wall November 1989" is on the end card.

**Correctness.**
- Answer line `Answer: (B) (ii), (i), (iii), (iv)`, 1 mark, in green: matches `**Ans. (B) (ii), (i), (iii), (iv)**` with mark 1.
- Years 1917, 1985, November 1989 and December 1991 match the bank's answer line and NCERT.
- The bank's second line (no mark) is given by the slots plus the year chain. It is not word for word: "Gen. Secretary" stands for "General Secretary" (fix 3), and the years are not beside their events (fix 1 solves this).
- Figures: the icons are neutral (flag over a crowd, leader at a podium, broken brick wall, a round state in pieces) with no portraits. The crate holds the photos in question order (i) to (iv), and the colours carry no order. Nothing gives away the order before an ask: the years appear only at `ok:` of the order ask, and the arrow only after the pick.
- End fact: Russia took the USSR's UN Security Council seat after December 1991. Correct.

**Screens.** Sheets are newer than index.html (index 18:18:09; 360 sheets 18:18:14 to 18:19:10, 390 sheets 18:19:18 to 18:20:02, 1280 sheets 18:20:11 to 18:21:05). Reports: all three finished, with no overflow, hidden or size changes. Checked by eye:
- 390x844: clean. The wall reads well and the hung figure is clear.
- 360x640 wrong-first: readable and nothing cut off. During the order ask only slot row 4 shows above the card, so the slots fill out of view. This is the shared player's card height, not this lesson; it comes back into view at ok.
- 1280x720: phone column, readable. Two findings:
  1. After the photos swap onto the hooks, the crate strip with its labels (i), (ii), (iii), (iv) stays under the wall, empty. It reads like a second row of places (fix 2).
  2. Slot row (i) now WRAPS ("(i) Gorbachev became Gen. / Secretary"). The `slots` nowrap limit in KNOWN-ISSUES.md is no longer true, so "General Secretary" can come back (fix 3).

**Hinglish.** Natural on the whole. Two stiff lines (fix 4). The s03 (iii) nudge repeats the s02 wrong-pick nudge word for word (fix 5). No repeated prop in a row: pick, order, mcq.

## Fixes

1. **s03, the year chain (visual-first 3b: "dates and sequences go on a `timeline` block … never as a line of text with arrows").**
   - Replace the two blue `write` items `1917 → 1985 → November 1989 →` (ok:1.55) and `December 1991` (ok:1.9) with one `timeline` block, `"id": "t1", "hold": true, "title": "Oldest first, with years"`, placed after the `slots` block. Its events use the bank's line, word for word:
     - `{"year":"1917","label":"Socialist Revolution in Russia","colour":<crimson>}`
     - `{"year":"1985","label":"Gorbachev became General Secretary","colour":<blue>}`
     - `{"year":"November 1989","label":"fall of the Berlin Wall","colour":<orange>}`
     - `{"year":"December 1991","label":"disintegration of the USSR","colour":<purple>}`
     The colours match the photos.
   - Add `reveal` items `{"ref":"t1","rows":[0]}` at ok:1.3, `[1]` at ok:1.5, `[2]` at ok:1.72 and `[3]` at ok:1.9, beside the existing `y-*` shows.
   - The block draws the gaps "68 years later / 4 years later / 2 years later". That makes the surprise visible (one long wait, then three events in six years) and puts each year beside its event, as the bank's answer line does. No speech changes.
   - Retest all three sizes, because the board gets taller at 360x640.
2. **s03, the `swap` at ok:0.3:** add `"crate"` to `hide` (next to c-i … c-iv and arc). Otherwise the empty crate strip with labels (i) to (iv) stays under the hung photos (390 10_after-s03, 1280 09_after-s03). If `crate` must stay as a base, remove its four roman labels in fig_wall.py, or make them part of the c-* groups, and rerun `python3 fig_wall.py --write`.
3. **s03 order line 2:** change `"(i) Gorbachev became Gen. Secretary"` to `"(i) Gorbachev became General Secretary"` (the bank's words). Slot rows now wrap at 1280x720 (09_after-s03 shows the row on two lines), so the round-1 reason for "Gen." no longer holds. Retest all three sizes, then remove or update the `slots` entry in pipeline/KNOWN-ISSUES.md.
4. **Hinglish, two stiff lines:**
   - intro[1] `"Exhibition hai USSR ka end, aur wall abhi khaali hai."` becomes `"Exhibition ka topic hai USSR ka end, aur wall abhi khaali hai."`
   - s02 say[0] `"…ya Wall ke broken hone ki, yaani girne ki?"` becomes `"…ya Berlin Wall ke tootne ki?"`. Retime the `brk` underline and the `c-iii` pulse to "tootne" (about 0.85).
   - Each edit is 1 word up or down, so the main path stays at or under 100 s.
5. **s03 order nudge for line (iii)** (the `lines[2].say`): it is word for word the s02 wrong-pick nudge, so a student who missed the pick hears the same two lines again. Make it point at what is now on the board: `"Upar wala arrow dekho: control kis photo se dheela hona shuru hua?"` / `"Wo photo Wall se pehle lagegi, phir socho."`. This uses the arrow, gives no full order, and ends "phir socho".

After the fixes: validate, compare, build, the three test.js runs, and a look at the 360x640 sheets for the taller s03.

Visual verdict: FIX
