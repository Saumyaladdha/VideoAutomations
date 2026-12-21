# Screen review, round 1: c12-pol-bipolarity-01

Reviewer: screen-reviewer (fresh agent, did not write the lesson).
Looked at: `test/360x640-wrong/sheet0.png`, `sheet1.png` (19 screens, wrong answer first), `test/390x844/sheet0.png`, `sheet1.png` (16 screens), `test/1280x720/sheet0.png`, `sheet1.png` (16 screens). Single screenshots opened where the sheet was unclear: `360x640-wrong/06_1-0-ask.png`, `17_after-s03.png`, `18_end.png`.
Earlier rounds: none (no `review.md`, no `review/` files before this one).

## Test runs (report.json)

| Run | Finished | Errors | Overflow | Hidden | Size changes | Asks found |
|---|---|---|---|---|---|---|
| 1280x720 | yes | 0 | 0 | 0 | 0 | 2 of 2 |
| 390x844 | yes | 0 | 0 | 0 | 0 | 2 of 2 |
| 360x640 (wrong first) | yes | 0 | 0 | 0 | 0 | 4 taps (2 wrong, 2 right) |

## Screen by screen

- **Question card (s01; 360 `00`–`04`, 390 `00`–`04`).** The full card (stem, four events, four options) fits in about 55% of the 360x640 board; nothing is pushed off. The highlight on "chronological order" and the underlines on "choose the correct option", "became", "broken" sit on their words and do not collide with the next line. No Devanagari anywhere. ✓
- **Part 2 start (360 `04_0-0-ask`, `05_1-0-s02`).** The heading "2 Arrange, then pick the option" appears below the card, then the board pages with "Earlier boards · 1"; the slots block "Oldest first" stands alone at the top. Light screen. ✓
- **Order ask (s02; 360 `06`–`11`, 390 `07`–`08`).** The four tiles fit on one line each at 360 wide. `06_1-0-ask` catches the card mid-opening (4th tile clipped); by `07_ask-s02` the board has glided and all four tiles show under the four empty slots. No years are on screen before the ask. Wrong taps (360 `08`, `09`) give red nudges and the slots stay empty. ✓
- **Slots filled + year chain (s02 ok; 360 `11`, `12`; 390 `08`, `09`).** All four rows level, one line each. The chain `1917 → 1985 → November 1989 → December 1991` wraps: at 390 it breaks after the last arrow (`… November 1989 →` / `December 1991`), which reads well; **at 360 it breaks between "December" and "1991"** (360 `12_1-0-s02-ok`, `13_1-1-s03`, `14`–`17`). A month torn from its year is a bad wrap and it stays on screen for the whole of s03. ✗ (fix 1)
- **s03 heading (360 `13_1-1-s03`; 390 `10`–`12`).** The part heading reads "ARRANGE, THEN PICK THE OPTION · THE OPTION": the scene title "The option" repeats the end of the part title, so the heading stutters, and at 360 it wraps onto two lines. ✗ (fix 2)
- **MCQ ask (s03; 360 `14`–`17`, 390 `12`–`13`).** The card sits under the copy; the four slots and the year chain stay visible above it, so the student can match the option against the copy. Options are one line each, no wrap. The answer line is written only at `ans` (`17_after-s03`): "Answer: (B) (ii), (i), (iii), (iv)" with the tick-1 at the right, one line at 360 (34 characters). Nothing gives the answer away before the ask. ✓
- **End (360 `18_end`; 390 `14`, `15`).** Board pages ("Earlier boards · 2") to the title "Gorbachev first, then the Wall" and two remember lines; both fit on one line at 360 ("2. Match the full string, not only its ends" is mid-write in the shot but has room). The end card "Russia took over the USSR seat in the UN" (`card_at` 2.55) does not appear in any test shot, so its fit could not be checked; the video reviewer should look at it.
- **1280x720.** Same column layout as the phone runs; nothing cut or crowded.
- **Jumps / vanished lines.** None: each page turn goes through "Earlier boards", the slots keep their size when the card opens (sizeChanges = 0).

## Note for the content reviewer (not a screen fix)

The slot line reads "(i) Gorbachev became **Gen.** Secretary"; the guide's copy (`guide.md` §2, Q1) writes "General Secretary". At 360 the abbreviated line already runs almost to the right edge of the slot, so if the full words are restored, check that the line still fits in one row (for example "(i) Gorbachev became General Secretary" without "Mikhail") or that the slot wraps cleanly.

## Fixes

1. **s02, `ok:2.1` write (the year chain): stop "December 1991" splitting at 360.** Replace the one `write` with two `write` lines, both blue: `1917 → 1985 → November 1989 →` (at `ok:2.1`) and `December 1991` (a beat later, e.g. `ok:2.6`, as Sir says "December unnees sau ikyaanve"). This gives the same break at 360, 390 and 1280. (If the player keeps non-breaking spaces in `write`, `November 1989` and `December 1991` in the one line would also do.) Screens: 360 `12_1-0-s02-ok`, `13_1-1-s03`, `14`–`17`.
2. **s03 scene title: rename "The option"** so the heading does not repeat the part title (it now shows "ARRANGE, THEN PICK THE OPTION · THE OPTION" and wraps at 360). Use a short distinct title such as "Match all four" (or drop the scene title from the heading). Screens: 360 `13_1-1-s03`; 390 `10`–`12`.

Screen verdict: FIX
1. s02: split the year chain into `1917 → 1985 → November 1989 →` and `December 1991` so the month never separates from its year at 360x640.
2. s03: rename the scene title "The option" (e.g. "Match all four") so the heading no longer reads "… pick the option · The option" and wraps at 360x640.
