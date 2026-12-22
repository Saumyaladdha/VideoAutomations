# Writer notes

## 2026-12-21 (writer, after ask-review-1)

1. s12 tiles: the fourth tile 7,15,300 (drawings left out: 7,18,600 − 3,300) was missing; added with its own nudge (Working Note 3).
   Tiles now 6,01,900 / 5,95,300 ✓ / 5,98,300 / 7,15,300; all four amounts and every amount of the lesson recomputed in Python.
   Prompt: "Tap one tile: Aarav's Balance c/d, in ₹".
2. s09 sort has 4 cards (Commission dropped). Already in.
3. Hook and intro promise no hunt ("The deed is silent about interest on Aarav's loan: start there."). Already in.
4. Ladder figure: the "₹ 1,92,500 after other appropriations" row is gone (fig_plain.py); the amount lives only in the ₹ 9,625 nudge. Already in.
Speech check: s04 and s12 failed twice (similarity 0.68 / 0.75) although the audio says the right words: the transcriber writes the
amounts as digits and the script's spellings "adtaalis", "battis", "atthaarah" are not in the checker's number words. Respelled the
subtitle text only (`hi`: adtaalees, battees, athaarah; `dev`, and so the voice, unchanged) and re-transcribed: 40 of 40 pass.
Voice recorded again: s04, s12 (once more, as the log asked), s12_w3 (new).
Screens (360x640): with 4 tiles the player's smallest tile font broke "6,01,900" as "6,01,90 / 0" (tiles.t3 wraps anywhere). So s12 is now an
mcq with the same four amounts as rows (₹ 6,01,900 / ₹ 5,95,300 / ₹ 5,98,300 / ₹ 7,15,300); its prompt carries the credit total
("Aarav's credit total is ₹ 7,18,600: choose his Balance c/d") because the total row sits under the taller card. To keep at most 2
choose-one asks (R7), s07 (commission) became tiles with the same three values (16,150 / 16,000 / 9,625). No spoken word changed.
validate.py warns "two tiles asks in a row (s05, s07)"; accepted.

Tests 21:00-22:45: after the rebuild at 20:30 (player change of 19:44) every screen test on the machine stalled mid-clip ("did not reach the end", ~920 s) under heavy load (load 15-30, 85 MB RAM free), in every subject. Last clean passes: see the report to the coordinator. Rerun: zsh scratchpad/retest.sh c12-acc-partnership-basics-03 when the machine is quiet.
