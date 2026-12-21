# Visual review v1 · c12-phy-electric-charges-01 (Assertion–Reason, 1 mark)

Reviewer: fresh (not the writer). Rule: `pipeline/rules/visual-first.md`, plus figure-guide, schema, subjects/physics/guide.md.

## What I checked

- **Validator:** `validate.py` PASS, 0 errors, 1 warning ("3 asks for 1 marks (expected 1 to 2)"). That warning comes from the Physics profile. visual-first §3 sets 2 to 3 asks for 1 mark and wins, so 3 is correct. Pattern `T A:lightning A:catch A:mcq T`, about 2.9 min of speech in all branches. Main path about 219 words, about 95 s, inside the 100 s limit for 1 mark. `compare.py` 0/0.
- **Opening:** passes. Right after the intro, s01 pins the `car` figure. It draws part by part as Sir speaks: cloud 0.1, rain 0.3, road 0.55, car 0.7, person 1.25, bolt 1.7. The student sees the storm scene within the first seconds. Sir tells it as a short story and does not read A and R.
- **Different from the other two reworked Physics lessons:** passes. dual-nature opens predict-first on a street-lamp picture with `pick`. moving-charges opens wrong-answer-first on the card with `two`. This lesson opens on the scene with a `lightning` round first.
- **Hands busy:** passes. The first ask (s02 lightning) comes about 25 s after the start. The next gap is s02 ok + s03, about 30 s, then s03 ok + s04, about 22 s. After the last ask, s05 and the end run about 28 s. Three different kinds with no repeat in a row. The tests found every ask at all three sizes.
- **Something to see for each idea:** passes. Check A has the orange `flow` over the outer surface. Check R has the green `safe` fill and `E = 0`, with e0 pulsing. The Link has person and safe pulsing. No text-only stretch is longer than 20 s.
- **Answer not given away:** passes. `flow` appears only on ok:1.25 in s02. `safe` and `e0` appear only on ok:1.6 in s04, after the MCQ. Check A is written only after the catch. Red is used only for the trap line. One borderline point: the s04 red line "Even if both are true…" leans towards "both true" before the MCQ. It is phrased as a condition and is the trap the board sets, so I accept it.
- **Copy vs the model answer:** passes. The Check A, Check R and Link texts are the teachers' sentences word for word. The "So A/R is true" and "So R correctly explains A" endings are carried by the point heads ("Check A: true", "Check R: true", "Link: R explains A"), as the Physics guide prescribes for A–R. The Answer line is (A) with the option's full words and mark [1]. Marks are unchanged (1).
- **Physics in the figure:** passes. The car is a closed outline. The flow is outside the body and lands on the ground beside the wheels, which is right: the discharge jumps past the tyres. The person and E = 0 are inside, and there is no charge inside. The "tyres stop the charge = false" card is right.
- **Screens:** the sheets are newer than index.html (index 18:18:50, first screen 18:18:53). The reports at 390x844, 360x640 --wrong and 1280x720 show 0 errors, 0 overflow, 0 hidden and 0 size changes. Nothing in the lesson is cut off or overlapping. The figure labels (lightning, outer surface, ground, E = 0) are readable at 360 px. The card with its four options fits above the catch card at 360x640.
  - At 360x640 and 1280x720 the "Earlier boards · N" pill sits over the section heading (for example 1280x720/12_2-1-s05). This is already in KNOWN-ISSUES [player], so it is not a fix for this lesson.
- **Hinglish:** mostly natural. One word is off: "stroke" in the B nudge (fix 5).

## Where it falls short of visual-first.md

The lesson is clean and correct, but it misses three things the rule asks for:
- the daily-life analogy picture (§0b);
- a named character carried through the lesson (§0b);
- the "see the surprise, Sir says why in one line" beat after the predict (§0.3). The lightning round's real misconception is the rubber tyres, and nobody ever explains it on the main path. Only the B nudge mentions it.

s03 also still nearly reads A aloud.

## Fixes

1. **s04, the analogy (§0b), with a picture.** Change the first sentence to: "Ab andar dekho: charge bahar hi bahar nikal gaya, andar ek bhi charge nahi, bilkul band steel ki lift jaisa, jahan phone ka signal bhi andar nahi aata." In `fig_car.py`, add a small part `lift`: a closed steel box with a phone showing a crossed-out signal and the label "closed metal box", bottom-right, clear of the rain, the flow and the labels (add the clearance to `check()`). Add `{"at":0.6,"type":"show","ids":["lift"]}` to s04. Add it to the s05 pinned show list as well if s05 re-pins the figure. The words are paid for by fixes 4 and 6.
2. **s02 ok_say, the surprise line (§0.3).** Replace the second sentence with: "Tyres nahi rokte: itna bada charge unke upar se kood kar ground me jaata hai, metal body ki outer surface par daudte hue." Keep `flow` at ok:1.25 and the blue status at ok:1.7. Pulse the tyres or the flow ends at the ground on "kood kar" if the figure has a part for it.
3. **s01, s05 and the intro, name the person (§0b, one character carried through).** In s01 change "Andar ek person baitha hai…" to "Andar Aman baitha hai…". In s05 change "Person isi zero field se safe hai…" to "Aman isi zero field se safe hai…". Optionally, in the s04 B nudge change "person ki safety" to "Aman ki safety". The copy keeps "The person" word for word.
4. **s03 sentence 1, do not read A aloud (§1).** Replace "Card par yahi hai: closed car par lightning strike kare, to person safe hai." with "Card par ye teen phrases dekho: closed car, lightning, safe." Keep the three `mark`s at 0.35 / 0.6 / 0.9 so each lands as it is named. This saves about 6 words.
5. **s04 option B nudge, natural Hinglish.** Change "Par tyres to stroke ko rok hi nahi sakte the" to "Par tyres to charge ko rok hi nahi sakte the".
6. **s04 sentence 3, length.** Remove "Kaunsa option sahi hai?" (the ask card already shows "Which option is correct?") and move the timings to the two sentences left: the status "no charge inside the shell" on sentence 1, the red line at 1.4. Check that the main path stays at 100 s or less with `validate.py`.

After the fixes: run `fig_car.py`, then `make_lesson.py`, `validate.py`, `compare.py`, `build.py` and the three `test.js` runs. The voice is still open for all clips, as `review.md` says.

Visual verdict: FIX
