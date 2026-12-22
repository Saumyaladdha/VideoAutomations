# Ask review 1: c12-math-vectors-01 (2 marks, section formula)

State reviewed: `lesson.json` as on disk 21 Dec 2026, 17:26 (rules 2). Reviewer did not write the lesson.

## Every ask

| Scene | Kind | Prompt | Outsider test |
|---|---|---|---|
| s02 | examine (3 lines of Aman's copy) | "Mark each line of Aman's answer ✓ or ✗, then tap Done marking" | PASS, with one leak. No formula is on the board, and 2p⃗+1·q⃗ looks natural to an outsider, so line 3 needs the chapter. But the hook ("One number on the wrong vector…") and the intro ("number kis vector par lagta hai?") say what the slip is, and only line 3 has a number on a vector. |
| s04 | mcq (3) | "Simplify on paper, then tap the position vector of R" | FAIL. The board already shows = {2(4î−ĵ+5k̂)+1(î+2ĵ−k̂)}/(2+1), and the figure labels the vectors 2q⃗ and 1·p⃗. Only multiplying, adding and dividing by 3 are left: the same fault as "Divide by 3", one line earlier. The wrong options (2 on p⃗; external division) cannot come from this board, so only 3î+3k̂ is possible. |

Checks (Python): R = (2q⃗+p⃗)/3 = 3î+3k̂; 2 on p⃗ gives 2î+ĵ+k̂; external division gives 7î−4ĵ+11k̂; all as keyed. s05 writes every step Sir speaks (2q⃗, 1·p⃗, 2+1 = 3, each component sum, 9/3, 0ĵ dropped). The part ends with the Hence line; marks 1 + 1. Praise, nudges and sentences are inside the limits.

## Fixes

1. s04 (fails the outsider test): replace it. Make the calculation the first ask, as the prediction, before any formula is on the board. Board: the figure (no 2 and 1 on the vectors) and "Let p⃗ = …, q⃗ = …" only. Prompt: "Find R on paper with the section formula, then tap its position vector (one of 4)." Options, each a real mistake, all computed: 3î+3k̂ (right); 2î+ĵ+k̂ (the 2 put on p⃗); 7î−4ĵ+11k̂ (external division); {5/2}î+{1/2}ĵ+2k̂ (mid-point). The praise must not state the formula ("Sahi! Ab dekho, Aman ka mark kahan gaya"). Aman's copy then shows where the commonest wrong option comes from, and Sir writes s03 to s06 as now.
2. If the order cannot change: delete the s04 ask and let Sir write s04 and s05 (R7 allows fewer asks). Do not keep an arithmetic ask.
3. Hook and intro give away the examine ask. Use a neutral hook: "Aman lost a mark in this answer. Find the line." Intro: "Section formula, 2 marks: pehle Aman ki copy check karo."
4. s02, nudge on line 1 ends "phir dekho"; every nudge ends "phir socho".

Verdict: FIX
