
## Changes made (round 1)

Writer: lesson-writer. Fixes from `review/round-1-examiner.md` (E), `round-1-content.md` (C) and `round-1-screen.md` (S). Where C and S disagreed on how to put the deed's lines back on screen, I used the blocks the schema has. The examiner's fix and the bank's sentences come first.

1. **E1 / C2 / S3 (s05, point (5.3) (I)): the `quote` key is deleted.** The point now has only `n`, `head`, `text` and `mark`, so the copy reads the bank's sentence without a break. To bring back the clause Sir reads, I followed C2. The source text now tags `[[own|obtain a receipt in your own handwriting]]`. The s05 board is: "Sample split" (0.5, as Sir says "do points"), then the question card "The deed, for (5.3)" (0.8), then an underline on `own` (1.3) and on `rcpt` (2.2), then the point. S3's separate `quote` blocks were not used, because the schema and the player have no `quote` block type (`schema.md`; `blocks.js` draws a quote only inside `point`). Also, deed lines written as items would add lines to the exam copy that the bank does not have. "Sample split" sits before the card, not after it, so that the card is the newest block and the marks can still move the view (`peek()`).
   - In the first test run, point (I) at 3.4 ended half under the subtitle bar at all three sizes ("hidden"), because it was written right under a card taller than the board. I added the guide's signpost `heading` "(5.3) From the source" at 3.0, which pairs with S5's "(5.3) From the chapter", and moved the point to 3.15. All three runs now pass.
2. **C3 / S4 (s02): the board is no longer empty while Sir compares the two lines.** I placed the question card "The deed, for (5.1)" at 0, underlined `sold` at 1.2 and highlighted `same` at 1.7 (C3). The tests showed the screen-reviewer's player issue: when the ask opens, the view jumps to the top of the tall card, so the marked lines were hidden behind the card at 390 and 360. To keep both lines on screen during the ask (S4's aim), I added a short rough-work line `“I have sold to you” → “the very same”` (sm, blue, no mark, 1.75). It is word for word from the source, and as the newest block it stays above the ask card (360x640 `13_1-0-ask` to `18_after-s02`). It does not give away "helpless". The first wording, with ", then", was 42 characters and was too wide at 1280x720.
3. **S1 (s04): "Rupees four a month" is kept above the ask card.** There is no `quote` block, so this is a rough-work `write` (sm, blue) `Rate: “Rupees four a month”` at 1.35, right after the `rate` underline. It stays visible through the ask and the "monthly rate" nudge at 360x640 (`30_2-1-ask` to `36_2-1-s04-ok`), and it sits above `4 × 12 = 48`. It does not give away Rs 48.
4. **C1 (s06): the trap ask needs the trap, not a keyword.** `crop` is replaced by `{"v": "again", "t": "He agreed not to claim payment without a receipt"}`, with the nudge "Ye to deed ki apni line hai, yaani point (I) dobara." / "Question ryots ki complaint maangta hai, jo chapter me hai, phir socho." `rcpt` is still in position 1. The hint is rewritten as given and no longer names receipts. Sir's last line now says "is condition ko" instead of "is receipt wali shart ko".
5. **C6 + S2 (s06 prompt):** the prompt is now "Which complaint fits the receipt condition?" (43 characters). It stands on its own, so the 360 card no longer covers the clause it pointed at (S2), and it uses the question's word "condition" (C6). This one prompt meets both fixes. C6's wording, "Which complaint of the ryots fits this condition?", still said "this", which was S2's problem, and S2's wording, "...the receipt clause?", did not use "condition". The keyword problem is solved by option `again`, which also contains "receipt".
6. **C6 ("shart" and "saboot"):** "shart" is now "condition" in the s03 `notown` nudge, the s06 hint, s06 sentence 4, the right-answer line 2 and the `int` nudge. In the end lines "saboot" is now "likha hua proof" and "wo proof". The `dev` and `en` lines are updated to match. No "shart" or "saboot" is left in the lesson.
7. **C7 (s02):** `owns` is replaced by `{"v": "kind", "t": "The moneylender kindly lent them back to him"}`, with the nudge "Tumne hire ko favour samajh liya." / "Deed kehti hai on hire, aur hire ke paise lagte hain, phir socho." The ✓ is still in position 2.
8. **C4 (intro):** sentence 1 is now "Ek peasant ki attharah sau tihattar ki deed, teen parts, aur examiner ka hisaab simple: 1, 1 aur 2 marks." "chalo saath me dekhte hain" is removed from sentence 2. Neither sentence says "apne hi" or "once owned".
9. **C5 (s05 sentence 1):** it is now "Ab (5.3), do marks, yaani do points; pehla point deed ki isi condition se." The s06 bridge ("doosra point bhi box me milega…") now answers a real doubt.
10. **S5 (s06):** I added the `heading` "(5.3) From the chapter" at 2.0, as Sir turns to the Deccan Riots Commission's petitions, and changed the scene title to "Point (II): from the chapter". The part label now fits on one line at 360 and 390.

Not changed: the examiner's notes (two asks in (5.2), and the part's `say` repeated by the s03 bridge) were not fixes.

**Checks after the fixes:**
- `validate.py`: PASS, 0 errors, 0 warnings, 30 voice clips.
- `compare.py`: PASS, 0 errors, 2 warnings ("catch in 2 of 3 History lessons", "trap-word in 2 of 3"). Both warnings are new since the reviewers ran: `c12-hist-kinship-caste-class-01` now also has a catch with trap-word. This lesson's catch on the source for (x.2) is the ask the History guide names for this pattern, and `variety.md` rule 3 says fit beats variety. The orchestrator should decide which lesson gives way, if one should.
- `build.py`: OK.
- `test.js`: PASS at 390x844, 360x640 --wrong and 1280x720, with 0 hidden, 0 overflow and 0 size changes. I looked at every 390 and 360 sheet.
- `export_script.py`: `script.md` was exported again.

## Round 1
- Examiner: FIX: the copy matched the bank word for word and the marks added to 4, but the `quote` in point (5.3) (I) split the bank's sentence on screen (review/round-1-examiner.md)
- Content: FIX: no Blocking failure, but the s06 trap ask could be won by matching "receipt", s02 and s05 had Sir talking over an empty board, "shart"/"saboot", a copied opening and a doubled s02 mistake (review/round-1-content.md)
- Screens: FIX: the rate and the receipt clause were hidden under the ask card at 360x640, s02 and s05 boards empty while Sir read deed lines, the quote broke point (5.3) (I), s06 label wrapped (review/round-1-screen.md)
Fixes for the writer:
1. s05: delete `quote` from point (5.3) (I); tag `own` in the source and show the card with underlines `own` and `rcpt` while Sir reads them.
2. s02: card, underline `sold`, highlight `same`, so the two lines are on screen; replace option `owns` with `kind` and its nudge.
3. s04: keep "Rupees four a month" above the ask card at 360x640.
4. s06: replace option `crop` with `again` (point (I) restated); hint without "receipt"; prompt that stands on its own and uses "condition".
5. s06: heading "(5.3) From the chapter" at about 2.0; scene title "Point (II): from the chapter".
6. Voice: "shart" → "condition", "saboot" → "proof"; new intro sentence 1; s05 sentence 1 announces only the first point.
Verdict: FIX

## Round 2
- Final review: PASS: all round-1 fixes landed (S3's separate `quote` blocks refused for a good reason: no such block; C2's route used); validate PASS 0/0, compare PASS 0 errors, 2 library-variety warnings; all 13 sheets newer than index.html and clean at 390, 360 (wrong-first) and 1280; copy equals the bank's model answer line for line, marks 1 + 1 + 1 + 1 = 4, 4 × 12 = 48 rechecked (review/round-2-final.md)
Fixes for the writer:
none (notes only: Sample split shown briefly before the (5.3) card; "hire" word-card example; end card timing to check in the video)
Verdict: PASS

## Visual rework

Made again by `make_lesson.py` (figures from `fig_deal.py`; SVGs `fig_deal.svg`, `fig_same.svg`, `fig_year.svg`, `fig_rcpt.svg`, each looked at with `render_svg.js`). The question, parts, copy (the bank's sentences word for word) and marks 1 + 1 + 1 + 1 = 4 are unchanged.

- **Opening (a one-tap challenge, its own among the History lessons):** Sir no longer reads the deed. He tells it in three short sentences (sold, hired back at four rupees a month, a receipt "in your own handwriting") while `sold`, `same`, `rate` and `own` light up on the card. Then comes one tap: "whose handwriting is on the receipt?" (the peasant's or the moneylender's). The student has to work out that "you" in the deed is the moneylender. The hook and intro set it up as a small game ("who wins in this deal?"). Kinship opens with `two` and Peasants with a picture and `pick`, so this one opens with an mcq challenge. `style.opening` is `read-and-mark`.
- **Pictures:** (5.1) `same` is a before/after: the very same cart and bullocks, first "his own", then "on hire" at Rupees four a month, linked by a "the very same" arc. "owner → hirer: debt made him helpless" appears after the answer. (5.2) `year` shows twelve empty month boxes while the student thinks; the 4s and "12 months × Rs 4 = Rs 48" fill in after the answer. (5.3) `rcpt` is a flow: Rs 4 paid, receipt "?", No receipt = "not paid" (point I), then the receipt is refused, "pay again!" and "deed enforced in court" (point II). The end card shows `deal`: the whole deal with "his handwriting" on the receipt.
- **Interactions (6 asks; there were 4):** s01b mcq challenge (new) · s02 (5.1) mcq · s03 (5.2) catch · s04 (5.2) Rs 4 / Rs 48 / Rs 192 · s05 `examine` (new): the student marks Neha's three lines for point (I), replacing Sir's explanation of "contend" · s06 (5.3)(II) mcq. No special kind comes twice in a row. There is no slider.
- **Talk cut:** the s01/s01b reading of the source, most of s05's explanation, and the end lines are shorter.
- **Main path** (validate's measure, words ÷ 2.3): **283 s before → 207 s after** (the target for 4 marks is 200 to 320 s).
- **Player note (not changed, it is shared):** a `draw` block renders figures without the colour and label styles, because they are scoped to `.tank svg`. So this lesson uses only pinned `fig` and `end.figure`.
- **Voice:** 19 of 38 clips have changed words and need `voice.py` before the video. Until then they play as subtitles.
- **Checks:** validate PASS 0/0 · compare PASS 0 errors (2 library-variety warnings: catch in 2 of 3 History lessons, "predict-then-see" in 2 of 3) · build OK · test PASS at 390x844, 360x640 --wrong and 1280x720 (0 hidden, 0 overflow, 0 size changes) · script.md exported.

## Changes made (visual review)

Applied `review/round-v1-visual.md` through `make_lesson.py` and `fig_deal.py`. The bank's copy (all four points word for word), the marks (1 + 1 + 1 + 1 = 4) and the parts are unchanged.

1. **Opening picture (fix 1): done.** s01 now opens on `deal`, built part by part as Sir speaks: `pz`+`ml` 0.1, `cart` 0.25, `sold` 0.45, `hire` 0.65, `pay` 0.85, `rc`+`rcq` 1.2. The timings were re-fitted because s01 is now two sentences ("Karz me doobe peasant ne carriages aur bullocks moneylender ko bech diye, aur phir wahi hire par liye, chaar rupaye mahina." / "Proof ke liye ek receipt, in your own handwriting."). validate rejects "Proof? Ek receipt…" as two sentences in one entry, so it reads "Proof ke liye…". The question card comes in at 1.35, after the picture, with `same`, `rate` and `own` highlighted on it at 1.5 to 1.75. The `sold` mark was dropped, because the arrow now shows it. s01b is a `pick` on the figure (targets `peasant`/`ml`), with the same nudges and hint. On the answer, `rcq` is swapped for `pen` at ok:1.2. compare.py did not refuse `pick`; it only warns that pick is in 3 of 3 History lessons. The device stays `predict-then-see`: `where-on-figure` and `trap-word` each added a warning. `style.opening` is now `draw-first`, which differs from Kinship (predict-first) and Peasants (real-scene-first). There is no mcq-mcq run any more (fix 3 of "what fails").
2. **s03 (fix 2): done.** Sentence 2 was deleted. The status line is at 0.4, `rfs` at 0.25 and `poss` at 1.2. Sentences 3 and 4 were not merged: validate fails a merged entry ("holds more than one sentence") and warns when the last line before an ask is not the question. So s03 is now three short sentences, the last one "Box ki kaunsi line ye batati hai?".
3. **p_5.3 + s05 (fix 3): done.** The duplicated "(5.3) do marks…" sentence was deleted. s05 is "Last line: contend yaani claim karna." plus the Neha examiner sentence. Re-timed: Sample split 0, `pay` 0.15, card 0.3, `rcpt` underline 0.6, `rq` 0.8, Neha's copy 1.4.
4. **s06 (fix 4): done.** The "point (I) dobara" sentence was deleted, because option D's nudge teaches it. The heading "(5.3) From the chapter" is at 1.0.
5. **End card (fix 5): changed.** The player has no `size` for `end.figure` (runtime.js `endHTML` renders a plain `.tank`). The last section must pin `rcpt` for the (5.3) flow (rq → ref, again, court), and the shared player must not be edited for one lesson. So `end.figure` was removed rather than left as an unreadable ~110 px picture. The finished `deal` (with "his handwriting") stays on the section 1 board. As asked, `rc` was split into `rc` + `rcq`, so "?" and "his handwriting" never show together.
6. **Figure labels (fix 6): done.**
   - Every "sm" label in `deal`, `same` and `rcpt` is now the normal label class.
   - `same` is cropped to viewBox x 12 to 392. "Rupees four a month" moved under "on hire", because at the larger size it would touch the second peasant's head. The "the very same" arc was re-routed under it.
   - `rcpt` keeps its height, because `again`/`court` show later.
   - Each figure was checked with render_svg.js and in the 360x640 sheets: the labels are now about 10 px.
- **Timing:** the gaps between taps on the main path are now about 10 s from the intro to the first tap, then about 30 s or less (the s03, s05 and s06 cuts).
- **Main path:** validate now estimates about 3.0 min of speech, below the 3.3 min floor for 4 marks. This is the only validate warning. It is the expected result of the reviewer's cuts, and talk was not added back.
- **Voice:** changed clips (intro, s01, s01b, s02, s03, s04, s04_ok, s05, s06, s06_ok, end and the earlier stale ones) need `voice.py` before the video.
- **Checks:**
  - validate PASS (0 errors, 1 warning: main path short);
  - compare PASS (0 errors; 3 library-variety warnings: pick 3 of 3, catch 2 of 3, predict-then-see 2 of 3);
  - build OK;
  - test PASS at 390x844 (6 asks), 360x640 --wrong (12) and 1280x720: 0 errors, overflow, hidden or size changes;
  - export_script.py wrote script.md.

## Visual rework check

Checker: fresh final checker (did not write or fix this lesson). lesson.json not edited.

- **Fixes from review/round-v1-visual.md:**
  1. Opening picture: done. s01 opens on `deal`, built part by part (pz+ml, cart, sold, hire, pay, rc+rcq). The question card comes in at 1.35, after the picture. s01 is two short sentences that tell the story; they do not read the question aloud. s01b is a `pick` on the figure, and `pen` replaces `rcq` only at ok:1.2. Seen at 390x844 frames 03 to 07, and at 360x640 frames 04 to 11 (wrong taps give nudges, then the right tap).
  2. s03: done. The status line is on the board, and the last spoken line is the question.
  3. p_5.3 + s05: done. The duplicate sentence was cut. s05 is the "contend" line plus Neha's copy to mark (`examine`).
  4. s06: done. The "point (I) again" sentence was cut, and the option D nudge carries the lesson.
  5. End card: `end.figure` removed. This is an acceptable alternative, because the player has no size option there. "?" and "his handwriting" never show together (rc/rcq split).
  6. Labels: now the normal class. At 360 the `deal`, `same` and `rcpt` labels are readable.
- **validate.py:** PASS, 0 errors and 1 warning. The main path is about 3.0 min, below the 3.3 min floor. This is accepted as the result of the requested cuts. Pattern: T pick mcq catch mcq examine mcq.
- **Screens:** the test sheets (18:44 to 18:45) are newer than index.html (18:44:05). At 390x844 I looked at sheets 0 and 2; at 360x640-wrong, sheets 0 and 2. Nothing is cut off or overlapped. Blank-looking frames are mid-glide or mid-write captures.
- **Copy and marks:** all five model-answer lines are in lesson.json word for word. The (5.3) lines are split into a head and a body, and each joins back to the bank text. Marks are 1 + 1 + 2 = 4, with four ticks of 1.
- **Student busy:** the first tap is about 10 s after the intro. There are 6 asks of 5 kinds, and the long talk gaps were cut.
- **Giveaways:** none. "his handwriting" appears only after the pick answer, and Rs 48 only after the s04 answer.
- **Note, not a fix:** dur.json and the audio are stale (for example, s01 is still 25.8 s). Run voice.py for the changed clips before the video.

Verdict: PASS

## Map added

- **The map:** `fig_map.svg` (figure `map`), made by `make_map.sh` with `pipeline/tools/map.py --bbox 69.6,17.0,77.6,21.8 --focus India --labels --pick none --max-height 210 --text 20`: the west coast from Kathiawar down past Bombay, with four pins in colour: Bombay (blue, the anchor on the coast), Poona and Ahmednagar (orange), Supa (crimson, where the revolt began). The tool's India boundary check passed and it printed all four pins "in India". Looked at with `render_svg.js` at 366 px: every name readable, nothing overlapping.
- **Source of the coordinates:** OpenStreetMap (Nominatim search, 2026-12-18): Mumbai 19.05 N 72.87 E · Pune 18.52 N 73.86 E · Supe, Baramati taluka, Pune district 18.34 N 74.38 E · Ahmednagar (Ahilyanagar) 19.09 N 74.75 E. The names on the map are NCERT's (Bombay, Poona, Supa, Ahmednagar). The facts Sir says were checked against the NCERT chapter PDF (`lehs301.pdf`, "A Revolt in the Countryside: The Bombay Deccan" and "The Deccan Riots Commission"): the movement began at Supa, a large village in Poona district, in 1875; account books burnt and debt bonds destroyed; from Poona the revolt spread to Ahmednagar; a commission of enquiry was set up.
- **Where it appears:** a new short scene `s05b` ("Where the ryots rose, 1875") in its own section `p53m` of part (5.3), between point (I) and point (II), just before Sir first names the Deccan Riots Commission in s06. Three sentences, no ask: Bombay and Poona appear as Sir says "Bombay se andar, Poona ki taraf", Supa as he names it, Ahmednagar as the revolt spreads; the status line under the map goes "The Bombay Deccan" → "1875: account books burnt, bonds destroyed" → "Enquiry: the Deccan Riots Commission".
- **What it replaced:** nothing was removed. It fills the stretch before s06 where the board had only the receipt picture and a heading while Sir spoke of the Commission. A section holds one pinned figure, so s06 moved to its own section `p53b` and pins `rcpt` again (`pay`, `rq`, `den` shown at 0); its words, ask, heading and point are unchanged. The six asks are unchanged (6 is the limit for 4 marks, so no tap-on-the-map ask was added; `pick` is already over its budget in History).
- **Honest note:** the model answer names no place. The map is context for point (II) (which ryots, where, and why the Commission had their petitions), not a mark-earning line. The analysis had listed the Supa revolt as "true, in the chapter, not asked". If the reviewer wants the lesson back as it was, remove `sec_map` and `sec_53b` in `make_lesson.py` (put s06 back in `sec_53`).
- **Length:** the main path grows by about 20 s (three sentences, 45 words). validate's "main path about 3.0 min, below the 3.3 min floor" warning is gone; the lesson is now inside the 3.3 to 5.3 min target for 4 marks.
- **Copy and marks:** all four points word for word as before, 1 + 1 + 1 + 1 = 4; question, parts, words, remember, intro and end unchanged.
- **Voice:** 1 clip to record: `s05b` (new). No existing sentence changed; the other 38 clips keep their audio. Until `voice.py` runs, s05b plays as subtitles.
- **Checks:** validate PASS (0 errors, 0 warnings) · compare PASS (0 errors, the same 3 library-variety warnings) · build OK (39 clips, 38 with audio) · test PASS at 390x844 (6 asks), 360x640 --wrong (12) and 1280x720: 0 errors, overflow, hidden or size changes (one first run at 390x844 reported a 1 px size wobble of the opening `deal` figure; it passed on the rerun and on the final build) · the map looked at on the 390x844 sheet and the 360x640 frame · script.md exported.

## Map check

Checker: fresh map checker (did not write this lesson or its map). lesson.json not edited.

- **Places:** I reran the `make_map.sh` command into a scratch file. The output is byte-for-byte the same as `fig_map.svg`, and the copy inside lesson.json (`figures.map`) is the same file. The tool's India boundary check passed and it printed all four pins "in India". My own latitude and longitude for each place agree with the script within 0.05 degrees:
  - Bombay (Mumbai) about 19.08 N 72.88 E: on the coast, as drawn.
  - Poona (Pune) about 18.52 N 73.86 E: inland and south-east of Bombay.
  - Supa (Supe, Baramati taluka, Pune district) about 18.33 N 74.37 E: south-east of Poona. This is the Supa of Poona district, not the Supa in Ahmednagar district.
  - Ahmednagar about 19.09 N 74.74 E: north-east of Poona.
- **Names and facts:** Bombay, Poona, Supa, Ahmednagar and "Deccan Riots Commission" are spelled as NCERT spells them. The three sentences match the chapter: the movement began at Supa in Poona district in 1875, account books were burnt and debt bonds destroyed, the revolt spread from Poona to Ahmednagar, and a commission of enquiry was set up.
- **Outline:** it comes from map.py unchanged (the rerun gives the same bytes), with no hand-drawn border and no shaded country.
- **Timing:** the map opens at the start of s05b, as Sir says "Bombay Deccan". Each pin and name appears on its word: Bombay at 0.55 and Poona at 0.82 of sentence 0, Supa at 1.28 just after "Poona ke Supa gaon", Ahmednagar at 2.12 on "Revolt Ahmednagar tak".
- **Giveaways:** none. The map scene has no ask, so the 2 to 4 options rule does not apply. It says nothing about receipts, so the s06 answer is not shown early; the Commission is named here before s06 uses it.
- **Screens:** the three test folders (12:30 to 12:33) are newer than index.html (12:29), and each report shows finished, with 0 errors, overflow, hidden parts or size changes (6, 12 and 6 asks). I opened the s05b frames at 360x640-wrong (40, 41), 390x844 (26) and 1280x720 (25). The whole map is in view, all four names are readable on the small phone, and nothing is cut off or overlapping.
- **Copy and marks:** the five model-answer lines in question.json are on the board word for word (head plus text of each point), and the marks are 1 + 1 + 1 + 1 = 4.
- **Length:** validate.py passes with 0 errors and 0 warnings. It prints about 6.1 min for all speech including the wrong-answer branches; the main path is about 3.4 min (464 words), inside the 3.3 to 5.3 min target for 4 marks.
- **Notes, not fixes:**
  1. The "Poona" name sits above its pin and just to the right of the Bombay pin. The colours (blue and orange) keep them apart, so I left it.
  2. The s05b voice clip is not recorded yet (38 of 39 clips). Run `voice.py` before the video.

Map verdict: PASS
