
## Changes made (round 1)

Fixes from review/round-1-examiner.md (E), round-1-content.md (C) and round-1-screen.md (S).

1. **E1 = C1 = S1, s05 point 1 split (guide §2 Q3, §3).** The `point` now holds "1." / "Economic collapse:" and only the first sentence ("The large state-controlled industries … ‘the largest garage sale in history’."), no mark. A `write` + `wrap` line at `at: 2.15` (mid "Phir tumhari line: ruble sharply gira…") carries "The value of the ruble fell sharply, and Russia’s real GDP in 1999 was below what it was in 1989." with `mark: "1"`. Joined, the two equal the bank's text (checked in Python). Marks still 1 + 1 = 2; validate.py counts it with 0 errors.
2. **C2, hook and intro.** Hook text: "You know what Shock Therapy was. This question does not ask that. Your answer’s first word decides both marks." ("Your answer’s first word" in place of the suggested "Its first word", which could be read as the question's first word, "Can".) Intro: "Is answer ka pehla word hi decide karta hai ki marks milenge ya nahi." / "Wo word kya hoga, aaj tum khud decide karoge." s01 sentence 3 now "Jo bas likhta hai ki Shock Therapy kya thi, uske marks yahin kat jaate hain." (`dev`, `en` match). plan.md §6 updated.
3. **C3, `compare-answers` overlap with -03.** Kept ask A as `two`; the reason is now written in plan.md §6: the guide names `two` for this question; this ask judges two opposite verdicts, while -03's `mcq` judges which point scores. compare.py still gives the two variety warnings about the shared device label, and they are accepted on that ground. If the orchestrator wants a single lesson to carry the device, the fallback is `mcq` + `bet` on the verdict.
4. **C4, s04 sentence 2.** Now "Par koi bhi do sach facts likh do, to dono marks nahi milte." (`dev` and `en` as given).
5. **C5, s02 timing.** The `students` block moved to `at: 0.1`, and "Dono copies dhyaan se padho." was added before the question. At 390×844 and 360×640 both copies are complete before the ask card opens (390 `10_0-1-ask.png`).
6. **C6, praise opener.** "Sahi jodi chuni!" was replaced by an opener entry of its own. I used "Bahut khoob!" in place of the suggested "Wah!", because after the change compare.py warned that "Wah!" is already in -03 (2 of 3 lessons in the chapter). "Bahut khoob!" is not used in this chapter. The two reason sentences are kept.
7. **S2, s06 timing.** Point 2 moved from `at: 0.6` to `at: 1.0`, so it is written while Sir reads the body (sentence 2). The block was not split (guide keeps point 2 whole).
8. **S3, blank board in s01.** Added a red `write` at `at: 2.1`, under the question card, during the "uske marks yahin kat jaate hain" sentence: "Only defined Shock Therapy: 0 of 2". The suggested "Wrote only what Shock Therapy was: 0 of 2" failed the 1280×720 width test, so I shortened it and made the line `wrap: true` (without wrap, test.js reported it too wide at 1280×720 although it showed whole). It is a red line, not part of the copy (guide §3).
9. **S shared-player note** ("Earlier boards" pill over the first line): this belongs to the player, so the lesson is unchanged. It is for KNOWN-ISSUES.md.

Checks after the changes: validate.py PASS (0 errors, 0 warnings, 16 voice clips, about 3.6 min of speech across all branches). compare.py PASS (0 errors; 2 warnings, both the accepted `compare-answers` overlap with -03). build.py done (16 clips, no audio yet). test.js 390×844 PASS (26 screens), 360×640 --wrong PASS (32 screens), 1280×720 PASS (22 screens): no overflow, hidden items or errors. I looked at every 390×844 sheet. export_script.py rewrote script.md.

## Round 1
- Examiner: FIX: every mark-earning line present word for word, marks 1 + 1 = 2; point 1 (222 characters) not split as guide §2 Q3 sets (review/round-1-examiner.md)
- Content: FIX: answer correct; point 1 split (blocking), hook/intro repeated -03's frame, compare-answers overlap not justified, s04 wording, s02 timing, praise opener (review/round-1-content.md)
- Screens: FIX: s05 board ran ahead of Sir (whole point 1 and its mark at once), s06 point 2 early, s01 blank under the card (review/round-1-screen.md)
Fixes for the writer:
1. s05: split point 1; first sentence in the `point` (no mark), ruble/GDP sentence as `write` + `wrap` with mark 1 at say[2].
2. Hook and intro: drop -03's "true facts, still no marks" frame; s01 say[2] reworded.
3. plan.md §6: justify keeping `two` / `compare-answers` against -03, or switch to `mcq` + bet.
4. s04 say[1]: "Par koi bhi do sach facts likh do, to dono marks nahi milte."
5. s02: students at 0.1; add "Dono copies dhyaan se padho." before the ask.
6. s04 right answer: praise opener as its own entry.
7. s06: point 2 to `at: 1.0`.
8. s01: one red line under the question card at about 2.1.
Verdict: FIX

## Round 2
- Final review: PASS: all 8 round-1 fixes landed (C3 kept `two` with a written reason; C6 used "Bahut khoob!" because "Wah!" is in -03); validate 0 errors 0 warnings, compare 0 errors 2 accepted variety warnings; 3 test runs fresh and clean, all 8 sheets looked at; copy == teachers' model answer word for word, marks 1 + 1 = 2, 1999/1989 correct (review/round-2-final.md)
Fixes for the writer: none.
Verdict: PASS

## Visual rework

Rule: `pipeline/rules/visual-first.md`. The teachers' copy (verdict, two points), its words and its marks (1 + 1) are unchanged; the part structure (three sections, six scenes) is kept. Figures come from `fig_shock.py` in this folder (`python3 fig_shock.py --write` puts them into `lesson.json`); each was rendered with `render_svg.js` and checked.

- **Opening, a picture of the situation (`style.opening`: `real-scene-first`).** s01 now pins the figure `switch`, drawn part by part as Sir tells the story in three short sentences: Socialist system (state industries, then the welfare roof over a family), the gold Shock Therapy bolt "all at once", then Capitalist system (private ownership, free trade). Sir no longer reads the question; he underlines "after the disintegration of Soviet Union" on "Soviet Union toota", highlights "Can Shock Therapy be called the best way" and underlines "Explain." as he says them. The red "0 of 2" line was dropped (the picture fills the board). The other two lessons of the chapter still open on the question card.
- **Visual anchors.** s02: when Kabir is chosen, the plan side of the picture (private ownership, free trade) pulses on "Meera ne picture ka plan likha". s03: figure `verdict` (Shock Therapy → "Ruin to the economies" / "Disaster upon the people"), each box drawn as its half of the verdict line is written; both pulse in s04 on "do reasons", and again one by one in the praise. s05–s06: figure `result`, "Economy | People": the factory with a "Sold cheap" tag, the ruble coin with a falling arrow, the real GDP bars 1989 / 1999 (shape only, 1999 at 0.6 of 1989, no numbers), then the family, the broken welfare roof ("Welfare destroyed", "Subsidies withdrawn") and "Pushed into poverty".
- **New quick interactions (2 → 4 asks, the most for 2 marks).** s05 `tiles` (estimate-first): "Russia’s real GDP in 1999, against 1989?" Above / Below ✓ / Same, before the mark-1 line is written; it replaces Sir's "years swap mat karna" warning with the student's own guess, and the GDP bars draw on the answer. s06 `lightning` (quick-recall, 20 s): four true/false cards on the judging ideas (slow change; Yes or No first; plan is not proof; one sale is not two reasons). The two mark decisions are unchanged: `two` (Meera / Kabir, the verdict) and `mcq` (which pair earns both marks). Kinds in order: two, mcq, tiles, lightning; no slider.
- **Talk cut to make room:** s01 66 → 56 words, s02 prompt shortened, s03's "Is line par mark nahi hai" dropped, s05 dictation shortened, "Khud try karo" folded into the challenge sentence, shorter praise in s04 and s06. Praise opener of the new tiles ask: "Sahi andaaza!" ("Bilkul!" is in -03).
- **Main path:** about 160 s before (369 words), about 160 s after (368 words); limit 165 s for 2 marks.

Checks: validate.py PASS (0 errors, 0 warnings); compare.py PASS (0 errors, 0 warnings: -03 no longer uses `compare-answers`; for a while it also tried `lightning`, then moved to `examine`, so this lesson keeps `lightning` as its own); build.py done (21 clips, no audio yet: the voice must be recorded again); test.js 390×844 PASS (26 screens), 360×640 --wrong PASS (37 screens), 1280×720 PASS (25 screens). All 390×844 sheets looked at. script.md exported again.

## Changes made (visual review)

Review: `review/round-v1-visual.md` (Visual verdict: FIX, 6 fixes). The teachers' copy (verdict line, points 1 and 2), its words and its marks (1 + 1 = 2) are unchanged.

1. **s03, no dictation.** say[1] is now "Likho: pehle No, phir kyun: economies ki ruin aur logon par disaster." (en/dev to match). Board re-timed on the new words: `st` 1.05, first `write` 1.15, `eco` 1.55, indented `write` 1.75, `ppl` 1.85.
2. **s01, first act sooner.** say[2] ("Question definition nahi maangta…") dropped. The `ask` highlight (1.7) and `cmd` underline (1.9) moved onto say[1] ("…isi ko Shock Therapy kehte hain"); the bolt `pulse` at 1.9 removed.
3. **s04, no cue before the ask.** The `pulse` of `eco` + `ppl` at 0.75 removed; the praise still pulses `eco` (ok:1.3) and `ppl` (ok:1.8).
4. **s06, analogy and picture.** say[2] is now "Ek jhatke me neeche koodna, ya stairs se utarna: a gradual change would have been better." ("stairs" instead of the review's "seedhi": validate.py flags "seedhi" as a Hindi word for "straight", and "stairs" is the everyday word). New figure `gradual` (fig_shock.py, H 140): a gold drop from a ledge, "All at once" (t7), beside a green staircase, "Step by step" (t3), a small person on each. Shown with `{"type":"draw","fig":"gradual","at":2.1}` after point 2. A `draw` sits outside the pinned figure box, where the player's figure classes do not reach, so its styles are written inline (`inline()` in fig_shock.py, the same helper as accountancy -03); checked in the 360×640 test screens.
5. **One character, Ivan's family.** s01 say[0]: "…Russia me factories state ki thin, aur Ivan jaisi families ko state ka welfare milta tha." s06 say[0]: "Ab doosra reason logon ka, Ivan ki family ka: number two, heading Social hardship." Spoken only, not on the copy.
6. **Figure `result` shorter (H 240 → 200)** so it draws wider on a small phone: GDP base 206 → 172 (bars 40 and 24 high, 1999 still at 0.6 of 1989, no number), year labels y 192, "Real GDP" y 124 (not 120: at 120 it would touch "Sold cheap", now moved to y 104 with "Ruble"), welfare labels y 124 / 146, poverty arrow 152–174, its label y 192, divider to 192. Optional fix done too: "all at once" in `switch` raised from `lb sm` to `lb`. All four figures re-rendered with render_svg.js and looked at.

Main path: about 352 words, about 153 s (was about 160 s; limit 165 s). The review's notes that review.md's "other two lessons still open on the question card" line is out of date: left as history.

Checks: validate.py PASS (0 errors, 0 warnings, 21 clips); compare.py PASS (0 errors, 0 warnings); build.py done (21 clips, no audio yet); test.js 390×844 PASS (25 screens), 360×640 --wrong PASS (37 screens), 1280×720 PASS (26 screens); script.md exported again. Voice must be recorded again for s01, s03, s06 (no audio has been recorded yet for this lesson).

## Visual rework check

Checker: fresh (did not write or fix the lesson). Rule: `pipeline/rules/visual-first.md`.

- **Fixes from review/round-v1-visual.md, all landed in lesson.json:**
  1. s03 say[1] is the short "Likho: pehle No, phir kyun: ..." line; the 24-word verdict is no longer read aloud.
  2. s01 "Question definition nahi maangta..." line is gone; the `ask` highlight and `cmd` underline show on "...isi ko Shock Therapy kehte hain" (sheet 390x844, frame 05).
  3. s04 has no pulse of `eco` + `ppl` before the ask. Only the praise pulses remain (ok:1.3, ok:1.8).
  4. s06 has the jump-or-stairs analogy and the new `gradual` figure ("All at once" gold drop, "Step by step" green stairs). It shows after point 2 at both phone sizes.
  5. Ivan's family is spoken in s01 say[0] and s06 say[0], and does not appear on the copy.
  6. `result` figure is shorter and draws wider. At 360x640 the labels "Sold cheap", "Ruble", "Real GDP", "1989", "1999" and "Pushed into poverty" are legible. The 1999 bar is still lower than 1989, with no number written.
- **validate.py:** PASS, 0 errors, 0 warnings. Pattern: T A:two T A:mcq A:tiles A:lightning, 21 clips, about 3.9 min over all branches.
- **Tests:** the test sheets (18:40 to 18:42) are newer than index.html (18:38), so I did not rerun them.
  - 390x844 report: no errors, overflow, hidden items or size changes. All 4 asks were found.
  - 360x640-wrong report: the same. Each ask's wrong answer and then its right answer were found.
- **Sheets I looked at:** 390x844 sheets 0 and 1, and 360x640-wrong sheets 2 and 3. Nothing is cut off or overlapping. The pinned figure, the copy and the ask cards fit. The end card is clean.
- **Opening:** the socialist-to-capitalist `switch` picture builds before the question card appears. Sir tells the story and does not read the question.
- **Student activity:** 4 asks of 4 different kinds (two, mcq, tiles, lightning). The tiles answer draws the GDP bars.
- **Copy and marks:** every sentence of the teachers' model answer is on the board word for word, including the quote marks around 'the largest garage sale in history'. Marks are 1 + 1 = 2, unchanged.
- **Answer not given away:** no cue appears before any ask.
- **Voice:** clips for s01, s03 and s06 still need to be recorded, as noted in the changes. This is a pipeline step, not a lesson fix.

Verdict: PASS

## Map added

- **The map.** Figure `region` (`fig_region.svg`, 400 × 200, made by `fig_region()` in `fig_shock.py`, which calls `pipeline/tools/map.py`; nothing drawn by hand): the Soviet Union from the Baltic coast to the Bering Sea. Parts: `c_soviet_union` + `lab_c_soviet_union` (the union as one crimson block, named "Soviet Union"), then the fifteen republics in five colours: `c_russia` (blue), `c_central_asia` (orange: Kazakhstan, Uzbekistan, Turkmenistan, Kyrgyzstan, Tajikistan), `c_baltic` (teal: Estonia, Latvia, Lithuania), `c_west` (gold: Ukraine, Belarus, Moldova), `c_caucasus` (purple: Georgia, Armenia, Azerbaijan), and `lab_c_russia`. Only two names are ever shown, "Soviet Union" and "Russia" (the ones Sir says); the group names exist in the file but are never shown. Names at 20 units (`--text 20`).
- **Source of coordinates.** No pins, so no latitude or longitude was typed in: only whole countries are shaded, from the tool's boundary data (Natural Earth 1:10 million, India point-of-view file, `data/maps/`). The box is `--bbox 17,34,180,79` (west, south, east, north). The tool's printout was read: India boundary check passed, the union is the 15 countries listed above (asserted as 15 in the script), "all checks passed". Test pins (not in the figure) fell where expected: Moscow in Russia, Tallinn in Estonia, Dushanbe in Tajikistan, Simferopol in Ukraine (so Crimea is drawn with Ukraine in this data). Present-day borders stand in for the republics' borders. The map was not compared against the NCERT map page; the lesson leans on no single border, only on "one union, then fifteen countries, Russia the biggest". The far tip of Chukotka (east of 180°) is cropped.
- **Where it appears.** A new opening section, "Where, and when", with one scene `s00` "Fifteen republics" (about 8 s, no ask). Sir: "December unnees sau ikyaanve me Soviet Union toota: pandrah republics, pandrah alag desh." then "Inme sabse bada, Russia." On "Soviet Union" the crimson block and its name appear; on "toota: pandrah republics" a `swap` replaces it with the five coloured groups; the status line "December 1991: 15 republics, 15 countries" is written; on "Russia" its name appears and the blue block pulses. This is the place the question's "after the disintegration of Soviet Union" and the copy's "Russia's real GDP" and "the people of the region" refer to.
- **What it replaced.** The text-only first clause of s01 ("December unnees sau ikyaanve me Soviet Union toota;"), which was spoken over an empty board before the `switch` picture began. s01 now starts "Russia me factories state ki thin, aur Ivan jaisi families ko state ka welfare milta tha." and its board was re-timed: `left` 0.2, `wel` 0.7, the underline of "after the disintegration of Soviet Union" at 1.03 (on "Phir"); the rest as before. Why a section of its own: a section holds one pinned figure, and `switch` is needed through s01 and s02. No ask was added or changed (still two, mcq, tiles, lightning: four, the most for 2 marks), so there is no tap-on-the-map ask. The teachers' copy, its words and its marks (1 + 1) are untouched; the other four figures are byte-for-byte the same.
- **Length.** Main path 353 → 362 words, about 153 → 157 s by the validator's measure (limit 165 s for 2 marks). Sections 3 → 4, scenes 6 → 7.
- **Voice clips changed: 2.** `s00` is new and `s01` has new words; both must be recorded (the page plays them as subtitles until then). The other 20 clips are unchanged. voice.py was not run.
- **Checks.** validate.py PASS (0 errors, 0 warnings, pattern T T A:two T A:mcq A:tiles A:lightning, 22 clips); compare.py PASS (0 errors, 0 warnings); build.py done (22 clips, 20 with audio); test.js 390×844 PASS (27 screens), 360×640 --wrong PASS (38 screens), 1280×720 PASS (27 screens), each with 0 errors, overflow, hidden items or size changes. Looked at: the map PNG (all parts, and its first and last stage), the 390×844 contact sheet (frames 00 to 03: outline, the Soviet Union block, the coloured republics with "Russia" pulsing and the status line; frames 04 and 05: s01 with its new timing), the Soviet Union frame and the s01 frame at 360×640, and the Soviet Union frame at 1280×720 (the coloured-republics stage was not caught by the test at those two sizes). script.md exported again.

## Map check

Checker: fresh (did not write the lesson or the map). Rules read: figure-guide.md "Maps", visual-first.md, schema.md, the subject guide, the map demo.

- **Drawn by the tool, unchanged.** I ran map.py again with the generator's arguments (`--bbox 17,34,180,79`, the six `--countries` groups, `--shade --labels --pick none --max-height 240 --text 20`). Its output is the same, character for character (110,216), as `figures.region` in lesson.json and as `fig_region.svg`. So no path was edited and nothing is hand-drawn. The tool's India boundary check passed (13 places inside, 8 outside) and it printed "all checks passed".
- **The right countries.** The union is exactly the fifteen republics: Russia; Kazakhstan, Uzbekistan, Turkmenistan, Kyrgyzstan, Tajikistan; Estonia, Latvia, Lithuania; Ukraine, Belarus, Moldova; Georgia, Armenia, Azerbaijan. No country is missing, repeated or extra. The figure has no pins, so I placed 20 test pins of my own (not in the lesson) from latitudes and longitudes I worked out. Each fell where it should:
  - the 15 capitals, each in its own republic (Moscow 55.75 N 37.62 E in Russia, Vilnius in Lithuania, Riga in Latvia, Tallinn in Estonia, Minsk in Belarus, Kyiv in Ukraine, Chisinau in Moldova, Tbilisi in Georgia, Yerevan in Armenia, Baku in Azerbaijan, Astana in Kazakhstan, Tashkent in Uzbekistan, Bishkek in Kyrgyzstan, Dushanbe in Tajikistan, Ashgabat in Turkmenistan);
  - Kaliningrad and Vladivostok in Russia;
  - Warsaw (Poland), Helsinki (Finland) and Ulaanbaatar (Mongolia) outside the union, unshaded.
- **Names.** Only "Soviet Union" and "Russia" are ever shown, spelled as NCERT spells them. The status line "December 1991: 15 republics, 15 countries" is correct. The group names (Central Asia, Baltic, West, Caucasus) are in the file but no board item shows them.
- **Timing.** The map outline is on the board from the start of s00. The crimson block and "Soviet Union" appear as Sir says "Soviet Union" (0.38, 0.46). The swap to the coloured republics comes on "toota: pandrah republics" (0.68). "Russia" and its pulse come on "Russia" (1.5, 1.62). Nothing appears before Sir names it.
- **Asks.** There is no tap-on-the-map ask and the figure has no `data-pick`. s00 has no ask, and the map does not show any later answer (verdict, GDP, the two headings). The four asks are unchanged: two, mcq, tiles, lightning.
- **Screens.** The three test runs (12:28 to 12:30) are newer than index.html (12:25), so I did not rerun them. All three reports show 0 errors, overflow, hidden items, size changes or cut figures.
  - 390×844 (sheet 0, frames 00 to 03, and frame 03 full size): outline, crimson Soviet Union with its name, then the five colours with "Russia" pulsing and the status line under the map. Nothing is cut off or overlapping.
  - 360×640 (sheet 0, and frame 02 full size): the map fills the width and "Soviet Union" is readable inside the block. The coloured-republics stage was not caught at this size (the test's next frame is already s01), so I judged it from the 390 frame and a 360-wide render of the figure.
  - 1280×720 (sheet 0): the same three stages, clean.
  - The Baltic and Caucasus patches are very small on a phone. That is acceptable here, because they carry no name and no ask.
- **Copy and marks.** question.json was last changed on 16 Dec and is untouched. The board's verdict line, point 1 (in its two pieces) and point 2 join to the teachers' model answer word for word; marks are 1 + 1 = 2.
- **Length.** validate.py: PASS, 0 errors, 0 warnings, 22 clips, about 3.9 min over all branches. Main path by the validator's formula: 362 words, about 157 s; the limit for 2 marks is 165 s.
- **Notes, not fixes.** Present-day borders stand in for the republics' borders (Crimea is with Ukraine in this data), and the far tip of Chukotka east of 180° is cropped; the lesson leans on neither. Voice for s00 and s01 is still to be recorded (a pipeline step).

Fixes: none.

Map verdict: PASS
