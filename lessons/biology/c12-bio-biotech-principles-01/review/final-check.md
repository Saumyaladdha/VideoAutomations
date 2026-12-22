# Final check: c12-bio-biotech-principles-01 (Class 12 Biology, 2 marks, palindromic sequence and EcoRI)

State checked: `lesson.json` of 21 Dec 2026, 17:41; `index.html` built 17:48; screen tests 17:50 to 17:52. The reviewer did not write the lesson and changed nothing except this file.

## A. The asks

| Scene | Kind | On the board and said before the ask opens | Verdict | Why |
|---|---|---|---|---|
| s02 | tiles, 1 of 3: GATTAG / AAGCTT / GAAGAA | Board: question card (the two strands underlined, "What are such sequences called?" highlighted); figure of the two strands, base under base, with 5′ and 3′ at the ends; no arrows, no "read 5′→3′" words, no name. Sir: "part (a) asks the name of these two strands", "The name comes only from reading both strands", "three new sequences; only the upper strand of each is given. Which one is another such sequence?" | pass | The student must build the partner strand and read it from its own 5′ end: the step the chapter teaches. Nothing on the screen or in Sir's words gives the reading direction or the answer. The common-sense pick (GATTAG, same forwards and backwards) is wrong, so an outsider fails. One right tile, checked below. It sits on the name line of (a) and is the trap Sir then names. |
| s04 | two, Riya / Aman / Neither | Board: figure of the site in a longer DNA, EcoRI outline round the six base pairs, Riya's and Aman's cuts as dashed lines with their names, status "EcoRI binds to its recognition sequence", the two students' cards (Riya 5′– G \| AATTC –3′ over 3′– C \| TTAAG –5′; Aman 5′– GAA \| TTC –3′ over 3′– CTT \| AAG –5′). Sir: inspects the length, binds, "Then it cuts both strands", introduces "Do students, Riya aur Aman". | pass | Where EcoRI cuts is nowhere on the board. The student needs "between G and A on both strands". Riya (lower cut straight under the upper one) and Aman (cuts at the centre) are the two real mistakes; "Neither" is right and cannot be picked by common sense. It earns the sticky-ends half mark of (b). |

Checks done for both asks:

- **Biology, recomputed in Python.** Partner strand read 5′→3′: GAATTC → GAATTC (palindromic); AAGCTT → AAGCTT (palindromic); GATTAG → CTAATC (not; it only reads the same backwards on one strand); GAAGAA → TTCTTC (not). So AAGCTT is the only right tile. EcoRI: 5′– G | AATTC –3′ and, on the lower strand as printed, 3′– CTTAA | G –5′: both cuts between G and A. Riya's lower cut is between C and T; Aman's cuts are between A and T (the centre). "Neither" is right. Pieces after the cut: 5′–G–3′ over 3′–CTTAA–5′, and 5′–AATTC–3′ over 3′–G–5′; both overhangs are AATT (5′→3′), as the figure draws them.
- **NCERT (chapter 9, read with `ncert.py`).** The definition on the board, "inspecting the length", "binds", "sugar-phosphate backbones", "a little away from the centre… between the same two bases on the opposite strands", "overhanging stretches called sticky ends" and MALAYALAM are NCERT's own words. The four answer points match the teachers' model answer in `question.json`; (b) is word for word. Marks ½ + ½ + ½ + ½ = 2.
- **Wording.** Both prompts say what to tap and how many choices, and read without Sir. Praise: 12 and 15 words, a word and the reason. Nudges: 16, 14, 16, 16 words, each ends "phir socho"; none hands over the answer (the GATTAG nudge says the test is on both strands; the Riya nudge points to her lower cut; the Aman nudge leaves Riya and Neither). Hints: 11 words each. Longest sentence 16 words. Sir's Hinglish uses the book's terms and everyday English words. Riya and Aman are introduced before they are used. On screen everything is English.
- **Earlier review (`ask-review-1.md`).** Fix 1: applied (hook and intro no longer say the strands read the same; the old prompt is gone). Fix 2 (preferred replacement): applied exactly, with the three tiles and Sir repeating the test on the question's own site in s03. Fix 3: applied (s01 no longer reads out the six letters). Fix 4: applied (the end is 22 words, 7.8 s, without the ligase clause; the end card carries it).

## B. The screens

Looked at all 23 pictures in `test/360x640-wrong/`, all 17 in `test/1280x720/`, and 6 in `test/390x844/` (03, 10, 11, 12, 15, 16).

No screen fault in a resting state. In every ask screen the three options are whole, the figure is whole, and the question is on the board (s02) or one tap away through the question button in the header (s04). Nothing in either figure covers anything: the cut lines run in the gaps between the base tiles, the stamps and labels have their own space, the 5′ glow sits behind its label. The figures are clean textbook drawings (four base colours used consistently, the enzyme as an outline, no people, no empty boxes). Each part ends with its points and marks; the end shows the model answer (2 of 2). No Devanagari, no "draft" tag.

Seen and not counted as faults (each lasts about a second, or belongs to the shared player):

- `360x640-wrong/21_1-1-end.png`, `1280x720/15_1-1-end.png`, `390x844/15_1-1-end.png`: the "Earlier boards · 2" pill lies over the upper "sticky end" label. This is the moment the last board is filed and the end board comes in (`app.js` sets the end board before Sir's end line), so it is a passing frame, and the pill is the shared player's (already in `pipeline/KNOWN-ISSUES.md`). The lower "sticky end" label and the status line say the same thing.
- `360x640-wrong/18_1-1-s05.png`, `1280x720/12_1-1-s05.png`: the two green lines with the right cuts (5′– G | AATTC –3′, 3′– CTTAA | G –5′) are written in the last 2 to 3 s of the praise, and the heading "Why sticky ends form" then glides them under the pinned figure. At 360×640 and 1280×720 they are in view for about a second; at 390×844 they stay (`390x844/12_1-1-s05.png`). Nothing is lost: the figure keeps the two arrows and "Each strand is cut between G and A", and the lines stay on the board above.
- `360x640-wrong/22_end.png`, `1280x720/16_end.png`: the end card's lower third is empty and its top edge hides the XP chip. Shared player, known issue.
- The tests ran at 3× speed, so `12_1-0-ask.png` (360) and `09_1-0-ask.png` (1280) show Aman's card still being written as the ask opens. At normal speed the cards are written about 4 s before the ask.

## C. The numbers

- `python3 pipeline/steps/step05_validate/validate.py c12-bio-biotech-principles-01`: PASS, 0 errors, 0 warnings (pattern T A:tiles T A:two T, 2 asks, 16 clips).
- `test/360x640-wrong/report.json`, `test/390x844/report.json`, `test/1280x720/report.json`: finished true; errors, overflow, hidden, sizeChanges, figure, figureNotes, tapWarnings all empty. The wrong-first run tapped GATTAG then AAGCTT, and Riya then Neither; both wrong taps got "No problem!", never "Correct!".
- From `dur.json`: main path 96.5 s (limit 120 s); first ask opens at 16.3 s (limit 20 s); longest stretch of talk 42.9 s (s02 praise + s03 + s04; limit 45 s); praises 5.2 s and 5.9 s; nudges 5.9 to 6.5 s; end 7.8 s. The line `p_b` plays only when part (b) is opened alone.
- Screen tests and voice were not run again, as instructed.

## Fixes

None required.

Polish, optional (none misleads a student; each needs only a rebuild, no new voice):

1. The header shows the lesson title "Palindrome, EcoRI, sticky ends" from the first second, while the hook and Sir treat the name as still to be found. It does not give away either ask (the word "palindrome" pushes towards the wrong tile GATTAG), but it spoils the reveal in s03. If wanted: `"title": "GAATTC: name it, find the cuts"`; leave `end.title` as it is.
2. To keep the two green cut lines in view on a small phone: move the two `write` items from s04 (`ok:1.45`, `ok:1.75`) into s05, after the heading, at `0.05` and `0.2`, and move the "Rule:" line from `0.3` to `0.45`. The right cuts then stand directly above the rule that explains them.
3. In `fig_ecori.py`, the upper "sticky end" label could sit at the right end of its bracket (x about 292, text-anchor start) so that the player's "Earlier boards" pill never lies on it.
4. A question for the Biology teacher, not a fault: the usual convention writes "Eco" of EcoRI in italics. I could not check how NCERT prints it (the look-up gives plain text only); the teachers' model answer prints it plain and the board follows the model answer.


Note added after the check (not by the reviewer): optional polish 1 was applied as written above (the title is now "Two strands: name them, find the cuts", because the Biology checks do not allow a bare sequence in a title); nothing else in the lesson changed. The page was rebuilt and the three screen tests run again.

Verdict: PASS
