# Visual review, round v1: c12-chem-solutions-01

I am a fresh reviewer. I did not write this lesson.

## What I checked

**Rules read:** `visual-first.md`, `figure-guide.md`, `schema.md`, `subjects/chemistry/guide.md`. I read `lesson.json`, `question.json`, `review.md`, `fig_visual.py` and `fig_dimer.py`. I compared the figure work with `pipeline/tests/heart-demo/fig_heart.py`.

**Validator:** `validate.py` passes with 0 errors and 0 warnings. It reports 8 asks and about 9.3 min of speech in total. The main path is about 360 s by the writer's count; at about 830 words of main-path speech that is about 2.3 words/s. The limit for 5 marks is 290 to 440 s, and 8 asks is the top of the 5 to 8 band for 5 marks.

**Screens:** the three sheets (390x844, 360x640-wrong, 1280x720) are newer than `index.html` (18:30 to 18:35 against 18:27). I opened every 390 sheet, the 360 sheets 0, 2, 3 and 4, two 1280 sheets, and the 390 and 360 full frames.

**Figures:** I rendered `bench`, `dimer`, `ions` and `s8` with every part shown.

### Opening
- The `bench` picture (three vessels, one for each part) is pinned at s01 0.0, and its first vessel appears at 0.2. That is within 10 s of the intro.
- The first playable moment is the s01b `examine` of Neha's copy (spot the mistake, `wrong-answer-first`). The other two Chemistry lessons (carbonyl, d-block) both open `given-first`, so this one is its own game. Good.
- In s01, Sir tells the situation over the picture and does not read the card. Good.
- **Sir still reads the question in three places:**
  - s02 `say[0]` repeats part (i) almost word for word;
  - s04 `say[0]` and `say[2]` read out every number of part (ii);
  - s08 `say[0]` reads out the numbers of part (iii).
  See fixes 2 and 3.

### Something to see for each main idea
- (i) dimer: `dimer` builds m1, then m2, the H-bonds and the label, after the ask. Good.
- (ii) ions and C = n/V: `ions` swaps K_2SO_4 for 2 K^+ + SO_4^{2−}, and the student taps the 2-litre beaker. The thermometer swaps °C to K. Good.
- (iii) S_8: `s8` zooms into one molecule, then shows the ring of 8. Good.
- **s09 (the M_2 formula, about 25 s) is text only.** The figure does not change while the formula, the note and the substitution are written. See fix 4.
- **No daily-life analogy** for the main idea, as §0b asks. See fix 5.

### Hands busy
The asks run: examine, tiles, mcq, tiles, pick, estimate, catch, mcq. No kind repeats next to itself. The gaps between asks, from the words counted at about 2.3 words/s:

| Stretch | Length |
|---|---|
| start → s01b | about 37 s, intro included |
| s01b → s02 | about 36 s |
| s02 → s03 | about 23 s |
| **s03 → s05** | **about 63 s** (s03 praise 37 words, s03b, s04's 57 words of reading) |
| s05 → s06 | about 33 s |
| s06 → s07 | about 27 s |
| **s07 → s08** | **about 44 s** (s07 praise 59 words) |
| **s08 → s10** | **about 47 s** (s09, 58 words) |
| **s10 → the end** | **about 50 s** (end 83 words) |

Eight is already the most asks allowed, so the fix is to cut talk, not to add asks (fixes 2, 3, 6).

### Correctness
I recomputed every number in Python:

| Step | Result |
|---|---|
| 2.32 × 10^{−2}/174 | 1.333 × 10^{−4} |
| ÷ 2 | 6.67 × 10^{−5} |
| 3 × 6.67 × 10^{−5} × 0.082 × 298 | 4.89 × 10^{−3} atm |
| 5.12 × 25.6/0.512 | 256 |
| 256/32 | 8 |

The estimate's mental route (3 × 6.67 ≈ 20, × 24 ≈ 4.8) is right.

The marks add to 5, the same as the model answer: 1, then ½ + ½ + 1, then ½ + ½ + 1.
- Parts (ii) and (iii) follow the model answer line by line. Splitting the n/C line and the x line into two lines is fine.
- **Part (i) is reworded, not word for word.** See fix 7.

The figures:
- The dimer is correct: each O–H···O=C bond runs from one molecule's O–H to the other's C=O, with two H-bonds.
- K_2SO_4 → 2K^+ + SO_4^{2−} is correct.
- S_8 is drawn as an 8-atom ring. The puckered crown is simplified to a flat ring, which is acceptable.

No picture or colour gives an answer away before its ask:
- m2, the H-bonds and the label appear only at `ok:`;
- the ions appear only at `ok:`;
- the ring appears only at `ok:`;
- "S_x = 256" appears only after 256 is written.

**But one answer is given away in words:** the s01b praise says the answer to the s06 pick. See fix 1.

### Screens
- 390x844 and 1280x720: the board is clean, the figures are readable, and the `bench` labels are readable (about 15 px).
- **360x640: during the s01b examine, line 1 of Neha's copy ("(ii) T = 25 °C = 298 K") and the "Neha's answer" header sit half under the pinned `bench` figure** (`test/360x640-wrong/07` to `10`). See fix 8.
- Player issues, not lesson fixes:
  - "Lock my guess" is below the fold at 360 (s07);
  - the "Earlier boards" tab covers the s8 "↓0.512 K" label (390 `45_3-2-end.png`);
  - the question card is clipped mid-line at its top and bottom while it scrolls.
  These are already in Needs or are generic, and are listed for the orchestrator.

### Length, Hinglish, props
- The length (about 360 s) is within 290 to 440 s.
- The Hinglish is natural ("Teen bartan dekho", "aadha kaam main kar deta hoon").
- No prop repeats next to itself.
- `compare.py` gives 3 variety warnings: pick, "why" and "where-on-figure" are each in 2 of 3 Chemistry lessons. These are acceptable. The s06 pick is the right tap-the-picture moment once fix 1 removes the giveaway.

## Fixes

1. **s01b `ok_say`: it gives away the s06 pick and the s08 point.** The praise "C ke liye moles ko 2 litre se divide karna tha, aur ΔT_f ek drop hai, usme 273 nahi judta" tells the student the answer to the s06 pick ("n is divided by what?") before it is asked. Replace the praise, in hi/dev/en, with:
   - "Zabardast, dono galat lines pakdi!" (en "Great, you caught both wrong lines!")
   - "Kyun galat hain, wo apni copy likhte waqt tum khud dekhoge." (en "Why they are wrong, you will see yourself as we write the copy.")

   Keep the per-line nudges; they play only on the wrong path.

2. **s04: Sir reads the card's data aloud.** He reads it in `say[0]` "Part (ii) me 2.32 into 10 power minus 2 gram…" and `say[2]` "R 0.082 diya hai, temperature 25…". Replace these two with one story line over the beaker: "Is 2 litre beaker me chammach bhar se bhi kam K_2SO_4 ghula hai, itne se salt se kitna osmotic pressure banega?". Move the `w2`, `vol` and `mm` marks to that sentence (0.3, 0.5, 0.7) and the `op` highlight to 0.9.
   - Keep `say[1]` (completely dissociated, with `diss` at 1.2) and `say[3]` (T in kelvin, with the thermometer swap).
   - Put `rr` on `say[2]` (the new index).
   - Re-time the heading and Given to the new indices.
   - This cuts about 25 words and helps close the 63 s gap from s03 to s05.

3. **s02 `say[0]` and s08 `say[0]`: Sir reads the question again.**
   - s02: replace `say[0]` with "Pehla flask: benzene me ethanoic acid, aur i aaya sirf 0.5." Keep the `benz` and `half` marks on it, and pulse `m1` at 0.5.
   - s08: replace `say[0]` with "Teesra beaker: sulphur benzene me, aur thermometer bas 0.512 K neeche gaya." Keep the `ws`, `wb` and `dt` marks on it.
   - s08 `say[1]`: tie the slip back to the character, with "…isliye isme 273 nahi jodte, Neha yahin chooki thi."

4. **s09 is text only (about 25 s, the figure is still).**
   - Add `{"type": "pulse", "ids": ["drop"], "at": 2.3}` as 0.512 goes into the substitution.
   - Add `{"type": "status", "text": "Small drop → few particles → heavy molecule", "tone": "blue", "at": 3.5}` as 256 comes out.
   - Drop `say[4]` ("Ye line half mark ki hai."): the ½ tick already shows it. This saves about 3 s and helps the 47 s gap from s08 to s10.

5. **No daily-life analogy (§0b).** In `fig_dimer.py`, add a part `pair`: two small shoes side by side, with a label "2 shoes → 1 pair" (t3, at least 15 px), under or beside "2 molecules → 1 particle".
   - Show it in s03 at `ok:2.2`, on a new praise sentence: "Jaise do joote milkar ek jodi gine jaate hain." (en "Just as two shoes are counted as one pair.")
   - To keep the length, shorten the existing s03 praise to two sentences: "Sahi pakda! Do molecules do hydrogen bonds se judkar dimer bante hain." / "Lagbhag saare pair ban jaate hain, isliye particles nearly half aur i close to 0.5."

6. **Trim the long praise and end lines so that no gap between asks is over about 40 s.**
   - s07 `ok_say` (59 words): cut to two sentences: "Bahut badhiya, guess sahi range me hai: 2 into 10 power minus 4, into 24, lagbhag 4.8." / "Exact working se pi 4.89 into 10 power minus 3 atm, aur ye therefore line unit ke saath." Re-time the four `ok:` writes to 0.6, 0.9, 1.3 and 1.8.
   - `end.say` (83 words): cut the exam-tip sentence to "Exam tip: har part me Given, Formula, aur unit ke saath therefore line." and re-time `remember_at`.
   - Add a closing beat for Neha in `end.say[0]`: "Dekho, Neha ke do marks tumne bacha liye, aur teeno answers khud nikale."

7. **s03b point: the copy must be word for word the model answer.** Set the `point` `text` to exactly "Ethanoic acid molecules associate in benzene to form dimers through hydrogen bonding, so the number of solute particles is reduced to nearly half. Hence, the van't Hoff factor is close to 0.5."
   - Change the `head` to a keyword that does not repeat it: "Association (dimer formation)".
   - Keep `mark` "1".

8. **Screen at 360x640, s01/s01b.** Line 1 of Neha's copy and its ✓/✗ box are half covered by the pinned `bench` figure during the examine (`test/360x640-wrong/07_ask-s01b.png` to `10`). Pin `bench` with `"size": "s"` in s01, since it is not the answer itself. Then re-run the three `test.js` runs and check that all four copy lines are fully visible at 360 while the ask is open.

For the orchestrator (player, not lesson): the 360 "Lock my guess" below the fold (s07), the "Earlier boards" tab covering the top label of a pinned figure, and the question card clipped mid-line while it scrolls.

Visual verdict: FIX
