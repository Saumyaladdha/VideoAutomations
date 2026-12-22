# Writer notes · c12-chem-carbonyl-01

## 21 Dec 2026, about 19:25 (fixes from final-check.md)

1. s03 is now `"kind": "tiles"` with the same prompt, options, nudges, praise and hint; no letters on the card. "C₆H₅COONa" fits its tile whole at 360x640 (`360x640-wrong/12_ask-s03.png`); options not reordered.
2. s02: clip recorded again with "C_8H_8O ek aldehyde par bhi fit hota hai; Tollens' test use hatata hai." / "C_8H_8O fits an aldehyde too; Tollens' test rules it out." (dev matches). Speech check: 0 wrong. Voice 137 s of 150 s.
3. s06: the line "–CH_3 → –CI_3 : substitution of 3 H by I" is now at "ok:0.3"; it is written only after the answer (`360x640-wrong/27_after-s06.png`).
4. End card at 1280x720: the formulas carry word joiners after the bonds, so H₂N–NH–C₆H₃(NO₂)₂ and C₆H₅C(CH₃)=N–NH–C₆H₃(NO₂)₂ stay whole; lines break only at "+" and at the arrows (`1280x720/24_end.png`).

Checked `make_lesson.py` gives the same `lesson.json` byte for byte. validate 0 errors (warnings: the false "space before a unit" on C₆H₃(NO₂)₂, two tiles asks in a row (s03, s06, which fix 1 brings), "open with Sir talking"); compare 0 errors (warning: sort in 2 of 4 Chemistry lessons). Kinds: sort, tiles, tiles; choose-one 0 of 3.
Not done: final-check small faults 4 (hydrazone atom labels about 9 px at 360x640) and 5 (question line half under the pinned figure in s04) were not listed as fixes and are not one-line changes.
