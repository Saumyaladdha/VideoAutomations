
## Changes made (round 1)

Edits were made in `make_lesson.py` (it writes `lesson.json`) and `fig_tube.py` (it writes `fig_tube.svg` and puts it into `figures.tube`).

**Examiner 1 / Content 1: the `dye` nudge in s02 stated a false fact.** Replaced `say[0]` with the examiner's text in all three languages (the examiner wins where the two fixes differ): "Methyl orange sirf ek indicator hai, wo chromate ion ko badalta nahi, aur is basic solution me wo khud yellow hi dikhta hai; yellow ion ke saath kya hua, wo dekho, phir socho." It does not mention acid, H plus or dichromate, and it still ends "phir socho."

**Content 2: option (A) gets its sentence.** s03 sentence 2 is now "To liquid ko H plus dena hi tha; N a O H, sodium hydrogen carbonate basic hain, acid sirf H C l hai." (`dev` and `en` match.) L3 is written at 2.2, on "H plus dena hi tha", and the `hplus` pulse is at 2.1.

**Content 3: the trap is named once, in red.** Added a red `write` after the answer line, outside the teachers' copy and with no mark: `Not (B) : methyl orange gives no H^{+}` (35 characters). It is written at 4.1, as Sir says "B nahi, methyl orange H plus nahi deta." The end's second sentence is cut to "Methyl orange sirf indicator hai." so the trap is not told twice in full. The remember point stays, at 1.3.

**Content 4: Hinglish wording.**
- s02 s0 now says "aur unke upar daala yellow potassium chromate".
- The equation sentence now says "... plus two H plus se banta hai C r two O seven two minus, plus H two O".

**Content 5: length.** The main path is 228 words, about 99 s, inside the 100 s limit. s03 is 83 words, under the 85-word limit for talking without a break. To make room I cut words outside the copy:
- the intro, now "Ye ek mark ka lab question hai." and "Solve se pehle guess karo, …";
- "coloured" in s01 s0 (the underline moved to 0.3, on "yellow");
- "pehle se" and "tube me" in s01;
- "wo" and "aur" in s02.

No line of the copy changed.

**Screen 1: no write during the praise.** Removed L1 from `ok:1.25` in s02. The praise now only swaps the figure: `q` → `hplus`, and `ion2`. L1 is written at the start of s03, at 0.25, as Sir says "Copy me likho: acid me yellow chromate ion, orange dichromate ion ban jaata hai." I checked at 360x640 (wrong-first run, `11_after-s02`): the board no longer moves while the card is open. The heading stays clear of the pill in every s03 screen.

**Screen 2: the finished copy holds before the end.**
- The answer line is now its own short sentence, "Answer, option D, H C l solution.", and is written at 3.05.
- Two sentences follow it: the red trap line, then "Bas, ek mark ke liye itna."

A real-speed run on a scratch copy at 360x640 (`/private/tmp/claude-501/s/360924955875/scratchpad/dblock-r1/test/360x640/`, frames 18 to 20) shows the complete copy, with [1] and the red line, on screen through two sentences (about 6 s) before the end board.

**Screen 3: the colour words are bigger.** The `sm` class is gone from "yellow" and "orange" in `fig_tube.py`, and the figure's own class check is updated to match. The words now render at normal label size. At 360 they clear the raised 2− and the right edge. "a few drops :" stays `sm`.

**Checks after the fixes**
- `validate.py`: PASS, 0 errors and 0 warnings.
- `compare.py`: PASS, 0 errors and 0 warnings.
- `build.py`: done, 10 clips, no audio yet.
- `test.js` at 390x844, 360x640 `--wrong` and 1280x720: all PASS. Each run finished with 0 errors, 0 overflow, 0 hidden and 0 size changes.
- `export_script.py`: `script.md` rewritten, exit code 0.

## Round 1
- Examiner: FIX: copy matches the model answer word for word, 1 mark; the `dye` nudge said a false fact (a few drops cannot colour a tube) (review/round-1-examiner.md)
- Content: FIX: same false `dye` nudge; option (A) had no sentence; trap never written in red; two stiff Hinglish lines; length budget (review/round-1-content.md)
- Screens: FIX: praise-time write pushed the heading under the pill at 360; finished copy held only about 3 s; "yellow"/"orange" labels too small (review/round-1-screen.md)
Fixes for the writer:
1. s02 `dye` nudge: replace with the true reason (indicator, does not change chromate, yellow in this basic solution).
2. s03: one sentence on why NaOH and NaHCO_3 are wrong (basic).
3. s03: one red line after the answer, "Not (B) : methyl orange gives no H^{+}"; shorten the end so the trap is not told twice.
4. s02 s0 "unke upar daala", s03 s1 "se banta hai".
5. Keep the main path ≤ 100 s.
6. Move the s02 `ok:1.25` write to s03 at about 0.25, said at the start of s03.
7. Write the answer line earlier and add a closing sentence so the full copy holds before the end.
8. `figures.tube`: drop `sm` from "yellow" and "orange".
Verdict: FIX

## Round 2
- Final review: PASS: all 8 round-1 fixes landed (none refused); validate and compare PASS with 0 errors and 0 warnings; three test runs are fresh and clean; copy matches the model answer line for line, 1 mark; equation balanced (atoms and charge); main path 228 words, about 99 s (review/round-2-final.md)
Fixes for the writer: none.
Verdict: PASS

## Colour pass
- Figure `tube` (fig_tube.py, regenerated with `--write`): the tube outline stays navy `ln` (container); the drops, their leader and "a few drops :" are blue (`s1 f1` / `t1`), and the H+ they give is blue `t1` too, shown only after the ask, so it names nothing early; "yellow" and CrO4 2− gold `t7`; "orange" and Cr2O7 2− orange `t2`; the "?" stays red. The two liquids keep their real colours (#FFD60A, #F77F00). Hard-coded drop fill replaced by `f1`. data-p / data-on unchanged; geometry, words and timing unchanged.
- validate PASS, build OK, test.js PASS at 390x844, 360x640 --wrong, 1280x720.

## Visual rework
- **Opening (guess first, a bet).** The question is no longer read aloud. Sir tells the story in three short sentences while the new story figure `lab` (`fig_lab.py`) draws itself part by part: "Abhishek's test tube", the tube, the drops with a red "?", the tilted K_2CrO_4 bottle, the yellow stream, the yellow liquid rising (CrO_4^{2−}), then the swap to orange. He underlines "not clean… few drops", "yellow coloured potassium chromate solution" and "changing immediately to orange" and highlights "most likely to be present" on the card as he says them. Then the student bets at about 20 s: "Guess first: the few drops were… an acid / a base / a dye", with Sure / Think so / Guessing. The guess is checked at the end: s05 closes with "Aur tumhara guess, acid, ekdum sahi nikla!" and a green "Guess ✓" stamp. The other Chemistry lessons open with two students (carbonyl) and an estimate (solutions).
- **Visual anchors.** Chromate to dichromate is shown as the tube's colour swap, with the Cr_2O_7^{2−} label appearing as Sir names it. H^{+} drops into the place of the "?" once the student finds it. The options are a second figure, `shelf` (`fig_shelf.py`): four reagent bottles A to D, each with its own cap colour. None of them is blue, gold or orange, so colour gives no hint. Methyl orange is drawn orange-red, which makes the trap visible. After the sort, D gets a green ring with a blue H^{+}, and with the red trap line B gets a red cross and "no H^{+}".
- **Hands busy.** There are now 3 asks, up from 1: the bet (mcq + bet, confidence-bet); tiles to fill the gap in 2CrO_4^{2−} + 2 ? → Cr_2O_7^{2−} + H_2O (H^{+} / OH^{−} / Na^{+}, next-step); and a sort of the four bottles into Acid / Base / Indicator (sort, why). The H^{+} tiles ask and the sort carry the mark-earning decisions. The asks come at about 20 s, 33 s and 63 s, and no special kind repeats in a row.
- **Kept.** The copy is the teachers' model answer word for word (the same four lines as before, [1] on "Answer : (D) HCl solution"), with the red trap line after it. The facts and both sections are as before. The old s02 mcq was replaced by the bet and the tiles. The "dye" nudge keeps the round-1 corrected fact. `fig_tube.py` and `fig_tube.svg` were retired; the backup is in the scratchpad.
- **Main path:** 228 words, about 99 s before; 220 words, about 96 s after (limit 100 s).
- **Checks:** `validate.py` PASS (0 errors, 0 warnings). `compare.py` PASS (0 errors, 2 variety warnings: device "why" on a sort ask; no device in the menu fits sorting reagents). `build.py` OK, 22 clips, no audio yet. `test.js` PASS at 390x844, at 360x640 --wrong and at 1280x720 (0 errors, overflow, hidden and size changes). `script.md` re-exported. Voice is still to be recorded, and the lesson needs a fresh review round (step 9) before voice.

## Changes made (visual review)

Fixes from review/round-v1-visual.md, all made in the generator scripts (make_lesson.py, fig_lab.py), then lesson.json regenerated.

1. **s03: the found H^{+} lands on the drops.** Added `{"at": "ok:0.2", "type": "swap", "hide": ["q"], "show": ["hplus"]}` and `{"at": "ok:0.3", "type": "pulse", "ids": ["drops", "hplus"]}`. These play during the praise line "Waah, H plus!". The `pulse` of `q` at 1.4 is gone. In its place the drops pulse at 1.6 ("drops ne kya diya?"), so the board still changes while Sir asks, and the red "?" is never pulsed again. Checked on the 390x844 screen after s03: "a few drops : H^{+}" in blue, with no "?".
2. **s04: Sir no longer dictates the equation.** Sentence 2 is now "Aur equation wahi, jo tumne abhi bhara." (dev "और इक्वेशन वही, जो तुमने अभी भरा।", en "And the equation is the one you just filled in."). The `write` of the equation moved to 2.1, on the word "equation". This removes about 6 s of letter-by-letter reading, so the gap between tiles and sort is now under 30 s.
3. **fig_lab.py: Abhishek is drawn on the board.** New part `abhi`: head with a skin fill, navy hair, eyes and a smile, a white lab coat in navy outline with lapels, and a soft blue shirt. He sits in the empty left area (x 30–114, y 46–128), below the name and above "a few drops :". He is shown with `name` at s01 0. New part `wow`: raised eyebrows and an orange "!", shown with the swap to orange at s01 1.75. New checks in fig_lab.py keep him clear of the name, the tube, the drops note and its leader. The optional happy Abhishek on the shelf figure was not added: the review lists it as optional, and the lab figure already carries him through section 1.
- Also: plural "thin" in "kuch drops thin", "Wo drops kya thin" and "drops acid thin" (the review's optional point), to match the dev text.

Teachers' copy lines (L1–L4), the marks [1] and the trap line are unchanged. Asks are still mcq+bet / tiles / sort, and the main path is about 90 s, within the 1-mark limit of 100 s.

Checks rerun:
- validate.py: PASS, 0 errors, 0 warnings (about 2.7 min of speech across every branch, 22 clips).
- compare.py: PASS, 0 errors, 2 warnings. Both are the known device "why" on a sort ask, which is a pipeline gap (variety.md lists no device for sort).
- build.py: built, no audio yet.
- test.js 390x844: PASS. --wrong --size 360x640: PASS. --size 1280x720: PASS. All three with 0 errors, 0 overflow, 0 hidden and 0 size changes.
- export_script.py: script.md rewritten.

## Visual rework check

Fresh checker (did not write or fix the lesson). Read review/round-v1-visual.md and "Changes made (visual review)"; checked lesson.json, the test reports and the newest contact sheets (390x844 and 360x640-wrong, 18:32–18:34, newer than index.html 18:31, so no rerun needed).

- validate.py: PASS, 0 errors, 0 warnings, pattern T A:mcq A:tiles A:sort T, about 2.7 min of speech, 22 clips.
- Test reports 390x844 and 360x640-wrong: finished, 0 errors, 0 overflow, 0 hidden, 0 size changes.
- Fix 1 landed: s03 has `ok:0.2` swap q → hplus and `ok:0.3` pulse drops+hplus; the only remaining pulse of `q` is in s01 (2.5), before the question is asked. Sheet 390 frame 09 shows "a few drops : H+" in blue, no red "?".
- Fix 2 landed: s04 subtitle reads "And the equation is the one you just filled in."; no letter-by-letter dictation.
- Fix 3 landed: Abhishek (part `abhi`) drawn in the left area from the first frame; `wow` (raised brows, orange "!") appears with the orange swap. He clears the name, tube and the "a few drops :" leader at both sizes.
- Opening: picture first (Abhishek, tube, pour, colour swap) with short story lines; Sir does not read the question aloud; bet at about 20 s.
- Student busy: mcq+bet, tiles, sort; wrong-first path at 360 gives the nudges ("In a base chromate stays yellow", "the colour does not change; think again").
- Copy and marks unchanged: all four teachers' lines are word for word in lesson.json; marks 1, tick "✓ 1" beside the answer. Equation balanced (Cr, O, H, charge).
- Nothing given away early: Cr2O7^2− label held to s03; D's H+ and green ring only in s05.
- Screens: nothing cut off or overlapping on either sheet. Known player issue (card top line cut mid-letter after scrolling to the highlight) is shared, not this lesson.

Remaining fixes: none.

Verdict: PASS
