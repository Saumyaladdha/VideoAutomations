# Review log: c12-bst-nature-of-mgmt-01

Round 1 reviews: `review/round-1-examiner.md` (PASS, no fixes), `review/round-1-content.md` (FIX, 3 fixes), `review/round-1-screen.md` (FIX, 2 fixes).

## Changes made (round 1)

**Content 1, s01 sentence 3 (either/or framing).** Done as given: "Poocha hai, team efficient hai ya nahi, aur effective hai ya nahi?" (dev and en as given). The `ask` highlight stays at 2.3. Content note A was also applied: the dev line now reads the company name with a pause, "कैरो, टेक सॉल्यूशन्स". s01 needs a new voice clip.

**Content 2, trap on the main path.** Applied, together with Screen 1. The two fixes disagreed about where L5 goes. Content 2 kept L5 in the s04 praise. Screen 1 showed that the praise sits under the open ask card, so L5 was never visible. Screen 1 wins on placement, and the examiner had no fix here. The trap sentence still goes on the main path, as the reason in the s04 praise: "Perfect!" · "Budget cross hone se task adhoora nahi hota, team effective hi rahi." The "option C" half of the suggested line moved to s05, where L5 is written.

**Content 3, ask 2 kind.** Applied. s04 is now `kind: "mcq"`, with each option's `t` exactly as printed, "(A) Efficient and Effective" to "(D) Neither efficient nor effective". The `v`, nudges, hint, device (`next-step`) and prompt are unchanged. This matches plan.md, keeps the words in front of the student and no longer repeats lesson -02's `tiles` at s04. The 360x640 and 390x844 screens show all four full options on the card with nothing cut off.

**Screen 1, the answer line is never seen.** Applied. A new scene **s05 "The answer line"** with no ask comes after s04 in section 2, so the board keeps the copy:
- s05 sentence 0, "Ab likho: budget se do lakh zyada spend hue, isliye not efficient.", writes L4 at 0.25.
- s05 sentence 1, "Answer line: option C, Effective but not efficient; mark isi line par hai.", writes L5 (green, mark 1) at 1.1. The rest of that sentence holds L5 on screen before the end card opens.
- The s04 praise was cut to two entries, so "not efficient" is not said twice in a row.
- Checked on screen: 390x844 `14_1-2-s05.png` and 360x640 `20_1-2-s05.png` show L4 in full and L5 with its ✓ 1 above Sir's bar, with no card over them. At 1280x720 the sampled frames fall just before L5 and then on the end card. test.js reports 0 hidden items at all three sizes.

**Screen 2, ₹ split from its amount.** Applied. A no-break space (U+00A0) now follows ₹ in "₹ 12,00,000" and "₹ 2,00,000" in:
- `question.source.text`;
- L4;
- the catch options' `t`;
- the Budget word card.

No words changed. At 360x640 "₹ 2,00,000." now moves to the next line as one piece (`05_1-0-s03.png`, `11_after-s03.png`). The copy still equals the model answer word for word: checked in Python with whitespace normalised.

**Length.** The new scene pushed the main path to about 110 s by validate's count, which gave a warning. To get back under 100 s, these lines were trimmed (the plan says to cut from the story first, never from the copy):
- intro sentence 1: "bas ek minute ka" dropped;
- s01 sentence 2: the outsourcing clause dropped, since it stays on the card;
- s03 sentence 1: now "Ab doosra word: case phir se dekho.", and card 2 now appears at 0.6;
- s04 sentence 1: "do lakh" dropped, since s05 says it;
- end sentence 3: now "Exam me option ke poore words likho, aur barah lakh aur do lakh add mat karo."

The main path is now 229 words, about 99.6 s. validate gives 0 warnings.

**Examiner notes (optional, applied).** The word cards now use the model answer's wording:
- Effectiveness: "Completing the given task (achieving the goal) on time."
- Efficiency: "Doing the task at minimum cost, with the right use of resources."

**Content note B.** This is handled by Screen 1.

**Checks after the changes:**
- validate: PASS, 0 errors, 0 warnings.
- compare: PASS, 0 errors, 0 warnings.
- build: 17 clips.
- test.js: PASS at 390x844, 360x640 --wrong and 1280x720.
- export_script: done.

**Voice needed:** s01, s03, s04, s04_ok, s05 (new), intro, end. The other clips are unchanged.

## Round 1
- Examiner: PASS: copy equals the model answer word for word, mark 1 on the answer line, all figures right (review/round-1-examiner.md)
- Content: FIX: s01 either/or framing, the trap missing on the main path, ask 2 tiles instead of the planned mcq (review/round-1-content.md)
- Screens: FIX: the green answer line was never visible (covered by the ask and end cards); ₹ split from its amount at 360x640 (review/round-1-screen.md)
Fixes for the writer:
1. s01 sentence 3: "Poocha hai, team efficient hai ya nahi, aur effective hai ya nahi?"
2. s04 right-answer praise: say on the main path that crossing the budget does not make the team ineffective.
3. s04 ask: `mcq` with the four options as printed.
4. Move L4 and L5 out of the s04 praise into a new scene s05 with no ask; shorten the s04 praise.
5. No-break space after ₹ in the case text and the ₹ write lines.
Verdict: FIX

## Round 2
- Final review: PASS: all five round-1 fixes landed. validate and compare give 0 errors and 0 warnings. The sheets are fresh (newer than index.html), and all three runs pass with 0 hidden items. L5 is visible with ✓ 1 at 390x844 and 360x640. The copy equals the model answer (Python, True), the marks add to 1 and every figure was recomputed (review/round-2-final.md)
Notes, not fixes: record voice again for s01, s03, s04, s04_ok, s05 (new), intro and end before video; at 1280x720 the end card covers the last copy lines when it opens ([player], KNOWN-ISSUES).
Fixes for the writer: none.
Verdict: PASS

## Visual rework
Following `pipeline/rules/visual-first.md`.
- **Opening (what would you do):** the student is CARO Tech's project manager judging the software team. Sir no longer reads the question. He tells it in three short sentences over a new coloured picture, `figures.project`, made by `fig_project.py`. The team is on screen from the first second. The six-month calendar, the budget bar, the outside firm and the "Delivered on time" tick appear as he names each one. As he says the deciding phrases, he underlines them on the card: within six months, budget of ₹ 12,00,000, outsourcing, on time. Then he highlights the ask.
- **Picture:** `fig_project.svg` is 400×174. It uses five colours: team blue, calendar green, budget gold, outside firm purple, overflow crimson. The budget bar is drawn to scale at 7 px per lakh, and the + ₹ 2,00,000 overflow sits on top of it. It is never summed. EFFECTIVE ✓ and NOT EFFICIENT ✗ stamps appear as each verdict is earned. It is re-pinned in each section.
- **Visual anchors:**
  - Effectiveness: the calendar and its tick, which pulse on the right answer, then the EFFECTIVE stamp.
  - Efficiency: the budget bar pulses. After the catch, the crimson overflow block appears (before/after).
  - The verdict: the overflow pulses, then the NOT EFFICIENT stamp appears with the answer line.
- **Interactions (3, one every 20 to 30 s):**
  - s02 `pick`, as the manager: tap the part of the picture that shows effectiveness. Options: calendar, budget bar or outside firm.
  - s03 `catch`: the cost words on the card. This was kept.
  - s04 `mcq`: the option for the manager's report. This was kept and still earns the mark.
  - No kind repeats.
- **Structure:** there are now 4 parts: You are the manager · Efficient? · The bill · Your verdict. The verdict got its own part so the re-shown card is never cut off under the subtitles while Sir talks. Scene ids s03 to s05 were kept, so their recorded nudges stay valid. The new scene is s02b.
- **Kept:** the copy is word for word the teachers' model answer (checked in Python). The mark is 1, on the answer line. Correctness is unchanged.
- **Main path:** 99.6 s before, 98.7 s after. The limit is 100 s. Sir's talk was shortened to make room.
- **Checks:**
  - validate: PASS, 0 errors. One warning: the profile expects 1 to 2 asks, but visual-first.md sets 2 to 3 for 1 mark, and that rule wins.
  - compare: PASS, 0 errors. Three variety warnings: lesson 03 also uses `pick`/where-on-figure.
  - build: done.
  - test.js: PASS at 390x844, at 360x640 with --wrong, and at 1280x720.
  - export_script: done.
- **Voice needed:** intro, s01, s02 (new words), s02_ok, s02_w*, s02_hint, s02b (new), s03, s04, s04_ok, s05, end. The s03 and s04 wrong-answer nudges and hints are unchanged.

## Changes made (visual review)
Source: `review/round-v1-visual.md`. All three fixes applied. The copy is still word for word the teachers' model answer (checked in Python: True), the mark is 1 on the answer line, and the main path is 227 words, about 98.7 s (limit 100 s).

1. **Fix 1, figure tap areas (applied).** In `fig_project.py`, `flag` now has `data-pick="time"`. The calendar's tap rect is cut to `x 16, y 4, 260 × 56` (ends at y 60, above the outside firm's y 66). A new `check_taps()` asserts that no two pick rects overlap. The figure was regenerated with `--write`, not edited by hand. With fix 2 dropping the pick, these areas are now unused, but the figure is safe if a pick comes back.
2. **Fix 2, predict in s01 and an opening of its own (applied).**
   - s01 sentence 3 is now the lead-in: "Do students ka verdict dekho: tum kiske saath ho?"
   - A `students` card shows Riya ("Budget crossed. / Neither!") and Aman ("On time. / Job done!"). Then comes a `two` ask, device `predict-then-see`, with the options Riya / Aman / Both half right.
   - The validator needs exactly one right option, so "Both half right" is it. Its praise gives no verdict: "Achha guess!" · "Dono aadhe sahi; kaise, wo do words batayenge."
   - The Riya and Aman nudges each grant the half that is true, then end "dekhte hain, phir socho." with no verdict.
   - The ask highlight moved to 3.05, and the card appears at 2.92.
   - The s02 `pick` was dropped. s02 is now a teach scene: write L1, pulse `cal` and `flag` at 1.05 on "Ye calendar dekho: software chhe mahine me deliver hua…", write L2 at 1.5, show `stE` at 1.85.
   - Asks: two, catch, mcq (3, inside 2 to 3 for 1 mark). The pick/where-on-figure overlap with -03 is gone.
3. **Fix 3, the daily-life analogy (applied).**
   - s05 has a new sentence 2: "Jaise auto time par pahuncha, par meter se zyada paisa laga: pahunche, par mehenga pada."
   - A `draw` block, `figures.auto`, comes in at 2.15, after L5. It is made by the new `fig_auto.py` with the scene kit: an orange auto with a ✓ "Reached on time" and a teal fare meter with a ✗ "Fare over the plan". It is 400×120, with no scene-kit warnings, checked in `render_svg.js`. Its caption is "Reached on time, but paid too much".
   - To pay for it, end sentences 0 and 1 were cut. `remember_at` is now [0.15, 0.4, 0.65] and `card_at` is 0.85.

**Checks:**
- validate: PASS, 0 errors. 2 warnings:
  - 3 asks against the profile's 1 to 2 (visual-first wins);
  - "should open with Sir talking": s01 counts as A because it carries the ask, but Sir speaks 4 sentences first.
- compare: PASS, 0 errors. 2 warnings:
  - `two` is now in 2 of 3 chapter lessons (-02 has it at s04);
  - predict-then-see does not usually suit `two`.

  Both follow from the reviewer's choice of kind.
- build: done.
- test.js: PASS at 390x844, at 360x640 with --wrong, and at 1280x720. 0 hidden, 0 overflow.
- export_script: done.

**Open checks:**
- Without voice, the s01 ask opens while Aman's two short lines are still being written. They finish under the open card. Check again after s01 is recorded, since the real clip is longer.
- At 390x844 the end card covers the analogy's labels when it opens. This is the known [player] end-card issue. The labels are visible during s05 sentence 2.

**Voice needed:** intro, s01, s01_w0, s01_w1, s01_ok, s01_hint, s02, s02b, s03, s04, s04_ok, s05, end.

## Visual rework check
Checker: fresh agent (not the writer or the visual reviewer). Read visual-first.md, figure-guide.md, schema.md, the Business Studies guide, review/round-v1-visual.md, "Changes made (visual review)", lesson.json, question.json, fig_project.py/.svg, fig_auto.py.

- **Fix 1 landed.** fig_project.svg: `flag` has `data-pick="time"`; the `cal` tap rect is x 16, y 4, 260 × 56 (ends y 60, above `out` at y 66). The pick was then dropped, so this only guards a future pick.
- **Fix 2 landed.** s01 opens on the figure built part by part (team, calendar, budget, outside firm, tick), then Riya and Aman cards, then a `two` ask (predict-then-see): Riya / Aman / Both half right. The nudges give no verdict. s02 is now a teach scene (L1, pulse cal and flag, L2, EFFECTIVE stamp). Asks: two, catch, mcq.
- **Fix 3 landed.** s05 has the auto and fare-meter analogy (`figures.auto`). It comes after L5, so it gives nothing away. End sentences 0 and 1 were cut.
- **validate:** PASS, 0 errors, 2 warnings (3 asks for 1 mark; s01 counts as an ask scene). Pattern: A:two T T A:catch A:mcq T. **compare:** PASS, 0 errors, 2 variety warnings (`two` budget; predict-then-see on `two`). These are design choices the visual reviewer made, not defects.
- **Copy and mark unchanged:** the five written lines match question.json `model_answer` L1 to L5 word for word. The only differences are nbsp in the ₹ figures and the answer line shown without bold. The mark is 1, on the answer line only.
- **Screens:** the tests (19:22 to 19:24) are newer than index.html (18:57). report.json at all three sizes: finished, 0 errors, 0 overflow, 0 hidden, 0 size changes, every ask found.
  - 390x844 sheets 0 and 1 checked.
  - 360x640-wrong sheets 0 and 2 checked: the wrong taps get nudges, the right taps get praise, the stamps come only after they are earned, and L4, L5 and ✓ 1 are visible at 360.
- **Visual-first:** the picture is on screen at t=0. Sir tells the case in short sentences; he does not read it aloud. The student is busy at about 28 s (gut call), then with the catch and the mcq. Nothing is given away: the +₹ 2,00,000 overflow comes only after the catch, and NOT EFFICIENT only after the mcq.
- **Open checks (not fixes, voice-timing and known player issues):**
  - Without voice, the s01 ask opens before Aman's lines finish writing (390 frame 06 shows "On ti"; at 360 the cards sit under the open ask). Recheck after s01 is recorded, because the real clip is longer.
  - The end card covers the auto analogy labels: the known [player] end-card issue.
  - The s04 scroll overlap under the pinned figure is a [player] issue: add it to KNOWN-ISSUES if it is not there already.
  - Voice is still needed for: intro, s01 (+ w0, w1, ok, hint), s02, s02b, s03, s04, s04_ok, s05, end.

Verdict: PASS
