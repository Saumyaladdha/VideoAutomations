# Final review, round 2: c12-geo-world-population-01

Reviewer: final reviewer, round 2 (did not write or fix this lesson). Read: step09 README, examiner / content-reviewer / screen-reviewer briefs, `subjects/geography/guide.md` §§ 2, 3, 7, `question.json`, `lesson.json`, `script.md`, `review/round-1-*.md`, `review.md`, `plan.md` (Needs).

## 1. Round-1 fixes: did they land?

| Round-1 fix | State | Evidence |
|---|---|---|
| Content 1: natural Hinglish in s02 sentence 2 and s04 sentence 1 | Landed | s02: "Population tabhi badhti hai jab births deaths se zyada hon, isliye growth lines ke beech ka gap hai." s04: "…dono kaafi gir chuke hain, aur population stable hai ya slowly badhti hai." Status line still on "gap" (1.7); indent line now at 0.7 on "aur population". |
| Content 2: unit on copy line 3 | Landed | "At S, both rates are low (about 15 per 1000) and almost equal." (guide §3: "per 1000", no comma). |
| Content 3: new intro and end openers | Landed | Intro "Ye curve dada-dadi ki big family se aaj ki small family ki kahani hai."; end "Position tumne khud curve se padhi, bina stage naam ke." "big/small" instead of "badi/chhoti" is right by the voice rule (everyday English words). |
| Screen 1: "Ans. (D) S" seen before the end | Landed | Written at s04 3.0 on a longer last sentence ("Answer: option D, position S, ek mark."). At 360x640 the fresh run shows "Ans. (D) S ✓1" above the end card (`test/360x640-wrong/21_1-0-end.png`). |
| Screen 2: copy crowded at 360x640, remove or shorten line 3 | Shortened, not removed: good reason | Guide §2 ("MCQ with a table or the diagram": the rule; the position it picks; the answer line) needs the position line. At 360x640 the whole copy now sits under the pinned figure with no orphan word (`20_1-0-s04.png`). |
| Screen 3 [player]: figure re-fits in end mode | Not lesson data; logged in `plan.md` Needs | Still visible: in end mode the "Earlier boards · 2" pill sits over "Stage II" (360 `21_1-0-end`, 1280 `15_1-0-end`). Not yet in `pipeline/KNOWN-ISSUES.md` (see notes). |
| Examiner notes (non-blocking) | Unit done; s02 status timing kept | Acceptable: the status is the teaching step, not the option. |

## 2. Checks run

- `validate.py`: PASS, 0 errors, 0 warnings, pattern T A:mcq A:pick T, 16 clips.
- `compare.py`: PASS, 2 peers, 0 errors, 0 warnings.
- Test sheets: the 390x844 sheets (18:22:40) were older than `index.html` (18:23:04), so I rebuilt (`build.py`, 18:29:06) and reran the three tests. All PASS: 390x844 (17 screens), 360x640 --wrong (23 screens, 4 asks answered), 1280x720 (17 screens); finished, 0 errors, 0 overflow, 0 hidden, 0 size changes. All six sheets are now newer than `index.html`, and I looked at every one.
- Screens: the question card, the figure (solid blue / dashed red, only 35 and 15, P Q R S above the dotted columns), both asks, and the wrong-first nudges all fit at every size. No stage bands, ring or gap mark appear before the pick. No Devanagari on screen. The copy fits under the figure at 360. At 390 the board has room under the R line for the Ans line during s04.
- Length: main path about 227 words (about 99 s), within 40 to 100 s for 1 mark.
- `status.json` shows voice "failed" with 0 of 16 clips. That is expected: review comes before voice (CLAUDE.md step 5). The voice step is still to run.

## 3. The copy marked again

| # | Copy line (s04) | Mark | Model answer → note |
|---|---|---|---|
| 1 | Country Z is in the **last stage**, where both fertility and mortality have declined considerably | | Bank line 2, word for word; scoring term bold once |
| 2 | (indent) and the population is either stable or grows slowly. | | Rest of bank line 2, word for word |
| 3 | At S, both rates are low (about 15 per 1000) and almost equal. | | The position the rule picks (guide §2); true to the figure |
| 4 | (red) At R, the birth rate is still above the death rate, so the population is still growing. | | The tempting option answered (guide §7 item 10) |
| 5 | (green) Ans. (D) S | 1 | Bank "Ans. (D) S" [1]: letter plus the option's full text |

The marks add up to 1. No ½, no `%`, no fourth stage, British spelling. Nothing on the copy that the question did not ask for. The question text and options in `lesson.json` match `question.json` exactly.

Numbers, recomputed independently from the two logistic curves (birth = 15.5 + 19.5/(1+e^(18(t−0.57))), death = 15 + 20/(1+e^(17(t−0.32)))), and also by rerunning `fig_curve.py` in scratch ("all checks pass"; its SVG equals `figures.curve`):

| Pos | t | Birth | Death | Gap |
|---|---|---|---|---|
| P | 0.10 | 35.00 | 34.54 | 0.46 |
| Q | 0.33 | 34.74 | 24.15 | 10.59 |
| R | 0.66 | 18.72 | 15.06 | 3.66 |
| S | 0.94 | 15.52 | 15.00 | 0.52 |

- "about 15 per 1000 and almost equal" at S is true.
- "At R the birth rate is still above the death rate" is true (18.7 against 15.1).
- The death rate falls first (t = 0.15 against 0.41). Three stages only. The texts on the figure are only 15, 35, the axis labels, the line labels, P/Q/R/S and Stage I/II/III. The stage names are hidden until the pick.
- Asks:
  - s02: the right option "The two lines almost meet" is right, and each wrong option is a real misreading.
  - s03: only S is both low and meeting. P (meet at 35), Q (wide gap) and R (gap open) are real wrong readings.
  - Neither answer is on the board before its ask.

## Remaining problems

No lesson-level problem. Nothing is wrong in fact or number, no mark-earning line is missing, no answer is given away, and no screen during the lesson is broken.

Notes for the orchestrator (`[player]`, not lesson data, do not block):
1. **[player] End mode covers the lower copy at 390x844 and 1280x720** (`test/390x844/15_1-0-end.png`, `test/1280x720/15_1-0-end.png`). The board is not scrolled to its last line when the end card opens, so the red R line is cut at the card's top edge and "Ans. (D) S" sits under the card. At 360x640 the Ans line stays above the card. The Ans line is on screen for the whole last sentence of s04, before end mode. Log in `pipeline/KNOWN-ISSUES.md` (same family as the human-settlements end-card entry), and confirm in the video review that "Ans. (D) S" is seen before the end card opens.
2. **[player] In end mode the "Earlier boards · 2" pill covers the "Stage II" label** (360 `21_1-0-end`, 1280 `15_1-0-end`). Log in `pipeline/KNOWN-ISSUES.md`.

Final verdict: PASS
