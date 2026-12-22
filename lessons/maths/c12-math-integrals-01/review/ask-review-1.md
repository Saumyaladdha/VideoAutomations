# Ask review 1: c12-math-integrals-01 (1 mark, Assertion–Reason)

State reviewed: `lesson.json` as on disk 21 Dec 2026, 17:26 (rules 2). Reviewer did not write the lesson.

## Every ask

| Scene | Kind | Prompt | Outsider test |
|---|---|---|---|
| s02 | tiles (3) | "By (R), the numerator √(10−x) of I becomes: tap a tile" | PASS. The board has only I and "x is replaced by a+b−x"; the student must take a and b from the limits and substitute. Wrong tiles are computed mistakes: √(2+x) is b−x in place of a+b−x; √(10−x) is no change. |
| s04 | mcq, the paper's 4 options (bet) | "Judge (A) and (R), then tap the correct option" | PASS (narrow). The board stops at 2I = 6, so the student must halve it (option D is the 2I trap) and decide whether R explains A. It is the paper's own MCQ and the 1 mark. |

Checks: I = 3 confirmed in Python (numerical integral 3.0); √(2+x) confirmed as the b−x result; option letters and order match the paper; keyed (A) matches the teachers' answer; Sir names option A by its words. Praise, nudges and sentences are inside the limits; every nudge ends "phir socho". Every number Sir speaks is on the board.

## Fixes

1. s04, board (teacher: every step written): after "Adding (1) and (2)," the sum itself is never a line; only a small note says the fraction is 1. Write the line `2I = ∫_{2}^{8} {√{10−x}+√{x}/√{x}+√{10−x}} dx` and then `= ∫_{2}^{8} 1 dx`.
2. s02, prompt: say the action first and the count: "Replace x by a+b−x. What does the numerator √(10−x) become? Tap one of the 3 tiles."

Both are polish; neither blocks the lesson.

Verdict: PASS
