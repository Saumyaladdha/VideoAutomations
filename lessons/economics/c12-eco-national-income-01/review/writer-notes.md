# Writer notes

## 2026-12-21 (ask-review-1 check, rebuild, tests)

Checked every fix of review/ask-review-1.md against lesson.json on disk:
1. Paper's MCQ asked right after Sir reads A and R (s02, first ask at about 19 s); no life bars, no "Consumer durable / Capital good" labels before it. The figure, Check A, Check R and the answer line come after the answer (s03). Nudges for (A), (B), (C) point to the Assertion's word "non-durable". Already in.
2. The s02 warm-up sort is gone: one ask for 1 mark. Already in.
3. Praise is word + reason: "Bilkul! Cars kai saal chalti hain: Assertion false, par Reason true." Kept as recorded (the reviewer's wording adds "option D"; the reason is the same, so no clip was recorded again).
4. Sir says Check A and Check R (s03, four sentences). Already in.

Changed now (screen text only, no voice):
- Ask prompt "Choose your option" -> "Judge A and R: tap one of the 4 options" (R4: the card says what to tap and how many).
- Section title "Read A and R, choose the option" -> "Read A and R" (the heading read "Read A and R, choose the option · Choose the option").

Option (D) cut off at 360x640 and 1280x720 (test 19:00-19:02, hidden=1): gone after the rebuild with the current shared player (the "xl" card now fits all four paper options); confirmed in 360x640-wrong/02_0-1-ask and 1280x720/03_ask-s02. Paper options unchanged.

Seen, not a lesson fault: at 360x640, as the board moves to the end, the "Earlier boards · 2" pill sits over the top labels of the pinned figure ("Household's car", "Firm's car") (360x640-wrong 10_1-0-end). Shared player.

After the last build (19:33): validate 0 errors; compare 0 errors; tests 390x844, 360x640 --wrong, 1280x720 all PASS (0 errors, overflow, hidden, size changes, figure). script.md exported.

## 2026-12-21 (final-check fixes)
1. s02 nudge for (B) replaced with the checker's line ("Ye option Assertion ko true maanta hai; non-durable word dobara padho, phir socho."); clip s02_w1 recorded again.
2. figures.goods in lesson.json: viewBox "0 0 400 164" -> "0 -26 400 190" (26 units free above the two top boxes for the "Earlier boards" pill). fig_goods.py was NOT changed or run: it is stale, it draws the older household/firm/milk figure (fig_goods.svg), not the two-box figure in lesson.json. Running `fig_goods.py --write` would put the old figure back. Do not run it.
3. validate, compare, voice (s02_w1 only), speech check, build, three tests, script.md.
Polish (C nudge "Ye bhi…") skipped: it is a spoken change, not screen text.

Final state: all three tests PASS (360 at 21:19, 390 at 21:35, 1280 at 22:29; build 20:45).
