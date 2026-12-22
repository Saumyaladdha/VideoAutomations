# Final check: c12-bio-health-disease-01 (2 marks, antibody diagram)

Reviewer did not write the lesson. State judged: `lesson.json` of 21 Dec 2026 17:47, `index.html` of 18:36, screenshots of 18:51 to 18:59 (all newer than the build). Nothing edited except this file.

The Biology teacher's two complaints on the old version are both gone:
- "Correct!" on a wrong guess of the number of chains: there is no guessing ask any more. A wrong tap on P shows the neutral heading "No problem!" (`360x640-wrong/04_after-s02.png`); a wrong marking of the copy shows "No problem!" and "2 lines are marked wrong: find them" (`360x640-wrong/13_after-s04.png`). "Rightly spotted!" and "Exactly!" appear only after the right answer.
- "Lengthy, lacks engagement": 71 s of voice against a limit of 120 s for 2 marks, 2 asks, the first at 17 s, longest talk 29 s.

## A. Every ask

| Scene | Kind | On the board and said before the ask | Verdict | Why |
|---|---|---|---|---|
| s02 | pick: tap P, Q or R on the figure | The question with its four highlighted phrases; the bare Y with pointers P, Q, R (no names, no labels). Sir: "An antibody's job is to bind to an antigen. Where on this Y will the antigen bind?" | pass | Nothing on the screen names the answer; the label "Antigen-binding site" appears only after the right tap. It needs the chapter fact (the antigen binds at the tip of the arm), and it earns the ½ for R. Weak point, not a fail: three spots, and the tip of a Y is a fair blind guess. |
| s04 | examine: mark 3 lines of a student's part (b) | (a) P – Heavy chain; Q – Light chain [1]; the figure with its three labels; Sir has said two small chains are light and two longer chains are heavy. Copy: "R – Antigen-binding site", "Symbol: HL", "Produced by T-lymphocytes" | pass | Line 1 is the step earned in s02. Line 2 needs the rule that the symbol counts the chains (H₂L₂); line 3 needs B against T lymphocytes. Neither is on the board. Both are the marks of (b) and the trap named in the hook. Tick and cross on every line, 48 px. |

Part (a) has no ask: Sir writes it in NCERT's words. That is what ask review 1 asked for (the old tap on "the light chain" was answerable by anyone from the short chain).

Facts checked against `question.json` and NCERT: P – Heavy chain, Q – Light chain, R – Antigen-binding site, H₂L₂ ("two small called light chains and two longer called heavy chains"), B-lymphocytes produce antibodies, T-cells "do not secrete antibodies but help B cells produce them". All right.

Wording: praise 2 + 10 words and 1 + 9 words; nudges 10 to 15 words, each ends "phir socho"; every sentence 15 words or fewer; prompts can be understood without the voice. On screen everything is English, no Devanagari, no draft tags.

Ask review 1, fix by fix: 1 applied (s02 is "tap where it binds", Sir writes (a) himself). 2 applied (examine of part (b) with the HL and T-lymphocytes errors). 3 not needed (no mcq kept). 4 applied (three points with marks). 5 applied (the hook now says part (b) asks three things, which the lesson tests).

## B. Every screen

Looked at both contact sheets of `360x640-wrong`, `1280x720` and `390x844`, and singly at: `360x640-wrong/02_1-0-ask.png`, `12_ask-s04.png`, `17_3-1-s05.png`, `18_3-1-end.png`, `19_end.png`; `1280x720/06_2-0-s03.png`, `08_ask-s04.png`, `13_end.png`.

No screen fault that blocks:
- Nothing covers anything on the figure; the three labels have their own space; colours carry meaning (blue heavy, purple light, green site).
- All tap spots are marked circles; the card says "Tap one of the 3 marked spots on the figure" and "Mark each line: ✓ right or ✗ wrong".
- The end card (`360x640-wrong/19_end.png`, `1280x720/13_end.png`): no line cut at the right edge; the model answer gives (a) and all three points of (b), "Marks: 2 of 2". A student can copy it.
- The question is one tap away (the page icon) when each ask opens.

Small things seen (none misleads a student):
- `360x640-wrong/12_ask-s04.png`: in s04 the figure is drawn small (`"size":"s"`), so its labels are about 9 to 10 px on a 360 px screen. Readable, but the line 1 nudge tells the student to read R's label there. The heading "A student's answer" is half faded under the pinned figure.
- `360x640-wrong/15_after-s04.png`: the praise card reads "The symbol is H two L two" (the subtitle spells the symbol in words; the board writes H₂L₂).
- `360x640-wrong/18_3-1-end.png` and `390x844/17_3-1-end.png` (one passing frame as the end card arrives): the "Earlier boards · 4" tab sits on the R label of the pinned figure. Shared player, not this lesson.
- `360x640-wrong/19_end.png`: the "10 XP in this question" chip is half under the "Lesson complete" card (the board scrolls; at 390 and 1280 it is clear).

## C. The numbers

- `python3 pipeline/steps/step05_validate/validate.py c12-bio-health-disease-01`: PASS, 0 errors, 0 warnings. Pattern T A:pick T A:examine T, 17 clips, voice 71 s of 120 s, 2 asks of 2 allowed, first ask at 17 s, longest talk 29 s, choose-one asks 0.
- `test/360x640-wrong/report.json`, `test/390x844/report.json`, `test/1280x720/report.json`: finished true; errors, overflow, hidden, sizeChanges, figure, figureNotes, tapWarnings, figcut all empty; every tap spot 48 × 48.
- `compare.json`: 0 errors, 1 warning (same opening as c12-bio-molecular-basis-01).

## Fixes (all polish, none needs a new voice clip unless said)

1. Marks inside (b), s05 board and the end card. The lines carry ½, ¼ and ¼. The subject guide's sample splits are in halves, and this is the only lesson in the library with a ¼. I expect a Biology teacher to query a quarter mark. Change: on "The molecule has two heavy and two light chains, so it is represented as H_2L_2." remove `"mark":"¼"`; on "Antibodies are produced by B-lymphocytes." change `"mark":"¼"` to `"mark":"½"` (R ½, symbol and cells together ½; total still 2). Worth doing before the teacher sees it.
2. English subtitles only (`en`; the spoken `hi` stays, so no re-recording): s04 `ok_say`: "The symbol is H₂L₂, and the cells are B-lymphocytes."; s05 second sentence: "The figure has two heavy and two light chains, so H₂L₂."
3. Optional, s04: drop `"size":"s"` from the figure only if the 360x640 test still shows all three lines of the copy above the card; otherwise leave it.
4. Optional, s02 idle hint ("At which end of the Y does the antigen fit?"): "end" rules out Q. A hint that only restates the ask: "Y ka kaunsa part antigen ko pakadta hai?" This one needs its clip recorded again, so do it only when the voice quota allows.

Verdict: PASS

## Re-check after the fixes

A second fresh reviewer, who did not write or review this lesson before. State judged: `lesson.json` of 21 Dec 2026 19:21, `index.html` of 19:22, screenshots and reports of 19:22 to 19:23 (newer than `lesson.json`). Nothing edited except this file; `validate.py` was run as the brief asks. The writer's notes (`review/writer-notes.md`) were checked against the files and the screenshots, not taken on trust.

### What changed since the PASS above, checked

- Marks in (b): no ¼ is left. (a) ✓ 1; (b) "R – Antigen-binding site." ✓ ½; the H₂L₂ line carries no mark; "Antibodies are produced by B-lymphocytes." ✓ ½; total 2, and `validate.py` C8 agrees. Seen on the board (`360x640-wrong/16_3-1-s05.png`) and on the end card (`360x640-wrong/18_end.png`, `1280x720/14_end.png`: ✓ ½, ✓ ½, "Marks: 2 of 2"). Sir says all three points are needed for the full mark, so the ½ beside the cells line reads as "symbol and cells together", which fits the teachers' answer (it puts no mark on the symbol line either).
- English subtitles write H₂L₂: the praise card reads "The symbol is H₂L₂, and the cells are B-lymphocytes." (`360x640-wrong/14_after-s04.png`); s05 "…so H₂L₂." The spoken `hi` is unchanged ("H two L two"): 17 of 17 clips counted as recorded.
- Optional 3 (figure size in s04) not done, with a sound reason (a larger figure would push the third copy line under the card). Optional 4 (the s02 hint) not done: judged again below, and it is not optional.

### A. Every ask, judged fresh

| Scene | Kind | On the board and said before the ask | Verdict | Why |
|---|---|---|---|---|
| s02 | pick: P, Q or R on the figure | The bare Y with pointers P (middle of the stem), Q (on the light chain along the right arm) and R (tip of the left arm); no names. The question card (in Earlier boards) with "P and Q", "region R", "symbolic representation", "cells that produce it" highlighted. Sir: "An antibody's job is to bind to an antigen. Where on this Y will the antigen bind: P, Q or R?" | **fail (the hint)** | The ask itself is sound: it needs the chapter fact that the antigen binds at the tip of the arms (Q also sits near the top of an arm, so "somewhere up the arm" does not settle it), and it earns R's ½. But after 15 s with no tap the player says and shows the hint "At which end of the Y does the antigen fit?". R is the only marked spot at an end of the Y (P is mid-stem, Q on the side of an arm), so a student who waits is handed R. |
| s04 | examine: ✓ or ✗ on 3 lines of a student's (b) | The figure (small) with its labels "Antigen-binding site" at R, "Light chain" at Q, "Heavy chain" at P; (a) written in s03 under "Small chains: light · longer chains: heavy". The copy: "R – Antigen-binding site", "Symbol: HL", "Produced by T-lymphocytes". Sir: "Part (b) has three things: R, the symbol and the cells. A student has written part (b) like this. Be the examiner: which line is right, and which is wrong?" | **fail (the hint)** | The marking itself needs the chapter: H₂L₂ (the symbol shows two heavy and two light chains) and B- not T-lymphocytes, neither of which is on the board; line 1 is the right line that stops a blind "all wrong". But the idle hint "Check the count of chains in the symbol, then the name of the cells." names exactly the two wrong lines out of three and states the rule line 2 tests (the symbol shows the count). A student who waits 15 s marks ✓ ✗ ✗ without knowing either fact. |

Facts rechecked against `question.json` and NCERT (Chapter 7): "two small called light chains and two longer called heavy chains. Hence, an antibody is represented as H₂L₂"; B-lymphocytes produce antibodies; "the T-cells themselves do not secrete antibodies but help B cells produce them". P – Heavy chain, Q – Light chain, R – Antigen-binding site. All right on the board, the cards and the end card. Wording: praise 2 + 10 and 1 + 9 words; nudges 10 to 15 words, each ends "phir socho"; every sentence within 16 words; prompts clear without the voice; English on screen, no Devanagari, no draft tag.

### B. Every screen

Looked at both contact sheets of `360x640-wrong`, `1280x720` and `390x844`, and singly at `360x640-wrong/02_1-0-ask.png`, `07_after-s02.png`, `11_ask-s04.png`, `12_after-s04.png`, `13_ask-s04.png`, `14_after-s04.png`, `16_3-1-s05.png`, `17_3-1-end.png`, `18_end.png`; `1280x720/14_end.png`.

No blocking screen fault:
- Nothing covers anything on the figure; the three tap spots are marked circles and the card says "Tap one of the 3 marked spots on the figure"; the examine has a ✓ and a ✗ button on every line and "Done marking"; a wrong marking shows "No problem!" and "2 lines are marked wrong: find them", never "Correct!".
- End (`360x640-wrong/18_end.png`, `1280x720/14_end.png`): the model answer gives (a) and the three points of (b) with ✓ 1, ✓ ½, ✓ ½ and "Marks: 2 of 2"; nothing cut at the right edge; the "10 XP in this question" chip is now fully above the card at 360x640.

Small things (none misleads a student):
- `360x640-wrong/11_ask-s04.png`: the s04 figure is small, its labels about 9 px; the heading "A student's answer" is half under the pinned figure. ("Produced by T-lymp" in that frame is the line still being written; it is whole in `12_after-s04.png`.)
- `360x640-wrong/16_3-1-s05.png`: as the copy grows, the heading and first line of the student's answer pass under the pinned figure; the two ✗ lines stay in view. The player's pinned figure.
- `360x640-wrong/17_3-1-end.png`: while Sir says the end lines, the "Earlier boards · 4" tab sits on the R label and the end card covers the last copy lines until the end board comes. Shared player, the same in every lesson.

### C. The numbers

- `python3 pipeline/steps/step05_validate/validate.py c12-bio-health-disease-01`: PASS, 0 errors, 0 warnings; pattern T A:pick T A:examine T, voice 71 s of 120 s, 2 asks of 2, first ask at 17 s, longest talk 29 s, choose-one 0, 17 of 17 clips recorded.
- `test/360x640-wrong/report.json` (19:23:23), `test/390x844/report.json` (19:22:46), `test/1280x720/report.json` (19:23:56): finished true; errors, overflow, hidden, sizeChanges, figure, figureNotes, tapWarnings, figcut all empty.
- `compare.json`: 0 errors, 1 warning (the same opening as c12-bio-molecular-basis-01; known).

### Fixes

1. **Required (records clip `s02_hint`).** s02 `ask.hint` in `make_lesson.py` and `lesson.json`: replace the one line with
   hi "NCERT ka antibody figure yaad karo: antigen kis jagah judta hai?",
   dev "एनसीईआरटी का एंटीबॉडी फ़िगर याद करो: एंटीजन किस जगह जुड़ता है?",
   en "Recall NCERT's antibody figure: where does the antigen attach?"
   It names no end, stem or side of the Y.
2. **Required (records clip `s04_hint`).** s04 `ask.hint`: replace the one line with
   hi "Har line ko NCERT ke words se milao: sahi hai ya galat?",
   dev "हर लाइन को एनसीईआरटी के वर्ड्स से मिलाओ: सही है या ग़लत?",
   en "Compare each line with NCERT's words: right or wrong?"
   It names no line.
   Then: `validate.py`, `python3 pipeline/steps/step06_voice/voice.py c12-bio-health-disease-01 --only s02_hint,s04_hint`, the speech check, `build.py`, the three screen tests, `export_script.py`. Nothing else changes.

Verdict: FIX

## Second re-check

A third fresh reviewer, who did not write or review this lesson before. State judged: `make_lesson.py` and `lesson.json` 19:41:30 (21 Dec 2026), clips `s02_hint` and `s04_hint` 19:41:42, `index.html` 19:41:49, screenshots and reports 19:42:20 to 19:43:29 (all newer than `lesson.json` and the build), `script.md` 19:47:16. Nothing edited except this file; `validate.py` was run as the brief asks. The writer's account (`review/writer-notes.md`, 19:50) was checked against the files, the built page, `voice-meta.json`, `video/check/speech.json` and the screenshots.

### The fixes of "Re-check after the fixes"

1. **Required: new s02 hint. Applied.**
   - `lesson.json`: hi "NCERT ka antibody figure yaad karo: antigen kis position par judta hai?", en "Recall NCERT's antibody figure: where does the antigen attach?"
   - The writer changed "kis jagah" to "kis position par" on validate's everyday-English warning. The meaning is the same, so this is fine.
   - Clip: 5.12 s, 12 words. The speech check heard "NCERT ka antibody figure yaad karo antigen kis position par judta hai" (score 1.0).
   - The built page carries the new line, and the old "At which end of the Y…" is gone.
   - **Judged:** it names no end, stem, side or tip. The NCERT figure is not on the screen at s02 (only the bare Y of the question), so "recall" needs the chapter. Not a give-away.
2. **Required: new s04 hint. Applied.**
   - hi "Har line ko NCERT ke words se milao: sahi hai ya galat?", en "Compare each line with NCERT's words: right or wrong?"
   - Clip: 4.32 s, 12 words. The speech check heard "har line ko NCERT ke word se milao sahi hai ya galat" (0.978, the plural s only, no difference flagged).
   - The old "Check the count of chains…" is gone from the built page.
   - **Judged:** it names no line, no rule and no count. Not a give-away.

The hints did not appear in the headless tests (the idle hint plays only after 15 s with no tap, and the tests tap). They were judged from the text and the clips' words.

### A. Every ask, judged fresh

| Scene | Kind | On the board and said before the ask | Verdict | Why |
|---|---|---|---|---|
| s02 | pick: P, Q or R on the figure | **Board:** the bare Y with pointers P (stem), Q (the light chain along the right arm) and R (tip of the left arm); no names, no labels (`02_1-0-ask.png`). The question is one tap away. **Sir:** "An antibody's job is to bind to an antigen. Where on this Y will the antigen bind: P, Q or R?" | pass | It needs the chapter fact that the antigen-binding site is at the tip of each arm (NCERT Figure 7.4); Q also sits high on an arm. The hint is now neutral. The nudges give the reason against the tapped spot (stem; side of the arm) without naming R. It earns R's ½. Weak point only: three spots. |
| s04 | examine: ✓ or ✗ on 3 lines of a student's (b) | **Board:** the figure (small) labelled "Antigen-binding site" (R), "Light chain" (Q) and "Heavy chain" (P); (a) written in s03 under "Small chains: light · longer chains: heavy". The copy: "R – Antigen-binding site", "Symbol: HL", "Produced by T-lymphocytes". **Sir:** "Part (b) has three things: R, the symbol and the cells. A student has written part (b) like this. Be the examiner: which line is right, and which is wrong?" | pass | Line 2 needs the rule that the symbol counts the chains (H₂L₂). Line 3 needs B- against T-lymphocytes. Neither is on the board. Line 1 can be read off R's label: it is the step won in s02, and the one right line stops a blind "all wrong". The hint is now neutral. A wrong marking gets "No problem!", the nudge for the first mis-marked line and "2 lines are marked wrong: find them", which says how many marks are off, not which (`13_after-s04.png`, `14_ask-s04.png`). |

- **Facts.** Checked against `question.json` and NCERT Chapter 7:
  - P – Heavy chain, Q – Light chain, R – Antigen-binding site.
  - Two heavy and two light chains, so H₂L₂.
  - B-lymphocytes produce antibodies; T-cells help B cells.
  - The marks ✓ 1, ✓ ½ and ✓ ½ add up to 2. All right on the board, the cards and the end card.
- **Wording.**
  - Praise: "Rightly spotted!" + 9 words; "Bilkul!" + 9 words.
  - Nudges: 15, 15, 12, 10 and 12 words; each ends "phir socho".
  - Prompts can be understood without the voice. English on screen, no Devanagari, no draft tag.
- **Ask review 1.** Fixes 1, 2, 4 and 5 are still in place; 3 is still not needed (no mcq).

### B. Every screen

Looked at both contact sheets of `360x640-wrong`. Looked singly at `360x640-wrong/02_1-0-ask.png`, `03_ask-s02.png`, `05_1-0-ask.png`, `06_ask-s02.png`, `08_1-0-ask.png`, `11_3-0-ask.png`, `12_ask-s04.png`, `14_ask-s04.png` and `19_end.png`, and at `1280x720/14_end.png`.

No blocking screen fault:
- **s02:** three marked 48 px circles. After the wrong tap on P, its circle goes and the nudge reads "the antigen does not bind to the stem, think again." (`05_1-0-ask.png`, `06_ask-s02.png`). No label shows before the right tap; "Antigen-binding site" and the status line come after it (`07_after-s02.png`, `08_1-0-ask.png`).
- **s04:** three lines with a ✓ and a ✗ button each, and "Done marking". In `11_3-0-ask.png` and `12_ask-s04.png` the third line is still being written ("Produc…", "Produced by T-lymphocy"); it is whole in `14_ask-s04.png`. A wrong marking shows "No problem!", never "Correct!".
- **s05** (sheet `16_3-1-s05.png`, `17_3-1-s05.png`): the two ✗ lines stay in view, and (b) is written in three lines with ½ marks.
- **End** (`360x640-wrong/19_end.png`, `1280x720/14_end.png`):
  - The model answer reads "(a) P – Heavy chain; Q – Light chain. ✓ 1", "(b) R – Antigen-binding site. ✓ ½", the H₂L₂ line, "Antibodies are produced by B-lymphocytes. ✓ ½" and "Marks: 2 of 2". The two remember lines and the XP chip sit above the card.
  - Nothing is cut at the right edge. It is a complete answer a student can copy.
- No Devanagari, no draft tag on any screen.

Small things (none misleads a student):
- `360x640-wrong/19_end.png`: the "Earlier boards · 4" pill sits on the top half of the end board's heading "Antibody: names, symbol and cells". The board scrolled up to keep the XP chip above the card. The model answer below it is fully clear, and at 1280x720 the heading is clear too. This is the shared player's pill, already in `pipeline/KNOWN-ISSUES.md` ("Earlier boards · N" pill covers text at 360×640), not this lesson's to fix.
- `360x640-wrong/12_ask-s04.png`: the s04 figure is small (labels about 9 px), and the heading "A student's answer" is half under the pinned figure (noted before).
- `360x640-wrong/18_3-1-end.png`: the Earlier boards tab sits on the R label while the end card arrives (shared player, noted before).

### C. The numbers

- `python3 pipeline/steps/step05_validate/validate.py c12-bio-health-disease-01`: PASS, 0 errors, 0 warnings. Pattern T A:pick T A:examine T, 17 voice clips, inside the 2-mark budget.
- Test reports, `test/360x640-wrong/report.json` (19:42:58), `test/390x844/report.json` (19:42:20) and `test/1280x720/report.json` (19:43:29):
  - finished true;
  - errors, overflow, hidden, sizeChanges, figure, figureNotes, tapWarnings and figcut all empty.
- `compare.json`: 0 errors, 1 warning (the same opening as c12-bio-molecular-basis-01; known).
- Speech check (`video/check/speech.json`, 19:41): `s02_hint` 1.0, `s04_hint` 0.978.

### Fixes

None. Both required hints are applied and neutral, both asks pass, and there is no screen fault of this lesson.

Verdict: PASS
