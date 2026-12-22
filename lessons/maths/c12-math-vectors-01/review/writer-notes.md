# Writer notes: c12-math-vectors-01

## 21 Dec 2026, 19:40 (fixes after final-check.md)

- Final check fix 1 (s03 idle hint): already in from the previous writer (hi/dev/en as the reviewer wrote them); s03_hint was recorded at 19:13 and the speech check passed (0 wrong). Not recorded again.
- Final check fix 2 (end Model answer): already in: "answer": true on the s01 "Let …" line, the s04 "Position vector of R …" line and the four "=" lines of s05. The end block now starts "Let p⃗ = …" (checked on `test/360x640-wrong/19_end.png`).
- Final check fix 3 (s05 side workings in brackets): already in: "(2q⃗ = 2(4î−ĵ+5k̂) = 8î−2ĵ+10k̂)", "(1⋅p⃗ = î+2ĵ−k̂)", "(î : 8+1 = 9, ĵ : −2+2 = 0, k̂ : 10−1 = 9)". validate.py warns "three or more = on one line" for the last one (the reviewer's own form); left as a warning.
- New (screen only, no voice): after the player change of 19:10 to 19:22 the s03 examine block no longer fitted between the figure and the card at 360x640: line 1 and its ✓ / ✗ were half under the pinned figure. `fig_route.py`: the figure is 32 units shorter (O at y 112, H 150), labels p⃗ and q⃗ moved so the small arrow over each keeps 10 units from its line, R's letter raised 6 units off the arrow to Q. The script's own layout checks pass. Now all three rows and their buttons are whole above the card.
- Polish seen, not changed (shared player): in the end card's remember point 1 the arrow over q renders like an accent at that small size.
