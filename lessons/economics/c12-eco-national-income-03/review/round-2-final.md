# Round 2 (final review): c12-eco-national-income-03 (Economics, Q6, 6 marks)

Reviewer: final reviewer, fresh agent, did not write or fix the lesson.
Read: pipeline/steps/step09_review/README.md, .claude/agents/examiner.md, content-reviewer.md, screen-reviewer.md, subjects/economics/guide.md sections 2, 3, 7, question.json, lesson.json, script.md (18:57, newer than lesson.json 18:50), review/round-1-*.md, review.md, plan.md (round-1 note and the `why` justification).

## 1. Round-1 fixes: did they land?

| Round-1 fix | In lesson.json now | Landed? |
|---|---|---|
| Examiner opt. 1: remove s03 heading "Second precaution" | s03 board has no heading; points 1) and 2) sit together under "(i) Precautions ..." | ✓ |
| Examiner opt. 2 / Content 3: "bank ne old-age pension likha hai" | s03 ok line 3: "Dhyan do, answer me old-age pension likha hai; ..." (hi, dev, en) | ✓ (examiner wording; same meaning as content's) |
| Content 1: s06 says the answer before the ask; device label | s06 say 1 is now the village (₹ 10 lakh up, 99 of 100 homes the same), it no longer names "who gets it"; ask is mcq with `bet: true`, `device: confidence-bet`, `sure_say` names no mistake; prompt, options, ok lines unchanged | ✓ |
| Content 2: end s0 "chhe ke chhe marks" not true | "Dekha, chhe me se paanch marks tumhare apne faislon se aaye." 1½ + 1½ + 1 + 1 = 5 rest on asks s02 to s05; the s07 mark is Sir's line | ✓ (and true) |
| Content 4: s02 mill/wheat chain copied from -02 | car maker buys tyres: sentences 2-3, prompt, three options, nudges, praise, hint all rewritten; point 1) text unchanged (teachers' words) | ✓ (see nit 1: glossary still uses the mill) |
| Content 5: s01 opening "Theek hai, ghabrao mat" | s01 s0 starts "Is question me do alag parts hain, ..." | ✓ |
| Screen 1: s03 title "Money with nothing in return" gives answer | title "Pensions and scholarships"; part label at 390 `18`, 360 `21` reads "(I) WHAT THE METHOD LEAVES OUT · PENSIONS AND SCHOLARSHIPS" | ✓ |
| Screen 2: "6 MARKS" badge clipped/hidden | both `question` items have `"label": "CBQ · Teachers' bank"`; "6 MARKS" sits inside the card at 360 (`00`-`10`, `33`-`41`), 390 (`00`-`10`, `27`-`32`) and 1280 | ✓ |
| Screen 3: s05 empty board | sticky note "The ratio · GDP per head = {GDP/Population}" at 2.4, drawn as a fraction (390 `35`, 360 `44`); it does not give "Falls" away. Note rather than `write` keeps the copy as the teachers' words: good reason | ✓ |
| Screen 4: s03 empty board | notes "Teacher's salary · Paid for a service: her classes" (1.55) and "Transfer payments · Old-age pension / Scholarship / Unemployment allowance" (2.75); neither states the reason "nothing in return" | ✓ |
| Screen 5: s06 heading "Reason 2: who gets it" hints at B | heading "Reason 2: per head is an average"; note "One village, one year · Income: up by ₹ 10 lakh / 99 of 100 homes: income the same" before the ask | ✓ |

Every round-1 fix landed. No fix was refused.

## 2. Checks run

- `validate.py`: PASS, 0 errors, 0 warnings; pattern T A:mcq A:mcq A:two A:tiles A:mcq T; 31 clips, about 8.9 min of speech including wrong branches.
- `compare.py`: PASS, 0 errors, 2 warnings, both on device `why` (s03, shared with -01). Justified in plan.md (line 153 and the round-1 note): ask 2 is the "because" where its 1½ marks are won. The s06 repeat is gone (now `confidence-bet`). Accepted.
- Tests: `test/` holds exactly 390x844, 360x640-wrong, 1280x720. Every `sheet*.png` (18:52 to 18:57) is newer than `index.html` (18:50), and index.html is newer than lesson.json. Reports: all three finished; errors, overflow, hidden, sizeChanges all empty; 5 asks found at every size (s06 as `mcq+bet`, wrong-first tapped A then B at 360).
- Contact sheets looked at: 390 sheet0-4, 360-wrong sheet0-5, 1280 sheet0-4 (1280 renders the same phone column; checked at sheet size), plus 390 `40_3-1-s06.png` full size.
  - No text cut off, no overlap, no Devanagari on screen. Notes wrap inside their stickies. Options wrap at a word inside their buttons. Tiles fit one row at 360.
  - No answer visible before its ask: point 1) appears only at s02 ok (390 `18`), point 2) at s03 ok (390 `24`), "(ii) Refuted" and the green verdict at s04 ok (390 `32`/`33`), the population point and example at s05 ok (390 `39`), the distribution point at s06 ok (390 `45`).
  - The board grows and glides; nothing vanishes. End board and end card reached at all sizes.
  - Known [player] items only (KNOWN-ISSUES.md): "Earlier boards" pill over the top line at 360 (`10`, `42`, `66`); the closing answer sheet briefly slices the last line of point 2) (360 `30`, 390 `24`), shown whole on the next screen. No lesson fix.

## 3. The copy against the teachers' model answer (marked again)

| Model answer line | On the copy | Note |
|---|---|---|
| **(i) Precautions in the expenditure method (any two)** | s02 `write wrap` | word for word |
| 1) Expenditure on intermediate goods is not included + text [1½] | s02 point 1), ✓ 1½ | head and text word for word (170 chars ≤ 200) |
| 2) Transfer payments are not included + text [1½] | s03 point 2), ✓ 1½ | word for word (163 chars) |
| (Other valid precautions ...) | not written | teacher's note; guide section 2 Q6 says leave out; "any two" kept |
| **(ii) Refuted** | s04 `write` | word for word |
| The statement is **refuted**: ... more goods per person. [1] | s04 green `write wrap`, ✓ 1 | verdict alone, before any reason (guide list 6) |
| Population growth: per capita availability = GDP ÷ population. ... | s05 point | word for word; "Per" capitalised as in the guide's copy; ÷ as a character |
| Example: GDP rises by 5% but population rises by 7%, so GDP per head falls. [1] | s05 `write wrap`, ✓ 1 | word for word; no space before % |
| Distribution of GDP: if the extra GDP ... more goods. | s06 point (88 chars) | word for word |
| Also GDP ignores non-monetary exchanges ... perfect index of welfare. [1] | s07 two lines (86 + 40 chars), ✓ 1 on the second | the 127-char sentence split after "(such as pollution)," with no word changed |

Marks on the copy: 1½ + 1½ + 1 + 1 + 1 = 6 = question marks (3 + 3). Every mark-earning line is present, in order, with the teachers' words, and the marks sit where the teachers put them. Board extras (part headings "Reason 1: more people", "Reason 2: per head is an average"; four sticky notes; the Arjun/Tanvi card) are screen furniture in a different style, not lines of the copy, and none states a reason the model answer does not have.

## 4. Numbers recomputed (Python)

| Quantity | Working | Lesson says | Check |
|---|---|---|---|
| GDP +5%, population +7% | 1.05 ÷ 1.07 = 0.98131 (−1.87%) | "falls" (copy); "lagbhag do percent kam" (s05 praise) | ✓ |
| Wrong tile "+2%" | 7 − 5 with the sign flipped | nudge: direction reversed | ✓ |
| End challenge GDP +7%, population +5% | 1.07 ÷ 1.05 = 1.01905 | "per head badhega" | ✓ |
| Marks | 1.5 + 1.5 + 1 + 1 + 1 | 6 | ✓ |
| "five of six marks from your decisions" | 1.5 + 1.5 + 1 + 1 (asks s02-s05) | 5 | ✓ |
| s06 note | ₹ 10 lakh; 99 of 100 homes unchanged | ₹, a space, "lakh" in full (guide section 3) | ✓ |

Facts: intermediate expenditure excluded (double counting); transfers excluded (nothing in return); retired employee's pension is payment for past work (guide section 4 trap); pollution is ignored, not deducted, by GDP; car tyres bought by a car maker are intermediate. All right.

Asks: each right option is right; each wrong option is a real mistake and wrong (s02 firm / "tyre is a final good"; s03 payer / size; s04 Arjun / Tanvi; s05 +5% / +2% / Same; s06 pollution deducted / pensions counted). Nothing asked is on the board before its ask.

## 5. Remaining problems

None that blocks (no wrong fact or number, no missing mark-earning line, no broken or cut-off screen, no answer given away).

Nit (optional, not a FIX item):
1. `words` (glossary, lesson.json lines 842 and 847; script.md 326-327): the examples still use the mill and wheat that round-1 content fix 4 removed from s02. Fix: "Intermediate goods" example → "The car maker's tyres: its spending is not counted."; "Double counting" example → "Adding the tyres at the car maker and again inside the car."

Final verdict: PASS
