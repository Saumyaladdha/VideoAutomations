# Round 2 final review: c12-acc-partnership-basics-02

Reviewer: fresh final reviewer, not the writer and not a round-1 reviewer. Accountancy, Class 12, Ch 1, teachers' bank Q5 (case, 4 × 1 mark).
Read: step09 README, examiner / content-reviewer / screen-reviewer briefs, guide §2, §3, §7, question.json, lesson.json, script.md, review/round-1-*.md, review.md.

## 1. Round-1 fixes

| Fix | Scene | Landed? | Evidence |
|---|---|---|---|
| E1 / C3 / S1: (iii) "full interest" line | s06 | ✓ | wrap, blue, at 1.3: "Profit ₹ 2,40,000 is more than the full interest of ₹ 1,50,000, so full interest is allowed." (92 chars, the model answer's words). Visible at all sizes (360 `31`–`33`, 390 `22`–`23`, 1280 `25`–`27`) |
| E2: trap clause in (iv) | s08 | ✓ | "Interest on capital comes only out of profits: none in a loss year, even if the deed provides for it." (101 chars), at ok:1.2; 390 `33`, 360 `48` |
| E3: "appropriation" on the board | s03 | ✓ | split into "Total due ₹ 1,50,000, but the profit is only ₹ 90,000." (1.4) and "Interest on capital is an appropriation, so it cannot exceed the profit." (2.4), each on its sentence |
| C1: part (ii) decision back to the student | s05 | ✓ | say[0] "Ab part (ii): yahan Babita ka share in profit poocha hai."; say[1] = order of appropriation; no "baaki saath hazaar", no "interest nahi"; q2 highlight at 0.6. ₹ 60,000 tile is a live mistake again (360 `25`) |
| C2: right option no longer echoes Sir | s08 | ✓ | say[0] "Ab last part: maan lo is saal firm ko tees hazaar ka loss hua."; p4 underline at 0.8 |
| C4: trap line in red | s03 | Refused, accepted | Conflicts with E3 (blue) and with guide §2's own Q5 template; pen colour is not a wrong fact, a missing line or a broken screen. Kept as a note below |
| S2: marks chip | all `question` items | ✓ | label "CBQ · Teachers' bank"; part cards "1 MARK", case card "4 MARKS"; chip whole at 360, 390, 1280 |
| S3: ₹ split from amount | all screen strings | ✓ | 59 × "₹ + U+00A0", 0 bare "₹ " in any board, card, option, copy, hook, end or words string. The 27 remaining "₹ " are only in optional English subtitle (`en`) strings. No line ends in a bare ₹ on any sheet |
| S4 (optional): write Babita's interest in s05 | s05 | Refused, accepted | It would put part (ii)'s decision on the board before the tile (conflicts with blocking C1) |

## 2. Checks rerun

- `validate.py`: PASS, 0 errors, 0 warnings, 27 voice clips.
- `compare.py`: PASS, 2 chapter peers, 0 errors, 0 warnings.
- Freshness: index.html 18:24:43; sheets 18:26 (390), 18:28 (360-wrong), 18:30 (1280): all newer. No rebuild needed.
- `report.json` ×3: finished, 0 errors / overflow / hidden / sizeChanges; 4 asks found at 390 and 1280, 8 taps (wrong then right) at 360.
- Contact sheets: all 12 opened (360-wrong 0–4, 390 0–2, 1280 0–3), plus 390 `33_4-0-s08-ok.png` at full size.
  - Nothing cut off or overlapping; Rohan's lines with the stacked 2/3 fit at 360; s07 options with fractions fit on one line; the 2×2 option grids never wrap.
  - No answer shows before its ask: each part starts on a fresh board; s06's new line states "full interest is allowed" but leaves the s07 choice (whole vs remaining, 1/3 vs 2/3) open, and the card itself already says "after interest on capital".
  - No Devanagari on screen.
  - Known player items only (not this lesson): the "Earlier boards" pill briefly covers the top line during the glide (360 `08`, `30`; 390 `16`); end card opens while the remember points are still being written (silent 3× timing).

## 3. The copy marked against the model answer

| Model answer line | On the copy | |
|---|---|---|
| (i) Abha 5,00,000 × 10% = 50,000; Babita 10,00,000 × 10% = 1,00,000; total 1,50,000 | s02 two lines; total in s03 line 1 | ✓ |
| (i) profit 90,000 < interest due; appropriation, cannot exceed profit | s03 lines 1 and 2 | ✓ |
| (i) whole profit as interest in ratio of due, 1 : 2 | Rohan's ticked line "All ₹ 90,000 goes as interest"; "Ratio of interest due = 1 : 2" | ✓ |
| (i) Abha = 90,000 × 1/3 = 30,000; Answer (D) [1] | s04 | ✓ |
| (ii) entire 90,000 used as interest (30,000 / 60,000); nothing left; Answer (C) Nil [1] | s05 | ✓ ("₹ 60,000 is interest, not share" is spoken in the praise; the bracket carries it on the copy) |
| (iii) profit > full interest, full interest allowed | s06 | ✓ (new) |
| (iii) remaining = 2,40,000 − 1,50,000 = 90,000; Babita 90,000 × 1/3 = 30,000; Answer (B) [1] | s07 | ✓ |
| (iv) only out of profits; none in a loss year even if the deed provides; Answer (C) Nil [1] | s08 | ✓ (new clause) |
| (iv) "the loss is simply shared 2 : 1" | spoken only (s08 praise) | not asked by the part; no mark |

Marks 1 + 1 + 1 + 1 = 4, each on its "Answer:" line. Order matches the model answer. Format (guide §3): ₹ with space and Indian commas, `2 : 1` / `1 : 2`, `×` and `−` (U+2212), `{1/3}` stacked, "Nil", headings (i)–(iv). Lengths: plain ≤ 39, marked ≤ 20, wrapped 54–107 (limit 110).

## 4. Numbers recomputed (Python, Fractions)

- Due 50,000 + 1,00,000 = 1,50,000; ratio 1 : 2; (i) Abha 30,000, Babita 60,000, left 0 → (D), (C) Nil.
- (iii) 2,40,000 − 1,50,000 = 90,000; Babita × 1/3 = 30,000 → (B). Distractors: 2,40,000 × 1/3 = 80,000 (A); 90,000 × 2/3 = 60,000 (C); 1,00,000 + 30,000 = 1,30,000 (D).
- Rohan's line 3: 90,000 × 2/3 = 60,000 (above her due of 50,000). s05 ₹ 30,000 tile = 90,000 shared 2 : 1, Babita's third.
- (iv) Nil → (C); 16,667 = 50,000 / 3 and 10,000 = 30,000 / 3 are "part of it" slips.
- End challenge, profit exactly 1,50,000: Abha 50,000, Babita's share in profit Nil.
- Every spoken amount (pachaas hazaar, ek lakh, dedh lakh, nabbe hazaar, saath hazaar, tees hazaar, do lakh chaalees hazaar) matches the board.

## 5. Remaining problems

None that meets the FIX bar (wrong fact or number, missing mark-earning line, broken or cut-off screen, answer given away).

Notes, not fixes:
- s08 `Answer: (C) Nil` (ok:3.3) is not caught in any test screenshot: the last capture is taken during praise say[3], just before the pen reaches it, and the next is the end card. The player glides the board to every new line (as in s05 and s07), so this is capture timing; confirm it in the video check.
- s07 and s08 asks letter their own options A/B/C, while the praise says "option B" / "option C" of the question card (the right ask option is C in s07 and A in s08). The card is on screen and the praise names the amount, so it reads correctly, but a writer could reorder the ask options to avoid the clash in a later edit.
- C4 (red trap pen) stays open as a style choice; decide it once in guide §2 Q5.
- For the orchestrator (shared files, not this lesson): guide §2 Q5 template still lacks the (iii) "full interest" line, the s03 "appropriation" line and the "even if the deed provides for it" clause; the ₹ no-break-space player fix (`MX()`) is not yet in `pipeline/KNOWN-ISSUES.md`.

Final verdict: PASS (0 fixes)
