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
