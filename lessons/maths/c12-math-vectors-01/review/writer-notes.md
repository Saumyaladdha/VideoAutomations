# Writer notes: c12-math-vectors-01

## 21 Dec 2026, 19:40 (fixes after final-check.md)

- Final check fix 1 (s03 idle hint): already in from the previous writer (hi/dev/en as the reviewer wrote them); s03_hint was recorded at 19:13 and the speech check passed (0 wrong). Not recorded again.
- Final check fix 2 (end Model answer): already in: "answer": true on the s01 "Let …" line, the s04 "Position vector of R …" line and the four "=" lines of s05. The end block now starts "Let p⃗ = …" (checked on `test/360x640-wrong/19_end.png`).
- Final check fix 3 (s05 side workings in brackets): already in: "(2q⃗ = 2(4î−ĵ+5k̂) = 8î−2ĵ+10k̂)", "(1⋅p⃗ = î+2ĵ−k̂)", "(î : 8+1 = 9, ĵ : −2+2 = 0, k̂ : 10−1 = 9)". validate.py warns "three or more = on one line" for the last one (the reviewer's own form); left as a warning.
- New (screen only, no voice): after the player change of 19:10 to 19:22 the s03 examine block no longer fitted between the figure and the card at 360x640: line 1 and its ✓ / ✗ were half under the pinned figure. `fig_route.py`: the figure is 32 units shorter (O at y 112, H 150), labels p⃗ and q⃗ moved so the small arrow over each keeps 10 units from its line, R's letter raised 6 units off the arrow to Q. The script's own layout checks pass. Now all three rows and their buttons are whole above the card.
- Polish seen, not changed (shared player): in the end card's remember point 1 the arrow over q renders like an accent at that small size.

## 22 Dec 2026, evening: the whole 4-mark case (teachers' second review)

The Maths teacher: "Question incomplete hai … (i) or (ii) part question me given hi nahi hai" and "Bas first or last step likhne ke full marks kar rakhe hai". The lesson is now the bank's whole Case Based Q3 (`data/sme-cbq/raw/maths.recovered.txt`, Chapter 10): (i) PQ 1 · (ii) M 1 · (iii) (a) R 2 OR (iii) (b) S 2. Same lesson id.
- question.json and this lesson's entry in `data/picks/maths.json`: marks 4, type "Competency Based – Case Based Question", qno "Chapter 10 · Case Based Q3", every part with the OR line, every model-answer line in the bank's words (only the fraction markup differs, as before). The bank prints no marks; the record puts the CBSE split (1, 1, 2, 2) on the last line of each part, and `marks_note` says how the lesson spreads them.
- T3: ½ a line. (i) PQ = q − p ½, = 3î−3ĵ+6k̂ ½. (ii) Position vector of M = (p+q)/2 ½, = 5/2 î+1/2 ĵ+2k̂ ½. (iii) (a) formula ½, substitution ½, (9î+0ĵ+9k̂)/3 ½, = 3î+3k̂ ½ (the "Hence" line keeps `answer: true`, no mark). (iii) (b) formula ½, substitution ½, (8−1)î+(−2−2)ĵ+(10+1)k̂ ½ (a working line the bank does not print, added so the 2 marks sit on four lines), = 7î−4ĵ+11k̂ ½.
- T4: (iii) (b) is part "iiib" with "alt": "iiia", section "external" (s07 cell ask, s08 the copy), figure `ext`.
- Asks: (i) tiles (find PQ; wrong: p − q, p + q; three tiles, since four vectors wrapped inside their tiles at 360 px); (iii) (a) mcq (option B is now two-thirds of PQ, 2î−2ĵ+4k̂: the mid-point became part (ii)'s answer) and examine (unchanged); (iii) (b) cell (S's formula: numerator by row, denominator by column). (ii) has no ask: the average of two vectors is not a chapter step; Sir names the trap (q − p)/2.
- Figure: `pq` and `M` added to `route`; `pq` is hidden when (ii) starts and `pq`, `M` when (iii) (a) starts (the figure keeps its parts from section to section; the first test showed M under the r label). New figure `ext`.
- Copy check: every marked "=" line has `check_text`, because the player gives a "= …" line the left side of the last written line with "=", which here is a bracketed side note ("(k̂ : 5−(−1) = 5+1)" became the label of PQ's answer). Shared-player fault, reported, not changed.
- Recorded again: intro, s01, s01a (+ ok, w0, w1, hint), s01b, s01c, s02, s02_w1, s07 (+ ok, hint, w0 to w4), s08. Speech check: 34 of 34 pass.
- Variety warnings left: a cell ask is in 2 of the 3 Maths lessons (budget 1 in 3); it is only in the OR part.
