# Final check: c12-eco-national-income-01 (1 mark, Assertion and Reason)

Checked: `lesson.json` of 21 Dec 2026, 19:33; `index.html` 19:33 (built after the shared player change of 19:22, so the end board glides back to the model answer); screenshots 19:34 to 19:35 (they match this `lesson.json`); `script.md` 19:37. Rules version 2. The checker neither wrote nor reviewed this lesson.

**Earlier review (`ask-review-1.md`).** Fix 1 applied: the paper's MCQ (s02) is asked right after Sir reads A and R; no life bars or "Consumer durable / Capital good" labels before it; figure, Check A, Check R and the answer line come after (s03); the nudges point to "non-durable". Fix 2 applied: the warm-up sort is gone (one ask for 1 mark). Fix 3: the praise is word + reason ("Bilkul! Cars kai saal chalti hain: Assertion false, par Reason true."), 11 words; the letter D is said in s03 ("answer option D"). Good reason to keep it. Fix 4 applied: Sir says Check A and Check R (s03, four sentences).

## The asks

| Scene | Kind | On the board and said before it | Verdict | Why |
|---|---|---|---|---|
| s02 | mcq, the paper's 4 options (`paper: true`) | Question card with A and R; "regardless of whether they are used by households or firms" and "different end users" underlined. Sir has read A ("cars and refrigerators are non-durable, whoever the user is") and R. Hook and intro: "one word decides the mark". "non-durable" is highlighted only after the right answer | **pass, but nudge (B) fails** | The ask is the paper's own question and its trap: a student who skims "non-durable" as "durable" picks (A), a real slip. Nothing on the board judges A or R before the answer. Key (D) checked against the teachers' answer and NCERT (consumer durables share durability with capital goods). Praise 11 words. **The nudge for (B) is misleading**: "Isme bhi Assertion true hai…", subtitle "Here too the Assertion is true; read its word non-durable again…". On screen Sir seems to say the Assertion is true, the opposite of the answer, and "too" makes no sense if (B) is the first tap. Fix 1. |

Nudges (A) 11 words and (C) 14 words, both true and ending "phir socho"; the hint "Read every word of the Assertion: is all of it true?" points without naming the word. No number to recompute (the lesson has no arithmetic); option letters and texts are the paper's, in the paper's order; the answer line "Answer: (D) Assertion (A) is false, but Reason (R) is true." with 1 mark, and Check A / Check R are in the teachers' words.

Note, not a fault of the lesson: an adult who never studied can see that cars are durable, and only (D) has A false. That is how the paper's question is built; the ask is the paper's MCQ, which R3 requires, and the slip it catches is real.

## The screens

Looked at: sheets of `360x640-wrong`, `1280x720`, `390x844`; singly `360x640-wrong/03_ask-s02.png`, `10_1-0-end.png`, `11_end.png`, `1280x720/03_ask-s02.png`, `07_1-0-end.png`, `08_end.png`.

- **`360x640-wrong/10_1-0-end.png`: the "Earlier boards · 2" pill lies on the figure's top labels "Household's car" and "Firm's car"** (the figure is pinned at the top of the board, under the pill). It is there at least while Sir says the first end line ("Remember: read every word of the Assertion"), until the board glides to the end board; not a single passing frame. The pill is the shared player's (`pipeline/KNOWN-ISSUES.md`), but the lesson-side stop-gap listed there (space above the figure's top labels) is missing. Fix 2. At 390x844 and 1280x720 the pill lies on the part heading "CHECK A, CHECK R, THE ANSWER" instead (`1280x720/07_1-0-end.png`): shared player, a heading, not counted.
- Ask card (`360x640-wrong/03_ask-s02.png`, `1280x720/03_ask-s02.png`): all four paper options fully visible, letters A–D, prompt says what to tap and how many. Only the options look tappable.
- End (`360x640-wrong/11_end.png`, `1280x720/08_end.png`): the end board starts at the top with "One flipped word: option (D)", the model answer block "Answer: (D) Assertion (A) is false, but Reason (R) is true. ✓ 1 · Marks: 1 of 1", then the two remember points. Nothing cut at the right edge. Complete for a 1-mark answer.
- Figure: two labelled boxes with end users, equal life bars, "Consumer durable" / "Capital good", bracket "both durable, different end users". Clean, no clip-art. No draft tag, no Devanagari on any screen.

## The numbers

- `validate.py c12-eco-national-income-01`: PASS, 0 errors, 0 warnings. Voice on the main path 48 s of 75 s; 1 ask (1 or 2 allowed); first ask at 17 s; longest talk 31 s.
- `test/*/report.json` (360x640-wrong, 390x844, 1280x720): finished; errors, overflow, hidden, sizeChanges, figure all empty; tapWarnings and figcut empty.

## Fixes

1. **s02, the nudge for option (B) (`s02_w1`).** Replace its say line with:
   - hi: "Ye option Assertion ko true maanta hai; non-durable word dobara padho, phir socho."
   - dev: "ये ऑप्शन असर्शन को ट्रू मानता है; नॉन ड्यूरेबल वर्ड दोबारा पढ़ो, फिर सोचो।"
   - en: "This option takes the Assertion as true; read the word non-durable again and think again."
   (12 words.) Record again only this clip: `python3 pipeline/steps/step06_voice/voice.py c12-eco-national-income-01 --only s02_w1 --verify` (its text changed, so no `--force` is needed).
2. **Figure `goods`: room for the "Earlier boards" pill.** In `fig_goods.py` and in `figures.goods` of `lesson.json`, change the SVG's `viewBox="0 0 400 164"` to `viewBox="0 -26 400 190"` (26 units of empty space above the two top boxes; nothing else moves). Then rebuild and rerun `test.js` at 360x640 `--wrong`, and check in `10_1-0-end.png` that "Household's car" and "Firm's car" are fully clear of the pill.
3. After 1 and 2: `validate.py`, `compare.py`, build, the three screen tests, and export `script.md` again.

Polish, not blocking: the nudge for (C), "Ye bhi Assertion ko true maanta hai…" ("This too takes…"), reads oddly if (C) is the first tap; "Ye option bhi…" would not. When the ask opens the question box is scrolled to the end of R, so the Assertion is one swipe up in the box (Sir has just read it aloud).

Verdict: FIX

## Re-check after the fixes

Checked on 22 Dec 2026 by a fresh checker (did not write, review or fix this lesson): `lesson.json` of 21 Dec 19:50; voice and speech check 19:50 (10 of 10 clips, 0 wrong, 0 without a current recording); `index.html` 20:45; screenshots 360x640-wrong 21:19, 390x844 21:35, 1280x720 22:29 (all after the build, so they show this `lesson.json`); `script.md` 22:44. The writer's account (`writer-notes.md`, "final-check fixes") was checked against the files, not taken on trust.

**The three fixes**

1. Applied. `s02` option (B) say is now exactly the line asked for: "Ye option Assertion ko true maanta hai; non-durable word dobara padho, phir socho." (13 words, ends "phir socho"; subtitle "This option takes the Assertion as true; read the word non-durable again and think again."). It no longer seems to call the Assertion true, and "too" is gone from it. Clip `s02_w1` was recorded again (speech check clean) and `script.md` carries the new line.
2. Applied. `figures.goods` has `viewBox="0 -26 400 190"`. In `360x640-wrong/12_1-0-end.png` the "Earlier boards · 2" pill sits in the new empty band above the figure, and "Household's car" and "Firm's car" are fully clear of it. The same holds in `1280x720/09_1-0-end.png`. At 390x844 (`09_1-0-end.png`) the pill sits on the part heading "CHECK A, CH…", as in the first check: it is the shared player, on a heading, and not counted. `fig_goods.py` was not run and is stale: it draws an older figure (household / firm / milk, `fig_goods.svg`), while the lesson's figure lives only in `lesson.json`. Nothing on screen comes from it. See the housekeeping note below.
3. Done. `validate.py c12-eco-national-income-01`, run now: PASS, 0 errors, 0 warnings, pattern T A:mcq T, about 1.2 min of speech. `compare`: 0 errors (19:50). `test/*/report.json` at all three sizes: finished; errors, overflow, hidden, sizeChanges, figure, tapWarnings and figcut all empty.

**The ask, judged again**

| Scene | Kind | On the board and said before it | Verdict | Why |
|---|---|---|---|---|
| s02 | mcq, the paper's 4 options (`paper: true`) | The question card with A and R; underlines on "regardless of whether they are used by households or firms" and "different end users". Sir has read A ("cars and refrigerators are non-durable, whoever the user is") and R. Hook and intro: "One word in this question decides the mark." No figure, no Check A or Check R, and no highlight on "non-durable" before the answer | pass | It is the paper's own question with its four options, letters and order. The key (D) matches the teachers' answer in `question.json` and the chapter: consumer durables and capital goods both last long, so A is false and R is true. The slip it catches is real: a student who reads "non-durable" as "durable" picks (A). Feedback: praise "Bilkul! Cars kai saal chalti hain: Assertion false, par Reason true." (11 words). Nudges for (A), (B) and (C) are 11, 13 and 15 words, each ends "phir socho", and each points to the word without giving the letter. The hint ("Read every word of the Assertion: is all of it true?") does not name the word. The card prompt says what to tap and how many. The outsider note of the first check stands: the paper built the question this way. |

No number to recompute: the lesson has no arithmetic. The answer line "Answer: (D) Assertion (A) is false, but Reason (R) is true." (1 mark), Check A and Check R are in the teachers' words.

**Screens looked at.** Sheets of 360x640-wrong (0, 1), 1280x720 and 390x844. Singly: `360x640-wrong/04_ask-s02.png`, `12_1-0-end.png` and `13_end.png`, and `1280x720/09_1-0-end.png` and `10_end.png`.
- Ask card (`04_ask-s02.png`): all four paper options are fully visible, with letters A–D and the prompt "Judge A and R: tap one of the 4 options". Only the options look tappable. The question is in the box above the card and stays one swipe up.
- The figure is clean: two labelled boxes, equal life bars, "Consumer durable" / "Capital good", and a bracket reading "both durable, different end users". There are no clip-art people, and the colours mark the two end users. No draft tag and no Devanagari on any screen.
- End (`360x640-wrong/13_end.png`, `1280x720/10_end.png`): the end board starts at the top with "One flipped word: option (D)". The model answer reads "Answer: (D) Assertion (A) is false, but Reason (R) is true. ✓ 1 · Marks: 1 of 1". Nothing is cut at the right edge, and the answer is complete for a 1-mark A-R question. Both shots are taken while Sir is saying the end line, so only the first remember point is written yet.
- No screen fault.

**Polish, not blocking**
- Housekeeping: `fig_goods.py` and `fig_goods.svg` in the lesson folder draw the old figure. Running `fig_goods.py --write` would bring that figure back. Delete them, or make the script draw the figure in `lesson.json` (with the new viewBox).
- The (C) nudge "Ye bhi…" from the first check is unchanged (spoken only; it reads oddly only when (C) is the first tap).

Verdict: PASS
