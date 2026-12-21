# Review: c12-bio-health-disease-01

Round 1 reviews: review/round-1-examiner.md, review/round-1-content.md, review/round-1-screen.md (all three: FIX).

## Changes made (round 1)

All changes are in `make_lesson.py` (it writes `lesson.json`), `fig_ncert74.py` and `fig_antibody.py`. After them: validate.py 0 errors 0 warnings; compare.py 0 errors 0 warnings; build.py OK (16 clips); test.js PASS at 390x844, 360x640 --wrong and 1280x720; export_script.py rewrote script.md. Main path about 373 words, about 162 s (limit 165 s for 2 marks).

Examiner
1. Part (b)'s mark on the line that completes (b): done. "(b) R – Antigen-binding site." has no mark now; "Antibodies are produced by B‑lymphocytes." carries "1" (wrap kept). Copy marks: 1 + 1 = 2. The s05 right-answer sentence 3 is now the examiner's text: hi "Part (b) ki teeno cheezein copy par aa gayin, tabhi (b) ka poora ek mark, total do marks." / en "All three things of part (b) are on the copy; only then is (b)'s full one mark earned: two marks in all." / dev "पार्ट बी की तीनों चीज़ें कॉपी पर आ गईं, तभी बी का पूरा एक मार्क, टोटल दो मार्क्स।"
2. H_2L_2 line: color blue → green. Done.

Content
1. s05 mark sum in the voice: same sentence as examiner fix 1. The two fixes disagree on wording; the examiner's wins (its sum is also correct: (b) one mark, two in all), so content fix 1 is covered by it and its own text was not used.
2. "sira/sire" → "tip": done in s03 say[1], s02 option `heavy` say[0] (en "to the tip of the arm"), s02 option `site` say[0] (en "This is the tip of an arm…"). dev updated to match. pR pulse 1.15 and status 1.45 kept.
3. s03 say[0] shortened to "Ab part (b), aur yahin par mark kat-ta hai." / "Now part (b), and this is exactly where the mark is lost." Done.
Nits, also applied: s04 `l1` 2.55 → 2.62 and `l2` 2.64 → 2.70; s01 say[2] "Par part (b) ke ek hi mark me teen cheezein hain: …"; end title "Antibody: names, symbol and cells".

Screen
1. Part 3 at 360x640: the H_2L_2 line sliced by the MCQ card and the B-lymphocytes line hidden. Tried first as asked: `"size": "s"` on ncert74. Not enough: at 360x640 the small figure plus status still left one line above the card; the H_2L_2 line was still sliced at the ask and, after the tap, the first line of the answer slid under the pinned figure. Fixed instead by moving s05 into its own section "The cells" (section 3 renamed "The symbol"), with no figure, so the card covers nothing: 360 `19_ask-s05` shows the board clear above the card, `25_3-0-s05-ok` shows "Antibodies are produced by B‑lymphocytes. ✓1" whole; 390 `19` and 1280 `20` the same. The H_2L_2 line is now never under a card (s04 has no ask). ncert74 went back to the normal size, since the small size made its labels too small to read and is no longer needed. A section without a figure does not draw `status` lines (plan.md Needs 3), so s05's two status lines became a sticky `note` "Part (b): three things / Region R: Antigen-binding site ✓ / Symbol: H_2L_2 ✓ / Cells that make it: ?" at 0.3; the board is not empty while Sir speaks, and no cell name is on it before the ask. Its red title is the player's note style, not a red pen line.
2. End sentence 0 said "four lines" with none on screen: changed to point to them, hi "Poora answer sirf chaar lines ka, upar Earlier boards me dekh lo." / en "The whole answer is only four lines; see it above in Earlier boards." (the "Earlier boards · 4" pill is on the end screen at every size). The end board has no block that can hold the four copy lines (only `remember`, 2 to 3 points).
3. "B‑lymphocytes" on the copy line now uses a non-breaking hyphen (U+2011): 390 `19`, 360 `25` show "B‑lymphocytes." whole on the second line, drawn in the board font. The teachers' wording is unchanged (only the hyphen character).
4. NCERT label covers: m1 to m4 are now plain plates in the picture's own grey (sampled 3 to 4 units outside each card: #cacace, #c8c8cc, #d0d0d3, #d2d2d3), with no border, so nothing shows before the names (390 `12`, 360 `16`). The white card with its border now comes in with each name (tS, tH, tL). fig_ncert74.py checks all pass.
Note A, also applied: "Heavy chain" label x 292 → 298 in fig_antibody.py (checks pass). The mid write-in frame still catches the label as it is drawn next to P (390 `10`); settled, it is clear.
Note B: player transitions, no lesson change.

## Round 1
- Examiner: FIX: part (b)'s mark sat as ½ on R and ½ on cells with nothing on H_2L_2, and the H_2L_2 answer line was blue (review/round-1-examiner.md)
- Content: FIX: voice mark sum wrong ("half aur half, poore do marks"), Hindi "sira/sire" for "tip", trap sentence repeated in s03 (review/round-1-content.md)
- Screens: FIX: at 360 the MCQ card sliced the H_2L_2 line and hid the B-lymphocytes mark line; end spoke of four lines not on screen; "B-"/"lymphocytes" split; white boxes on NCERT label covers (review/round-1-screen.md)
Fixes for the writer:
1. Move (b)'s mark to the B-lymphocytes line (1), drop ½ from R, rewrite the s05 praise sum; H_2L_2 line green.
2. Fix the voice mark sum; "sira/sire" → "tip"; shorten s03 sentence 0.
3. Make room for the s05 lines at 360; point the end sentence to the copy; non-breaking hyphen in B‑lymphocytes; grey label covers.
Verdict: FIX

## Round 2
- Final review: PASS: every round-1 fix landed (screen fix 1 by moving s05 to its own section "The cells", a sound alternative to `size: "s"`); validate and compare 0/0; the three fresh test runs pass with no cut-off or give-away; the copy matches the teachers' four lines, marks 1 + 1 = 2, H_2L_2 and 162 s rechecked (review/round-2-final.md)
Fixes for the writer:
none (optional nits only, in review/round-2-final.md)
Verdict: PASS

## Colour pass
- Palette, the same in both figures: heavy chain colour 1 (blue), light chain colour 5 (purple), antigen-binding site colour 3 (green). Bars, ticks, pointers and P/Q/R are now navy instead of black.
- `antibody` / `antibody_q` (fig_antibody.py): the chains are drawn with s1/s5, a thin light sheen and the `dep` shadow, so they look like rounded tubes. The geometry, widths and lengths are unchanged, so long vs short still decides the pick ask, and no colour is explained before it. The nH/nL outlines are now f1+s1 and f5+s5 (they were yellow `hi`), and their labels are t1/t5. The nS ring is s3 with `glow` and its label is t3. The aria-label now reads "blue/purple" instead of "dark/grey".
- `ncert74` (fig_ncert74.py): NCERT's picture and the grey plates m1..m4 are unchanged. The outlines h1/h2 are s1 and l1/l2 are s5. The label cards are now fN+sN with `dep` and their labels are tN.
- No words, timing, marks or part names changed. Every data-p, data-on and data-pick is the same as before (checked against the old lesson.json). Both figure scripts' checks pass. validate 0/0, build OK, and test.js passes at 390x844, 360x640 --wrong and 1280x720.

## Visual rework
Rule: pipeline/rules/visual-first.md. All changes are in `make_lesson.py` (it writes `lesson.json`) plus a new figure script `fig_army.py`. The teachers' four copy lines, their marks (1 + 1 = 2) and the correctness are unchanged.
- Opening: the lesson now opens by asking the student to guess, and the guess is checked later. Sir no longer reads the question aloud. In s01 he tells it as a story in one sentence ("germ ghusa, blood ne Y shape ke antibody molecules ki army bhej di"). As he speaks, the Y is drawn part by part on a new figure `antibody_draw`, which is the question drawing with its chains, bars and pointers hidden at the start. "antibody molecule" is underlined on the card.
- s02 is the guess, an `estimate` with the prompt "How many chains make one Y?" (0 to 8, answer 4, device estimate-first). An amber status line says "Guess now, check it later", and "symbolic representation" is highlighted as Sir says the check will come with the symbol. s03 shows the pointers P, Q and R one by one and highlights "P and Q", "region R" and "cells that produce it". style.opening is now `draw-first`, because predict-first is now used by c12-bio-molecular-basis-01.
- The guess is checked in section 4, "(b) Check your guess". Sir counts the chains on NCERT Fig 7.4 while the outlines and labels appear. A green status line reads "Your guess: 4 = 2 heavy + 2 light ✓". Then there is a new `tiles` ask, "Two heavy, two light: the symbol?", with the options HL, H_2L_2 ✓ and H_4L_4. The student now builds H_2L_2 instead of Sir saying it. The end recalls the guess: "Shuru ka guess yaad hai, chaar chains, isiliye H two L two."
- New picture `army` (fig_army.py, with its checks; rendered and checked as a PNG). It shows a pathogen, an unnamed lymphocyte marked "?", and a stream of blue and purple Ys, two of them holding the pathogen's spikes. It is drawn part by part in s07 as Sir tells the story. At the right answer, the "?" is swapped for "B-lymphocyte". It replaces the sticky note in "(b) The cells", so every main idea now has a picture: Y and pointers, the R region ring, the NCERT count, and the army.
- Parts: the lesson now has `parts` (a) and (b), and each section has its `part`. Section "P, Q and R" is split into "(a) P and Q on the Y" and "(b) R on the Y", because validate now requires this. The first sentence of s05 now stands on its own.
- Asks went from 2 to 4, all of different kinds: estimate, pick, tiles, mcq. The pattern is T A:estimate T A:pick T A:tiles A:mcq. The mark-earning pick (light chain) and mcq (B-lymphocytes) are kept.
- Main path: before, about 373 words, about 162 s. After, about 353 words, about 153 s (limit 165 s). Sir's talk was shortened in s02 to s05 and at the end.
- Checks: validate 0 errors and 0 warnings. compare 0 errors and 1 warning: pick is now in 2 of the 3 Biology lessons, because c12-bio-inheritance-01 added a pick in its own rework. The pick is kept here because it is this diagram question's mark decision. build OK; test.js PASS at 390x844, at 360x640 with --wrong, and at 1280x720. script.md re-exported.
- Voice: the clips are not recorded yet. The build plays the changed lines as subtitles, so the voice step must run again: `python3 pipeline/run.py c12-bio-health-disease-01 --from voice --to test`.

## Changes made (visual review)
Fixes from review/round-v1-visual.md. All changes are in `make_lesson.py`, which writes `lesson.json`. The teachers' four copy lines and their marks (1 + 1 = 2) are unchanged.
1. **s05: the student now finds what R is.** Sir no longer just says the answer. He says one line ("R par hi mark kat-ta hai: dekho, R ka pointer kisi chain ko nahi chhoota.") and then "To jaldi batao, R kya hai?". pR pulses at 0.62 and 1.3, and the red status "Pointer R touches no chain" stays. Then comes a `lightning` ask (device quick-recall, 20 s) with the prompt "True or false? Look at R on the Y.":
   - "R is a third chain." (false)
   - "R is the place at the arm's tip where the antigen fits." (true)
   - "R is formed by the tips of a heavy and a light chain." (true)

   The review asked for 2 cards, but validate.py allows a lightning ask only 3 to 6, so I added a third. It teaches the corrected idea that the tips of the two chains make the site. Sir's line after the cards plays whatever the score, so it does not praise. It gives the one-line why in the review's wording: "Dono chains ke tips jahan milte hain, wahi region antigen ko pakadta hai." Then "To R hai antigen-binding site." The nS ring shows at ok:0.7 and "(b) R – Antigen-binding site." is written at ok:1.5. "khaali region" is gone. s05 is about 17 s of speech (about 21 s before trimming).
2. **s06: the `tiles` ask is dropped.** Sir's count on NCERT 7.4 stays, with the outlines and labels appearing as he counts and the green status "Your guess: 4 = 2 heavy + 2 light ✓". His third sentence is now the result line: "Heavy ka H, light ka L, dono do-do, to H two L two, yahi tumhara chaar wala guess hai." The H_2L_2 copy line is written on the main path at 2.5, as the result of the guess. The asks are now estimate, pick, lightning and mcq: 4 kinds, the most allowed for 2 marks.
3. **Riya is named.** s01: "Riya ko cold hua: uski body me germ ghusa, to blood ne Y shape ke antibody molecules ki army bhej di." The show times for the Y's parts move 0.3/0.38/0.5/0.72 → 0.4/0.48/0.6/0.8 so they still fall on the drawing words. s07 sentence 0: "Part (b) ki last cheez: Riya ke blood me ye army kaun bhejta hai?"
- Checks:
  - validate: 0 errors, 0 warnings. Pattern T A:estimate T A:pick A:lightning T A:mcq. The main path is about 357 words, about 155 s (limit 165 s).
  - compare: 0 errors, 3 warnings. Pick is in 2 of 3 Biology lessons, as accepted before. Lightning and the quick-recall device are each in 2 of 3, shared with c12-bio-inheritance-01. These are kept because the visual review asked for this lightning on R.
  - build: OK.
  - test.js: PASS at 390x844, at 360x640 with --wrong, and at 1280x720. At 360 the lightning card sits below the Y and leaves R and its pointer in view (360 `16_ask-s05`).
  - export_script.py: rewrote script.md.
- Voice is still stale: 21 clips, none with audio for the changed lines. Run `python3 pipeline/run.py c12-bio-health-disease-01 --from voice --to test`.

## Visual rework check
Checker: fresh (did not write or fix the lesson). Rule: pipeline/rules/visual-first.md.
- Fixes from review/round-v1-visual.md, all landed (checked in script.md, exported from lesson.json):
  1. s05: Sir no longer gives the answer. He says one line ("R ka pointer kisi chain ko nahi chhoota") and then the `lightning` ask comes up with pR pulsing. The asks are "R is a third chain" (F), "the place at the arm's tip where the antigen fits" (T) and "formed by the tips of a heavy and a light chain" (T). The third card was added because validate needs 3 or more. It is correct: the variable ends of a heavy and a light chain form the site. The why-line follows, then the nS ring, then "(b) R – Antigen-binding site.". "khaali region" is gone.
  2. s06: the `tiles` ask is dropped. Sir counts on NCERT 7.4 as the outlines and labels appear, then gives the H-for-heavy, L-for-light line. The H_2L_2 line is written on the main path as the result of the guess. Asks: estimate, pick, lightning, mcq (4, all different).
  3. Riya is named in s01 and called back in s07.
- validate.py: PASS, 0 errors, 0 warnings. Pattern: T A:estimate T A:pick A:lightning T A:mcq. About 3.7 min of speech in all branches.
- Tests: the 390x844, 360x640-wrong and 1280x720 runs (18:37 to 18:39) are newer than index.html (18:36), so I did not rerun them. Overflow and hidden are empty in all three reports. I looked at the 390 sheet0 and the 360 sheet1 and sheet2.
  - Opening: the Y is drawn part by part while Sir tells the one-line Riya story, and the estimate guess follows. Sir never reads the question aloud; the question card only gets highlights.
  - At 360 the lightning card sits below the Y, with R and its pointer in view. The army picture can be read, and "?" becomes "B-lymphocyte" only after the right answer.
  - Settled frames show nothing cut off or overlapping. The "(b) R –" line and the "Pathogen" label are mid-write or mid-glide frames only.
- Copy and marks are unchanged: the teachers' four lines, with (a) 1 and (b) 1 on the B-lymphocytes line, for 2 in total.
- Nothing is given away: no chain names before the pick, the R answer only after the lightning, and the cell name only after the mcq.
- Not a fix: the voice is still stale. Run `python3 pipeline/run.py c12-bio-health-disease-01 --from voice --to test` before the video.
Verdict: PASS

## Figure polish

All five figures were rendered and looked at (phone width), then again on the 390x844 screens. No sentence, mark or copy line changed; `lesson.json` differs from the earlier one only in `figures`.

- **army: redrawn** (`fig_army.py`). Before: a bare teal circle, a bare crimson circle with stick spikes, stick Ys on a white board. Now a scene in the blood: straw-coloured plasma with a few red blood cells far behind (new part `plasma`, on from the start); the cell is a real white blood cell (ruffled membrane, shaded cytoplasm, rough ER, mitochondria, the large round nucleus with chromatin); the pathogen is a shaded sphere with surface bumps and club-shaped spikes; every antibody is a small Y of two blue heavy chains side by side in the stem and a purple light chain outside each arm (the lesson's colours), near ones larger and far ones small and faint; the two bound ones each hold a spike head in the cleft at an arm tip. Parts `cell`, `cellq`, `cellname`, `germ`, `flow`, `army1`, `army2` keep their names and meaning; the cell's name is still hidden until the answer ("?" on the nucleus); viewBox still 400 x 180.
- **antibody, antibody_q, antibody_draw: redrawn lightly** (`fig_antibody.py`, one drawing, three copies). The chains are now rounded tubes (a darker edge, the chain's colour, a band of light on the upper-left side, a soft shadow) and a little wider (9 and 8 units; printed 7 and 6.4). Centre lines, lengths, bars, ticks, pointers P, Q, R, the hidden name parts and the three tap targets are unchanged. Kept as a Y of plain chains on purpose: it is the question paper's own drawing, and domains, a backdrop or extra colour would add things the paper does not show and could hint at R.
- **ncert74: kept.** It is NCERT's own printed Figure 7.4 with our labels on top: a textbook picture is not redrawn.

Checks after the polish: check_figures, validate (0 errors, 0 warnings), compare (PASS; 3 variety warnings, all about ask kinds, none about a figure), build (21 clips, 21 with audio), test 390x844, 360x640 --wrong and 1280x720: all PASS.

Note: the recorded video in `video/` was made before this polish and still shows the old figures; record it again to see the new ones.
