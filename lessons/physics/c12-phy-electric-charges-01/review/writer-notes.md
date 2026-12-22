# Writer notes

## 21 Dec 2026, about 19:30: fixes from `review/final-check.md`

All changes made in `reshape_rules2.py` and `fig_car.py`, then the scripts were run, so `lesson.json` matches them.

1. s03, card 2: "The charge stays on the outer surface of the metal body." became "The charge flows only over the outer surface of the metal body." (still `true`). Same change in `plan.md`. It fits on two lines at 360x640 (`test/360x640-wrong/11_after-s03.png`).
2. s03 `ok_say`: "Dekho, charge outer surface se ground me gaya: tyres ya earthing ka role nahi." / "See, the charge went to the ground over the outer surface: tyres and earthing play no part." Clip `s03_ok` recorded again: 5.56 s, 14 words, speech check passes.
- Polish, figure: `mood='surprised'` dropped from the person in `fig_car.py` (plain face now); `fig_car.py --write` checks pass.
- Polish not done: the lone "A" on the third line of the answer at 1280x720 is the player's line-breaking; changing the answer's words for it is not worth it.

Checks: `validate.py` 0 errors, 1 warning (C8, the teachers' Check A / Check R / Link layout). Three screen tests (19:23–19:24) finished with errors, overflow, hidden, sizeChanges, figure empty.
