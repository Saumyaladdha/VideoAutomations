# Known issues and ideas (input for /audit-pipeline)

These were found by reviewers during the first two lessons (2026-12-14). None of them blocks a lesson; fix them in the shared player or the checks when there is time. Remove an item once it is fixed.

## Shared player (pipeline/player/)
- **Part heading inside a board:** when a `heading` starts a new part, the pinned figure can jump about 60 px in one frame (c10 s07 at 2:04, video review round 3) instead of gliding.
- **Desktop (1280x720):** a new section heading is half cut at the top of the board for about 1 s while the board glides (c10 s06).
- **Small phone (360x640):**
  - the board dips about 7 px when an answer card opens;
  - a three-line wrong-answer nudge touches the edges of its bubble.
- **Figure labels at 360x640:** the figure is height-limited, so 15-unit labels render at about 10 px. Consider a minimum label size, or let figures take more height on small phones.
- **Subtitles run ahead of the voice** by 1–2.5 s on long lines (found by the video reviewer, c12 round 2: s03 and the end line). Cause: `syncCap` in engine.js adds a fixed 4% lead (`+ 0.04`), and subtitle chunks are timed by character count, not by when the words are really spoken. Quick fix: a fixed lead of about 0.3 s (`+ Math.min(0.04, 300 / ln.ms)`). Proper fix: voice.py finds the real sentence starts from the pauses in each clip, stores them, and the player uses them for subtitles and for `ok:N.F` board timings. Either one needs every video recorded again.
- **End card:** now that the points are on the board only, the lower third of the end card is empty. It could be shorter in end mode, but keep "sizes never jump".
- ~~**`slots` rows cannot wrap**~~ RESOLVED (2026-12-17): slot rows now wrap at all three sizes (c12-pol-bipolarity-01 visual round: "(i) Gorbachev became General Secretary" wraps cleanly at 390×844, 360×640 and 1280×720), so that lesson uses the teachers' "General Secretary" again.
- **Political Science year check ignores `timeline`** [subject check]: subjects/political-science/checks.py rule 7 builds its copy text from `write`/`point` items and order lines only, so an MCQ whose years sit in the `timeline` block that visual-first 3b requires still warns "write each year on the board beside its event" (c12-pol-bipolarity-01, visual round, 2026-12-17). Fix: add each timeline event's `year + label` to `copy_text`.
- **A month torn from its year:** a wrapped `write` can break between "December" and "1991" at 360×640. Writers split the line by hand for now; no-break spaces between a month and its year in `write` would fix it everywhere.
- **Board pauses during long subtitles:** the board can stay unchanged for up to about 7 s while Sir finishes a long last subtitle chunk. Writers should time an item into long final sentences.
- **A `mark` or `focus` on a table cell does not move the collapsed card window** [player]: `runtime.js` (the `mark` case and the ask `focus`) scrolls the `.qcmp` card to `el.offsetTop - 34`, but a `[[key|…]]` piece inside a `<td>` has the cell (or table) as its offsetParent, so offsetTop is a few pixels and the window stays on the card's first lines. c12-geo-human-settlements-01 (visual round v1, 2026-12-17): s01 marks t01/t11 and the s02 lightning `focus: "t11"` leave rows 1901 and 1911 out of view at 390 and 360. Fix: measure with `el.getBoundingClientRect().top - card.getBoundingClientRect().top + card.scrollTop`. Lesson fallback used: a small `table` block (rows 1901 and 1911) under the card.
- **Pinned figure glides up after the praise at 360×640** [player]: when the copy lines are written during a praise, the board glides about 10–15 px, so the top of a pinned figure (title, tallest bar value) goes under the top edge while the answer card is still open. c12-geo-human-settlements-01 s07 at 360×640 (`40_2-1-s07-ok`); the ask screen itself shows the whole figure.
- **Ask card hides the marked cells of a tall question card** [player]: when an ask opens and the newest block is a question card taller than the board, `ensure()` resets the view to the card's top, so the table rows Sir has just marked disappear under the card. c12-geo-human-settlements-01 (round 1, 2026-12-16): s04 at 390×844 shows only rows 1901 and 1911 (the ask is about 1911 to 1951), at 360×640 not even the table body; s02 at 360×640 hides the table body. Fix: keep the last `mark`ed piece in view above the card, as `peek()` does; add a case to `pipeline/tests/all-blocks/` (tall question card with a table, a mark, then an ask at 360×640). A `question` option to show only the table (or chosen rows/columns) would also help.
- **A wrongly tapped figure part stays faded after a `pick` is solved** [player]: a wrong tap adds `.no` to the `[data-pick]` part (`[data-pick].pick.no{opacity:.35}`), and nothing removes it, so that part of the figure stays pale for the rest of the lesson. In c12-hist-peasants-zamindars-01 (visual review v1, 2026-12-17), a wrong tap on `land` leaves "Uncultivated land", half of (R), pale through s02 and s03, even while s03 pulses it. Fix in runtime.js, next to the `catch` clean-up after `await mcq(...)`: `if (A.kind === "pick") tagged.forEach(el => el.classList.remove("no", "pick"));`.
- **"Earlier boards · N" pill covers text at 360×640** [player]: it sits on the top line of the board (c12-geo-human-settlements-01 screens 18_0-1-ask, 28_2-0-s04, 37_2-0-end). Give it a solid background and a gap, or keep the top 28 px free while it shows.
- **End card opens before the `remember` tips are written** [player]: at 360×640 and 390×844 the card covers the board while tip 1 is still being written; tips 2 and 3 are never seen (c12-geo-human-settlements-01, round 1). Open the end card after the last `remember` line, or keep the tips above its top edge. To confirm in the video.

## Signature interactions (asks.js, added 2026-12-15)
- `circuit` handles up to 4 resistors in one series group plus one parallel group; mixed networks (two parallel groups) need a new layout.
- `aim` is prism-only. Lenses, mirrors and the critical angle need their own live figure (`przCalc` is the model).
- The lightning round's reactions ("Sahi!", "It was true") are on screen only, not voiced.

## Checks
- **validate.py** cannot see "working shown before the ask". For example, "δ = 45° + 45° − 60°" was written before the tiles ask "δ = ?". It only catches the final answer itself. Idea: warn when every number in the right option can be computed from the last board line written before the ask.
- **compare.py** catches copied sentences, but not a copied *device*, for example two lessons where Sir deliberately makes a slip for the student to catch, each with "Bahut bachche yahin ruk jaate hain". Idea: tag asks with a `device` field in plan.md / lesson.json and compare devices across the batch.
- **voice.py** flags speed relative to the lesson's median. Formula lines (with commas) are naturally slower (c12 s05_ok, 1.6 words/s). Idea: exclude clips that contain a formula from the relative check, or loosen it for them.
- **Speech check** (videocheck.py, added 2026-12-15) catches wrong or missing words, not tone, stress or a mispronounced English term that still transcribes right. Idea: ask the transcriber to also flag unclear or odd-sounding words.

## Lessons (optional, small)
- c12 video (2026-12-15): the "How sure are you?" row shows for 0.7 s. The recorder now waits before the bet and the card keeps the chosen bet; it shows from the next recording.
- c10 end: point 3 ("I = V/R, with units") is written but Sir's end line does not say it.

## Process
- Round 1 of both examples failed on the same two things:
  - an invented source label (validate.py now blocks it);
  - an answer visible early via a word card or slider (validate.py now blocks word cards and slider states, and warns on earlier board lines).
- Writers sometimes let Sir do the mark-winning step himself (the LCM addition, Ohm's law, the final subtraction). The reviewer caught it each time. Consider a planner rule: list the mark steps from the exam sheet and assign each one to "student" or "Sir" in plan.md, with at least half to the student.

- 2026-12-16 · player · At 360×640, right after an ask, the "Earlier boards" chip can sit over a section heading for a moment (seen in c12-chem-d-block-01). Cosmetic.
- Speech check: a number Sir says in Hindi words is matched to the transcriber's digits as a stretch, not by value (`videocheck.py` `_numbers`). A wrong number spoken in place of the right one is not caught; a reviewer should listen to number-heavy clips (Accountancy, Economics, dates in History and Political Science).

- **Order ask with 5 lines at 360×640, wrong answer first** (seen 2026-12-18, `c12-bst-nature-of-mgmt-03` s06): while the nudge bubble is open, the fifth option of the card is cut off at the bottom edge (`test/360x640-wrong/23_hidden.png`). The lesson's own nudge, not the shared lines. The card should scroll or the bubble should shrink at this size.

## Player after the teachers' review (21 December 2026)
- **Previous step goes back by a step, not by a line** [player]: a step is one section of the lesson. "Previous" (the button beside pause, and on the answer card) starts the current step again from its first line; pressed within 5 s of a step's start it goes to the step before. Tapping the lesson title opens "Steps so far" to jump to any step already played. Asks of that step are asked again, and the XP returns to what it was at the step's start. Going back to one single line inside a step is not built: the board is rebuilt per step, not per line.
- **The 0.2 s fade is checked by reading the code and by the test finishing, not by listening** [player]: `test.js` runs without sound, so a click or a chopped syllable at the fade would not be caught. Listen once on a real phone when the new voice is recorded.
- **A copy can be marked before its last line is written** [player]: in "mark a copy" (examine) the tick and cross buttons are live as soon as the ask opens; when Sir's lines before the ask are very short, the last lines of the copy are still being written (seen only in `tests/all-asks` at 3× speed, `test/360x640-wrong/13_ask-s04.png`). Real lessons say more before the ask. If it shows in a lesson, let the copy start earlier (`"at"` nearer 0).
- **Tap sizes**: `test.js` fails a pick spot or a tick/cross button under 44 px on a phone and warns under 48 px; the buttons are 48 px and pick hit areas 48 px in the test lesson. Two pick spots drawn closer than 48 px apart in a figure get smaller hit areas: move the spots apart in the figure.
- **Model answer of an older lesson**: a lesson without `"end": {"answer": true}` ends as before (title, figure, remember points). Lines without a `mark` are not in the model answer.

## What to tap (catch ask and the others), 21 December 2026
- **Catch ask** [player]: the phrases are filled, bordered buttons in the question and the rest of the text is dimmed; the card says "Tap one of the N highlighted phrases" and, when a phrase is on a crowded line, off screen or behind the card, shows the same phrases as buttons ("chips"). A long case under a tall pinned figure on a 360×640 phone shows only two or three lines of the question while the ask is open: the chips are then the main way to answer. A shorter figure (or `"size": "s"`) leaves more of the case in view.
- **A phrase that breaks across two lines** gets a border on each piece (two boxes for one phrase). It reads correctly but is not pretty; keep a catch phrase to five words or so.
- **The button border touches a comma or full stop that follows the phrase** (the border is drawn outside the text so that lines do not move when the ask opens). Cosmetic.
- **Tiles and slider asks are not in `tests/all-asks`**: their instruction lines ("Tap a tile", "Drag the slider") were checked on real lessons' screenshots, not by a test of their own. Add one scene of each to the test lesson.
- **Pinned figure over the question while it grows** (seen in `c12-bst-nature-of-mgmt-01`, start of s03, 360×640): for a moment the new row of the figure and the case text behind it are both visible. Belongs to the figure work, not to the asks.

## Found in the final checks (21 December 2026, evening)
- **End board and the model answer** [player, FIXED the same evening]: the board followed the last remember line, so the top of the "Model answer" block (the verdict, the opening lines) sat above the top edge at 360×640 and 1280×720 (c12-pol-bipolarity-02, -03). Now, 1.4 s after the last remember point is written, the board glides back so the model answer starts at the top of the view (`ansTop` in runtime.js). Lessons built before this change show the old behaviour until rebuilt.
- **XP chip half under the end card** [player]: "N XP in this question" at the bottom of the end board is half hidden by the end card at all three sizes (c12-chem-solutions-01, c12-phy-moving-charges-01, c12-phy-dual-nature-01). Put it at the top of the end board, or leave room under it.
- **Model answer card is narrower than the board at 1280×720** [player]: units break across lines ("mol / L^{−1}", "256 g / mol^{−1}", "= / S_8") in c12-chem-solutions-01. Let the block use the full board width, or keep a value and its unit together with no-break spaces.
- **`given` items are not drawn in the model answer** [player]: `answerHTML` has no case for `type: "given"`, so a numerical's Given box cannot appear in the end card.
- **Section headings are upper-cased** [player CSS]: "(A) THE SALT BRIDGE", "(III) (A)". Chemistry and Maths symbols in headings read oddly in capitals; consider `text-transform:none` for headings that hold a formula.
- **"Earlier boards" pill over a figure label while the board glides** [player]: still seen for a moment on part headings and figure titles (c12-hist-colonialism-countryside-01 `14_2-0-s03`, c12-chem-carbonyl-01 "NaOH + I₂", c12-bst-nature-of-mgmt-01/-02 "Planned: 6 months", "Slowly"). Writers add about 18 units of space above a figure's top label as a stop-gap.
- **The answer card still says "Tap to answer" after a right answer** [player]: (c12-phy-dual-nature-01). Change it to the praise label or hide it once solved.
- **Lightning (true/false) round has no reason line per card** [asks.js]: a wrong tap shows only "It was false". Writers put the reason in the `ok_say` line after the round. A per-card `why` would be better.
- **Copy lines are written on a fixed clock** [asks.js, `BOARDX.copy`]: at 3× speed the last line of a copy finishes about 0.5 s after the card opens. Divide the delays by the playback speed.
- **Handwriting delays at 3× test speed**: test screenshots can catch a line half written; reviewers must not fail a lesson for that alone (check at 1×).
- **The view jumps to the top of a section at a scene start** when a scene re-pins a figure (several lessons). Cosmetic.
- **`tests/all-asks` fails `validate.py`** (52 errors, mostly rules v2 budgets on a test lesson that is not a real lesson). Give the test lesson `"test": true` and skip the budget checks for it.
- **Map note in test.js**: "figure may be cut off" on a full-width map is a false alarm (geography lessons); the screens are whole.
- **Pick card list loses subscripts** [player]: `pickNote` in runtime.js builds the list of choices with `plain()`, which drops `<sub>`/`<sup>`, so "dB_x" shows as "dB x" (c12-phy-moving-charges-01; the writer used Unicode "dBₓ" instead). Keep sub and sup in that list.
- **Card cuts the last line of a long board point at 360×640** [player]: when an ask opens right after a long point, the card can slice its last line (c12-phy-moving-charges-01 `13_ask-s04`). `ensure()` should keep the newest block's bottom above the card's top.
