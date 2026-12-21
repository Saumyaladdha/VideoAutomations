# Final review, round 2: c12-bio-health-disease-01

Antibody: name P, Q and R. Biology, Class 12, Ch 7 Human Health and Disease. 2 marks ((a) [1], (b) [1]). standard-diagram.

Reviewer: a fresh final reviewer who did not write or fix the lesson. Read: step09_review/README.md, the examiner, content-reviewer and screen-reviewer agent files, subjects/biology/guide.md §2, §3 and §7, question.json, lesson.json, script.md, review/round-1-*.md and review.md (including "Changes made (round 1)").

## 1. Round-1 fixes: did they land?

| # | Round-1 fix | Landed? | Evidence |
|---|---|---|---|
| E1 | Part (b)'s mark on the line that completes (b); "½" removed from R line; s05 praise rewritten | Yes | lesson.json: "(b) R – Antigen-binding site." has no `mark`; "Antibodies are produced by B‑lymphocytes." has `mark: "1"`. s05 ok say[2] = "Part (b) ki teeno cheezein copy par aa gayin, tabhi (b) ka poora ek mark, total do marks." |
| E2 | H_2L_2 line blue → green | Yes | s04 write `color: "green"`; green at 390 `14_2-0-ask` |
| C1 | Voice mark sum ("half aur half, poore do marks") | Yes, via E1's text | The new sentence sums correctly: (b) 1, total 2. The writer's reason for using the examiner's text instead of the content text is sound. |
| C2 | "sira/sire" → "tip" (s03 say[1], s02 `heavy`, s02 `site`) | Yes | No "sira"/"sire" left in lesson.json; all three lines say "tip" |
| C3 | s03 say[0] shortened ("Ab part (b), aur yahin par mark kat-ta hai.") | Yes | script.md s03 |
| C nits | s04 l1 2.62, l2 2.70; s01 say[2] reworded; end title | Yes | script.md s04 timings; end title "Antibody: names, symbol and cells" |
| S1 | H_2L_2 line sliced by MCQ card; B-lymphocytes line hidden at 360 | Yes, by a better route | `"size":"s"` tried and refused with a good reason (still sliced at 360). s05 moved to its own section "The cells" with no figure. 360 `20_ask-s05`, `25_3-0-s05-ok`; 390 `19_3-0-s05-ok`; 1280 `20_3-0-s05-ok`: the card covers nothing, and "Antibodies are produced by B‑lymphocytes. ✓1" is whole above it. s04 has no ask, so the H_2L_2 line is never under a card (390 `14`, 360 `18`). |
| S2 | End: "four lines" not on screen | Yes (sentence changed) | End say[0] now "…upar Earlier boards me dekh lo."; "Earlier boards · 4" pill is on the end screen at all sizes. Refusing to add the four lines is reasonable: the end board has no block for them. |
| S3 | Non-breaking hyphen in "B‑lymphocytes" | Yes | U+2011 on the copy line; 390 `19`, 360 `25`, 1280 `20` show "B-lymphocytes." unbroken on the second line |
| S4 | Grey NCERT label covers, no white boxes | Yes | 390 `12`, 360 `16`: no empty boxes on fig ncert74 before tS/tH/tL |
| S note A | "Heavy chain" label x 292 → 298 | Yes | fig_antibody.py line 86; settled frames (390 `11`, 1280 `13`) show "P  Heavy chain" clear |

## 2. Checks run now

- `validate.py`: PASS, 0 errors, 0 warnings (pattern T A:pick T T A:mcq, 16 clips).
- `compare.py`: PASS, 0 errors, 0 warnings (2 peers).
- Tests: `test/` holds exactly 390x844, 360x640-wrong, 1280x720. index.html 18:28:39; first test screenshot 18:28:42; all sheets 18:29:39 to 18:31:50, so all are newer than index.html. All three `report.json`: finished, no errors, overflow, hidden or size changes; every ask found; the wrong-first run took both wrong paths (heavy, T) and recovered.
- Contact sheets looked at: 390 sheet0–1, 360 sheet0–2, 1280 sheet0–1, plus single screens 1280 `13_1-1-ask`, `20_3-0-s05-ok`, 390 `14_2-0-ask`.
  - No text cut off, no overlap in settled frames, no Devanagari (also checked in code: no Devanagari outside `dev`).
  - No answer before its ask: before the pick, nL/nH hidden and the status line gives only lengths; before the MCQ the note says "Cells that make it: ?" and no cell name is on the board.
  - Only transition frames show overlap (360 `06` Y over the fading question card; 360 `26` note under the pill; 360/390 `14`/`10` "PHeavy chain" mid write-in). These are the player's glide/write-in frames, already noted in round 1 (note B) and not lesson faults.

## 3. The copy, marked again

| Model answer line | Teachers' mark | On the copy (scene, colour, mark) | Note |
|---|---|---|---|
| (a) P – Heavy chain; Q – Light chain. | 1 | s02, green, 1 | Identical string; 37 chars (≤ 40) |
| (b) R – Antigen-binding site. | (b) 1 | s03, green, — | Identical |
| The molecule has two heavy and two light chains, so it is represented as H_2L_2. | (inside b) | s04, green, wrap, — | Identical; subscripts per guide §3 |
| Antibodies are produced by B-lymphocytes. | (inside b) | s05, green, wrap, 1 | Identical except the hyphen is U+2011 (display only) |

- Order matches; no line missing; nothing extra on the copy. Format per guide §2 ("P – Heavy chain; Q – Light chain", 1 per part), §3 (H_2L_2), §7 (items 2, 6, 9, 10, 11, 12, 14 pass; others n/a).
- Numbers recomputed in Python: marks 1 + 1 = 2 = question marks; chains 2 + 2 = 4 → H_2L_2; main path 373 Hinglish words ≈ 162 s at 2.3 words/s (2-mark limit 80–165 s).
- Facts: heavy = longer, light = small (NCERT 7.3.1); antigen-binding site at the arm tips (NCERT Fig 7.4); B-lymphocytes produce antibodies, T-cells help but do not secrete; macrophages phagocytose; mast cells release histamine and serotonin (NCERT 7.3). All wrong options are real mistakes and wrong.

## 4. Remaining problems

None that need a fix (no wrong fact or number, no missing mark line, no broken or cut-off screen, no answer given away).

Optional nits (not required):
1. s05: the note's last line stays "Cells that make it: ?" after the right answer; the green copy line answers it, but a ✓ update would close the checklist.
2. s05: the note title "Part (b): three things" is red (player note style), while guide §3 keeps red for the trap. Not a pen line, so left as is.
3. Main path is 162 s of a 165 s cap: any later wording change must not add words.
4. Voice has not been recorded yet (status.json voice: failed, 0 of 16 clips); that is step 6, after this PASS.

Final verdict: PASS
