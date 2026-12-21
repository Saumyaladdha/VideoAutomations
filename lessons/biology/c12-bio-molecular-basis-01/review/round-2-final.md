# Final review, round 2: c12-bio-molecular-basis-01

Biology · Class 12 · Ch 5 Molecular Basis of Inheritance · teachers' bank Q2 · Assertion–Reason · 1 mark
Reviewer: fresh final reviewer (did not write or fix this lesson). Covers examiner, content and screens for round 2.

Read: step09 README, examiner / content-reviewer / screen-reviewer briefs, `subjects/biology/guide.md` §2, §3, §7, `question.json`, `lesson.json`, `script.md`, `review/round-1-*.md`, `review.md` (Changes made, round 1).

## 1. Round-1 fixes: did they land?

| Round-1 fix | Landed? | Evidence |
|---|---|---|
| Screen 1 / Content 1: answer line hidden under the end card | Yes | New section 4 "Write the answer", scene s06, no figure: rowA (0.42), rowR (0.62), green wrapped "Correct option: …" with mark 1 (0.85), then a closing sentence. My own timed run at 1× from section 4 (scratchpad screenshots) shows the whole two-line answer with ✓ 1 on screen for about 3–4 s at 360x640, 390x844 and 1280x720 before the end card. |
| Screen 2: rows A and R never visible together | Yes | Both rows are written together in s06, away from the pinned fork. s02 now has a status "A: True"; s04 has no row under the figure. |
| Screen 3: s04 status clipped by the ask card at 360 | Yes | "R says: only 3′→5′" sits fully above the card (`360x640-wrong/14_1-2-ask.png`, `15_ask-s04.png`). |
| Screen 4: continuous / discontinuous tags small at 360 | Yes | Tags visibly larger on every sheet; clear of the template lines. |
| Content 2: s04, let the student compare | Yes | Status "R says: only 3′→5′" (amber), prompt "Which option do you mark?", hint "Figure par naye strand ke green ends dekho, aur unhe Reason ki direction se milao." No verdict on R before the ask. |
| Content 3: add the bet | Yes | s04 mcq has `bet: true`, device `confidence-bet`, sure_say "Itne sure the, par ek baar ruk kar dekho." (names no mistake). Test reports show kind `mcq+bet`. compare.py now warns bet in 2 of 3 Biology lessons; justified in plan.md §7 (three Biology lessons, different chapters). Accepted, not blocking. |
| Content 4: anti-parallel fact on the board | Yes | s03 blue status "New strand is anti-parallel to its template" at 0.4, before ahL; replaced by green "New strand grows 5′→3′" at ok:1.65. Contains no 5′→3′ before the ask. |
| Content 5: language | Yes | "DNA ligase inhe baad me join karta hai"; "Reason kehta hai, DNA polymerases sirf three prime to five prime direction me polymerisation karte hain."; tile "Both ways". Highlights on "only" and "3′→5′ direction" land on the right words (`03_0-0-s01.png`, `04_0-0-ask.png`). |
| Content 6: intro not a copy of the History lesson | Yes | "Ghabrao mat, do statements hain, saath me check karte hain." |
| Examiner optional note (read the left template bottom to fork) | Refused, good reason | Main path at its time limit; board text unchanged and matches the model answer; the s03 wrong-tile feedback already reads the template that way. |

## 2. Checks run

- `validate.py`: PASS, 0 errors, 0 warnings, 18 voice clips, pattern T T A:tiles A:mcq T T.
- `compare.py`: PASS, 0 errors, 2 warnings (bet / confidence-bet in 2 of 3 Biology lessons; justified in plan.md §7).
- Tests: index.html built 18:12:11; all sheets newer (390x844 18:13, 360x640-wrong 18:15, 1280x720 18:16). All three `report.json`: finished, 0 errors, 0 overflow, 0 hidden, 0 size changes; every ask found (360 run also plays both wrong branches).
- Contact sheets looked at: `390x844/sheet0-1`, `360x640-wrong/sheet0-2`, `1280x720/sheet0-1`, plus `1280x720/13_1-2-ask.png` and `14_2-0-s05.png` at full size.
  - Question card fits at 360 with all four options; no Devanagari; no apostrophe primes.
  - Fork figure physically right at every size: left template 5′ top / 3′ bottom, new strand 5′ bottom → 3′ at the fork, one arrow; right template 3′ top / 5′ bottom, pieces 5′ top → 3′ bottom, arrowheads away from the fork; DNA ligase marks at the two gaps.
  - No answer before its ask: eL (green 5′ / 3′) appears only after ask 1 is answered; "R has the direction reversed" and point p1 only after ask 2.
  - The 3× test sheets catch s06 only as its heading arrives (the end card then follows at 3×), so I ran a 1× timed capture of section 4 at the three sizes: rows A/R and the full answer line with ✓ 1 are in view for about 3–4 s, nothing clipped.
- Main path: 229 words of `hi` ≈ 100 s (1-mark window; fail line 112 s).

## 3. The copy, marked again against the model answer

Final copy in board order: point p1 (s04) · point p2, point p3 (s05) · row A True · row R False · "Correct option: (C) Assertion (A) is true, but Reason (R) is false." [1] (s06).

| Model answer line | On the copy? | Note |
|---|---|---|
| Correct option: (C) Assertion (A) is true, but Reason (R) is false. [1] | Yes | Equal string (checked in Python), 67 characters, wrap, green, mark "1". |
| Explanation: A is true. R is false: DNA polymerases catalyse polymerisation only in the 5′→3′ direction. | Yes | rows A True / R False; p1 text is the teachers' sentence word for word. |
| Because of this, replication is continuous on the template with 3′→5′ polarity and discontinuous on the template with 5′→3′ polarity. | Yes | p2, equal string. |
| The discontinuous fragments are later joined by DNA ligase. | Yes | p3, equal string. |

- Marks on the copy: 1 (only the answer line carries a mark) = question marks 1.
- Option logic recomputed in Python: with A true and R false, only (C) holds; (A), (B) need R true, (D) needs A false. Each wrong option is a real mistake and its nudge does not give the answer.
- Ask 1: right tile 5′→3′; 3′→5′ (reading the template's ends) and "Both ways" (dropping "only") are real mistakes.
- Question text and options on the card equal `question.json` once the highlight markup is removed.
- Facts against NCERT: polymerisation only 5′→3′; continuous on the 3′→5′ template, discontinuous on the 5′→3′ template; fragments joined by DNA ligase; RNA polymerase (end card, voice only) also 5′→3′. All correct. No Okazaki / leading / lagging / primer on screen.
- Format (guide §3): true primes (U+2032) with →, NCERT spelling (polymerisation, catalyse), point heads are keywords, mark in `mark`, red only for the trap, green for the answer line.

## 4. Remaining problems

None blocking.

Note, not a fix: guide §2 lists the A–R copy as verdict A · verdict R · corrected fact · answer line. On the final board the rows A/R come after the three fact points, next to the answer line, because the round-1 screen fix moved them away from the pinned figure. Every model-answer line is present, word for word, and the verdicts sit directly above the line that carries the mark, so this costs no mark. Leave as is.

Final verdict: PASS
