# Visual-first review, round v1: c12-chem-d-block-01 (Yellow turned orange, 1 mark)

Fresh reviewer. Read: visual-first.md, figure-guide.md, schema.md, exam-first.md, subjects/chemistry/guide.md, question.json, lesson.json, make_lesson.py, fig_lab.py / fig_shelf.py output, review.md, compare.json. Ran validate.py. Opened all three test sheets (all newer than index.html: index 18:19:53, sheets 18:20:46 / 18:22:21 / 18:23:47).

## What I checked

**Opening (visual-first §1).** Good. The `lab` figure is pinned at sentence 0 and builds part by part (tube, drops + red "?", bottle, yellow pour, liquid rises, swap to orange) while Sir tells the story in 3 short sentences. Sir does not read the question; he underlines "not clean… few drops", "yellow coloured potassium chromate solution", "changing immediately to orange" and highlights "most likely to be present" as he says them. Playable moment (bet) at about 20 s.

**Different from the other two Chemistry lessons.** Yes: carbonyl opens with `lightning`, solutions with `examine`; this one with an `mcq` + bet. Ask kinds mcq+bet / tiles / sort, no prop repeated in a row.

**Hands busy.** validate.py: PASS, 0 errors, 0 warnings, about 2.8 min of speech counting every branch. Main path (right answers): intro 4 s, s01 ends 16 s, bet about 20 s, tiles about 33 s, sort about 63 s, then s05 + end to about 96 s. 3 asks, the most allowed for 1 mark. Gaps: 13 s, 30 s, then about 30 s to the end. Both gaps are at the upper limit of the 20 to 30 s rule. Fix 2 shortens the s04 gap.

**Every main idea has something to see.**
- Idea 1 (yellow chromate becomes orange dichromate): seen as the colour swap, and the Cr_2O_7^{2−} label appears in s03. Good.
- Idea 2 (the drops must give H^{+}): nothing changes on the lab figure. The `hplus` part exists in `figures.lab` but no board item ever shows it. The red "?" on the drops is never answered, even though review.md says "H^{+} drops into the place of the '?'". (Fix 1)
- Idea 3 (which bottle): the shelf figure, then the green ring on D and the red cross on B. Good.

**Story character (§0b, §5).** Abhishek appears only as a text label, "Abhishek's test tube". No person is drawn, and the shelf section has no link back to him. The left third of the lab figure (x 10–150, y 40–130) is empty on every screen. (Fix 3)

**Dictation.** s04 is the dull stretch: about 23 s of "Copy me likho…", then Sir reads the equation letter by letter ("two C r O four two minus, plus two H plus…"). The student filled in exactly this equation 10 s earlier. (Fix 2)

**Correctness.**
- Copy against question.json model_answer. Word for word: "The yellow chromate ion changes to the orange dichromate ion when the solution is acidified :", "2CrO_4^{2−} + 2H^{+} → Cr_2O_7^{2−} + H_2O", "∴ The liquid present must supply H^{+} ions, i.e. it is HCl solution.", "Answer : (D) HCl solution" [1]. The marks add up to 1. "Solution :" is dropped and the answer line comes last, which is the layout subjects/chemistry/guide.md prescribes for a 1-mark MCQ.
- Equation balanced: Cr 2/2, O 8/8, H 2/2. Charge: left 2(−2) + 2(+1) = −2, right −2.
- Nudges:
  - OH^{−}: "two extra oxygens" is right (10 against 8).
  - Na^{+}: "has no hydrogen" is right.
  - Base: chromate stays yellow, right.
  - Dye: methyl orange is yellow above pH 4.4, and K_2CrO_4 solution is mildly basic, so it is right.
- Sort bins: NaHCO_3 and NaOH as base, methyl orange as indicator, HCl as acid. Correct at Class 12 level.
- Figures:
  - Real colours: #FFD60A yellow and #F77F00 orange.
  - The K_2CrO_4 bottle is tilted, and the stream leaves from its mouth.
  - Methyl orange bottle drawn orange-red, which is right for the reagent and makes the trap visible.
- Nothing is given away early:
  - The orange colour is in the question itself.
  - The Cr_2O_7^{2−} label is held until s03.
  - On the shelf, the cap colours (purple, teal, green, pink) carry no meaning, and D's blue H^{+} and green ring appear only in s05.

**Screens** (390x844, 360x640-wrong, 1280x720).
- No overflow, no overlap and no size jumps. report.json is clean at all three sizes.
- Shelf labels read well. The "Guess ✓" stamp sits just above D's green ring without touching it.
- The lab figure is small at 360 and 390. The tube is about 60 px wide, and "a few drops :" (sm) is the smallest text, but it is still readable.
- Player issue, not a lesson issue: once the card scrolls to the highlight, its top line is cut through the middle of the letters at 360 and 390 (e.g. "clean and contained a few drops of some"). This was also seen in other lessons.

**Length and Hinglish.**
- Main path about 96 s, within the 1-mark limit of 100 s. 220 words.
- The Hinglish reads naturally ("aur colour turant orange!", "Pehle guess, phir proof.").
- Small point: "kuch drops thi" and "Wo drops kya thi" should be plural "thi**n**" to match the dev text (थीं). That is optional.
- compare.json still warns that device "why" does not suit a sort ask. variety.md lists no device for `sort`, so this is a pipeline gap, not a lesson fix. It belongs in KNOWN-ISSUES.md.

## Fixes

1. **s03 (most important): land the found H^{+} on the drops.**
   - Add board items after the tiles ask is solved: `{"at": "ok:0.2", "type": "swap", "hide": ["q"], "show": ["hplus"]}` and `{"at": "ok:0.3", "type": "pulse", "ids": ["drops", "hplus"]}`. The praise line says "Waah, H plus!".
   - Remove the `pulse` of `q` at s03 1.4 (or move it before 1.4 with nothing after), so the red "?" is not pulsed after it should have been answered.
   - Make the change in make_lesson.py, not by hand in lesson.json.
   - This also makes review.md's claim true. Without it, the mystery mark stays red on the figure for the whole first section.

2. **s04: stop dictating the equation the student just built.**
   - Replace sentence 2, "Equation: two C r O four two minus, plus two H plus, se C r two O seven two minus, plus H two O.", with "Aur equation wahi, jo tumne abhi bhara." (dev: "और इक्वेशन वही, जो तुमने अभी भरा।", en: "And the equation is the one you just filled in.").
   - Keep the `write` of the equation timed to that sentence (about 2.1).
   - This cuts about 6 s of letter-by-letter reading and brings the 33 s → 63 s gap under 30 s.

3. **fig_lab.py: put Abhishek on the board.**
   - Draw a simple Abhishek in the board's style in the empty left area (x about 20–130, y about 36–128, above "a few drops :"): head, shoulders and a lab coat outline in navy `ln` with one soft fill, like the part-by-part build in pipeline/tests/heart-demo/fig_heart.py. Give him part `abhi` and show it with `name` at s01 0.
   - Add a small surprised mark ("!" or raised eyebrows) as part `wow`, shown at the swap (s01 1.75).
   - Optionally, add a small happy variant shown with `okD` in s05, if he can be reused in the shelf figure's free top-left corner.
   - Keep every label inside 8 px of the edge, and keep the "a few drops :" leader clear of him.
   - This carries the story's one character through the lesson (visual-first §0b, §5).

Visual verdict: FIX
