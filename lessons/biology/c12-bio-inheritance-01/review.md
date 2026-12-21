# Review: c12-bio-inheritance-01

Round 1 reviews: review/round-1-examiner.md (FIX), review/round-1-content.md (FIX), review/round-1-screen.md (FIX).

## Changes made (round 1)

Writer: lesson-writer. All changes are in `make_lesson.py` (which writes `lesson.json`) and `fig_pedigree.py` (which writes `fig_pedigree.svg`). The copy, its order and its marks (1 + 1 + 1 + ½ + ½ = 4) are unchanged.

**Examiner**
1. remember[2], end.say[3], end.card: the 2/3 is now tied to Aa × Aa.
   - remember[2] reads "Unaffected child of Aa × Aa: carrier = {2/3}, not {1/2}", the examiner's wording.
   - end.say[3] uses the examiner's hi and en ("do carriers ka jo child unaffected dikh raha hai…"), with dev to match.
   - end.card: the examiner's text "Known unaffected, Aa × Aa? Count 3 cells, not 4." is 48 characters, over the 44 limit. The old card says "already", which is the framing being removed. I used "Aa × Aa, unaffected? Count 3 cells, not 4." (42 characters), which keeps the examiner's meaning.
2. s01 sentence 4 and s08 sentence 1 now use the examiner's text (phenotype not known, against shown unaffected), with dev to match. The "car" underline moved from 3.55 to 3.5, so it lands on "II-1 ka". The II-1 pulse stays at 0.8, on "II-1 pedigree me unaffected". The s08 title "II-1, already born" became "II-1", because "born" was the misleading idea.

**Content**
1. Same as examiner fix 1. Where the two disagreed on end.say[3] ("pehle se unaffected paida ho chuka" against "unaffected dikh raha"), I used the examiner's wording, because P2 shows that being born is not what decides the chance.
2. end.say[2] now reads "Recessive disorder me affected daughter ke father unaffected hon, to wo X-linked nahi, autosomal hai." (dev and en to match). remember[1] reads "Daughter aa, father unaffected: autosomal".
3. s05 now says "recessive" in the test:
   - prompt: "If X-linked recessive, who must be affected?";
   - Sir's test sentence: "…maan lo ye recessive gene X chromosome par hota";
   - the ask sentence: "X-linked recessive hota to…";
   - the amber status: "Test: suppose the recessive gene is on X".
4. The s08 status is now "I-1 × I-2 is Aa × Aa: AA, Aa, Aa, aa", at 1.8, on "to square wahi hai". It replaces "II-1: a child of I-1 and I-2, both Aa". It stays above the answer card at 360, 390 and 1280. The screen reviewer offered "II-1 from Aa × Aa: 1 AA : 2 Aa : 1 aa" instead; I used the content wording because it lists the four cells the student must count.
5. Hinglish swaps, each with dev to match:
   - "Generally, unaffected person AA ya Aa ho sakta hai."
   - "…unhe carriers kehte hain."
   - "Cells phir se count karo, phir dekho."
   - "Cells to sahi choose kiye."
   - "Tumne chaaron cells count kiye."

**Screen**
1. The s08 cells stay in view (see content fix 4). The heading is now one line, "(C) TWO CHANCES · II-1": the section title became "(c) Two chances" and the scene title "II-1".
2. The (b) points are out of `ok:`. A new scene, s05b "The copy" (section b, no card), has Sir read them. The (b) Autosomal point (mark 1) is at 0.35; "Not X-linked recessive" is at 1.3. The s05 praise lost its fourth sentence, which the new scene now says. Both points are now at rest under the figure at 360 and 390 (360-wrong 31/32, 390 25/26).
3. The two II-1 copy lines are out of `ok:`. A new closing scene, s08b "The copy" (no card), pulses II-1 at 0.2, writes "II-1 is unaffected, so he is AA or Aa…" at 0.4 and "Probability of being a carrier = {2/3}" (½) at 1.3. Sir then finishes with "ye last half mark hai, ab apne shuru wale guess se mila lo". That sentence moved here from the s08 praise, so the line rests for a few seconds before `end` (360-wrong 53/54). The red trap status stays in the s08 praise.
4. Pedigree labels are bigger:
   - person numbers and legend 15 → 21;
   - genotypes 19 → 26;
   - numerals 19 → 22.

   To make room, the rows moved apart (I 30, II 106, III 200; viewBox 400 × 250). The II-3 × II-4 sibship bar now runs below the row-II genotype labels. The legend squares are 15 and the legend is spaced wider. All of `fig_pedigree.py`'s checks pass, and every hidden label is at least 6.5 units clear. The figure was looked at as a PNG and in all three runs.
5. The Punnett table no longer has the wide "Gametes" cell. I first tried the gametes as `cols`, but the player sets table headers in capitals, so the gamete "a" showed as "A" (wrong). The gametes are now a first row with an empty corner (rows: ["", "A", "a"], ["A", "AA", "Aa"], ["a", "Aa", "aa"]), so the three columns come out nearly equal. The title says which parent is where: "Gametes: II-3 (Aa) left, II-4 (Aa) top". This also settles the examiner's nit.

**Length:** the new scenes pushed the main path to 5.5 min, over the 5.3-min target. To bring it back (now 5.3 min, no warning):
- the s05 opener is merged into the test sentence ("Part (b) me bhi mark evidence ka hai, to test karte hain…");
- the end's first sentence ("Dekha, poora case…") is cut (remember_at is now [0.5, 1.55, 2.4] and card_at 2.75);
- the s02 naming sentence and the s05b and s08b lines are shorter.

**Checks rerun:**
- validate: PASS, 0 errors. 1 warning: the three "=" on the (c) line, which is the teachers' line word for word, as both reviewers noted.
- compare: PASS, 0 errors. 3 warnings: the bet repeats; this is already justified in plan.md.
- build: 31 clips.
- test: PASS at 390x844, 360x640 --wrong and 1280x720, with 0 errors, 0 overflow, 0 hidden and 0 size changes.
- script.md exported again.

## Round 1
- Examiner: FIX: copy complete and word for word, marks 4; the 2/3 takeaway was stated as a general rule, and the s01/s08 set-up said "already born" (review/round-1-examiner.md)
- Content: FIX: the 2/3 and the autosomal end rules were too general; s05 lacked "recessive"; the Punnett cells were hidden at ask 4; some Hindi words needed English (review/round-1-content.md)
- Screens: FIX: Punnett square under the card at ask 4; the (b) points and the II-1 copy lines never at rest; pedigree labels too small at 360; Punnett columns uneven (review/round-1-screen.md)
Fixes for the writer:
1. remember[2], end.say[3], end.card: limit the 2/3 to an unaffected child of Aa × Aa.
2. s01 sentence 4, s08 sentence 1: the difference is a known phenotype, not "already born".
3. end.say[2], remember[1]: say "recessive" in the autosomal rule.
4. s05: "X-linked recessive" in the prompt, in the test sentence and in the status.
5. s08: status "I-1 × I-2 is Aa × Aa: AA, Aa, Aa, aa", so the cells stay above the card; heading on one line.
6. Hinglish swaps: Generally, kehte hain, count karo/kiye, choose kiye.
7. s05b: new scene for the (b) points, out of `ok:`.
8. s08b: new closing scene for the II-1 copy lines, out of `ok:`.
9. fig_pedigree.py: labels about 40% larger.
10. Table px: three nearly equal columns.
Verdict: FIX

## Round 2
- Final review: PASS: all 10 round-1 fixes landed (the shorter end card and the gamete row are reasoned refusals of the exact wording); the copy matches the model answer line for line, the marks add to 4 and 1/4 and 2/3 were recomputed; validate and compare PASS; rebuilt, and all three tests PASS, with every sheet viewed (review/round-2-final.md)
- Notes for the video check, no change asked: the s08b 2/3 line should rest before the end card at 1×; remember tip 3 and the end card (known player issue).
Fixes for the writer:
(none)
Verdict: PASS

## Colour pass
- Figure `pedigree` (fig_pedigree.py, regenerated and written with `--write`): affected symbols and the legend's filled square are crimson (s4, gradient `pedigree-gA`), every unaffected person is blue (s1, gradient `pedigree-gU`), and all symbols have the `dep` shadow. Lines, numerals and numbers stay navy. Genotype labels: aa crimson (t4), Aa orange (t2), "AA or Aa" blue (t1). The green highlight rings also glow.
- No answer is given away: all unaffected people share one colour, so carriers do not stand out before the asks. Genotype colours show only when their labels appear, after the asks. Parts, data-on, data-pick, words and timing are unchanged. Validate, build and the three test.js runs pass.

## Visual rework
Rule: pipeline/rules/visual-first.md. Edited in `make_lesson.py` (writes `lesson.json`); new figure scripts `fig_xtest.py`, `fig_two3.py`. The copy, its words and its marks (1 + 1 + 1 + ½ + ½ = 4) and the part order are unchanged.

**Opening: a true/false blitz (its own game; the other Biology lessons open with a pick and a tiles ask).**
- Intro: Sir tells the story in three short sentences (one family, two ill children, healthy parents). He no longer reads the question aloud.
- s01: one sentence over the question card. He highlights "autosome-linked recessive", "one evidence from the pedigree" and "Justify using the pedigree" as he says them.
- s02 (new section "True or false?"): the pedigree is pinned and a `lightning` round of 5 cards on the family starts about 10 s after the intro. Its praise names the key: two affected children, both with unaffected parents. The old "read the pedigree" talk (s02) is gone.
- style: hook `surprise`, opening `recall-first`; hook card rewritten to match. The guess-first intro and "compare with your guess" line are dropped.

**Pictures added**
- `xtest` (draw in (b), inline styles because draw blocks are outside the figure classes): father XY, mother XX, daughter; the father's only X runs to the daughter (teal), the mother's X (purple). It shows only the rule, not who would be affected.
- `two3` (pinned, size l, new last section "(c) Why 2/3", built part by part): the four Aa × Aa cells, aa struck out ("II-1 is unaffected"), "3 cells left, 2 of them Aa", "= 2/3". Colours match the pedigree's genotype labels.
- New status lines as anchors: "A = normal allele, a = thalassemia allele" (s03), "Which parent would have to be affected?" (s05).

**Interactions (6 asks; the 4 mark decisions kept)**
- s02 lightning (new) · s04 mcq (parents Aa) · s05 pick on the pedigree (was an mcq: same options, now tapped on the figure's I-1, I-2, II-3, II-4) · s06 sort: II-2, III-1 → aa, II-3, II-4 → Aa (new; replaces Sir's talk; the copy line moved to s06b "The copy") · s07 tiles 1/4 · s08 bet 2/3.
- No kind twice in a row.

**Length:** main path 316 s before, 265 s after (limit 320 s for 4 marks). s03 and s05 were trimmed, and s04 is down to its question.

**Checks:** validate PASS (1 warning: the teachers' three-"=" genotype line, as before). compare PASS (4 variety warnings: pick and bet budgets, the sort device, a praise opener). build: 39 clips, voice still to record. test PASS at 390x844, 360x640 --wrong and 1280x720 (0 errors, overflow, hidden, size changes); 390 sheets looked at. script.md exported.

## Changes made (visual review)
Source: review/round-v1-visual.md. Edited `make_lesson.py` (writes lesson.json), `fig_pedigree.py`, `fig_two3.py`, `fig_xtest.py`. The teachers' copy lines, their marks (1 + 1 + 1 + ½ + ½ = 4) and the part order are unchanged.

1. **Sort no longer half-answered (s03, s04, s06).**
   - s03 sentence 3 is now "Recessive disorder sirf aa me dikhta hai, to II-2 aa hai." Only `g-II-2` shows (3.8).
   - The status "A = normal allele, a = thalassemia allele" moved to s04 at 0.1, and "II-2 = aa, parents unaffected" moved to 0.55 so both stay readable on the single status line.
   - s06 is a three-bin sort: "aa (affected)", "Aa (carrier)", "AA or Aa". Cards: III-1 → aa, II-3 and II-4 → Aa, III-2 → AA or Aa, with the reviewer's nudge for III-2. A hint and an ok line about III-2 were added. At "ans" it shows `g-II-3`, `g-II-4`, `g-III-1` and `g-III-2`.
   - fig_pedigree.py has the new part `g-III-2` ("AA or Aa", blue t1), placed under her number. The figure is 22 units taller (H 250 → 272). Its checks were updated and pass, with 6.6 units of clearance.
   - **Not applied: the device change to "where-on-figure".** In variety.md that device suits only pick, so compare.py still warns that it does not suit sort. It also added a new warning ("where-on-figure in 2 of 3 lessons"). No device in the menu lists sort, so the sort stays on "next-step".
2. **Less talk between turns.**
   - s03: sentence 1 is now "Dominant hota to ek parent affected hota.", and the tail of sentence 2 is cut.
   - s05: sentence 0 is now "Part (b): maan lo gene X par hota." The reviewer's "Ab (b): …" made validate warn that part (b), played alone, leans on the part before it, so "Ab" was dropped.
   - s07: sentence 0 is now "Ab next child: har child ek fresh Aa cross Aa hai." The "Pehli row" sentence is gone. The table shows at 1.05, and rows 0 and 1 are revealed at 1.5 and 1.85.
   - **s07 last sentence: worded differently from the review.** It is "Doosri row khud socho: next child affected hone ka chance?", not "Ab poora square dekh ke batao…". The square's second row stays hidden until the answer, so "poora square dekh ke" would not match the board.
3. **s07:** `"size": "s"` was removed from the pinned pedigree. At 360x640 (frame 45, the s08 ask) the numbers and genotype labels read clearly.
4. **fig_two3.py:**
   - The head is now "I-1 (Aa) × I-2 (Aa)" in `lb`.
   - Navy gamete letters A / a sit above the columns and left of the rows (part `head`, data-on).
   - The cells moved 24 units right and 28 down (H 190 → 212).
   - Rendered with render_svg.js and checked at 390, frame 35.
5. **fig_xtest.py:** all X and Y letters are drawn in the player's sans font, bold (`font:700 22px var(--ui, sans-serif)`), in the same colours. The Y is now unmistakable.

**Checks:**
- validate: PASS, 1 warning (the teachers' three-"=" genotype line, as before). About 6.6 min of speech.
- compare: PASS, 6 variety warnings (sort device, pick/lightning/bet budgets, quick-recall/confidence-bet devices).
- build: 39 clips. The changed sentences in s03, s05, s06 and s07 need voice.
- test: PASS at 390x844, 360x640 --wrong and 1280x720, with 0 errors, overflow, hidden and size changes. 390 frames 21 and 35 and 360 frame 45 were viewed.
- script.md re-exported.

## Visual rework check
Checker: a fresh agent (did not write or fix this lesson). Read round-v1-visual.md and "Changes made (visual review)"; checked lesson.json, fig_pedigree/two3/xtest .svg, the 390x844 sheets 0-2 and 360x640-wrong sheet 3.
- validate.py rerun: PASS, 0 errors, 1 warning (the teachers' three-"=" genotype line, unchanged). About 6.6 min of speech, 39 clips. Tests (18:45-18:48) are newer than index.html (18:43), so not rerun; all three report.json show 0 errors, overflow, hidden and size changes, and every ask was found.
- Fix 1 landed: s03 shows only `g-II-2`; the allele status moved to s04; s06 is a three-bin sort (aa / Aa / AA or Aa) with III-1, II-3, II-4, III-2, and no genotype label for those four shows before "ans" (390 frame 21). New `g-III-2` "AA or Aa" label is correct. The device stays "next-step", with a sound reason given.
- Fix 2 landed: s03, s05 and s07 say lines are cut as asked. The changed s07 last line fits the board, because row 2 stays hidden.
- Fix 3 landed: s07 pedigree has no "size": "s"; at 360 (frames 36-47) the numbers and genotype labels can be read.
- Fix 4 landed: two3 has the head "I-1 (Aa) × I-2 (Aa)" and navy A / a gametes on the top and left (390 frames 34-35). The struck aa cell, 3 cells left, 2 Aa = 2/3 is correct.
- Fix 5 landed: xtest X/Y letters use `font:700 22px var(--ui, sans-serif)` (`--ui` is the player's sans variable). The Y reads as a capital (390 frames 13-18). The father's X is teal, the mother's purple, which is correct.
- Opening: the intro tells the story, Sir does not read the question aloud, the pedigree is pinned and the lightning ask comes in s02. The student is busy, with 6 asks (lightning, mcq, pick, sort, tiles, mcq+bet).
- Copy and marks: the model-answer lines are on the board word for word ((a), (b), the carriers line, 1/4 (25%), carrier = 2/3), and the marks are 1 + 1 + 1 + ½ + ½ = 4, unchanged. Nothing gives an answer away before its ask. Nothing is cut off or overlapping at 390 or 360.
Remaining fixes: none.
Verdict: PASS

## Figure polish

Figures only: no sentence, no copy line and no mark changed (lesson.json outside `figures` is identical; build reports 39 clips, 39 with audio). Every part name and tap value is kept. Checks after the polish: check_figures, validate, compare, build, test 390x844, test 360x640 --wrong, test 1280x720: all pass.

- `xtest` (the drawing in part (b)): redrawn. The bare square and two bare circles are now three family portraits with faces (scene kit), in frames that keep the pedigree's own symbols: a square frame for the father, round frames for the mother and the daughter, edged blue like the unaffected people of the pedigree. The letters X and Y now sit beside real chromosomes (two chromatids joined at a centromere, banded, with a shine; the Y much smaller than the X): the father's X teal, the mother's two X purple, as before. Same labels (Father, Mother, Daughter, his only X), same arrows, same caption; a soft wall behind. It still does not say who would be affected. viewBox 400 x 200 -> 400 x 208.
- `two3` (the 2/3 square in part (c)): redrawn. The gamete letters are now gametes: the father I-1's two kinds of sperm above the columns and the mother I-2's two kinds of egg beside the rows, each carrying its allele. Each cell is a rounded, shaded tile that holds the son it stands for: three healthy boys (AA, Aa, Aa) and one pale, unwell boy (aa), who is the one struck out. Parts (head, c00, c01, c10, c11, cut, why, left, ans), colours (AA blue, Aa orange, aa crimson, the strike red), words and the 2/3 are unchanged; the cells still start hidden. viewBox unchanged (400 x 212).
- `pedigree` (the question's figure): kept as the printed notation, with a light polish. A pedigree is a standard chart: square = male, circle = female, filled = affected (NCERT Figure 4.13), and the question prints it this way, so faces or other shapes in place of the symbols would be wrong for the exam. Added only: a soft tinted band behind each generation (new part `bands`, on from the start, no words) and rounder shading on the symbols. Every person, number, line, ring, genotype label and tap target is where it was, and the script's own clearance checks still pass. viewBox unchanged (400 x 272).

Note: the recorded video in `video/` was made before this polish, so it still shows the old figures; record again (step 10) to bring it up to date.
