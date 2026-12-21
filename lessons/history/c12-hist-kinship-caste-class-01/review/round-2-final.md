# Final review, round 2: c12-hist-kinship-caste-class-01

Reviewer: fresh final reviewer (did not write or fix the lesson). Read: step09 README, the examiner / content-reviewer / screen-reviewer briefs, `subjects/history/guide.md` §2, §3, §7, `question.json`, `lesson.json`, `script.md`, `review/round-1-*.md`, `review.md`.

## 1. Round-1 fixes: did they land?

| Round-1 fix | Landed? | Evidence in lesson.json |
|---|---|---|
| Examiner 1: end.say[2] "Thus" voiced as दस | Yes | `dev` = "… और थस के साथ अपना स्टैंड दो।" |
| Examiner 2: s04.say[2] "though" voiced as दो | Yes | hi "… claim kiya, par practice me variations the." / dev "… पर प्रैक्टिस में वेरिएशन्स थे।" |
| Content 1: strong-word test given to the student; s06 term ask removed | Yes | new scene s01b, `catch` (device `trap-word`) on `[[tt]]` / `[[exa]]` ✓ / `[[hpl]]`; "exactly" underline at `ans`, "no connection" at `ok:2.35`; s01 no longer underlines either word; s06 is told ("Ye exogamy ke ideal ke against gaya …"), (VII) at 3.4. Asks: catch, sort, mcq, mcq, mcq (5) |
| Content 2: s04 "though" | Yes | same as examiner 2 ("par"; the examiner's wording won, reason given in review.md) |
| Content 3: s06 sentence 3 clarity | Yes | "… same gotra ki thi, yaani shaadi kin group ke andar hui." |
| Content 4: s11 "aath points rule ko toot-te" | Yes | "… aur baaki aath points pehle student ke exactly ko kaat-te hain." |
| Content 5: careful words in the voice | Yes | s10 "Ab last evidence, kabhi kabhi norms ko challenge bhi kiya gaya." (no "khul kar"); s03 card "Kings shown rich" nudge 1 = "Brahmanical rules me wealth kiske paas honi thi, ye socho." |
| Content 6: s01 "behes" → "discuss" | Yes | hi/dev/en all "discuss / डिस्कस / discussing" |
| Content 7: s02 order | Yes | "Aur yahi compare karna …" is now sentence 3; "sample split" written at 4.3 on the split sentence |
| Screen 1: question card header | Yes | `"label": "Competency-based question", "sub": "8 marks"`; "8 MARKS" visible at 360, 390 and 1280. The shared player now also caps the chip (`.qch .chip{max-width:64%}` in blocks.css) |
| Screen 2: s05 "Board par chaar points" | Yes | "Abhi jo chaar points likhe, wo practice ko texts se match karte dikhate the." |
| Screen 3: s03 static board | Yes | sticky `note` "One test for every evidence / Did practice match the rule, or break it?" at 0.55 (not a copy line, so the copy stays the bank's 17 sentences) |
| Screen 4: two-line part headings at 360 | Yes | "Second view: (I)–(IV)", "First view: (V)–(VIII)", "Rule vs practice: (IX)–(XII)"; scenes "The opening", "Two piles", "More matches", "One epic", "Challenged". Every section · scene line is one line at 360 |
| Screen 5: option wraps (nit) | Yes | s05 options have no trailing commas, C = "The second view is fully wrong"; s09 C = "It is only a story; it shows nothing." Each on one line at 360 |

Voice `dev` lines (93) scanned again for English words written as Hindi homophones (दो, दस, सो, टू, नो) and for Latin letters or digits: every remaining दो is Hindi "two"/"give", every नो is "no connection", थस is "Thus". No Latin characters.

## 2. Checks run

- `validate.py`: PASS, 0 errors, 0 warnings, pattern `T A:catch T A:sort T T A:mcq T T T A:mcq T A:mcq`, about 8.9 min of speech, 32 voice clips.
- `compare.py`: PASS, 0 errors, 3 warnings: sort with `predict-then-see`; catch in 2 of 3 History lessons; `trap-word` in 2 of 3. All three are justified in `plan.md` (the guide's opinion row names "`catch` the strong word in the claim", and round-1 content review made it blocking). Not a blocker.
- **Tests were stale and have been rerun.** The 390×844 and 1280×720 sheets (18:29) were older than `index.html` (18:38). The shared player's `blocks.css` also changed at 18:59 ("sort: compact enough for a 360 × 640 phone with the bubble open"). So I rebuilt (`build.py`, 19:03:40) and reran all three tests (sheets 19:06):
  - 390×844: **PASS**, 5 asks, 0 errors / overflow / hidden / size changes, 58 screens.
  - 360×640 wrong-first: **PASS**, 10 taps, 0 errors / overflow / hidden / size changes, 73 screens. The round-1 "card: Brahmana trader" clip is gone: with the new compact sort CSS, both chip rows sit well inside the card with the nudge bubble open (`24_ask-s03` to `27_ask-s03`).
  - 1280×720: **PASS**, 5 asks, 0 errors, 57 screens.
- I looked at every contact sheet: 360 `sheet0`–`sheet6`, 390 `sheet0`–`sheet4`, 1280 `sheet0`–`sheet4` (plus single screens `1280/10_ask-s01b`, `1280/20_ask-s03`, `1280/27_1-1-s04b`). I found:
  - no cut-off text and no overlap;
  - no Devanagari on screen;
  - no screen with more than four points;
  - no answer shown before its ask:
    - s01b: neither "exactly" nor "no connection" is underlined before the tap. Only the three options are dashed, which is normal for a catch.
    - s05: (V) is absent while the card is up.
    - s09: (XI) is absent.
    - s11: the "Thus," lines are absent.
    - s03: the sort cards come before (II), (III), (VIII) and (IX).
  - Each nudge shows next to its wrong option and keeps the answer back.
  - Screens caught in motion, which are not faults: 360 `69_after-s11` and 390 `54_after-s11` (the last closing line still being written), 360 `71_4-0-end` and 390 `56_4-0-end` (the board gliding to the recap).

## 3. The copy marked against the teachers' model answer

The copy as the board shows it at the end, with marks:

| # | Line on the board (scene) | Mark | = bank line? |
|---|---|---|---|
| 1 | The Dharmasutras and Dharmashastras were Sanskrit texts in which Brahmanas laid down norms for society. (s02) | | yes |
| 2 | They claimed that everybody had to obey these norms, but historians compare them with other evidence. (s02) | 1 | yes |
| – | sample split: 1 + 12 × ½ + 1 = 8 marks (s02, small, no mark) | | guide-required label |
| 3 | (I) The second view is not fully correct, because … recognised as authoritative. (s04) | ½ | yes |
| 4 | (II) Most ruling dynasties claimed to follow patriliny, though there were variations in practice. (s04) | ½ | yes |
| 5 | (III) Other textual traditions generally show … partly matches … access to wealth. (s04b) | ½ | yes |
| 6 | (IV) The Manusmriti said … Xuan Zang also observed … outside the city. (s04b) | ½ | yes |
| 7 | (V) The first view is also not correct, as … not all-pervasive … difficult communication. (s05, at ans) | ½ | yes |
| 8 | (VI) Women were expected to adopt the husband's gotra, but many Satavahana queens evidently retained … (s06) | ½ | yes |
| 9 | (VII) Some of these queens belonged to the same gotra, which went against the ideal of exogamy. (s06) | ½ | yes |
| 10 | (VIII) Only Kshatriyas were supposed to be kings, yet the Shungas and Kanvas were Brahmanas, and the Shakas were regarded as mlechchhas. (s07) | ½ | yes |
| 11 | (IX) Trade was meant for Vaishyas, but Charudatta in the Mrichchhakatika is both a Brahmana and a merchant. (s08) | ½ | yes |
| 12 | (X) Some members of the silk weavers' guild at Mandasor took up other occupations … (s08) | ½ | yes |
| 13 | (XI) Draupadi's marriage with the Pandavas suggests that polyandry may have been prevalent … may have seemed undesirable to Brahmanas. (s09, at ans) | ½ | yes |
| 14 | (XII) The Matanga Jataka, in which a chandala questions pride of birth, shows that such norms were also challenged. (s10) | ½ | yes |
| 15 | Thus, both views are one-sided. (s11, at ans, green) | | yes |
| 16 | These texts tell us what their authors wanted society to be, and they did influence people. (s11, ok:1.4) | | yes |
| 17 | However, real life was more varied, so they must be read with other sources. (s11, ok:2.4) | 1 | yes |

Python check (`n + head + text` for points, `text` for writes, compared by string equality with `question.json` `model_answer`): **17 of 17 lines present, word for word, in the bank's order**; the only extra line is the guide-required "sample split". Format against guide §2, §3, §7:
- two openings, (I)–(XII), a closing that starts "Thus,", and the turn in words at (V);
- at most four points under each heading; headings are signposts;
- NCERT spellings, varnas capitalised, texts plain;
- every careful word kept (on the whole, generally, partly, evidently, suggests, may have been, may have seemed);
- no dates, no BC/AD, no "%".

## 4. Numbers recomputed (Python)

- Marks on the board: 1 + 12 × ½ + 1 = **8** = the question's marks.
- Bank answer: **17** sentences, **12** numbered points, 316 words by `split()` (304 without the numerals). This matches "satrah sentences", "baarah points" and "A 300-word answer".
- Points that match (I)–(IV) = **4**; the rest (V)–(XII) = **8**. This matches "chaar points … match", "baaki aath points" and "aath against chaar".
- Sort bins [1, 0, 1, 0]: Brahmana kings → broke, (VIII); Patriliny claimed → matched, (II); Brahmana trader → broke, (IX); Kings shown rich → matched, (III). This gives **2 + 2**, which matches "Do cards ne rule ko match kiya aur do ne toda". s07 and s08 recall the "broke" pile correctly.
- Spoken ordinals: Do = (II), Teen = (III), chaar = (IV), "point five" = (V). They all agree.
- End card: "teen marks … chhe points" agrees with guide §2 (3 marks = six ½-mark points).

## 5. Asks

| Scene | Right option | Wrong options are real mistakes, and wrong | Answer hidden before the ask |
|---|---|---|---|
| s01b catch | exactly | "These texts" (topic, not size), "how people lived" (subject of the claim) | yes |
| s03 sort | 2 matched / 2 broke, as above | misplacements are the target slip; nudges name the rule, not the bin | yes |
| s05 mcq | The first view is also not correct | "therefore correct" (counting matches as proof); "second view is fully wrong" (wrong student, hardens "not fully") | yes |
| s09 mcq | It suggests polyandry may have been prevalent. | "proves … common in early India" (hardening, over-generalising); "only a story" (the second student's error) | yes |
| s11 mcq | Thus, both views are one-sided. | "second view more convincing" (counting piles); "both views are correct" (no stand) | yes |

## 6. Remaining problems

None that block. Notes (not fixes):
- `plan.md` still describes s06 as an `mcq` (A3). This is stale planning text; `lesson.json` is right. Optional tidy-up.
- The compare warnings on catch / `trap-word` budget are justified (see §2).
- Voice is not recorded yet (`status.json`: voice failed, 0 of 31 clips). Next step: `run.py c12-hist-kinship-caste-class-01 --from voice --to test`.

Final verdict: PASS
