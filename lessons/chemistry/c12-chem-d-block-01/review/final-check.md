# Final check · c12-chem-d-block-01

1 mark · MCQ in a lab story · "Yellow turned orange" · checked 21 Dec 2026, about 19:10.
Independent check; nothing was edited except this file.

What was judged: `lesson.json` (saved 17:42), `index.html` (built 18:46), screenshots `test/360x640-wrong/` (18:56, current), `test/390x844/` and `test/1280x720/` (17:49: taken after the last change to `lesson.json`, but before the 18:46 build).

## The ask

| Scene | Kind | On the board and said before it | Verdict | Why |
|---|---|---|---|---|
| s01 | mcq, the paper's four options (A to D) | Figure: the tube, the K₂CrO₄ (yellow) bottle, the liquid now labelled "orange", "a few drops : ?". Sir: the pour, the colour change, the drops, "which liquid were those drops?". Hook and intro say only that the colour is the clue. | pass | Nothing names acid, H⁺, pH or dichromate before the ask (the Cr₂O₇²⁻ label and H⁺ appear only in the praise). Methyl orange is a live trap for anyone who has not read the chapter. One right answer, (D), same as the teachers' answer. It is the 1 mark. |

Checked and right:
- Option letters, order and words are the paper's. Sir names "option D, HCl solution" by words and letter.
- 2CrO₄²⁻ + 2H⁺ → Cr₂O₇²⁻ + H₂O balances in atoms (Cr 2, O 8, H 2) and in charge (−2 on each side); it is NCERT's equation and the teachers' line.
- The three nudges are true (NaHCO₃ solution is basic and chromate stays yellow; OH⁻ turns dichromate back to chromate; methyl orange is only an indicator), 12 to 15 words, each ends "phir socho". Praise is 13 words. The idle hint names dichromate but not the medium.
- No confidence step (`bet` is not used), no guessing ask.
- As typeset on the screenshots: K₂CrO₄, CrO₄²⁻, Cr₂O₇²⁻, 2H⁺, H₂O all have the right subscripts and charges (`15_1-1-s03.png`, `10_0-0-ask.png`).

Earlier review (`ask-review-1.md`): fix 1 applied (the "depends on pH" line and Sir's NCERT sentence are now the first line of s02, after the ask). Fix 2 applied (Cr₂O₇²⁻ is shown only in the praise). Fix 3 respected (longest talk 42 s).

## Screen faults

1. `360x640-wrong/03_ask-s01.png`, `05_hidden.png`, `07_ask-s01.png`, `09_hidden.png`: **option D is still not fully visible at 360x640.** All four options can be read and tapped, and the words "HCl solution" are complete, but the bottom edge of row D (its border and shadow, about 3 px) is cut by the strip above the control buttons. `report.json` lists it: `hidden: ["card: DHCl solution", "card: DHCl solution✓"]`. At 390x844 and 1280x720 the four rows are complete. The cause is the height: option (A) needs two lines, so four rows plus the prompt bubble are a few pixels taller than the card allows on the smallest phone.
2. `360x640-wrong/10_0-0-ask.png`, `390x844/04_1-0-s02.png`: **the test tube is drawn empty while its label says "orange Cr₂O₇²⁻".** One screen earlier (`390x844/03_after-s01.png`) the orange liquid is there. It disappears in the copy of board 1 that is shown while the lesson moves to "The answer in the exam". It is on screen only during that move, but it is the moment the answer is revealed. The liquid is the only part of the figure drawn inside a clip-path group, which is the likely cause.
3. `360x640-wrong/03_ask-s01.png` (small): between the figure and the ask card a strip of the question card shows half a line of text ("clean and contained a few drops of some"), cut through the middle. The question itself is one tap away (the page icon), so this is untidy, not misleading.

Not faults: the end screenshots (`360x640-wrong/16_end.png`, `1280x720/09_end.png`, `390x844/08_end.png`) were taken while the two "remember" lines were still being written, so the settled end screen is not in any screenshot. From the widths, line 2 ("Yellow CrO₄²⁻ + acid : orange Cr₂O₇²⁻") fits: at 1280x720 it has reached "orange Cr" with room left. The model answer card shows "Answer : (D) HCl solution ✓ 1 · Marks: 1 of 1", which is the complete exam answer for a 1-mark MCQ; the reason and the equation are on the board above it. No Devanagari, no draft tag. The figure is a plain test tube and a reagent bottle, colours used for the two solutions only.

## The numbers

- `validate.py`: PASS, 0 errors, 1 warning ("the lesson should open with Sir talking, not with an ask": the lesson does open with Sir's intro line; the ask comes at 12 s).
- Voice 54 s of 75 s; 1 ask (1 or 2 allowed); first ask at 12 s; longest talk 42 s.
- `report.json` at all three sizes: finished, no errors, no overflow, no size changes, figure clean. `hidden` is clean at 390x844 and 1280x720 and **not clean at 360x640** (fault 1).

## Fixes

1. **Option D at 360x640 (needed).** The lesson cannot fix this by itself: the paper's wording of option (A) must stay, and the prompt is already one line. In the shared player, in the small-phone block (`@container phone (max-height:720px) or (max-width:375px)` in `pipeline/player/player.css`), give the option list about 10 px more: reduce the height of a one-line prompt bubble (it is 67 px tall for one line of text; 48 px is enough) or the gap between option rows. Then run the 360x640 test again and confirm `hidden` is empty and row D shows its bottom border. This also fixes the same shaved last row on other four-option cards with a two-line option.
2. **The empty tube (needed, small).** In `fig_tube.py`, draw the liquid without a clip-path: replace the clipped rectangles of `st1` and `st2` by a path with the inside shape of the tube, `M176 82V128A24 24 0 0 0 224 128V82Z`, with the same fills (#FFD93B, #F28C1E) and the same `data-p` names and classes. Rebuild, then look at the screen just after the answer and at "Earlier boards · 1": the tube must stay orange in both.
3. **Optional.** The note "CrO₄²⁻ ⇌ Cr₂O₇²⁻ : depends on pH" is an unbalanced line on the exam copy, directly above the balanced equation. Writing it as "CrO₄²⁻ and Cr₂O₇²⁻ interconvert : depends on pH" keeps NCERT's words and leaves only one equation on the copy. No voice change.

The ask, the chemistry and the exam copy are right. The lesson goes back only for the two screen faults.

Verdict: FIX

## Re-check after the fixes

Checked 21 Dec 2026, about 19:30, by a fresh agent that did not write or review this lesson before. Nothing was edited except this file (running `validate.py` rewrote `validate.json`, as it always does).

What was judged: `lesson.json` and `index.html` (both 19:22), screenshots at all three sizes (19:22 to 19:23, taken after that build, so current), `review/writer-notes.md` (its claims checked below, not taken on trust).

### The fixes from the first check

1. **Option D at 360x640: done.** `360x640-wrong/02_ask-s01.png`, `04_0-0-ask.png`, `06_after-s01.png`: row D is whole, with its bottom border and shadow, and there is a clear gap above the control strip. `report.json` has `hidden: []` at all three sizes.
2. **The empty tube: done.** `lesson.json`, `index.html` and `fig_tube.svg` contain no `clipPath`; `st1` and `st2` are drawn as the path `M176 82V128A24 24 0 0 0 224 128V82Z`. In `360x640-wrong/07_1-0-s02.png` (board 1 kept as "Earlier boards · 1" while the lesson moves to "The answer in the exam") and in `06_after-s01.png`, the tube is orange, with "orange Cr₂O₇²⁻" and "a few drops : H⁺" beside it.
3. **The copy line (optional): done.** The line now reads "CrO₄²⁻ and Cr₂O₇²⁻ interconvert : depends on pH". It fits on one line at 360x640 (`10_1-1-s03.png`), and the only equation on the copy is the balanced one.

### The ask, judged fresh

| Scene | Kind | On the board and said before it | Verdict | Why |
|---|---|---|---|---|
| s01 | mcq, the paper's (A) to (D) | Figure: the empty tube, then the K₂CrO₄ (yellow) bottle, the pour, the tube turning orange (label "orange" only), "a few drops : ?". The question card, with the story underlined. Sir: the pour, the colour turning orange, the drops already in the tube, "which liquid were those drops?". Hook and intro: "the colour is the clue". | pass | The student has to know that orange means dichromate and that chromate becomes dichromate in acid. Nothing on screen or in speech names acid, H⁺, pH or dichromate before the tap: Cr₂O₇²⁻ and H⁺ appear only after a right answer (`ok:1.1`, `ok:1.15`). An outsider is drawn to methyl orange; NaHCO₃ and NaOH are the real "base" slips. One right answer, (D), the teachers' answer. The prompt can be understood without sound; the praise is 12 words; the three nudges are 13 to 16 words and end "phir socho"; the hint names dichromate but not the medium. No confidence step and no guessing ask. |

Rechecked: 2CrO₄²⁻ + 2H⁺ → Cr₂O₇²⁻ + H₂O balances in atoms and in charge (−2 = −2). The answer line and option letter match `question.json`.

### Screens

- No screen fault found. The ask screens (`360x640-wrong/02_ask-s01.png`, `05_ask-s01.png`, `1280x720/02_ask-s01.png`) show all four options whole and the figure clear of the card. The exam copy (`10_1-1-s03.png`) has the reason, the equation, the "therefore" line and "Answer : (D) HCl solution ✓ 1".
- End screen, settled: `360x640-wrong/12_end.png` and `1280x720/09_end.png` show the title, then the model answer "Answer : (D) HCl solution ✓ 1 · Marks: 1 of 1", then both remember lines in full. Nothing is cut at the right edge. This is the complete answer to a 1-mark MCQ.
- No Devanagari and no draft tag on any screen.

### The numbers

- `validate.py` (run again at 19:25): PASS, 0 errors, 2 warnings. The first warning is a 47-character line in s02; on screen it fits on one line. The second, "open with Sir talking", is a false alarm: the intro line plays first and the ask opens at 12 s.
- `compare.json`: 0 errors, 1 warning (no signature interaction). This lesson is a 1-mark MCQ that uses the paper's own options, so no ask or screen fault follows from it.
- `report.json` at 360x640 (wrong answers first), 390x844 and 1280x720: finished, and `errors`, `overflow`, `hidden`, `sizeChanges` and `figure` are all empty.
- Voice 54 s of 75 s; 1 ask (1 or 2 allowed); first ask at 12 s; longest talk 42 s.

### Polish (does not block, nothing to fix in this lesson)

- In the shared player, the strip of the question card between the pinned figure and the ask card shows a line of text cut through the middle (`360x640-wrong/02_ask-s01.png`, `1280x720/02_ask-s01.png`). The question is one tap away, so this misleads no one. It belongs in `pipeline/KNOWN-ISSUES.md`.
- The praise clip `s01_ok` has 6.5 s of speech. R8 allows about 6 s, so it is half a second over. The C11 row of the checks table says `validate.py` tests "praise over 6 s", but the code does not test it.

Verdict: PASS
