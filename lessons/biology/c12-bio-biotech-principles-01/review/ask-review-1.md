# Ask review 1: c12-bio-biotech-principles-01 (2 marks, palindrome and EcoRI, Board 2026)

State reviewed: `lesson.json` as on disk 21 Dec 2026, 17:26 (rules 2). Reviewer did not write the lesson. (At 17:27 the writer changed only three board timings in s04; the findings below are the same.)

## Every ask

| Scene | Kind | Prompt | Outsider test |
|---|---|---|---|
| s02 | tiles (2) | "Read the lower strand as you read 5′– GAATTC –3′. Tap the result." | FAIL. The hook ("do they read the same?") and the intro tell the student the two strands read the same, and the prompt itself says 5′ to 3′. With two tiles, one of them the printed line CTTAAG, the tile that repeats the upper strand is the only plausible one. What is left is reading six printed letters from the other end. |
| s04 | two (Riya, Aman, Neither) | "Whose cuts are EcoRI's cuts? Tap Riya, Aman or Neither." | PASS. Nothing on the board says where EcoRI cuts. It needs "between G and A, the same two bases on both strands"; Riya (lower cut straight below the upper one) and Aman (cuts at the centre) are real mistakes, and "Neither" is right. |

Checks: (a) and (b) match the teachers' answer; the points of (b) are the teachers' lines. EcoRI cuts 5′–G|AATTC–3′ and 3′–CTTAA|G–5′: right. The nudges on Riya's and Aman's copies are true. The MALAYALAM caution is NCERT's own. Praise, nudges and sentences are inside the limits; every nudge ends "phir socho". The end is 25 words, about 10 s: at the limit.

## Fixes

1. s02 (fails): take away the giveaways, so the student, not the screen, decides the reading direction. (a) The hook and the intro must not say the strands read the same. Hook: "Two strands, one name. The name comes from how you read them." Intro: "Board 2026, 2 marks: pehle dono strands sahi direction me padho." (b) The prompt must not carry the 5′→3′ cue: "Read the lower strand in the same orientation as the upper strand. Tap what you get (one of 2)." Two tiles can stay: CTTAAG is the real mistake (read from the left), and an outsider who follows the left-to-right arrow now picks it and is wrong.
2. s02, the stronger replacement (preferred, because reading six letters is still light work for Class 12): test the trap Sir names in s03 ("not one strand read backwards"). Prompt: "Which of these is another such sequence? Tap one of the 3 (upper strand shown, 5′→3′)." Options, checked in Python: AAGCTT (right: its partner strand read 5′→3′ is also AAGCTT); GATTAG (reads the same backwards on one strand, the MALAYALAM mistake; partner strand reads CTAATC); GAAGAA (a repeat; partner reads TTCTTC). Sir then shows the same test on the question's own site.
3. s01, Sir reads out six letters ("G, A, A, T, T, C") that are printed on the screen. Use the line to set the task instead: "Is sequence ka naam (a) ka half mark hai: dono strands padhkar hi milega."
4. End: 25 words is at the 10 s limit. Drop "inhe DNA ligase jodta hai" from Sir's line; the end card already says it.

Verdict: FIX
