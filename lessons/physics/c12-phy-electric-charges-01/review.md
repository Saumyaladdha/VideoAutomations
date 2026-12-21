# Review · c12-phy-electric-charges-01

Round 1 reports: `review/round-1-examiner.md` (PASS, no fix), `review/round-1-content.md` (FIX: 2), `review/round-1-screen.md` (FIX: 1).

## Changes made (round 1)

Examiner: no fix on the copy. Its notes (s01/s02 voice cuts, 4 silent clips in the video record, "1 marks" in the script header, option wording to be confirmed by the teachers) are for the voice/video steps and the user; the voice part is the same as content fix 1 below.

1. **Content fix 1 [voice]: record s01, s02, s02_w0 again.** Ran `voice.py c12-phy-electric-charges-01 --only s01,s02,s02_w0,s03_ok,s04 --force --batch 1` (s03_ok and s04 included because screen fix 1 changed their text). **Not done:** every request returned 402, "the Gemini project has no credits left". The old mis-cut s01, s02 and s02_w0 clips are still in `audio/`; s03_ok and s04 have no audio (the player shows the words and times them without sound). `lesson.json` needed no change for this fix. Still to do once funds are added: the command above, then `check_speech.py` (s01 must end "…electrostatic field zero hota hai", s02 must run "Car ki body metal ki hai … kaunse words hain wo?", s02_w0 must start "'Electrostatic field' to wo quantity hai"), build, test, and record the video again. Written under "Needs" in `plan.md`.
2. **Content fix 2 [figure]: no red in the charge flow.** In `fig_car.py` the `flow` part now draws in a warm orange in the bolt's family: each `ray dr` and `ray dash` path has `style="stroke:#DD6B20"`, each arrow head `style="fill:#DD6B20"`, and the label is `<text class="lb"><tspan style="fill:#C05621">outer surface</tspan></text>`. The bolt (amber), the body (light blue), "E = 0" (green) and all geometry are unchanged. `check()` has a new assert: no `ray`, `arrow` or `lb r` part without its own colour (it finds 11 such parts in the old figure, 0 in the new). `fig_car.py` passes all checks; the SVG went into `lesson.json` through `make_lesson.py`. At 360x640 (`test/360x640-wrong/12_ask-s03.png`) the only red on the s03 screen is the trap line.
3. **Screen fix 1: Check R, the Link and the Answer line were hidden under the open MCQ card at 360x640.** Applied the s04 route the reviewer gave:
   - the s03 praise is now two entries: "Bilkul!" + "Andar charge nahi, to har point par field zero hai."; `e0` stays in the praise (ok:1.6, on "field zero"), and so does the green status "E = 0 inside: shielded" (ok:1.75);
   - a new scene **s04 "Write the answer"**, no ask, in section 2 under the pinned figure, carries the rest of the praise sentence for sentence: "To yahi electrostatic shielding hai, isliye R true hai." writes **Check R: true** (0.35); "Person isi zero field se safe hai, to R hi A ka reason hai." writes **Link: R explains A** (1.3); "To answer option A: dono true hain, aur R correct explanation hai." writes the **Answer** line with its mark [1] (2.3). The first sentence now starts with "To", the bridge after an answer (lesson-rules §4), and keeps the reviewer's words otherwise;
   - checked with timed screens of s04 at 360x640 (a puppeteer script in the scratchpad): the heads of Check R and the Link and both lines of the Answer with ✓1 are on screen together while Sir says the answer; the test runs report 0 hidden at all three sizes.
   - Main path: 226 words (was 224), about 98 s, inside 40 to 100 s. Copy unchanged in words, order and marks (1).

Checks after the fixes:
- `fig_car.py`: all checks passed.
- `validate.py`: PASS, 0 errors, 0 warnings, 15 voice clips.
- `compare.py`: PASS, 7 peers, 0 errors, 0 warnings.
- `build.py`: built, 15 clips, 13 with audio (s03_ok and s04 wait for voice).
- `test.js`: 390x844 PASS · 360x640 --wrong PASS · 1280x720 PASS (0 errors, 0 overflow, 0 hidden, 0 size changes).
- `export_script.py`: `script.md` written.
- Not run: the speech check and the video, which need the new voice clips.

## Round 1
- Examiner: PASS: every model-answer line on the copy word for word, in order, mark 1 on the answer line; voice cuts noted for the voice step (review/round-1-examiner.md)
- Content: FIX: s01/s02/s02_w0 voice clips cut at the wrong sentence; red used for the charge flow as well as the trap (review/round-1-content.md)
- Screens: FIX: Check R, Link and the Answer line hidden under the open MCQ card at 360x640 (review/round-1-screen.md)
Fixes for the writer:
1. [voice] Record s01, s02, s02_w0 again and rerun the speech check.
2. [figure] Charge flow and "outer surface" in orange, not red, so red stays the trap colour.
3. [lesson] Move Check R, Link and the Answer line into a new no-ask scene s04 written with the card closed.
Verdict: FIX

## Round 2
- Final review: PASS: fix 2 (orange flow; only red is the trap line) and fix 3 (s04; all three blocks readable at 360x640, 390x844, 1280x720) landed; fix 1 not done because the voice API has no credits (402), a voice-step item with no lesson change; validate and compare 0/0, three fresh test runs 0 errors/overflow/hidden/size changes; copy equals the model answer word for word, 1 mark, main path ≈ 98.8 s (review/round-2-final.md)
Fixes for the writer: none. Open for the voice step: record s01, s02, s02_w0, s03_ok, s04 once credits are added, rerun the speech check, build, test, and record the video again.
Verdict: PASS

## Visual rework

Rule: `pipeline/rules/visual-first.md`. Made again from `make_lesson.py` and `fig_car.py` (both edited; run `fig_car.py`, then `make_lesson.py`).

**Opening: the storm, drawn part by part (style.opening `real-scene-first`).** Section 1 "The storm" pins the `car` figure at full size from the first word of s01. Sir no longer reads A and R: he tells it as a story in two short sentences while the picture draws itself: cloud, rain, road, car, the person inside, then the glowing lightning bolt on the roof ("lightning hits the roof"). The other two reworked Physics lessons (dual-nature, moving-charges) open with other moves; this one opens on the scene.

**Figure (`fig_car.py`).** It now has a storm above the car: a grey gradient cloud and blue rain, which sit clear of the labels. The car has a light-blue body and a green `safe` fill (the shielded inside), and the person is a separate part. The charge is drawn as animated orange `flow2` dashes running over the outer surface to the road. Red is still kept for the trap line only. The parts appear in this order: cloud, rain, road, car, safe, person, bolt, flow, e0. `check()` was rewritten for the new parts. It checks that the outline is closed, that the stroke runs from the cloud to the roof, that the flow stays outside the body and lands on the road, that the person and "E = 0" are inside, and that the labels are clear of rain, cloud and lines. All checks pass. Render checked with `render_svg.js`, and the labels are readable at phone width.

**Interactions (3 asks; before: 2):**
1. s02 **lightning round** (new, `quick-recall`): three true/false cards about where the charge goes (through the person / the tyres stop it / over the metal body). When the student gets them right, the charge is drawn running over the outer surface to the ground.
2. s03 **catch** (kept): in section 2 the question card comes in and Sir highlights its deciding phrases (closed car, lightning strikes, is safe) as he says them. The student then taps "closed conducting shell", and Check A is written.
3. s04 **mcq** (kept, the mark-earning decision): picture re-pinned small, "no charge inside the shell". On the right answer the inside turns green and "E = 0" appears.

**Visual anchors.** Check A is the charge running over the outer surface. Check R is the green inside with "E = 0", which pulses as Check R is written. For the Link, the person and the green inside pulse as the Link is written.

**Layout.** The question card moved from section 1 to its own section 2 ("Check A: the card"). With the picture pinned above it, the card and its four options were cut off at 360x640 and 1280x720. It is now three sections: The storm / Check A: the card / Check R and the Link.

**Kept.** The copy is unchanged, word for word (Check A, Check R, Link, and the Answer line with [1]). The B/C/D nudges are kept, and the B nudge now points back to the lightning round.

**Main path.** Before: 226 words, about 98 s. After: 219 words, about 95 s (limit 100 s).

**Checks.**
- `validate.py`: PASS, 0 errors, 1 warning: "3 asks for 1 marks (expected 1 to 2)". The Physics profile allows 1 to 2 asks, but visual-first.md sets 2 to 3 for 1 mark and wins where the rules disagree.
- `compare.py`: PASS, 0 errors, 0 warnings.
- `build.py`: built with 17 clips.
- `test.js`: 390x844 PASS, 360x640 --wrong PASS, 1280x720 PASS (0 errors, overflow, hidden or size changes).
- `export_script.py`: done.

**Open: voice.** The words changed, so all 17 clips need recording again (`voice.py c12-phy-electric-charges-01`), followed by the speech check, build, test and video. Until then the player shows the words as timed subtitles.

## Changes made (visual review)

Applied all six fixes from `review/round-v1-visual.md`:

1. **Analogy picture (§0b).** `fig_car.py` has a new part `lift`, bottom-right next to the car. It shows a closed steel lift with two doors and a phone inside whose signal bars are crossed out, labelled "closed metal box" (lb sm) under the road. `check()` now also checks that the lift stays at least 6 px from the car scene (car, flow, wheels, rain, cloud, road), that the phone sits inside the lift, that the label stays clear of all lines, the lift and the other four labels, and that everything is inside the margins. s04 sentence 1 now ends with "band steel ki lift jaisa, jahan phone ka signal bhi nahi aata", with `show lift` at 0.6. The reviewer's wording was shortened by two words ("bilkul", "andar") to stay within the length. s05 does not pin the figure again, so the lift stays on the board.
2. **Surprise line (§0.3).** s02 ok_say sentence 2 is now "Tyres nahi rokte: itna bada charge unke upar se kood kar ground me jaata hai, metal body ki outer surface par daudte hue." `flow` still appears at ok:1.25 and the blue status at ok:1.7, and a new `pulse flow` at ok:1.45 lands on "kood kar". The figure has no separate tyre part.
3. **One named character.** "Aman" is now in s01 ("Andar Aman baitha hai…"), s05 ("Aman isi zero field se safe hai…") and the s04 B nudge ("Aman ki safety"). The copy on the board still says "The person", as the teachers wrote it. The intro never mentioned the person, so it is unchanged.
4. **s03 no longer reads A aloud.** Sentence 1 is now "Card par ye teen phrases dekho: closed car, lightning, safe." The three `mark`s stay at 0.35, 0.6 and 0.9.
5. **B nudge.** "stroke" is now "charge".
6. **s04 length.** Removed "Kaunsa option sahi hai?". The status moved to 0.35 (sentence 1), the person pulse to 0.15, and the red trap line stays at 1.4. Once that sentence was gone, `validate.py` warned that "the last spoken sentence before an ask should be the question itself". To fix this, sentence 2 itself now ends in the question: "Dono true lagein, to bhi 'A because R' test karo: kaunsa option?" (11 words, the same as before).

Length: after the fixes the main path was 232 words, over the 230-word limit, and the validator warned at 1.7 min. I cut it to 226 words (about 98 s) by changing the intro line 2 to "Ek mark ka question, chalo dekhein." and s05 line 3 to "To answer option A: dono true, aur R correct explanation." The teachers' copy, the options, the Answer line and the marks [1] are unchanged.

Checks: `fig_car.py` all pass. `validate.py` PASS, 0 errors, 1 warning: "3 asks for 1 marks", which is justified because visual-first §3 sets 2 to 3 asks for 1 mark. `compare.py` PASS, 0/0. `build.py` OK. `test.js` 390x844 PASS, 360x640 --wrong PASS, 1280x720 PASS: 0 errors, 0 overflow, 0 hidden, 0 size changes. `export_script.py` rewrote script.md. Voice: the changed clips (intro, s01, s02, s02_ok, s03, s04, s05 and the others build.py lists) must be recorded again.

## Visual rework check

Checker: fresh (not the writer or the visual reviewer). Read visual-first.md, figure-guide.md, schema.md, the Physics guide, review/round-v1-visual.md and "Changes made (visual review)".

- **All six fixes landed** (checked in lesson.json): (1) `lift` part in the `car` figure (closed steel box, phone with crossed-out signal, label "closed metal box"), shown in s04 with the "band steel ki lift jaisa" line; clear of the flow (flow ends x=314, lift starts x=334). (2) s02 ok_say surprise line "Tyres nahi rokte: … kood kar ground me jaata hai …". (3) "Aman" in s01, s04 B nudge and s05; board copy still says "The person". (4) s03 opens "Card par ye teen phrases dekho: closed car, lightning, safe." and no longer reads A aloud. (5) "stroke" gone. (6) "Kaunsa option sahi hai?" removed; the last line before the MCQ ends in the question.
- **validate.py** PASS, 0 errors, 1 warning ("3 asks for 1 marks", justified by visual-first §3); pattern T A:lightning A:catch A:mcq T. **compare.py** PASS 0/0.
- **Screens:** test sheets (390x844 18:30, 360x640-wrong 18:31, 1280x720 18:32) are newer than index.html (18:29:47), so no rerun needed. Reports: 0 errors, 0 overflow, 0 hidden, 0 size changes; every ask found; wrong-first branches play. Looked at both contact sheets: storm scene draws first (cloud, car, bolt) within the first seconds, lightning round at s02, catch on the card, MCQ, end card. Lift and its label readable at 360 px, nothing cut off or overlapping (the "Earlier boards" pill over the heading is the known [player] issue).
- **Picture first, no reading aloud, student busy:** yes. Opens on the drawn scene told as a story; A/R are never read; three different asks, no long gap.
- **Answer not given away:** `flow` only after the lightning round, `safe`/E = 0 only after the MCQ; the red "Even if both are true: test 'A because R'" line before the MCQ is a condition, not the answer (accepted in v1).
- **Copy and marks unchanged:** Check A, Check R, Link match the teachers' model answer word for word; "Answer: (A) Both A and R are true and R is the correct explanation of A", marks 1.
- **Physics:** discharge over the outer surface to ground, nothing inside, E = 0 inside; lift analogy (closed metal box blocks the signal) is correct shielding.
- Open, not a fix: the changed clips need the voice recorded again before video.

Verdict: PASS
