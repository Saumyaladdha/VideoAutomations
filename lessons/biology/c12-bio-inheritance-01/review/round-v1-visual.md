# Visual review, round v1: c12-bio-inheritance-01

Reviewer: a fresh agent; I did not write this lesson. Rule: `pipeline/rules/visual-first.md`.

## What I checked

Read: visual-first.md, figure-guide.md, schema.md, subjects/biology/guide.md, question.json, lesson.json, plan.md, review.md (including the "Visual rework" notes), make_lesson.py, fig_xtest.py/svg, fig_two3.py/svg. I also compared the opening with the other two Biology lessons.
Ran: `validate.py c12-bio-inheritance-01`: PASS, 0 errors, 1 warning (the teachers' three-"=" genotype line). About 6.7 min of speech in total. I estimated the main path from words at 2.3 words/s: about 265 s, inside the 200 to 320 s allowed for 4 marks.
Screens: the test sheets (18:30 to 18:36) are newer than index.html (18:30), so I did not run test again. I viewed 390x844 sheets 0 to 3 and several single frames, 360x640-wrong sheets 1 and 3, and 1280x720 sheets 1 and 2. All three report.json files show 0 errors, 0 overflow, 0 hidden and 0 size changes.

**What passes**
- **Opening.** The intro tells the story in three short sentences ("one family… parents healthy"). Sir does not read the question aloud. s01 is one sentence over the card, with three highlights. The pedigree is pinned and a 5-card `lightning` starts in s02, about 6 s after the intro. This is a different game from the peers: health-disease opens with a drawing and an `estimate`, molecular-basis with `two`.
- **A picture for each main idea.** Main ideas: the pedigree in (a), the X-test drawing in (b), the pedigree genotype labels in (c), the Punnett table, and the coloured 2/3 square. Rings, pulses and status lines keep the board moving.
- **Asks.** There are 6: lightning, mcq, pick, sort, tiles, mcq+bet. That is the top of the 4 to 6 range for 4 marks, and no kind repeats in a row.
- **Copy against the model answer.** Each model-answer line is on the board word for word. Splits:
  - (a) point plus "So the parents must be carriers.";
  - (b) point plus the X-linked line;
  - (c) genotype line plus bracket, the cross line plus "So the probability… = 1/4 (25%)", and the II-1 line plus "Probability of being a carrier = 2/3".
  - Marks are 1 + 1 + 1 + ½ + ½ = 4, as in the bank's 1 + 1 + 2.
  - One small addition: the (b) reason line carries the head "Not X-linked recessive", which the teachers' copy does not have. It is harmless and passed round 2, so I ask no change.
- **Science.**
  - The pedigree matches page 12.
  - The genotypes are right: I-1, I-2, II-3 and II-4 are Aa; II-2 and III-1 are aa; II-1 is AA or Aa.
  - Aa × Aa gives 1 AA : 2 Aa : 1 aa, so an affected child is 1/4. The carrier chance for an unaffected child is 2/3.
  - X-test: a father passes his only X to every daughter. In the drawing the father's X is teal and the mother's purple, which is correct.
  - two3: the aa cell is struck, 3 cells are left and 2 are Aa. Cell colours match the genotype labels (AA blue, Aa orange, aa crimson).
- **No early giveaway by colour.** All unaffected people share one blue, and genotype colours appear only with their labels.
- **Hinglish** reads naturally and keeps English terms ("carrier", "autosome", "phenotype").

## Fixes

1. **s03 + s06: half of the sort is already on the board.**
   - The problem: s03 sentence 3 says "II-2 aur III-1 dono aa hain" and shows `g-II-2` and `g-III-1` ("aa" in crimson) at 3.85. In s06 the student then sorts II-2 and III-1 into "aa" while both labels are showing. That breaks "never ask what is already on the board", and two of the four taps teach nothing.
   - In s03:
     - Cut sentence 3 to "Recessive disorder sirf aa me dikhta hai, to II-2 aa hai." (en: "A recessive disorder shows only in aa, so II-2 is aa.").
     - Show only `g-II-2` there. Leave `g-III-1` hidden.
     - Move the status "A = normal allele, a = thalassemia allele" to s04 at 0.1. s04's say already uses "II-2 aa hai".
   - In s06, make it a three-bin sort:
     - bins `["aa (affected)", "Aa (carrier)", "AA or Aa"]`;
     - cards III-1 → 0, II-3 → 1, II-4 → 1, III-2 → 2. III-2's nudge: "III-2 unaffected hai, par uske parents Aa × Aa hain: AA bhi ho sakti hai, phir socho.";
     - add a `g-III-2` label ("AA or Aa", t1) in fig_pedigree.py;
     - at "ans", show `g-II-3`, `g-II-4`, `g-III-1` and `g-III-2`.
     - Change `device` from "next-step" (compare warns that it does not suit sort) to "where-on-figure".
   - This also sets up the "unaffected child of Aa × Aa" idea before the s08 bet without giving 2/3 away.

2. **s03, s07: Sir talks too long between the student's turns.**
   - Estimated talk since the last ask:
     - s04: 46 s;
     - s05: 35 s;
     - s06: 36 s;
     - s07: 41 s;
     - s08: 33 s.
   - The rule is one action every 20 to 30 s, and the lesson is already at the 6-ask ceiling, so cut words instead.
   - **s03 (30 s → about 18 s):**
     - Cut sentence 1 to "Dominant hota to ek parent affected hota." Its status already says this.
     - Cut sentence 2's tail ", to copy me verdict ke saath ye naam likho". The end recap says it.
     - Apply fix 1's cut to sentence 3.
   - **s07 (25 s → about 15 s):**
     - Cut sentence 0 to "Ab next child: har child ek fresh Aa cross Aa hai."
     - Drop sentence 2 ("Pehli row: …"). Reveal rows 0 and 1 of `px` during sentence 1, at 1.5 and 1.85.
     - Sentence 3 becomes "Ab poora square dekh ke batao: next child affected hone ka chance?"
   - **s05:** cut sentence 0 to "Ab (b): maan lo gene X par hota." The amber status already carries the rest.

3. **s07/s08: the pinned pedigree is unreadable at 360.**
   - `{"type": "fig", "fig": "pedigree", "size": "s"}` in s07 shrinks the pedigree in section c2. At 360x640 the genotype labels and numbers are about 6 px (360 sheets, frames 36 to 47).
   - In s08 the student must check II-1 in the pedigree: the 1/2 nudge says "II-1 ko pedigree me dekho", and `g-II-1` appears there.
   - Remove `"size": "s"` in s07. The table and the copy lines still fit below; the 390 frames show room.

4. **s08b, figure two3: the square has no gametes or parents.**
   - It reads as four coloured boxes, not as the cross of I-1 × I-2.
   - In fig_two3.py:
     - replace the head "Aa × Aa" (class `lb sm`, about 13 px on a 390 board) with "I-1 (Aa) × I-2 (Aa)" in `lb`;
     - put gamete letters A / a above the two columns and to the left of the two rows, in navy `lb`, as part `head` (data-on), so it matches the s07 table;
     - move the cells right by about 24 px to make room.
   - Re-render with `render_svg.js` and check frame 36 at 390.

5. **s05, figure xtest: the Y looks like a small "y".**
   - The chalk font draws the father's "Y" like a lowercase "y" (390 frame 14, 360 frame 19). In a sex-chromosome picture X and Y must be unmistakable.
   - In fig_xtest.py, draw the chromosome letters (all X and the Y) in the sans font with weight 700 (e.g. `font:700 22px var(--sansf, sans-serif)`, or whatever the player's sans variable is). Keep the colours.

Not asked as fixes, for the record:
- compare warns that pick is in 2 of 3 Biology lessons and the bet in 2 of 3. Both are justified in plan.md and fit here.
- The "Earlier boards" pill sits over the top of the pinned figure for a moment while the board scrolls (390 frame 19, 360 frame 20). This is player behaviour, not this lesson.

Visual verdict: FIX
