# Final check: c12-bio-molecular-basis-01 (1 mark, Assertion–Reason, replicating fork)

Reviewer did not write the lesson. State judged: `lesson.json` of 21 Dec 2026 17:52, `index.html` rebuilt at 19:06, screenshots of 19:07 to 19:08. Nothing edited except this file.

Note on timing: when this check began, the screenshots were from 18:34 to 18:36 (the build before 19:06). In those, option D of the paper's card was hidden at 360x640 and both reports listed `hidden: card: D…`. The writer's rebuild and three fresh test runs landed during the check; everything below is judged on the fresh runs.

**Option D (the fault of the earlier run): fixed.** All four options A to D are fully visible at 360x640 when the ask opens, after a wrong tap and after the right one (`360x640-wrong/09_1-1-ask.png`, `10_ask-s03.png`, `14_after-s03.png`), and at 1280x720 (`1280x720/06_1-1-ask.png`) and 390x844 (sheet). `hidden` is empty in all three reports.

## A. Every ask

| Scene | Kind | On the board and said before the ask | Verdict | Why |
|---|---|---|---|---|
| s02 | pick: tap the left or the right template strand | The question with "3′→5′ direction" highlighted; the fork with only the two template strands and their 5′ and 3′ ends (no new strand, no arrow). Sir: "The ends of both are marked. On which template will the new strand be built continuously?" | pass | The choice needs "polymerisation is 5′→3′, so the template with 3′→5′ polarity is copied continuously". Nothing on the screen says it. Weak point, not a fail: two spots, so a blind guess is right half the time; s03 then tests the reason. |
| s03 | mcq, the paper's own 4 options | The fork now shows the continuous new strand on the left and the pieces on the right, and the tag "Continuous synthesis"; no arrowheads, no 5′→3′ anywhere. Sir: "Look at the two new strands. Judge both A and R yourself." | pass | A can be read off the figure, but whether R's direction is right is not on the board, and the s02 praise ("this template is 3′→5′, so continuous") pulls towards "R is true": that is the trap. It is the 1 mark. Paper's letters, order and words; Sir names "option C, A true hai par R false". |

Facts checked against `question.json` and NCERT (Figure 5.8 and its text): the left template has its 3′ end at the open end of the fork, so it has 3′→5′ polarity and is copied continuously; the right template's lower end is 5′ (the nudge says so, correctly); both new strands are drawn 5′→3′; fragments joined by DNA ligase; answer (C). The three points and the answer line are the teachers' lines.

Wording: praise 1 + 13 and 1 + 9 words; nudges 12 to 15 words, each ends "phir socho"; no sentence over 15 words. English on screen, no Devanagari, no draft tags. Wrong taps show "No problem!", never "Correct!".

Ask review 1, fix by fix: 1 applied (prompt is "Judge A and R: tap one of the 4"). 2 applied (Sir no longer reads A off the figure; "Fork par dono new strands dekho. Ab A aur R dono ko khud judge karo.").

## B. Every screen

Looked at both contact sheets of all three sizes (fresh runs), and singly at `360x640-wrong/09_1-1-ask.png`, `10_ask-s03.png`, `14_after-s03.png`, `17_2-0-s04.png`, `18_end.png`; `390x844/09_2-0-s04.png`; `1280x720/06_1-1-ask.png`, `09_2-0-s04.png`, `12_end.png`.

Screen fault:
- **`390x844/09_2-0-s04.png`: the row for A is cut off at the right edge.** It reads "A   True: built in pieces on one ten" and the word "template" is clipped by the edge of the row. In the earlier 360x640 run (18:34, same `lesson.json`) it was clipped sooner, at "True: built in pieces on one". `1280x720/09_2-0-s04.png` shows the tail of the same row sticking out at the right edge. The row below it ("R   False: it is 5′→3′") fits. Cause: a `row` keeps its text on one line and hides what does not fit (`.row3 span{white-space:nowrap}`, `overflow:hidden`), and 37 characters do not fit beside the label on a phone. The test does not catch it (`overflow: []`).

Small things seen (none misleads a student):
- `360x640-wrong/10_ask-s03.png`: with the four-option card open at 360x640, the top of the figure (the 5′ and 3′ at the helix, half of the tag "Continuous synthesis") is scrolled off. The arms, both new strands and the lower 3′ and 5′ stay visible, which is what A and R need. Acceptable as the price of showing all four options.
- Cards and subtitles spell the primes in words ("the polarity three prime to five prime") while the board writes 3′→5′.

Everything else is clean: nothing covers anything on the figure (every tag and end label has its own space, the ligase pointers end on the joins), tap spots are marked circles, the board ends with the three points and "Correct option: (C) Assertion (A) is true, but Reason (R) is false. [1]", and the end card (`360x640-wrong/18_end.png`, `1280x720/12_end.png`) shows the model answer with the option's full text, "Marks: 1 of 1", and no line cut.

## C. The numbers

- `python3 pipeline/steps/step05_validate/validate.py c12-bio-molecular-basis-01`: PASS, 0 errors, 0 warnings. Pattern T A:pick A:mcq T, 14 clips, voice 61 s of 75 s, 2 asks of 1 to 2 allowed, first ask at 16 s, longest talk 32 s.
- `test/360x640-wrong/report.json`, `test/390x844/report.json`, `test/1280x720/report.json` (19:08): finished true; errors, overflow, hidden, sizeChanges, figure, figureNotes, tapWarnings, figcut all empty.
- `compare.json`: 0 errors, 0 warnings.

## Fixes

1. **Required (no voice change).** s03, board, the row with `"id":"rowA"`: change `"text":"True: built in pieces on one template"` to `"text":"True: built in pieces"` (21 characters; the R row of 18 fits with room to spare). Then build, run the three tests, and look at the A row at 360x640 after the right answer.
2. For the pipeline, not this lesson: the screen test should fail a `row` whose text is wider than its box (`.row3 span` with `scrollWidth > clientWidth`), since this cut-off passed with `overflow: []`. Seven `row` items exist across the lessons.
3. Polish, English subtitles only (`en`; spoken `hi` stays, so no re-recording): write the directions as on the board, for example s02 praise "This template has the polarity 3′→5′, so synthesis on it is continuous." and s02 nudge "The lower end of this template is 5′; recall the direction of the polymerase, think again."
4. Polish, optional: the first section and scene are titled "The arrow in R", which points at R before the student has judged anything. "Read A and R" is neutral (title only; the voice stays).

Verdict: FIX

## Re-check after the fixes

A second fresh reviewer, who did not write or review this lesson before. State judged: `lesson.json` of 21 Dec 2026 19:21, `index.html` of 19:22, screenshots and reports of 19:22 to 19:23 (newer than `lesson.json`). Nothing edited except this file; `validate.py` was run as the brief asks. The writer's notes (`review/writer-notes.md`) were checked against the files and the screenshots, not taken on trust.

### The fixes of the section above

1. Row A shortened to "True: built in pieces": applied in `lesson.json`. It no longer matters much, because of the new finding below: the row is not seen in the flow at all.
2. Pipeline check for cut rows: not this lesson's.
3. English subtitles write 3′→5′ and 5′→3′ as on the board: applied (`script.md`; seen in `360x640-wrong/04_after-s02.png` "The lower end of this template is 5′;" and `07_after-s02.png` "This template has the polarity 3′→5′,"). `hi` unchanged: 14 of 14 clips counted as recorded by `validate.py`.
4. First section and scene titled "Read A and R": applied (`360x640-wrong/00_0-0-s01.png`).

### A. Every ask, judged fresh

| Scene | Kind | On the board and said before the ask | Verdict | Why |
|---|---|---|---|---|
| s02 | pick, 2 marked spots | The fork with only the two template strands and their four 5′/3′ ends; no new strand, no arrow. The question card (in Earlier boards) has "3′→5′ direction" highlighted. Sir: s01 "Let us check the Reason's direction, 3′→5′, on the fork."; s02 "The fork has two template strands, and the ends of both are marked. On which template will the new strand be built continuously?" | pass | Needs the chapter step: polymerisation is 5′→3′, so the template with 3′→5′ polarity is copied continuously. Each template reads 3′→5′ in one direction, so the s01 words do not pick one. The hint ("In which direction does the polymerase build a new strand?") asks for the fact without pointing at a strand. Weak point only: two spots. |
| s03 | mcq, the paper's 4 options | The fork with the continuous new strand on the left, pieces on the right, the tag "Continuous synthesis"; no arrowheads, no 5′/3′ on the new strands, no 5′→3′ anywhere. Sir: "Look at the two new strands on the fork. Now judge both A and R yourself. So which option will you mark?" | pass | A can be seen on the figure, as it should; whether R's direction is right is nowhere on the screen, and the s02 praise ("3′→5′, so continuous") pulls an outsider towards "R is true", which is the trap. The paper's letters, order and words; (C) is right; Sir names "option C, A true hai par R false". The idle hint "Check the direction of the arrow in R." restates where to judge (polish 3 below). |

Facts rechecked against `question.json` and NCERT: DNA-dependent DNA polymerases polymerise only 5′→3′; continuous on the 3′→5′ template, discontinuous on the 5′→3′ template; fragments joined by DNA ligase; (C). In the figure the left template runs 3′ (open end) to 5′ (fork), the new left strand 5′→3′ towards the fork, the right pieces 5′→3′ away from it; the s02 nudge ("the lower end of this template is 5′") is right. Wording: praise 1 + 13 and 1 + 9 words; nudges 12 to 16 words, each ends "phir socho"; prompts clear without the voice; English on screen, no Devanagari, no draft tag.

### B. Every screen

Looked at both contact sheets of `360x640-wrong`, `1280x720` and `390x844`, and singly at `360x640-wrong/02_1-0-ask.png`, `04_after-s02.png`, `07_after-s02.png`, `09_1-1-ask.png`, `14_after-s03.png`, `15_2-0-s04.png`, `17_2-0-s04.png`, `18_end.png`; `1280x720/08_after-s03.png`, `09_2-0-s04.png`, `11_2-0-end.png`, `12_end.png`.

Screen fault (blocks):
- **The A and R rows are never seen by the student.** In s03 the rows `rowA` ("True: built in pieces") and `rowR` ("False: it is 5′→3′") are written `"at":"ans"`, while the answered card is open. The card covers everything below the red status line (`360x640-wrong/14_after-s03.png`, `1280x720/08_after-s03.png`). When the praise ends the card goes and s04 starts at once on the same figure: the player keeps the figure and cross-fades the rest of the old board out in 0.42 s (`pipeline/player/engine.js`: the ghost copy is removed after 420 ms). So the rows show only as a pale copy under the s04 figure that fades away: `360x640-wrong/15_2-0-s04.png` (the R row, pale), `390x844/09_2-0-s04.png` (both rows, pale), `1280x720/09_2-0-s04.png` (the R row, pale), and in Earlier boards. The writer's account is right. In the flow this is two lines written under a card and then a flash of two pale lines that vanish, against R12 (the lines being written are never under a card) and the board model (nothing vanishes). They are not needed: what the student does see already carries the verdict (the status line "R has the direction reversed", "R says: 3′→5′ ✗" and "Built: 5′→3′" on the figure), and the s04 copy writes "R is false: polymerisation is only 5′→3′" and "Correct option: (C) Assertion (A) is true, but Reason (R) is false."

Small things (none misleads a student):
- `360x640-wrong/09_1-1-ask.png`: the four-option card covers the last few pixels of both arms; the end labels 3′ and 5′ and both new strands stay visible.
- `1280x720/11_2-0-end.png`: while Sir says the end lines, the end card slides over the last lines of the s04 copy; the end board with the model answer follows (`12_end.png`). Shared player, the same in every lesson.

End screen (`360x640-wrong/18_end.png`, `1280x720/12_end.png`): "Correct option: (C) Assertion (A) is true, but Reason (R) is false. ✓ 1", "Marks: 1 of 1", the two remember lines; nothing cut at the right edge. Complete for a 1-mark Assertion–Reason.

### C. The numbers

- `python3 pipeline/steps/step05_validate/validate.py c12-bio-molecular-basis-01`: PASS, 0 errors, 0 warnings; pattern T A:pick A:mcq T, voice 61 s of 75 s, 2 asks, first ask at 16 s, longest talk 32 s, 14 of 14 clips recorded.
- `test/360x640-wrong/report.json` (19:23:08), `test/390x844/report.json` (19:22:35), `test/1280x720/report.json` (19:23:35): finished true; errors, overflow, hidden, sizeChanges, figure, figureNotes, tapWarnings, figcut all empty.
- `compare.json`: 0 errors, 0 warnings.

### Fixes

1. **Required (no voice change).** In `make_lesson.py`, and so in `lesson.json`, s03 `board`: delete the two items `{"at":"ans","type":"row","id":"rowA","label":"A","text":"True: built in pieces"}` and `{"at":"ans","type":"row","id":"rowR","label":"R","text":"False: it is 5′→3′"}`. Keep every other s03 item (the figure `show` items and the status line). Nothing spoken changes. Then `validate.py` (the copy goes from 6 lines to 4, still 0 errors expected), `build.py`, the three screen tests, and look at `360x640-wrong` after-s03 and the first 2-0-s04 screen: no pale A or R row under the s04 figure.
2. Optional, with fix 1: let the visible status line carry both halves of the praise: change `"text":"R has the direction reversed"` to `"text":"A true · R has the direction reversed"`, only if it stays on one line at 360x640; otherwise leave it.
3. Polish, optional (records one clip, `s03_hint`): the idle hint "R me arrow ki direction check karo." points at R as the part to doubt. A hint that only restates the task: hi "A ko fork par dekho, R ko polymerase ki direction se milao.", en "Check A on the fork; check R against the polymerase's direction." Do it only when the voice quota allows.

Verdict: FIX

## Second re-check

A third fresh reviewer, who did not write or review this lesson before. State judged: `make_lesson.py` 19:41:20 and `lesson.json` 19:41:24 (21 Dec 2026), clip `s03_hint` 19:41:40, `index.html` 19:41:45, screenshots and reports 19:42:11 to 19:43:11 (all newer than `lesson.json` and the build), `script.md` 19:47:16. Nothing edited except this file; `validate.py` was run as the brief asks. The writer's account (`review/writer-notes.md`, 19:50) was checked against the files, the built page, `voice-meta.json`, `video/check/speech.json` and the screenshots.

### The fixes of "Re-check after the fixes"

1. **Required: delete the A and R rows. Applied.** Neither `rowA` nor `rowR` is in `make_lesson.py`, `lesson.json` or `index.html` (no match for "rowA" or "True: built in pieces"). The s03 board is now only the figure items shown on the right answer (tagD, ahL, eL, ahR, eR, rOK, rR; rX during the praise) and the status line. `360x640-wrong/15_2-0-s04.png`: no A or R row under the s04 figure. All that shows there is a pale copy of the status line, which fades out in the 0.42 s cross-fade as s04 starts. That line was seen whole a moment before (`14_after-s03.png`), so nothing the student never saw flashes up. This is the shared player's cross-fade, not a fault of this lesson.
2. **Optional: status line "A true · R has the direction reversed". Applied.** It is on one line, in red, above the answered card at 360x640 (`14_after-s03.png`) and at 1280x720 (`08_after-s03.png`, sheet). It appears during the praise, after the right answer, so it gives nothing away.
3. **Optional: new s03 hint. Applied.** `lesson.json`: hi "A ko fork par dekho, R ko polymerase ki direction se milao.", en "Check A on the fork; check R against the polymerase's direction." Clip `s03_hint`: 4.70 s, 12 words, recorded 19:41:40. The speech check heard exactly these words (score 1.0). The built page has the new English line, and the old "Check the direction of the arrow in R" is gone.
   - The hint did not appear in the headless tests (the idle hint plays only after 15 s with no tap, and the tests tap), so it was judged from the text and the clip.
   - It names no option and no direction. The polymerase's direction is not on the screen when the ask opens. Judging R is what every Assertion–Reason asks, so "check R" points at nothing the student would not check anyway.
   - It does not give the answer away.

### A. Every ask, judged fresh

| Scene | Kind | On the board and said before the ask | Verdict | Why |
|---|---|---|---|---|
| s02 | pick, 2 marked spots | **Board:** the fork with only the two template strands. The end labels are 3′ (lower left) and 5′ (lower right), and 5′ and 3′ at the helix. No new strand, no arrow. The question is one tap away (Earlier boards · 1, page icon). **Sir:** s01 "Let us check the Reason's direction, 3′→5′, on the fork."; s02 "The fork has two template strands, and the ends of both are marked. On which template will the new strand be built continuously?" | pass | It needs the chapter step: polymerisation is only 5′→3′, so the new strand is continuous only on the template with 3′→5′ polarity (the left one). Each template reads "3′→5′" in one direction (the left one from the bottom up, the right one from the top down), so the s01 words do not pick one. The hint ("In which direction does the polymerase build a new strand?") asks for the fact without pointing at a strand. The nudge after the wrong tap ("The lower end of this template is 5′") is true. Weak point only: two spots. |
| s03 | mcq, the paper's 4 options | **Board:** the fork with the continuous new strand on the left, pieces on the right, and the tag "Continuous synthesis". No arrowheads, no 5′/3′ on the new strands, no "5′→3′" anywhere (`09_1-1-ask.png`, `10_ask-s03.png`). After the wrong tap (A) the figure is unchanged. The arrows, "R says" and "Built" come only with the right answer (`12_1-1-ask.png`). **Sir:** "Look at the two new strands on the fork. Now judge both A and R yourself. So which option will you mark?" | pass | A can be seen on the figure, as it should be. Whether R's direction is right is nowhere on the screen. An outsider is left with A, B or C, and the s02 praise ("3′→5′, so continuous") pulls them towards "R is true", which is the trap. The paper's letters, order and words are used, and (C) agrees with `question.json`. The new hint is neutral (see above). |

- **Facts.** Checked against `question.json` and NCERT Figure 5.8:
  - DNA-dependent DNA polymerases polymerise only 5′→3′.
  - Synthesis is continuous on the 3′→5′ template and discontinuous on the 5′→3′ template. The fragments are joined by DNA ligase. The answer is (C).
  - In the s04 figure: the left new strand runs 5′ (open end) → 3′ (fork); the right fragments run 5′ (fork side) → 3′ (away); "R says: 3′→5′ ✗" and "Built: 5′→3′". All right.
- **Wording.**
  - Praise: "Sahi!" + 13 words; "Perfect!" + 9 words.
  - Nudges: 15, 14, 12 and 13 words; each ends "phir socho".
  - Prompts can be understood without the voice. English on screen, no Devanagari, no draft tag.
- **Ask review 1.** Both fixes are still in place: the prompt is "Judge A and R: tap one of the 4", and Sir no longer reads A off the figure.

### B. Every screen

Looked at both contact sheets of `360x640-wrong` and `sheet0.png` of `1280x720`. Looked singly at `360x640-wrong/02_1-0-ask.png`, `03_ask-s02.png`, `05_1-0-ask.png`, `06_ask-s02.png`, `09_1-1-ask.png`, `10_ask-s03.png`, `12_1-1-ask.png`, `13_ask-s03.png`, `14_after-s03.png`, `15_2-0-s04.png` and `18_end.png`, and at `1280x720/12_end.png`.

No screen fault:
- **s02 ask:** two marked 48 px circles, all four end labels clear, and the card below the figure. After the wrong tap: "No problem!" and the nudge, and the left spot remains (the player's usual pick).
- **s03 ask:** `09_1-1-ask.png` is the instant the card arrives. Then the board glides (`10_ask-s03.png`): both arms, both new strands and the lower 3′ and 5′ are in view above the card, and all four options are whole. The top of the figure (the helix labels, half of the tag) scrolls off; this was accepted before, and the question is one tap away. Wrong tap: A is marked ✗ with "No problem!", never "Correct!" (`12_1-1-ask.png`, `13_ask-s03.png`).
- **After the right answer** (`14_after-s03.png`): the status line is on one line above the card, and "R says: 3′→5′ ✗" and "Built: 5′→3′" are visible.
- **s04** (sheet `16_2-0-s04.png`, `17_2-0-s04.png`): the three points are written in order, then "Correct option: (C) Assertion (A) is true, but Reason (R) is false. ✓ 1".
- **End** (`360x640-wrong/18_end.png`, `1280x720/12_end.png`):
  - The heading "(C): A is true, R is false" is clear of the Earlier boards tab.
  - The model answer reads "Correct option: (C) Assertion (A) is true, but Reason (R) is false. ✓ 1", with "Marks: 1 of 1" and the two remember lines.
  - Nothing is cut at the right edge. It is complete for a 1-mark Assertion–Reason.
- No Devanagari, no draft tag on any screen.

Small things (none misleads a student):
- `360x640-wrong/15_2-0-s04.png`: the status line's pale copy fades under the s04 figure for about 0.4 s (the shared player's cross-fade; the line was seen whole in `14_after-s03.png`).

### C. The numbers

- `python3 pipeline/steps/step05_validate/validate.py c12-bio-molecular-basis-01`: PASS, 0 errors, 0 warnings. Pattern T A:pick A:mcq T, 14 voice clips. The main path's speech, by `voice-meta.json`, is about 61 s of the 75 s allowed.
- Test reports, `test/360x640-wrong/report.json` (19:42:44), `test/390x844/report.json` (19:42:11) and `test/1280x720/report.json` (19:43:11):
  - finished true;
  - errors, overflow, hidden, sizeChanges, figure, figureNotes, tapWarnings and figcut all empty.
- `compare.json`: 0 errors, 0 warnings.
- Speech check (`video/check/speech.json`, 19:41): `s02_hint` and `s03_hint` heard as written.

### Fixes

None. Every required fix is applied, both asks pass, and there is no screen fault.

Verdict: PASS
