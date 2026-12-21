# Review: c12-hist-kinship-caste-class-01

## Changes made (round 1)

Reviews read: `review/round-1-examiner.md`, `review/round-1-content.md`, `review/round-1-screen.md`. Where two fixes differed, the examiner won (fix C2 below).

### Examiner
1. **end.say[2]: "Thus" voiced as दस.** Done: `dev` now says `और थस के साथ अपना स्टैंड दो।`; `hi` and `en` kept.
2. **s04.say[2]: "though" voiced as दो.** Done as the examiner wrote it: `hi` "… claim kiya, par practice me variations the.", `dev` "… क्लेम किया, पर प्रैक्टिस में वेरिएशन्स थे।"; `en` kept.
- Optional (s11 "aath points rule ko toot-te"): done, see content fix 4.

### Content reviewer
1. **Strong-word test given to the student; s06 term-only ask removed.** Done.
   - Question markup: `“[[tt|These texts]] tell us [[exa|exactly]] [[hpl|how people lived]].”` (wording unchanged).
   - s01 no longer underlines "exactly" and "no connection" itself; it keeps its five sentences and the two highlights.
   - New scene **s01b "The strong word"** (validate warned that s01 with seven sentences was too long for an ask, and that the lesson opened on an ask, so the ask got its own short scene): "Har claim me ek word hai jo bahut bada daava karta hai." / "Pehle claim me wo word kaunsa hai?", then a `catch` (device `trap-word`, prompt "Which word makes the first view too strong?") with options These texts (nudge), exactly (right), how people lived (nudge), using the reviewer's nudges split into one sentence per entry.
   - Right-answer line: "Ye hui na baat!" (not "Sahi pakda!", which s05 already uses) / "Exactly ka matlab har cheez me, bina kisi farak ke, aur ye bahut bada daava hai." / "Doosre claim me yahi kaam no connection karta hai, aur poora answer inhi do words ko test karega." The "exactly" underline is written at `ans`, and the "no connection" underline at `ok:2.35`, as Sir says it.
   - s06 is now told, with no ask. Sentence 4 is "Ye exogamy ke ideal ke against gaya, yaani gotra ke bahar shaadi ka rule.", and point (VII) is written at 3.4. The endogamy nudge and the `choose-formula` device are gone.
   - Asks: catch, sort, mcq, mcq, mcq (5).
   - compare.py now warns that catch is in 2 of 3 History lessons and `trap-word` in 2 of 3. Accepted and justified in `plan.md` (Writer's notes): the History guide's opinion row names "`catch` the strong word in the claim", and the reviewer made it blocking.
2. **s04 "though".** Applied as examiner fix 2 ("par", not "halaanki"; the examiner wins). Every `dev` line was grepped for English words written as Hindi homophones (दो, दस, सो, टू, नो) and for Latin letters or digits. Every remaining दो is Hindi "two" or "give", and every नो is "no connection". Nothing else to fix.
3. **s06 sentence 3, clarity.** Done: "… phir bhi inme se kuch queens same gotra ki thi, yaani shaadi kin group ke andar hui." Board (VII) is unchanged.
4. **s11 sentence 2.** Done: "Copy par chaar points practice ko texts se match karte dikhate hain, aur baaki aath points pehle student ke exactly ko kaat-te hain." The "aath against chaar" nudge stays consistent.
5. **Careful words in the voice.** Done.
   - s10 sentence 1 is now "Ab last evidence, kabhi kabhi norms ko challenge bhi kiya gaya." ("khul kar" is dropped).
   - In s03, the "Kings shown rich" nudge 1 is now "Brahmanical rules me wealth kiske paas honi thi, ye socho."; nudge 2 is kept.
6. **s01 sentence 1.** Done: "Do students Dharmasutras aur Dharmashastras ke baare me discuss kar rahe hain." (dev डिस्कस, en "Two students are discussing the Dharmasutras and Dharmashastras.").
7. **s02 order.** Done. Sentences 3 and 4 are swapped, and the "sample split" write moved to the new sentence 4 (at 4.3).

### Screen reviewer
1. **Question card header.** Done: `{"type": "question", "at": 0, "label": "Competency-based question", "sub": "8 marks"}`. "8 MARKS" now shows at 360, 390 and 1280. The [player] part (`.chip` nowrap) is written under "Needs" in `plan.md` for `pipeline/KNOWN-ISSUES.md`. The lesson-writer does not edit `pipeline/`.
2. **s05 "Board par chaar points".** Done: "Abhi jo chaar points likhe, wo practice ko texts se match karte dikhate the." (en "The four points we just wrote show practice matching the texts.").
3. **s03 static board.** Done, as a sticky `note` and not as a `write`, so the exam copy stays exactly the bank's 17 sentences. The note is "One test for every evidence / Did practice match the rule, or break it?" and appears at 0.55, as Sir says the test. The Manusmriti example is not written there.
4. **Part headings at 360.** Done.
   - Sections are now "Second view: (I)–(IV)", "First view: (V)–(VIII)" and "Rule vs practice: (IX)–(XII)".
   - Scenes are s02 "The opening", s03 "Two piles", s09 "One epic" and s10 "Challenged".
   - s04b is now "More matches". "Kings and chandalas" still wrapped to two lines at 360 behind "Second view: (I)–(IV)".
   - Every section · scene line fits one line at 360 (checked on the 360 screens).
5. **Option wraps (nit).** Done.
   - The s05 options no longer end in commas, and C is now "The second view is fully wrong".
   - s09 C is now "It is only a story; it shows nothing."
   - Each now fits on one line at 360.

### Checks after the fixes
- validate.py: PASS, 0 errors, 0 warnings, about 8.9 min of speech, 32 voice clips.
- compare.py: PASS, 0 errors, 3 warnings (sort + predict-then-see, already justified; catch and trap-word budget, justified above).
- build.py: built, 32 clips, no audio yet.
- test.js 390×844: PASS (5 asks). test.js 1280×720: PASS (5 asks).
- test.js --wrong 360×640: **FAIL in 4 of 5 runs** (it passed once), "card: Brahmana trader". While a sort nudge is shown, the second chip row of the sort card is clipped by a few pixels (`test/360x640-wrong/26_hidden.png`). This is the player's sort card height, and it was already under "Needs". Round 0 passed only because of the check's timing. No lesson-level change removes it. Details are in `plan.md` → Needs.
- export_script.py: `script.md` rewritten.

## Round 1
- Examiner: FIX: the copy was complete (17 of 17 bank lines, word for word, 1 + 12 × ½ + 1 = 8), but two voice words were wrong: "Thus" voiced as दस (end) and "though" as दो (s04) (review/round-1-examiner.md)
- Content: FIX: the strong-word test was done by Sir, not the student (add a catch on "exactly"); the s06 endogamy nudge gave the answer; "though" voiced as "two"; smaller wording fixes in s01, s02, s03, s06, s10, s11 (review/round-1-content.md)
- Screens: FIX: "8 MARKS" was cut off on the question card; s05 pointed at points no longer on screen; s03 board was static for about 18 s; part headings wrapped at 360; option wraps (nit) (review/round-1-screen.md)
Fixes for the writer: 14 numbered fixes in the three files above; all applied (see "Changes made (round 1)").
Verdict: FIX

## Round 2
- Final review: PASS: every round-1 fix landed (14 of 14). validate PASS (0/0); compare PASS (0 errors, 3 justified warnings). The tests were stale against index.html and the shared player CSS of 18:59, so I rebuilt and reran: 390×844 PASS, 360×640 wrong-first PASS (the sort-card clip is gone), 1280×720 PASS. Every sheet has been looked at. The copy is 17 of 17 bank lines word for word in order; marks 1 + 12 × ½ + 1 = 8; spoken counts 17 / 12 / 4 / 8 and the sort's 2 + 2 recomputed. No answer is shown before its ask. (review/round-2-final.md)
Fixes for the writer: none.
Verdict: PASS

## Visual rework
Done under `pipeline/rules/visual-first.md`. The copy has not changed: it is still the bank's 17 sentences, word for word and in order, marked 1 + 12 × ½ + 1 = 8. A script checked this against `question.json`. The heading of section 3 changed only because that section was split in two. Everything else in the part structure stays as it was.

**Opening (two students disagree).** Sir no longer reads the question aloud. In s01 he tells it as a short story: "two students are arguing… Riya says… Aman says…". At about 5 s a `students` card puts Riya's and Aman's claims side by side. s01a "You are the judge" highlights *Evaluate both views* (and *state your own conclusion* in the praise) and asks a `two` ask, "Who is right?": Riya / Aman / Neither, fully. The lesson then finds out why. The strong-word `catch` on "exactly" (s01b) follows, as before. Hooks are now different across the three History lessons: this one has hook `trap` and opening `predict-first`. Peasants opens with its picture, Colonialism with read-and-mark.

**Pictures, in `fig_board.py`** (it is re-runnable: `python3 fig_board.py --write`; each one was render-checked):
- `test` (section 1, pinned) is drawn part by part as Sir speaks: the rule (a gold scroll, "Dharmashastras"), real life (a teal walled city), the test arrow "matched or broke?", then the Matched and Broke piles. In s03 the huts outside the city appear for Xuan Zang's example, with a "Matched ✓" stamp, before the sort. This replaces the text-only sticky note.
- `matches` (section 2, pinned) has four green tiles, (I) to (IV): norms seen as authoritative, patriliny claimed, kings and priests rich ("partly"), chandalas outside. Each tile appears as its point is written, and (III) glows on "generally and partly".
- `reach` is a drawing in the copy at point (V): Brahmana influence reaches one place but is stopped by hills ("regional diversity") and a river ("difficult communication"). Its styles are inlined because the player colours figure classes only inside a pinned figure.
- `gotra` (section 4, pinned) shows the father's gotra (orange) and the husband's gotra (blue), the rule arrow and the queen's name. After the pick, an orange "practice" arrow appears and the name turns orange (VI). Then come the same-gotra pair "✗ exogamy" (VII) and the kings box "Kshatriyas only? ✗ Shungas, Kanvas: Brahmanas ✗ Shakas: mlechchhas" (VIII).
- `breaks` (section 5, pinned) has four crimson tiles, (IX) to (XII): Brahmana merchant (scales), weavers taking other work (spool), one epic with "may" (book), a chandala questioning (speech bubble).

**Asks: 5 before, 9 after.** In order: `two` (s01a, who is right) · `catch` (s01b, the strong word) · `sort` (s03, four cards into the piles) · `mcq` (s04, whom the matched pile answers: Aman, so the second view comes first; new) · `mcq` (s05, how (V) begins: the turn) · `pick` (s06, tap the gotra the queens' names came from: father's; new, it replaces Sir telling it) · `mcq` (s09, careful words for (XI)) · `lightning` (s10, four true/false cards on the evidence; new) · `mcq` (s11, the conclusion, which closes the opening guess). No special kind comes twice in a row, and there is no slider.

**Structure.** The turn (V) is now its own short section, "The turn: (V)", so that the gotra figure starts a fresh board and stays pinned over (VI) to (VIII). At 390, (VI) and later (VIII) had been pushed under the subtitles. There are now 6 sections.

**Main path: about 426 s before, about 403 s after** (validate's measure; the target for 8 marks is 400 to 600 s). Talk was cut to make room for the new asks: the intro, s01, s03, s04b, s07, s08 and s10 are shorter. A few lines were added where Sir talks about the picture ("Drawing dekho…", "Picture me dekho, dono circles ek hi colour ke hain."). Every new sentence has hi, dev and en. The voice has not been recorded yet, so all 42 clips need voice.

**Fixed after the first test run.** At 360 and 1280, (XI) stayed under the subtitles after the s09 answer card closed, because the board did not glide again until (XII). (XII) is now written at the very start of s10. The "? suggests" line on the (XI) tile had appeared before the s09 ask and gave the answer away. It is now its own part, `b3s`, shown only on the right answer. The tile reads "one epic, one marriage" until then.

**Checks.**
- validate: PASS, 0 errors, 0 warnings (about 9.2 min of speech in all, 42 voice clips).
- compare: PASS, 0 errors. The 5 warnings are library budgets only: a "predict-then-see" sort (already accepted in round 1), pick and catch in 2 of 3 History lessons, and the "where-on-figure" and "predict-then-see" devices in 2 of 3.
- build: OK.
- test.js: 390×844 PASS (9 asks), 360×640 wrong-first PASS, 1280×720 PASS. I looked at the 390 contact sheets.
- export_script.py: `script.md` rewritten.

The voice is still to be recorded: 42 clips, none recorded yet.

## Changes made (visual review)
Applied `review/round-v1-visual.md`. The copy has not changed: it is still the bank's 17 sentences, word for word and in order, marked 1 + 12 × ½ + 1 = 8.

1. **s01 opening picture: done, as a new figure.** `fig_board.py` has a new figure, `meet`, drawn with the scene kit. It shows Riya (a girl pointing), the scroll, and Aman (a boy laughing), with the bubbles "exactly how people lived!" and "no connection!". It is pinned at s01 0.2, with riya + scroll0 at 0.4, bub_r at 1.3 and aman + bub_a at 2.3.
   - say1 and say2 are now a story ("Riya ne scroll padha aur boli…" / "Aman hansa, ye sirf kagaz ke rules hain…"). The `students` card stays for the `two` ask and moves to 2.8.
   - **Deviation:** the review asked to swap Riya and Aman away inside the `test` figure. That failed the tests at 360×640 and 1280×720: the question card and the figure are both pinned in section 1, so s02's first copy line and the students card fell under the subtitles.
   - So s01–s01b are now their own section, "Two claims", with the `meet` figure. s02–s03 are section "One test", where `test` is pinned at s02 0.3 on a fresh board, as before. There are now 7 sections.
2. **Riya and Aman carried through: done.**
   - `matches` has a strip under the tiles with Aman's and Riya's busts. Aman's crimson "“no connection” ✗" (`aman_x`) shows at s04b 4.75, and s04b say4 now ends "…to Aman ka no connection gira".
   - `breaks` has Riya's bust with "“exactly” ✗" (`riya_x`), shown at s10 with a new line, "Aur dekho, Riya ka exactly bhi yahin toot gaya."
3. **s02 analogy: done.** say2 is now the school rule-book line. The `rulebook` part (K.book, "rule book: tie every day") shows at 2.3, and the `kid` part (K.student, no tie, "real life: no tie!") at 2.75. A swap replaces them with the Matched pile at s02b 1.6.
   - The spoken "Sample split" line is removed. Its `write` is kept, at s02b 1.9 (validate later asked to split s02, so this is the old 4.9).
   - One new line drives the analogy home: "Rule book batati hai kya hona chahiye, real life batati hai kya hua."
   - s02 was 39 s of talk, so it was split into s02 and s02b "One test".
4. **s04 mcq → tiles: NOT as written.** `subjects/history/profile.json` lists `tiles` under asks.avoid, and validate fails it. The ask is now a `pick` on the figure (device where-on-figure): the student taps Aman's or Riya's bust in the new strip of `matches`. The prompt and every `say` are kept. The kinds still differ from the asks before and after it (sort, pick, mcq).
5. **Sir says the idea, the board holds the sentence: done.**
   - s04b say0–2 are rewritten as the review gave them.
   - s07 say1 is "Raja sirf Kshatriya, par Shungas aur Kanvas to Brahmana the, aur Shakas mlechchha." It is one sentence because validate needs one sentence per entry.
   - s08 say0 and say1 are shortened, and the names are kept.
6. **lightning moved from s10 to the end of s07: done.**
   - The cards: every evidence broke (F), the Satavahana queens (T), Brahmana influence equal (F), "The Shungas and Kanvas were Kshatriyas." (F).
   - s07 say2 is "Ab ek quick check, sach ya galat?". ok_say is "Kya baat hai! / Ab occupation ke rules dekhte hain." This is not "Shabaash", which s11 also uses.
   - s10 ends "Baarah points ho gaye, ab bas conclusion bacha." and has no ask.
   - **s09 → tiles: NOT as written**, for the same reason (History avoids tiles). s09 stays an mcq with its old option texts, but becomes a **bet** (sure / think so / guessing), with sure_say "Tum bahut sure the, par ek baar ruko."
   - So s09 bet and s11 mcq are two different interactions, with s10 between them.
7. **Memory hook: done, but with different wording.** The green line `Hook: 4 matched ✗ Aman · 8 broke ✗ Riya` is written at s10 3.4. The suggested "→ both one-sided" was left out on purpose: it is the right option of the s11 ask that comes next, so writing it would give the answer away.
8. **gotra at 390: done.** The figure is now 240 tall, with circles of r 57, labels at lb 19 and tap areas of 120 × 120. The queen's name box, the kings box and the same-gotra pair are moved down. It is checked on the 390 sheet.

Also added, to keep the main path inside the 8-mark range after the cuts: s03 "Picture me dekho, huts city ki wall ke bahar hain…" (pulse huts) and s08 "Picture me dekho, Brahmana ke haath me taraazu…" (pulse b1 b2).

**Asks (9):** two · catch · sort · pick · mcq · pick · lightning · mcq (bet) · mcq. No special kind comes twice in a row, and there is no slider.

**Checks:**
- validate: PASS, 0 errors, 0 warnings, about 9.3 min of speech, 44 voice clips.
- compare: PASS, 0 errors, 6 warnings. They are library budgets: pick, catch, predict-then-see, where-on-figure, the sort device, and the "Kya baat hai!" opener being used in 2 of 3 lessons.
- build: OK.
- test.js: 390×844 PASS (9 asks), 360×640 wrong-first PASS, 1280×720 PASS. I looked at s01, s04 and s07 on the 390 sheets.
- export_script.py: `script.md` rewritten.
- The voice is not recorded yet: 44 clips.

## Visual rework check
Final checker (fresh agent, not the writer or fixer). Read `review/round-v1-visual.md` and "Changes made (visual review)".

- **validate.py (rerun):** PASS, 0 errors, 0 warnings, about 9.3 min of speech, 44 voice clips. Asks in order: two · catch · sort · pick · mcq · pick · lightning · mcq (bet) · mcq. No special kind twice in a row.
- **Tests:** all three runs (18:53:58 onward) are newer than `index.html` (18:53:52), so no rerun was needed. Reports: 390×844, 360×640-wrong and 1280×720 all finished, with 0 errors, 0 overflow, 0 hidden and 0 size changes. I looked at 390 sheets 0, 2, 3, 4 and 5 and at 360-wrong sheet 0.
- **Copy and marks:** a script compared every `write` line and every `point` head + text with `question.json` `model_answer`. All 17 of 17 match word for word and in order. The board shows ✓1, then (I)–(XII) at ½ each, then ✓1, for 8 marks in all. The added lines (the green hook and the sample split) are extras outside the copy.
- **Fixes landed:**
  1. **s01 opening picture:** done. The question card is followed by the drawn `meet` figure, with Riya pointing, the scroll, Aman laughing and the two bubbles. The subtitle is now a story ("Riya read the scroll…"), not the quotes read aloud. The `two` ask follows with the drawn pair on screen.
  2. **Riya and Aman carried through:** done. The busts appear in `matches`, with "no connection ✗" under Aman after (IV). They appear in `breaks`, with "exactly ✗" under Riya before the conclusion.
  3. **Rule-book analogy:** done. Sir no longer says the "Sample split" line aloud; it is written only.
  4. **s04 and s09 tiles:** replaced with a figure `pick` (s04) and an mcq with a `bet` (s09), because the History profile avoids `tiles`. This is acceptable: the asks still differ from their neighbours.
  5. **Reading aloud:** fixed. The s04b, s07 and s08 subtitles now give the idea ("Point one: other traditions also saw these norms as authoritative", "Three: kings and priests appear rich"), not the sentence on the board.
  6. **Lightning:** moved to the end of s07. The four cards do not need anything not yet taught. On the 390 sheets, the 76 s stretch with no action is broken up.
  7. **Green hook:** "Hook: 4 matched ✗ Aman · 8 broke ✗ Riya" appears after (XII). It does not give away the s11 answer ("both views are one-sided").
  8. **gotra figure at 390:** fixed. The circles are now large and readable, and the pick targets are clear.
- **Nothing given away:** the queen's-name orange arrow and the "practice" label show only after the s06 pick. The (XI) "? suggests" tag shows only after s09. The conclusion line is written only after the s11 answer.
- **Screens:** nothing is cut off or overlapping. In 61_after-s11 the last copy line is caught while it is being written, which is normal.

No remaining fixes.

Verdict: PASS

## Map added
One real map, at the turn of the answer, in place of the hand-drawn `reach` picture. The copy has not changed: 17 of 17 bank lines, word for word and in order (a script compared them with `question.json`), marked 1 + 12 × ½ + 1 = 8. No ask was added or changed (still 9).

**Where and why.** Point (V) is the only line of the answer that is about land: "a subcontinent with great regional diversity and difficult communication". Until now a small drawing (a scroll, arrows, hills and a river) stood for it. The map shows the subcontinent itself and puts on it the names the next points use: Shungas and Kanvas, Shakas (VIII), Mandasor (X), Satavahanas (VI). The student sees that the evidence which breaks the rules comes from regions far apart.

**The map** (`figures.map`, `fig_map.svg`, look at `fig_map.png`). Made by `pipeline/tools/map.py` from `fig_board.py` (`fig_map()`, re-runnable with `python3 fig_board.py --write`); nothing is drawn by hand. Crop `--bbox 66,13.5,91,32 --focus India`, 400 × 240, names at 20 units. India's official boundary check passed, and the tool placed all four pins in India.
- Rivers: Ganga, Narmada, Godavari (drawn without their names, because Sir does not name them).
- Pins, coloured by the point they belong to:

| Pin | Placed at | Lat, long | Why there (NCERT) | Colour |
|---|---|---|---|---|
| Shungas, Kanvas | Pataliputra (Patna) | 25.61 N, 85.14 E | "the immediate successors of the Mauryas" (Theme 3); Pataliputra was the Mauryan capital (Theme 2) | purple, as the kings box |
| Shakas | Girnar, Junagadh | 21.52 N, 70.47 E | the rock inscription of the Shaka ruler Rudradaman on the Sudarshana lake, Gujarat (Themes 2 and 3) | purple |
| Mandasor | Mandsaur | 24.07 N, 75.07 E | "Mandasor (Madhya Pradesh)" (Theme 3) | teal |
| Satavahanas | Paithan (Pratishthana) | 19.48 N, 75.38 E | "parts of western India and the Deccan" (Theme 3); Paithan was their capital | orange, as the queens |

- **Source of the coordinates:** the towns' gazetteer figures (GeoNames / Wikipedia infobox), entered from memory and not fetched in this run. Cross-checks: the tool's printout (all four in India) and the drawn map itself, where Patna falls on the Ganga and Paithan on the Godavari.
- **Limits to know:** borders are present-day; a dynasty is one pin at one place tied to it, not the extent of its realm; the four names are from different centuries. That Pataliputra was the seat of the Shungas and Kanvas, and Paithan of the Satavahanas, is standard history but is not a sentence of NCERT Theme 3: a content reviewer may want to confirm it.

**In the lesson (s05, section "The turn: (V)").** The map is the section's pinned figure; point (V) is written under it.
- On the right answer, in the praise: the three rivers appear on "is subcontinent me" (ok:1.6); then each pin and its name appear as Sir says it (Shungas and Kanvas 2.17, Shakas 2.4, Mandasor 2.57, Satavahanas 2.76); all four pins pulse on "sab door door" (2.93).
- **Replaced:** the `draw` of `reach` with its caption "Influence: not all-pervasive". `reach` is removed from `figures` and from `fig_board.py`; `fig_reach.svg` is deleted.
- **One sentence changed** (s05, right answer, sentence 3 of 4): "Drawing dekho, influence kahin pahuncha, par regional diversity aur difficult communication ne use roka." is now "Map dekho, east me Shungas aur Kanvas, west me Shakas, Madhya Pradesh me Mandasor, aur Deccan me Satavahanas, sab door door." (en: "Look at the map: the Shungas and Kanvas in the east, the Shakas in the west, Mandasor in Madhya Pradesh, and the Satavahanas in the Deccan, all far apart.") It is 6 words longer, about 2 to 3 s; the main path stays inside the 8-mark range.
- **Voice: 1 clip changed, `s05_ok`** (of 44). It plays as subtitles until it is voiced again: `python3 pipeline/steps/step06_voice/voice.py c12-hist-kinship-caste-class-01` records only that clip. Voice was not run here.

**One thing a reviewer should look at.** The player shows a section's figure from the section's first moment when the section before it also had a figure, whatever the figure's `at`. So the bare outline (no rivers, no names) is on screen while Sir asks how point (V) begins, about 11 s and the ask, before he speaks of it. It gives nothing away. It was tried with the point above the map instead: the map then jumped down when the point was written, so the pinned order was kept. At 390 × 844 the whole of point (V) shows under the map. At 360 × 640 and 1280 × 720, while the answer card is open, the pinned map leaves room for only the last line or two of the point, and the line above them is half under the figure's edge (`test/360x640-wrong/48_3-0-s05-ok.png`, `test/1280x720/30_3-0-s05-ok.png`); the point is read as it is written, then slides up. The tests count nothing hidden, but a screen reviewer should judge it.

**Checks (all after the last change).**
- validate: PASS, 0 errors, 0 warnings, about 9.4 min of speech, 44 voice clips.
- compare: PASS, 0 errors, 6 warnings: the same library budgets as before (pick, catch, the two devices, the sort device, one praise opener). None comes from the map.
- build: OK, 44 clips, 43 with audio.
- test.js: 390 × 844 PASS (9 asks), 360 × 640 wrong-first PASS (18 asks), 1280 × 720 PASS: 0 errors, 0 overflow, 0 hidden, 0 size changes each. Looked at 390 sheet 2 and the s05 screens at all three sizes: every name readable, nothing overlapping, pins in place. "Shungas, Kanvas" sits across the line of the Ganga, with a white edge; it reads clearly.
- export_script.py: `script.md` rewritten.

Not re-reviewed by the examiner or the content and screen reviewers: the verdict above is from before the map.

## Map check
Fresh checker (not the writer). Read the Maps section of `figure-guide.md`, the map demo, `fig_board.py`, `lesson.json` (s05), `question.json` and the screens.

- **The outline is the tool's own.** Reran `map.py` with the arguments in `fig_board.py` (`--bbox 66,13.5,91,32 --focus India --pins … --labels --rivers Ganga,Narmada,Godavari --max-height 240 --text 20 --pick none`). The output is identical, character for character, to `fig_map.svg` and to `figures.map` in `lesson.json`: no hand-drawn border, no edited path. The tool's India boundary check passed (official boundary, 13 places inside, 8 outside).
- **Pins, worked out again by me.** Patna (Pataliputra) 25.6 N, 85.1 E; Junagadh (Girnar) 21.5 N, 70.5 E; Mandsaur 24.1 N, 75.1 E; Paithan 19.5 N, 75.4 E. All four agree with the pins to within 0.02 degrees, and the tool places all four in India. On the drawing, Patna sits on the Ganga, Paithan on the upper Godavari, Mandasor north of the Narmada in western Madhya Pradesh, and the Shakas pin in the Saurashtra peninsula. No country is shaded apart from India as the focus.
- **Names.** Shungas, Kanvas, Shakas, Mandasor, Satavahanas: as NCERT Theme 3 spells them (Mandasor, not Mandsaur). The three rivers are drawn without names, and Sir does not name them.
- **Timing.** The bare outline is on screen from the start of the section (about 11 s before the ask); it carries no rivers, pins or names, so it gives nothing away. The rivers appear on "is subcontinent me"; each pin and then its name appear as Sir says it; all four pulse on "sab door door". Seen in `test/360x640-wrong/47` (rivers only, "Shungas and Kanvas in the east" just starting) and `48` (all four). Point (V) is written only after the answer.
- **Asks.** There is no tap-on-map ask (`--pick none`, no `data-pick` in the figure). The s05 ask is an mcq with 3 options; "The first view is also not correct" is the right one and matches the head of point (V).
- **Screens.** The three test runs (12:41 to 12:47) are newer than `index.html` (12:39), so they were not rerun. Each report: finished, 0 errors, 0 overflow, 0 hidden, 0 size changes, 0 figures cut. Looked at the s05 screens at all three sizes. At 360 × 640 the map fills the width and every name is readable; pins and names do not collide. "Shungas, Kanvas" lies across the Ganga and the Nepal border and "Shakas" touches the Kutch coast, both with a white edge, both clear.
- **Copy and marks.** All 17 `model_answer` lines are on the board word for word (script check). Marks are unchanged: 1 + 12 × ½ + 1 = 8.
- **Length.** `validate.py` rerun: PASS, 0 errors, 0 warnings, about 9.4 min of speech, inside the 10 min of an 8-mark lesson.

Notes, not fixes:
- At 360 × 640 and 1280 × 720, while the answer card is open, only the last line of point (V) shows under the pinned map and the line above it is half under the map's edge (`360x640-wrong/48`, `1280x720/30`). This is the pinned-figure behaviour of the shared player, not a fault of the map; at 390 × 844 the whole point shows.
- Clip `s05_ok` has new words and is not voiced yet (build: 43 of 44 with audio). Record it before the video.
- Pataliputra as the seat of the Shungas and Kanvas, and Paithan of the Satavahanas, is standard history but not a sentence of NCERT Theme 3. Sir only says "east" and "Deccan", which NCERT supports.

No fixes.

Map verdict: PASS
