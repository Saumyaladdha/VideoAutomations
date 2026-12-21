
## Changes made (round 1)

Writer: lesson-writer. Reviews applied: review/round-1-examiner.md, round-1-content.md, round-1-screen.md.

**Examiner**
1. (optional) Remove the red line "A purchase is the buyer's cost" from s04: **not applied, with reason.** `pipeline/rules/lesson-rules.md` asks for exactly this: "The trap is told in context, in one short red line", and its pen colours make red the colour for traps. Guide section 3 says an unneeded Given item gets a red "Not needed" line; it does not keep red for that alone (guide section 2 itself writes a red trap line on the double-counting copy). The line is the trap of the question (guide section 4: X's purchases taken as Y's cost), it sits beside Step 1 where that trap bites, and it earns no mark, so the teachers' answer on the board is unchanged. Without it, s04 would be four sentences over a heading only, and content fix 1's new line-1 nudge points the student to this red line. The question card can't serve instead, because by s04 it has collapsed into "Earlier boards".
2. s02 Given: "Addition to stock of X" changed to "Additions to stock of X = ₹ 50 crore", to match row (v). **Done.**

**Content**
1. s05 examine nudges: line 1 now says "Red line ko is formula se milao, GVA of Y me kiski purchases minus hoti hain, phir socho." Line 3 now says "Is subtraction ka do sau kahan se aaya, line two se, to pehle us number ko row se check karo, phir socho." The `dev` fields were rewritten to match. Line 3's `en` is now a single sentence ("Where did the 200 in this subtraction come from, line two, so check that number against its row first; think again."), because validate.py rejects two sentences in one entry. Neither nudge gives the answer, and both end "phir socho". **Done.**
2. s08 sentence 2: the stock is no longer called the remainder. It now says "Doosra formula dekho, X ka output teen taraf gaya, kuch desh me bika, sau crore export hua, kuch stock me raha." I kept "taraf" where the reviewer wrote "jagah", because validate.py flags "jagah" as a Hindi word where an English one is expected. **Done.**
3. s01 sentence 2: now "…dono ki Gross Value Added equal hai, isi se hum firm X tak pahunchenge." **Done.**
4. s03 sentence 2: "jodti hai" changed to "add karti hai" (`dev`: ऐड करती है). **Done.**
5. All checks rerun (below). The new s05 nudges fit the feedback bubble at 360×640 (360x640-wrong/18_after-s05.png, 19_1-1-ask.png).

**Screen**
1. Step 3 no longer opens on an empty board. s08 gains a sentence, "To domestic sales of X equal Output minus Exports minus Change in stock.", and the formula line `Domestic sales of X = Output − Exports − Change in stock` is written on it at 2.1. The line was removed from s09's ok-lines. In s09's ok_say, the sentence that repeated the formula was dropped, and the figures line `= 750 − 100 − 50 = ₹ 600 crore` [1] moved to `ok:1.05`, where Sir says the figures. That leaves one more ok sentence after it. The tiles ask now sits under the formula (390x844/30_3-1-ask.png). **Done.**
2. s10 moved into section `step3` after s09, and section `firmy` was deleted. Y's working now sits under the Step 3 heading, below X's formula and ₹ 600 crore, as in the bank copy. A small `Firm Y` line is written at 0.85, when Sir says "both the firms". Nothing about Y's exports or stock is written before the ask. **Done.**
3. Marked results moved earlier, and each ok_say now ends with a bridge:
   - s05: `ok:3.6` → `ok:3.05`, with the bridge "Ab ye GVA le ke firm X par chalte hain."
   - s07: `ok:2.7` → `ok:2.05`, with "Ab X ka output mil gaya, dekhte hain ye kahan gaya." The formula line moved `ok:1.6` → `ok:1.5`, to follow the shortened sentence.
   - s10: sentence line `ok:1.5` → `ok:1.1`, result `ok:2.6` → `ok:2.05`, with "To ye raha chautha mark, dono firms ke answers board par."

   All three results are now whole on the phone screens (390x844/19_1-1-ask.png, 25_2-1-s07-ok.png, 39_3-2-s10-ok.png). The end board's title is now "Two firms: X ₹ 600 crore, Y ₹ 700 crore", so both answers stay on screen at the end; the schema has no option to keep the last board. **Done.**
4. Non-breaking spaces join each Given value to "crore" (`₹ 700 crore` …), and the same is done on every written result line, because at 390 the green final line had split "₹ 700 / crore". At 360 and 390 every figure now stays with its unit. The narrow Given/To find column split is a [player] item: I recorded it under "Needs" in plan.md. I did not edit `pipeline/KNOWN-ISSUES.md` myself, because the lesson-writer may not edit `pipeline/`; the orchestrator should add it. **Done (lesson part).**

**Length.** With the new lines, the main path came to 5.6 min against a target of 3.3 to 5.3 min, so I shortened Sir's speech without touching any board line or ask:
- intro: both sentences;
- s01: sentences 1 and 3;
- s02: sentence 3;
- s04: sentence 4;
- s07: sentence 1 and the ok explanation;
- s09: sentence 1;
- s10: sentence 1 and the ok nil sentence;
- end: sentence 4, with `card_at` 3.55 → 3.25.

**Checks after the fixes**
- validate.py: PASS, 0 errors, 0 warnings, 31 voice clips.
- compare.py: PASS, 0 errors, 0 warnings.
- build.py: built, 31 clips, no audio yet.
- test.js 390x844: PASS, 4 asks, no overflow, no hidden items, no size changes.
- test.js 360x640 --wrong: PASS, 8 taps.
- test.js 1280x720: PASS.
- export_script.py: script.md written.

I looked at every 390x844 contact sheet and at the 360x640 sheets for s04 to s10.

## Round 1
- Examiner: PASS: every mark-earning line present, marks add to 4, numbers right; two optional clean-ups (red trap line in s04, "Additions" wording in s02) (review/round-1-examiner.md)
- Content: FIX: s05 examine nudges gave the answer, s08 called the stock the remainder, two translated/Hindi phrasings (s01, s03) (review/round-1-content.md)
- Screens: FIX: Step 3 and s10 on empty boards, marked results written too late to be seen, Given values split from "crore" (review/round-1-screen.md)
Fixes for the writer:
1. s05: rewrite the line-1 and line-3 examine nudges so they do not reveal the answer; end with "phir socho".
2. s08: the stock is not the remainder ("kuch stock me raha").
3. s01 sentence 2 and s03 sentence 2: natural Hinglish ("isi se hum firm X tak pahunchenge", "add karti hai").
4. s08/s09: write the domestic-sales formula in s08 so the tiles ask is not on an empty board.
5. s10: move into section step3, add a small "Firm Y" line, nothing about Y's exports/stock before the ask.
6. s05, s07, s10: write marked results earlier (ok:3.05, ok:2.05, ok:2.05) and end each ok_say with a bridge.
7. s02 and all result lines: non-breaking spaces so "₹ N crore" never splits.
Verdict: FIX

## Round 2
- Final review: PASS: all round-1 fixes landed (examiner's optional s04 removal refused with a sound reason); validate and compare PASS with 0 errors/0 warnings; three fresh test runs clean and newer than index.html; all 13 contact sheets checked; copy matches the teachers' model answer line for line, 4 marks; every number recomputed (550, 750, 600, 700) (review/round-2-final.md)
Fixes for the writer: none. (Orchestrator: add the narrow Given/To find column at ≤390 to pipeline/KNOWN-ISSUES.md as a [player] item.)
Verdict: PASS

## Visual rework
- **Opening: spot the slip.** After a two-line intro, Sir tells the situation in two sentences while the card highlights the deciding phrases ("equal values of GVA", "Domestic Sales of both the firms", row (ii)), and Kunal's Step 1 copy appears about 8 s in; the student marks it line by line (`examine`): his "Y's purchases = ₹ 200 crore" is X's purchase. Sir no longer reads the question aloud.
- **Pictures (fig_firms.py, all to the question's numbers, asserted in the script):** `firms`, the situation drawn part by part (firm Y and its ₹ 700 crore output, firm X, goods Y→X ₹ 200 crore and X→Y ₹ 150 crore in one neutral colour, X's exports and stock); `bars`, Step 2 as stacked bars to scale (GVA 550 + IC = output, the equal-GVA line, X's total hidden until the ask); `split`, Step 3 as output split into sold at home / exports / stock, to scale (X: ? then 600; Y: ? then all 700 at home).
- **Interactions (6 asks, was 4):** examine (Kunal's copy) → sort (what is part of X's output: exports, stock, sold to Y yes; bought from Y no) → pick (tap Y's purchase arrow on the picture, earns the GVA of Y line) → mcq (which formula fills the whole bar) → tiles (X's domestic sales) → mcq (Y's domestic sales). Every mark-earning decision is still the student's; the teachers' copy lines and their four 1-mark lines are unchanged.
- **Length:** main path 317 s before, 239 s after (limit 320 s for 4 marks); the speech was cut to make room.
- Checks: validate PASS 0/0, compare PASS 0/0, build, test 390x844 PASS, 360x640 --wrong PASS, 1280x720 PASS; export_script run. Voice not recorded yet (37 clips).

## Changes made (visual review)
Fixes from review/round-v1-visual.md:
1. **s02–s04 (51 s without acting).** The `sort` ask moved from s04 to the end of s03. It is asked straight off the finished picture: "Picture se batao, kya kya X ne banaya, yaani X ke output ka hissa hai?" The Given/To find block is now written silently at 1.92, and s03 sentence 3 is gone. s02 ok sentence 3 is now "Ab picture se sahi answer nikalte hain." s03 sentences 1 and 2 and the sort ok line were trimmed. s04 has no ask now. It writes both formulas as the result of the sort ("Aur tumhara sort hi doosra formula hai, output desh me bika, export hua, ya stock me raha."). Deviation: the GVA formula is still said and written first, so the board keeps the teachers' line order (GVA formula, then Value of Output). s05 sentences 2 and 3 were merged.
2. **s05 ok / s06 (39 s).** s06 sentence 1 is now "Y ka bar dekho, neeche GVA, upar intermediate consumption." Sentences 2 and 3 are merged ("…green bar bhi paanch sau pachaas, upar do sau jo X ne Y se khareeda"). xg shows on "green bar" at 1.33 and xic on "do sau" at 1.66. The pick ok bridge and the s06 prompt were shortened. s07 sentence 1 was trimmed ("X ke saat sau pachaas me se sau export hua, pachaas stock me gaya."), and so was sentence 3 and the s06 ok bridge.
3. **s01 (copy at 11–12 s).** s01 sentence 1 was dropped. The equal-GVA / both-firms setup now sits in intro sentence 1. The eq and ask highlights are at 0.1 and 0.5, r2 is underlined at 0.7, and Kunal's copy is written at 1.3, about 5 s in.
4. **s06 cut-off under the mcq card.** In fig_firms.py `fig_bars`, the scale is now 0.16 px per ₹ crore and H is 190 (BASE 162). There is a new assert on K and on the IC segments being ≥ 22 px. After `--write`, the GVA line was whole at 390 but the IC line was still under the card. At 360x640 the pinned figure plus the card leave no room for any line (`"size": "s"` was tried and did not help). So the two Step 2 lines ("GVA of X = GVA of Y = ₹ 550 crore (given equal)." and the IC of X line) are now written on the ok path (ok:1.05, ok:1.35), as the result of the bar ("Bar ke dono hisse jodo…"), before the Output lines. The teachers' order is unchanged. During the ask the board shows only the bars, which carry 550 and 200, and nothing is sliced.

Speech between actions on the main path (words/2.3): about 26, 31, 30, 33, 30 and 24 s, down from 30, 51, 23, 39, 33 and 24. The main path is about 190 to 215 s. The teachers' copy and the four [1] marks are unchanged.

Checks after the fixes: validate.py PASS (0 errors, 0 warnings, 37 clips); compare.py PASS (0/0); build.py built (37 clips, no audio yet); test.js 390x844 PASS (6 asks); 360x640 --wrong PASS (12 taps); 1280x720 PASS; all with 0 overflow, 0 hidden and 0 size changes. export_script.py wrote script.md. Screens 25_ask-s06 (360) and 15_ask-s06 (390): during the mcq the board shows only the whole bars figure, with no sliced line. The machine was under heavy load, so several test runs crashed with "detached Frame" before they started (an environment problem, not the lesson). Each test was rerun until it passed.

## Visual rework check
Final checker (fresh, did not write or fix). Read review/round-v1-visual.md and "Changes made (visual review)".
- validate.py rerun: PASS, 0 errors, 0 warnings, 37 clips. compare.py rerun: PASS, 0/0. Pattern T A:examine A:sort T A:pick A:mcq A:tiles A:mcq.
- Tests (19:22 to 19:26) are newer than index.html (18:57), so no rerun was needed. In the reports for 390x844, 360x640-wrong and 1280x720, every run finished, with 0 errors, 0 overflow, 0 hidden and 0 size changes. All 6 asks were found.
- Fix 1 (51 s gap): landed. The sort is asked at the end of s03, straight off the finished firms picture (390 06/07_ask-s03). The Given block is written silently. The two formulas appear after the sort (09_1-2-s05).
- Fix 2 (39 s gap): landed. The s06 lines are trimmed, and the bars figure shows during the mcq (15_ask-s06).
- Fix 3 (copy within 10 s): landed. Kunal's lines are written at s01 1.3. The examine shows at 02_0-1-ask, and Sir is not reading the question.
- Fix 4 (cut-off under the mcq card): landed. The bars figure is whole at 390 (15_ask-s06) and 360 (24 to 27, wrong-first). The GVA and IC lines are written on the ok path (390 16_after-s06, 360 28_after-s06). Teacher line order is kept.
- Opening: a playable spot-the-slip on Kunal's copy. Every idea has a picture (firms flow, stacked bars, output-split bar). The student acts about every 30 s.
- Copy and marks: the four ✓1 marks are on 550, 750, 600 and 700. No copy changed (compare.py is clean). The bars show "Output ?" and "sold at home: ?" until their asks, so no answer is given away. The 360 wrong-first path shows the nudges and the right answers correctly.
- Small note, not a fix: at 360 during the sort (12/13_ask-s03), the Given list scrolls partly under the pinned figure. The cards carry the values, so nothing needed is lost.
Verdict: PASS
