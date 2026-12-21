# Visual review, round v1: c12-hist-colonialism-countryside-01 (History, 4 marks, source-analysis)

Reviewer: fresh visual reviewer. I did not write this lesson. I did not edit lesson.json.

## What I checked

- **Rules read:** visual-first.md, figure-guide.md ("size": "l"), schema.md, variety.md, the History guide (the source-analysis row and the Ch 9 row). I also read question.json, lesson.json, script.md, review.md and fig_deal.py.
- **validate.py:** PASS, 0 errors and 0 warnings. About 6.2 min of speech, 38 clips. Asks: mcq, mcq, catch, mcq, examine, mcq. That is 6 asks, the top of the 4 to 6 range for 4 marks. Main path is about 207 s by review.md's measure.
- **Copy:** all four points are the bank's model answer word for word, checked by script against question.json. Marks are 1 + 1 + 1 + 1 = 4. The (5.3) Sample split of 1 + 1 was accepted in round 2.
- **Facts:**
  - 4 x 12 = 48 is right, and Rs 192 is the per-bullock trap.
  - "you" in the deed is the moneylender, so the receipt is in his handwriting.
  - The NCERT complaints are right: receipts refused, a new bond every three years, over Rs 2,000 interest on Rs 100.
  - The Deccan Riots Commission is named correctly.
  - The court line is from the model answer.
- **Giveaways:** none.
  - `pen` ("his handwriting") appears only on the end card.
  - `hl` ("debt made him helpless") appears only after the s02 answer.
  - The `fill` and `tot` parts of `year` appear only after the s04 answer.
  - `den` appears only after the s05 answer, and `ref` only on the s06 answer.
  - The `same` before/after does show "his own" and "on hire" before the s02 ask. That is the deed's own wording, and the key word "helpless" is still the student's inference, so I accept it.
- **Screens:** the sheets are newer than index.html (index 18:32, tests 18:34 to 18:37). I looked at 390x844 sheets 0 to 2, 360x640-wrong sheets 1 and 4, and 1280x720 sheet 0.
  - Nothing is overlapped or hidden. The marker on the end card at 390 is the write animation mid-stroke, not a cut-off.
  - Readability problems are listed below.
- **Variety:** the siblings open with predict-first (Kinship, `two`) and real-scene-first (Peasants, picture plus `pick`). This one is read-and-mark plus an mcq challenge, so it is different. No slider.

## What fails visual-first.md

1. **The opening is reading, not a picture or a playable moment.**
   - The intro promises "Padhne se pehle ek small game". Then s01 shows only the text card "The deed" for 25.8 s while Sir narrates and four phrases light up (sheets 00 to 03 at every size).
   - The first tap comes about 26 s after the intro. The limit is 10 s.
   - The `deal` figure was drawn for exactly this opening: peasant, moneylender, cart, the sold and hire arrows, Rs 4, the receipt "?", and `data-pick` on both men. It is used only on the end card.
2. **Gaps between taps are too long.** The rule is one tap every 20 to 30 s, measured from dur.json on the main path:
   - after the intro to s01b: about 26 s (fails rule 1, see above);
   - s02 answer to the s03 ask: s02_ok 10.3 + p_5.2 4.5 + s03 29.6 = **about 44 s**;
   - s04 answer to the s05 ask: s04_ok 12.8 + p_5.3 7.4 + s05 29.4 = **about 50 s**;
   - s05 answer to the s06 ask: done line + s06 26.7 = **about 35 s**.

   The lesson already has the maximum 6 asks, so the cure is to cut talk.
3. **The first two asks are the same plain-text mcq in a row** (s01b, s02). Four of the six asks are text mcqs.
4. **Readability.** The pinned figures are drawn on a 400-wide viewBox with "sm" labels.
   - At 360 the `same` labels ("Rupees four a month", "his own", "the very same") and the `rcpt` labels ("Rs 4 paid", "Peasant", "Moneylender") are about 7 to 8 px.
   - The end-card `deal` at 360x640 (51_end) is about 110 px wide, and its labels cannot be read.

## Fixes (numbered)

1. **s01 + s01b (opening picture, the top fix).**
   - In s01, replace `{"type":"question","label":"The deed","at":0}` as the first block with `{"type":"fig","fig":"deal","at":0}` built part by part as Sir speaks:
     - `show ["pz","ml"]` at 0.1;
     - `show ["cart"]` at 0.4;
     - `show ["sold"]` at 0.7;
     - `show ["hire"]` at 1.1;
     - `show ["pay"]` at 1.5;
     - `show ["rc"]` at 2.1.
   - Do NOT show `pen` before the s01b answer. Add `{"type":"show","ids":["pen"],"at":"ok:1.2"}` in s01b.
   - Bring the question card in at about 2.4 of s01, after the picture is built, and move the highlights `same`, `rate` and `own` onto it there (or into s02 and s04, where they are used).
   - Cut s01 to two sentences, so the tap comes about 10 s after the intro. For example:
     - "Karz me doobe peasant ne carriages aur bullocks moneylender ko bech diye, aur phir wahi hire par liye, chaar rupaye mahina."
     - "Proof? Ek receipt, in your own handwriting."
   - Make s01b a `pick` on the figure (targets `pz` and `ml`, which are already tagged `data-pick`), with the same prompt, nudges and hint. That also ends the mcq-mcq run in fix 3.
   - If compare.py refuses `pick` because Peasants used it in the lesson before, keep the mcq, but only with the `deal` picture on screen above it.
2. **s03 (44 s gap → 30 s or less).** Delete sentence 2 ("Ek mark ka source part box se hi answer hota hai; bahar se … mark pakka nahi."). The status line "1-mark source part: answer from the box" already says it on the board; move its `at` to 0.4. Merge sentences 3 and 4 into "Box kehta hai usne saari possessions de di thi; phir bhi hire se mana kyun nahi kar sakta tha? Wo line pakdo." Target: s03 is 15 s or less.
3. **p_5.3 + s05 (50 s gap → 30 s or less).**
   - The part `say` for 5.3 and s05 sentence 1 both say "(5.3) do marks". Delete s05 sentence 1 and move "Sample split: (I) 1 + (II) 1" to `at` 0.
   - Shorten sentence 2 to "Last line: contend yaani claim karna."
   - Keep sentence 3 (Neha, the examiner).
   - Re-time `pay`, the card, the `rcpt` underline and `rq` across the two remaining sentences.
   - Target: s05 is 15 s or less.
4. **s06 (35 s gap → 30 s or less).** Delete sentence 2 ("Jo bachcha point (I) hi dobara likhta hai, use do me se ek mark milta hai."). Option D's nudge already teaches this when the student falls for it. Move the heading "(5.3) From the chapter" to about 1.0.
5. **End card readability (360x640).**
   - Pin the end `deal` figure large: give the end figure `"size": "l"` if the player supports it on `end.figure`, or else show `deal` as the pinned fig of the last section. At present it renders at about 110 px wide.
   - In fig_deal.py, hide the receipt's "?" once `pen` shows. Today the end card shows "?" and "his handwriting" side by side. Split `rc` into `rc` (the receipt) and `rcq` (the "?"), and swap `rcq` → `pen` on the s01b answer.
6. **Figure labels (`same`, `rcpt`, `deal`; fig_deal.py).** Raise the "sm" labels to the normal label class, or crop each viewBox to the drawn area: `same` uses about x 20 to 380, and `rcpt` has empty space under y 130 until `again`/`court` show. That puts the labels at 10 px or more at 360. Re-run render_svg.js and the three test.js runs.

Notes, not fixes:
- After these cuts, 19+ clips change. Run voice.py before the video (review.md already says 19 of 38 are stale).
- Hinglish is natural throughout. Sir never reads the question aloud, and the copy and marks are untouched.

Visual verdict: FIX
