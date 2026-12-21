## Changes made (round 1)

Writer: lesson-writer. Sources: review/round-1-examiner.md (E), round-1-content.md (C), round-1-screen.md (S). Where two fixes disagreed, the examiner and the teachers' model answer won.

**Examiner**
- E1 (s06, the (iii) line missing). Done. Added the wrapped blue line "Profit ₹ 2,40,000 is more than the full interest of ₹ 1,50,000, so full interest is allowed." at 1.3, after the `p3` underline. The wording is the model answer's. This also covers C3 and S1.
- E2 (s08, the trap clause missing). Done. The wrapped line now reads "Interest on capital comes only out of profits: none in a loss year, even if the deed provides for it." It is still written at `ok:1.2`.
- E3 (s03, "appropriation" only spoken). Done. The line is split into two wrapped blue lines: "Total due ₹ 1,50,000, but the profit is only ₹ 90,000." at 1.4, and "Interest on capital is an appropriation, so it cannot exceed the profit." at 2.4.

**Content**
- C1 (s05, Sir took both decisions of part (ii) himself). Done.
  - say[0] is now "Ab part (ii): yahan Babita ka share in profit poocha hai."
  - say[1] is now the order of appropriation: interest on capital first, and only the profit left after it is shared 2 : 1. All three languages are written as the reviewer gave them.
  - The `q2` highlight moved to 0.6.
  - say[2], the tiles, the nudges, the hint, L9 and L10 are unchanged.
  - Sir no longer says "baaki saath hazaar" or "interest nahi", so ₹ 60,000 is still a live wrong tile and the device `compute` is honest.
- C2 (s08, the right option echoed Sir). Done. say[0] is now "Ab last part: maan lo is saal firm ko tees hazaar ka loss hua." (hi, dev and en as given). The `p4` underline moved to 0.8. The options are unchanged.
- C3 (s06 line). Done under E1, with the examiner's and the model answer's wording (the reviewer's 93-character text is the same sentence).
- C4 (s03, write the trap in red). **Not applied: it conflicts with E3.** E3 specifies `"color": "blue"` for both s03 lines. The examiner's section 3 also weighed guide §3's red-pen rule against the guide's own Q5 template, which keeps these lines blue, and ruled "Not a fix". Under the tie-break rule (the examiner wins), both lines stay blue. If the orchestrator prefers red, set `"color": "red"` on the second s03 line, "Interest on capital is an appropriation, so it cannot exceed the profit."; that is the only change needed.

**Screen**
- S1 (s06 board unchanged for three sentences). Done under E1. I used the model answer's "full interest", not the reviewer's "interest due". I did not add the optional "Abha ₹ 50,000, Babita ₹ 1,00,000" line, because the model answer has no such line. At 360×640 the wrapped line, the s07 working and the MCQ sheet all fit (screens 33 to 39).
- S2 (the marks chip cut to "4 M"). Done.
  - Every `question` item now has `"label": "CBQ · Teachers' bank"`.
  - The four part cards (s02, s05, s06, s08) also have `"sub": "1 mark"`.
  - The s01 card keeps the default "4 MARKS".
  - The chip now shows whole at all three sizes.
- S3 (₹ split from its amount). Done in the lesson. Every on-screen string now has U+00A0 after `₹` (42 places): the question text and options, the board writes and headings, Rohan's copy lines, the tiles and MCQ options, the hook, the end card and the words. `validate.py` and `checks.py` accept it.
  - The screens show no bare ₹ at a line end. Before, 360 `06`/`07` showed "balances of ₹ / 5,00,000"; now the case card breaks before "₹ 5,00,000".
  - The player-level fix (`MX()`) is written under Needs 4 in plan.md, for the orchestrator to add to `pipeline/KNOWN-ISSUES.md`. A writer does not edit `pipeline/`.
- S4 (optional, write "Babita's interest = ₹ 90,000 − ₹ 30,000 = ₹ 60,000" in s05). **Not applied.**
  - It conflicts with C1, which is blocking: it would put the decision of part (ii) on the board before the tile, namely that all ₹ 90,000 went as interest and the ₹ 60,000 is interest.
  - After C1, Sir's first s05 sentence ("yahan Babita ka share in profit poocha hai") is what the heading and the highlighted card already show, so the screen problem behind S4 is gone.

**Also updated**
- plan.md: §2 has L4a, L11a, the new L17 and the line count; §4 has the s05, s06 and s08 rows; Needs gains items 4 (the ₹ player fix) and 5 (the guide Q5 template), and notes that item 2 is worked around.
- script.md was exported again.

**Checks rerun**
- `validate.py`: PASS (0 errors, 0 warnings, 27 voice clips).
- `compare.py`: PASS (0 errors, 0 warnings).
- `build.py`: OK.
- `test.js`: PASS at 390×844 (35 screens), at 360×640 with wrong answers first (50 screens) and at 1280×720 (38 screens). Every run had 0 errors, 0 overflow, 0 hidden and 0 size changes. I looked at the 390 and 360 contact sheets.
- Main path: about 646 words, about 281 s (limit 200 to 320 s).

## Round 1
- Examiner: FIX: (iii) "full interest is allowed" line missing, (iv) "even if the deed provides for it" missing, "appropriation" only spoken (review/round-1-examiner.md)
- Content: FIX: Sir took both decisions of part (ii) before the tile; s08 right option echoed Sir; s06 line missing; trap line not red (review/round-1-content.md)
- Screens: FIX: s06 board unchanged for three sentences; marks chip cut to "4 M"; ₹ split from its amount at line ends; optional s05 line (review/round-1-screen.md)
Fixes for the writer:
1. s06: add "Profit ₹ 2,40,000 is more than the full interest of ₹ 1,50,000, so full interest is allowed." (wrap, blue, at 1.3).
2. s08: wrapped line "Interest on capital comes only out of profits: none in a loss year, even if the deed provides for it."
3. s03: split into "Total due ₹ 1,50,000, but the profit is only ₹ 90,000." (1.4) and "Interest on capital is an appropriation, so it cannot exceed the profit." (2.4).
4. s05: new say[0] and say[1] (order of appropriation); q2 highlight at 0.6.
5. s08: say[0] "Ab last part: maan lo is saal firm ko tees hazaar ka loss hua."; p4 underline at 0.8.
6. Every `question` item: label "CBQ · Teachers' bank"; part cards sub "1 mark".
7. No-break space after ₹ in every on-screen string.
(C4 red pen and S4 optional s05 line refused by the writer for conflicting with E3 and C1.)
Verdict: FIX

## Round 2
- Final review: PASS: all seven round-1 fixes landed; the two refusals are sound; validate and compare PASS with 0 warnings; 3 fresh test runs clean, all 12 contact sheets checked; copy matches the model answer line for line, 1 + 1 + 1 + 1 = 4, every number recomputed (review/round-2-final.md)
Fixes for the writer: none. Notes for the video check and the orchestrator are in review/round-2-final.md (s08 answer line timing, ask letters vs card letters, guide Q5 template, KNOWN-ISSUES ₹ entry).
Verdict: PASS

## Visual rework
Opening: **what would you do**. The student is the firm's accountant. Sir no longer reads the case aloud. He tells it in three short sentences over a picture that is drawn part by part, and he underlines or highlights the deciding phrases on the card as he names them (ratio, both capitals, 10% p.a., profit ₹ 90,000). Then Abha and Babita each claim the bigger interest, and the student decides whose claim stands. The other two Accountancy lessons open differently: 01 with spot-the-mistake (examine) and 03 with a picture and a pick.

**Pictures added** (`fig_firm.py` draws all five to scale, checks every number with asserts and writes them into lesson.json with `--write`). Colours stay the same throughout: Abha blue, Babita orange, profit green, deed and interest purple, remaining profit gold, red only for the shortfall, the limit and the loss.
- `firm` (opening): the clay toy firm, the two partners with their capitals as bars (₹ 5,00,000 against ₹ 10,00,000), the deed scroll (10% p.a.) and the profit cash box (₹ 90,000). Babita's bar glows after the answer.
- `due` (part i): interest due ₹ 1,50,000 against the profit ₹ 90,000, with the red "short ₹ 60,000" and "the limit" line. Two candidate splits of the ₹ 90,000 (Rohan's 2 : 1 and a 1 : 2 split). After the answer, a cross goes on Rohan's split and a tick on the 1 : 2 split.
- `flow` (part ii): Profit → 1st interest on capital → 2nd the rest shared 2 : 1. After the answer: "all ₹ 90,000" under the interest box, "Left: Nil" under the last box.
- `big` (part iii): profit ₹ 2,40,000, then the full interest ₹ 1,50,000, then the remaining ₹ 90,000. After the answer, the remaining piece is split 2 : 1 (Abha ₹ 60,000, Babita ₹ 30,000).
- `loss` (part iv): the deed still says 10%, the cash box holds no profit, and a loss of ₹ 30,000. The dashed "interest?" arrow to Abha is crossed out, with "Nil", after the answer.

**Interactions** (6 asks, 4 to 6 for 4 marks; no kind twice in a row):
1. s02 mcq, role: "You keep the books: whose claim stands?" (Abha: she takes 2/3 of the profit / Babita: her capital is double). This replaces Sir explaining that interest goes by capital.
2. s05 mcq + bet: "Which split of the ₹ 90,000 is right?" (Rohan's 2 : 1, the upper bar / 1 : 2, the lower bar). This is the mark-earning decision of (i). It replaces the examine on Rohan's copy, because the chapter's previous lesson (01) now opens with an examine, and compare.py allows a special kind in every other lesson only.
3. s06 order (new): put the year-end steps in order (profit → interest on capital → the rest shared 2 : 1). This replaces Sir telling the order of appropriation.
4. s07 tiles: Babita's share in profit (₹ 60,000 / Nil / ₹ 30,000), unchanged as the decision of (ii).
5. s09 mcq: which working gives Babita's share, unchanged as the decision of (iii).
6. s10 lightning, a true/false blitz in the loss year (4 cards). The decision of (iv), "none in a loss year, even if the deed provides for it", is now made by the student card by card.

**Kept:** every teachers' copy line word for word, with its mark (1 + 1 + 1 + 1 = 4), the four parts and their answers (D), (C), (B), (C), the no-break space after ₹, and the round-1 fixes.
**New for parts:** the lesson now has `parts` (i) to (iv), as validate.py now requires. Parts (ii) and (iii) have a carry-over line and Sir's one sentence for when they are played alone.
The word cards "Interest on capital" and "Respectively" no longer name Babita, so they cannot give away the opening answer.
Scene ids are renumbered s01 to s10 (s01 was split into the story and the role; s06, the order scene, is new). No voice has been recorded yet, so no clip is lost.

**Main path:** about 281 s before, about 267 s after (613 words; limit 200 to 320 s). Sir's talk was cut to make room for the new asks.

**Checks:**
- validate PASS (0 errors, 0 warnings).
- compare PASS (0 errors, 0 warnings).
- build OK.
- test.js PASS at 390×844 (37 screens), at 360×640 with wrong answers first (55 screens) and at 1280×720 (39 screens).
- At 360×640 the s08 line was first hidden under the subtitles once the q3 mark scrolled the card. The `big` figure was made shorter (the split is now drawn inline) and s08's sentence was split in two; after that the run was clean.
- The 390 contact sheets were checked.
- script.md was exported again.

## Changes made (visual review)

Applied every numbered fix of `review/round-v1-visual.md`:

1. **s04 is now a predict-and-see pick.** `fig_firm.py` (`due` figure) gained two transparent tap areas: `p90` over the right end of the profit bar (x 180–220, y 70–106, inside part `prof`) and `p150` over the right end of the due bar (x 300–340, y 18–52, inside part `dueB`); regenerated with `--write`. s04 say is now two sentences (the dues against the cash box; "Tum accountant ho: bar par interest kahan tak de sakte ho?"). The ask is `pick` / `predict-then-see`, "Tap where the interest allowed must stop", with the reviewer's p150 nudge (ending "phir socho") and p90 praise, plus a hint. `short`, `limit`, the appropriation write and the `dueA` pulse moved to `ok:` timings (ok:1.1, 1.3, 1.6, 2.5), so the limit is found by the student, not told. Old say[1] and say[2] deleted (their content is now the ok say).
   - Small changes from the review's text: the praise opener had to be its own sentence entry (validate.py: one sentence per entry), so the ok timings were moved by one sentence from what the review gave. The reviewer's "bar par tap karo" is a banned phrase (lesson-rules.md), and validate.py wants the last sentence before an ask to be the question, so the line ends with a question instead. I used "Zabardast!" instead of "Sahi pakda!", because compare.py flagged "Sahi pakda!" as already used in a sibling lesson.
2. **s06: removed the `order` ask and the `slots` item.** say[1] is the reviewer's one telling sentence; box1/box2/box3 now show at 1.15/1.45/1.8 while Sir says it. The lesson still has 6 asks.
3. **s05 right option say shortened** to the reviewer's two sentences, with "Kya baat hai!" kept as its own entry. The ok writes were re-timed to match: cross ok:1.1, tick ok:1.4, ratio ok:1.7, "Abha = …" ok:2.3, Answer ok:2.85.
4. **s02:** deleted "Ab tum is firm ke accountant ho."; the question is now "Tum kiski baat maanoge?" / "Whose claim do you accept?"; the board was moved down by one sentence (pulse abha 0.2, status 0.4, pulse babita/capB 1.2, status 1.4).
5. **s10 lightning card 3** now reads "Abha gets a smaller interest, as in part (i)." (still false).

Teachers' copy lines and marks are unchanged (1 + 1 + 1 + 1 = 4). Asks: mcq, pick, mcq+bet, tiles, mcq, lightning (6, no kind twice in a row). The main path is about 590 words, about 257 s (limit 200–320 s).

Checks: validate.py PASS (0 errors, 0 warnings). compare.py PASS (0 errors, 1 warning: pick is used in 2 of 3 chapter lessons; I kept it because here the tap is the discovery the review asked for). build.py OK (33 clips, no audio yet). test.js PASS at 390×844 (6 asks), 360×640 --wrong (12 taps: the p150 wrong tap and the p90 right tap both found; the targets were checked on screens 16 and 20) and 1280×720. export_script.py refreshed script.md.

Not done here (shared player): the lightning bubble's Hinglish "Nahi, ye galat hai." (`pipeline/player/asks.js:208`) still needs fixing in the shared player or an entry in KNOWN-ISSUES.md.

## Visual rework check

Final checker (did not write or fix the lesson). lesson.json was not edited.

- **Fixes from review/round-v1-visual.md, all landed in lesson.json:**
  1. s04 is a `pick` / `predict-then-see`, "Tap where the interest allowed must stop". It has p150 (nudge ends "phir socho") and p90 (ok), plus a hint. `short`, `limit`, the appropriation write and the `dueA` pulse are all at `ok:` timings, so the limit is found by the student, not told.
  2. s06: the `order` ask and the `slots` item are gone. box1, box2 and box3 show at 1.15, 1.45 and 1.8 under one telling sentence.
  3. s05: the ok say is shortened to the reviewer's two sentences, and the writes are re-timed (ok:1.1 to 2.85).
  4. s02: the redundant opener is deleted. The ask comes right after "Whose claim do you accept?", and the board is shifted.
  5. s10 card 3 reads "Abha gets a smaller interest, as in part (i)." It is still false.
- **validate.py:** PASS, 0 errors, 0 warnings. Pattern: mcq, pick, mcq+bet, tiles, mcq, lightning. That is 6 asks, with no kind twice in a row. About 6.0 min of speech across all branches.
- **Tests:** all three runs (18:47–18:50) are newer than index.html (18:45). Every report shows finished, 0 errors, 0 overflow, 0 hidden and 0 size changes. The asks are 6 at 390×844 and 1280×720, and 12 at 360×640-wrong.
- **Contact sheets:** I looked at the 390×844 sheet0 and the 360×640-wrong sheet1.
  - The opening builds the `firm` picture (partners, capital bars, deed, cash box) as Sir tells the story. Sir does not read the case aloud.
  - At 360×640, the s04 pick works both ways:
    - the wrong tap (p150) gets the nudge;
    - the right tap (p90) then shows the short piece, the limit line and the appropriation line.
  - Nothing is cut off or overlapping.
- **Copy and marks:** the teachers' lines are all present. These include "cannot exceed the profit", "Ratio of interest due = 1 : 2", the "entire ₹ 90,000" line and "full interest is allowed". The answers are (D) ₹ 30,000, (C) Nil, (B) ₹ 30,000 and (C) Nil. Marks are 1 + 1 + 1 + 1 = 4, the same as before.
- **No giveaway:**
  - The limit, short piece, tick and cross appear only after the answer.
  - The pick's choices are positions on the figure, not words that give the answer away.
- **Still open (shared player, not this lesson):** the lightning bubble shows the Hinglish "Nahi, ye galat hai." (`pipeline/player/asks.js:208`). Track it in KNOWN-ISSUES.md. It is not a blocker for this lesson.

Verdict: PASS
