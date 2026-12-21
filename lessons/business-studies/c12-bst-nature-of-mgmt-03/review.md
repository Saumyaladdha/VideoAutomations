
## Changes made (round 1)

Writer, after `review/round-1-examiner.md` (PASS, no fixes), `round-1-content.md` (FIX, 5) and `round-1-screen.md` (FIX, 7). All changes are in `make_lesson.py`; `lesson.json` is generated from it. The copy was checked again in Python after the changes: headings, text and marks of (i), (ii), (iii) are still word for word the teachers' model answer, 2 + 2 + 2 = 6.

### Content review

1. **s09, option A nudge gave the answer.** "Ye line reverse ho gayi." replaced by "Pehle functions ko dekho." (hi, dev, en). The second sentence is unchanged.
2. **"Continuous" taught in the everyday sense.** Done in all four places:
   - s02, sentence 1: now "continuous yaani management ke functions jo baar baar chalte rehte hain".
   - s02 cards: "Work never ends" → "Plans monthly"; "Again and again" → "Hires every year", each with the reviewer's nudge. Same order, same bins. The reviewer's card was "Plans every month"; it is "Plans monthly" because the sorted pill "✓ Plans every month" broke into two lines inside its box at 360×640. The meaning and the nudge ("jo har month hota hai") are the same.
   - "Club needs it too": the nudge says "Club koi business nahi hai…" (no "cricket"). Its second sentence and the nudge of "Tea stall needs it" no longer say "kab tak" / "time": they now say "baar baar", to match the new key.
   - s02 right-answer line: "…continuous batata hai kab, yaani baar baar, aur all pervasive batata hai kahan."
   - end, sentence 3: "…planning aur checking jo poore saal baar baar chalti hai…". `card_at` stays 3.1.
3. **s08, the option could be matched by the word "dimensions".** Sir now reads "management means management of work, people and operations"; the prompt is `He wrote: 'management of work, people and operations'. The slip?`.
4. **end, sentence 0 copied `-02`.** Now "To copy par teen headings hain, aur har ek ke neeche poore do marks ki explanation." `remember_at` unchanged.
5. **Three translated-sounding lines.** s06: "Ab is point ki scoring line likhte hain." · s05: "Actual meaning ye hai: …" · s02 right-answer line: "…ka difference tumhe clear hai."

### Screen review

1. **s09 heading gave away the answer.** Scene title "Same functions, different ways" → "India and Japan".
2. **Question card header cut off.** The `question` item of s01 now has `"label": "Competency-based", "sub": "6 marks"`. The reviewer's label was "Competency-based question"; meanwhile the shared player began to shorten a tag wider than 64% of the card with "…", and at 360×640 that label showed as "COMPETENCY-BASED QUES…". "Competency-based" fits whole at all three sizes, with "6 MARKS" beside it. `source.label` is unchanged. The `[player]` part (KNOWN-ISSUES) is not the writer's to edit; the player has since been changed.
3. **Headings wrapped to two lines.** s02 "Which scene, which heading" → "Four scenes" (37 with the section); s06 "How the five functions run" → "The scoring line" (34); s09 → 37; new s10 → 35. All one line at 360.
4. **Finished point (iii) never seen whole.** New closing scene **s10 "The last line"**, no ask: "To is line ko complete karo: only the way they are carried out differs with culture and conditions." (the indented line with `"mark": "2"` is written at 0.35) and "Teesre point ke bhi do marks, aur copy complete, chhe me se chhe." s09's right-answer line now ends "Last line start karo: the basic functions are the same everywhere." (the first half is written on the answer, as before). The card closes and the whole point stands with its "✓ 2". Pattern is now `T A:sort A:mcq T T A:mcq T A:mcq A:mcq T`; 29 clips.
5. **s08 opened on an empty board.** The other student's line is written in red as Sir reads it (`write`, `wrap`, red, id `slip`, at 2.45: "Management means management of work, people and operations.", the words of content fix 3) and struck out on the right answer; point (iii) is written under it. It is not a line of the copy: it is red, struck, and carries no mark. s03 and s05: left as they are, as the reviewer allows (a `point` cannot write its heading first; nothing can be shown there without giving the answer).
6. **Scoring word not visible.** `**simultaneously**` → `__simultaneously__`; the underline shows in the handwriting at all sizes. The guide asks for bold; bold has no visible effect in a handwritten line, so the underline stands in for it (noted in `plan.md`, Needs).
7. **Options with one word on a second line.** s03 B "To unite all efforts towards them"; s06 A "One by one, in a fixed order"; s08 A "It explains multi-dimensional", B "It explains group activity"; s09 A "Functions differ; the way same" (the reviewer's "the way is same" is not good English; this one mirrors the right option "Functions same; the way differs"). Two more that wrapped the same way at 360×640 were shortened too: s03 C "To set social and personal objectives" → "To set its social objectives" (its nudge now says "Social objectives ek doosri list me aate hain…") and s06 B "Only when the environment changes" → "Only if the environment changes". Every option is now one line at 360×640.

### Examiner

No fixes. Its two optional notes: the s02 / s05 clash is gone with content fix 2 (s02 no longer says "kaam jo kabhi finish nahi hota"), so s05 sentence 1 is unchanged; the "Cricket club" nudge is fixed (content fix 2).

### Checks after the changes

- `validate.py`: PASS, 0 errors, 0 warnings. Main path 831 words, about 361 s (6 marks: 330 to 500 s). 5 asks, 29 voice clips.
- `compare.py`: PASS, 0 errors, 1 warning (`predict-then-see` on a sort; accepted in `plan.md`, section 6).
- `build.py`: built.
- `test.js` 390×844, 360×640 `--wrong`, 1280×720: all PASS (0 errors, 0 overflow, 0 hidden, 0 size changes). Sheets looked at for 390×844 and 360×640.
- `export_script.py`: `script.md` written again.
- Note: the shared player was edited several times during this round. Between 17:59 and 18:50 the restyled sort card cut its second row of cards at 360×640 (this lesson, and the sorts of `c12-pol-bipolarity-03` and `c12-acc-partnership-basics-01`, failed the 360×640 test for that reason alone); the player's own fix at 18:50 ("sort: compact enough for a 360 × 640 phone") ended it.

## Round 1
- Examiner: PASS: the copy is the teachers' model answer word for word, 2 + 2 + 2 = 6, no fixes (review/round-1-examiner.md)
- Content: FIX: a nudge in s09 gave the answer, and "continuous" was taught in the everyday sense that earns 0 (review/round-1-content.md)
- Screens: FIX: the s09 heading gave away the answer, and "6 MARKS" was cut off on the question card (review/round-1-screen.md)
Fixes for the writer:
1. s09, option A: drop "Ye line reverse ho gayi" from the nudge.
2. s02 and end: teach "continuous" as functions that run again and again; two new sort cards, new key, new end line.
3. s08: take "three dimensions" out of the quoted line and the prompt.
4. end, sentence 0: reword; it copied the closing opener of `-02`.
5. s06, s05, s02: three lines that sounded translated.
6. s09: rename the scene; its title was printed in the part heading.
7. s01: shorten the question card header so "6 MARKS" fits.
8. s02, s06, s09: shorten the scene titles so the heading stays on one line.
9. s09: add a closing scene s10 with no ask, so the finished point (iii) is seen whole.
10. s08: write the other student's line in red as Sir reads it, and strike it on the answer.
11. s06: underline "simultaneously"; bold does not show in the handwriting.
12. s03, s06, s08, s09: shorten the options that left one word on a second line.
Verdict: FIX

## Round 2
- Examiner: PASS: headings, text and marks of (i), (ii), (iii) equal the model answer exactly; 2 + 2 + 2 = 6 (review/round-2-final.md)
- Content: PASS: all 5 content fixes landed; facts, asks and nudges are correct (review/round-2-final.md)
- Screens: PASS: all 7 screen fixes landed; all 16 contact sheets are clean at the three sizes (review/round-2-final.md)
Fixes for the writer:
None.
Verdict: PASS

## Changes made (round 1)

Writer, after the re-run round-1 reviews: `review/round-1-examiner.md` (PASS, no fixes), `round-1-content.md` (FIX, 3) and `round-1-screen.md` (PASS, no fixes). No fixes disagreed. All three content fixes were already in `make_lesson.py` and `lesson.json` (20:53, same wording as the reviewer's, with `dev` and `en`); I checked each line in all three languages, regenerated `lesson.json` from `make_lesson.py` and reran every check.

1. **s01, sentence 3: Sir said the printed headings earn nothing.** Now: "Headings print hain, phir bhi copy par har heading likhni hai, par zyada marks uske neeche ki explanation ke hain." (`dev` and `en` as the reviewer gave). Board timing unchanged (underlines at 2.45 and 5.12).
2. **s08, nudge of "No slip: it is NCERT's own line".** Sentence 0 is now "Baat NCERT ki hi hai, par sahi baat galat heading ke neeche zero deti hai." (`dev`: "बात एन सी ई आर टी की ही है, …"). Sentence 1 unchanged. The option text stays as it is: it is the student's wrong claim, and the nudge now corrects it accurately.
3. **s03, option `own`.** "To give each member his own goal" → "To set a goal for each member" (29 characters, one line at 360×640, `test/360x640-wrong`). Its nudge ("Har member ka apna goal…") still fits.

Examiner and screen: no fixes. The copy is still the teachers' model answer word for word, 2 + 2 + 2 = 6.

### Checks after the changes

- `validate.py`: PASS, 0 errors, 0 warnings. Main path 838 words, about 364 s (6 marks: 330 to 500 s). 5 asks, 29 voice clips.
- `compare.py`: PASS, 0 errors, 1 warning (`predict-then-see` on a sort; accepted in `plan.md`, section 6).
- `build.py`: built, 29 clips, 0 with audio (voice is step 6, after review passes).
- `test.js` 390×844 (53 screens), 360×640 `--wrong` (68 screens, 10 taps), 1280×720 (53 screens): all PASS, finished, 0 errors, 0 overflow, 0 hidden, 0 size changes. All five 390×844 sheets looked at: no answer before its ask, every option one line, each "✓ 2" on the last line of its point, no Devanagari on screen.
- `export_script.py`: `script.md` written again.

## Round 1
- Examiner: PASS: the copy is the teachers' model answer word for word, 2 + 2 + 2 = 6, no fixes (review/round-1-examiner.md)
- Content: FIX: Sir said the printed headings earn nothing (s01), the s08 "No slip" nudge called a paraphrase NCERT's own line, and an s03 option said "his own goal" (review/round-1-content.md)
- Screens: PASS: all earlier screen fixes are still on screen; nothing is cut off or given away at the three sizes (review/round-1-screen.md)
Fixes for the writer:
1. s01, sentence 3: say each heading must be written, with most of the marks in the explanation.
2. s08, nudge of "No slip": "Line NCERT ki hi hai" → "Baat NCERT ki hi hai, par sahi baat galat heading ke neeche zero deti hai."
3. s03, option `own`: "To set a goal for each member".
Verdict: FIX

## Round 2
- Examiner: PASS: headings, text and marks of (i), (ii), (iii) equal the model answer exactly; 2 + 2 + 2 = 6; every number recomputed (review/round-2-final.md)
- Content: PASS: all 3 round-1 fixes landed in hi, dev and en; facts, asks and nudges are correct (review/round-2-final.md)
- Screens: PASS: all 16 sheets (fresh, newer than index.html) are clean at the three sizes; no answer shown before its ask (review/round-2-final.md)
Note: validate.py now gives 1 warning from the new visual-first.md rule (no picture in the opening). It conflicts with the subject guide, section 6, for a recall question, and it is not a FIX item. No audio has been recorded yet (0 of 29 clips); voice comes next.
Fixes for the writer:
None.
Verdict: PASS

## Visual rework

The lesson is now visual first and keeps the student's hands busy. The teachers' copy is unchanged word for word (2 + 2 + 2 = 6), and so are the three parts and every mark-earning decision. The generator is `make_lesson.py`, which imports the figures from the new `fig_mgmt.py` (each figure is built part by part, with a render check of every figure at phone width).

- **Opening (its own game):** Sir tells the situation in the intro in two short sentences (the headings are printed; one word decides the marks). s01 highlights *Explain* and underlines *the following* as he says them, about 8 s. s02 is a **true/false blitz** (`lightning`, 4 claims, 20 s), the only opening of its kind among the subject's lessons. Sir no longer reads the question aloud. Style opening: `recall-first`.
- **Pictures (5 new figures):** `copy`, one point of the copy (heading, 2–3 lines, example, the 2-mark bracket); `goal`, four people pulling their own way, then all arrows on the target, a "5,000 heaters" label and a success meter; `day`, the five functions as coloured chips, a "together, again and again" loop and a manager's day (morning / afternoon / evening); `orgs`, a school, a hospital, a party office and a firm; `world`, managers in India and Japan with the same five function dots, drawn in the copy after the answer. Every main idea now has a visual anchor, and the copy lines still appear as Sir dictates them.
- **Interactions (5 asks → 8):** s02 `lightning` (opening) · s03 `pick` on the copy figure: where most of the 2 marks are (this replaces Sir's "headings are printed" talk) · s04 `mcq` unite efforts (marks; the arrows swap to the target on the answer) · s07 `mcq` simultaneously (marks; the loop appears) · s08 `pick` on the day: when is he controlling (the example lines follow) · s09 `mcq` spot the slip (marks) · s10 `sort` school / hospital / party / firm into economic / social / political (it maps the point's words onto the picture) · s11 `mcq` India and Japan (marks; last line). No two special kinds in a row, and no slider.
- **Cut:** the s02 sort of four scenes and its long set-up, s01's long read of the question, and the separate last-line scene (now in s11's praise line).
- **Main path:** before 838 words, about 364 s · after 785 words, about 341 s (6 marks: 330 to 500 s). 36 voice clips, none recorded yet.
- **Checks:** `validate.py` PASS, 0 errors, 0 warnings. `compare.py` PASS, 0 errors, 4 warnings: the pick budget and the shared `where-on-figure` device with lesson 01, which was reworked at the same time, plus the sort-device warning that was accepted before. A `cell` ask was dropped because lesson 02 now has one. `build.py` built. `test.js` 390×844 (51 screens), 360×640 `--wrong` (74 screens, 16 taps) and 1280×720 (52 screens): all PASS, 0 overflow, 0 hidden, 0 size changes. I looked at all five 390×844 sheets: no answer shows before its ask, and the figures are readable. `script.md` exported again.
- Needs a fresh review round (step 9) before voice: the scenes and the asks changed.

## Visual rework check

Final checker, fresh (not the writer or the fixer). Read visual-first.md, figure-guide.md, schema.md, the subject guide, lesson.json, question.json, plan.md (incl. "Visual review v1"), review/round-v1-visual.md, fig_mgmt.py and the six fig_*.svg. The test folders were incomplete or older than index.html, so I ran the checks again, one command per line: `validate.py` PASS (0 errors, 0 warnings, 8 asks, 40 clips); `test.js` 390x844 PASS (52 screens, 0 overflow, 0 hidden, 0 size changes); `test.js --wrong --size 360x640` PASS (70 screens, 16 asks, all 0). compare.json: 0 errors, 0 warnings. I looked at all five 390x844 sheets and the 360x640-wrong sheets.

Fixes from round-v1-visual.md:
1. s05/s06/s07: landed. s06 is now an `order` ask (five functions; chips and point (ii) appear on ok), and s07 opens with the "neat line, but does Meera really…?" surprise. s05 gives the why ("kitne heaters bike, target ke against") and lets the board write the copy lines.
2. s03 pick removed; card 4 of the lightning is now "The printed heading alone earns the 2 marks." (false), with the matching ok_say. s03 builds fig_copy part by part with the 2-marks bracket. Landed.
3. Meera runs through s01 (opening picture fig_meera: Meera, team of four, heaters), s04, s05, s07, s08, s10 and s11. Landed.
4. The ok-lines name only the keyword ("keyword hai simultaneously / common to all organisations"); no full English copy line is read aloud. Landed.
5. fig_orgs is all one neutral colour (s7/f7/t7), so no bin colour hints; the sort device is now `given-or-asked`, and compare gives no warnings. Landed.
6. fig_orgs viewBox is 156 high and fig_world is 180. fig_world shows the same five dots in a line (India) and in a circle (Japan), with the labels "same 5 functions" and "different way". Landed. fig_world still uses inline styles, not palette classes. This is cosmetic, and it renders correctly.
7. "katte" is fixed. Landed.

Confirmed:
- **Picture first:** the opening picture of Meera, her team and the heaters, with the lightning blitz within about 8 s. Sir no longer reads the question aloud; he only names the situation.
- **Student busy:** 8 asks of 6 kinds (lightning, mcq, order, pick, sort, mcq), with gaps of about 33 to 37 s.
- **Copy and marks unchanged:** the point heads, points and writes match the bank's model answer word for word. The only extra board text is the struck-through student's line in s09 and the sort caption in s10. Marks are 2 + 2 + 2 = 6.
- **No answer given away before its ask:** the arrow swap, point (i), the loop, "= Controlling", point (iii), the world figure and the last line all appear at ans or ok.
- **Nothing broken on screen** at either size.

Nit (not a FIX item): in the s08 nudges, the Hinglish still says "kar raha hai" for Meera, for example "Morning me wo … decide kar raha hai" and "log hire kar raha hai". It should say "kar rahi hai" before voice is recorded. The English subtitles are correct.

Fixes for the writer:
None.
Verdict: PASS
