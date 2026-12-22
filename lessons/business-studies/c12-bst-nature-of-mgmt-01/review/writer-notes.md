## 21 Dec 2026, 19:35 — fixes from final-check.md

1. Nudge for (B) is one sentence now: "Board par definitions dekho: on time kaam kis term ki definition me hai, phir socho." (16 words). Clip s01_w1 recorded again.
2. Hook: "A one-mark case: a deadline, a budget and four options. Two NCERT terms decide the option." (screen only).
3. fig_project.py: (a) the extra-cost box is filled solid in its border's crimson (`ln s4 t4`) and "+ ₹ 2,00,000" is centred under it (x = 246); (b) the viewBox starts at y = −18 (`TOP_PAD = 18`), so the "Earlier boards" tab no longer sits on "Planned: 6 months" at 360x640 (checked on 360x640-wrong/10_1-0-end.png). Written into lesson.json with `fig_project.py --write`.

Validate: 0 errors, 1 warning (as before). Tests at the three sizes: finished, all lists empty.

## 21 Dec 2026, 22:15 — fixes from the re-check

1. s01 asks the paper's MCQ cold: say = "Case padho: ek deadline, ek budget." / "Effective aur efficient alag terms hain; paper ka kaunsa option sahi hai?"; board = the question card only (0.05, "1 mark"). Prompt, options, praise, (A) and (D) nudges and hint unchanged.
   New (B) nudge, the fix's words split into two sentences so that no sentence is over 16 words (18 words in all): "Kaam on time hua, par cost zyada lagi." / "Kaunsa term time ka hai, kaunsa cost ka, phir socho."
   s02 say = the five lines of the fix. s02 board in the fix's order: fig; Effectiveness definition at 0.39 (on "effectiveness matlab"); flag 1.35; the effective proof line 1.45; stE 1.85; Efficiency definition 2.1; bud 3.05, out 3.3, extra 3.45; the not-efficient proof line 3.5; stN 3.9; answer line 4.2.
   Recorded again: s01 (8.5 s), s01_w1 (7.9 s), s02 (24.6 s). Speech check 9 of 9. validate: 0 errors, 1 warning (as before); voice 48 s of 75 s, first ask at 11 s, longest talk 37 s.
   Screen addition: `"focus": "time"` on the s01 ask. At 360x640 the four-option card covers most of the case window; focus scrolls the window to "…completed its project on time by outsourcing…, leading to an additional expense of ₹ 2,00,000", so the facts the student applies are in view above the card (360x640-wrong/03_ask-s01.png). It shows the case only, not the terms.
   End: on 360x640-wrong/14_end.png nothing is under the end card (model answer, "Marks: 1 of 1", XP). One earlier test run caught a frame (10_1-0-end) where the end card had risen over the s02 board before the board moved to the model answer; there the answer line was briefly under the card. That is the player's end transition (see the report), not the lesson's layout.
