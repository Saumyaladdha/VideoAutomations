# Final review, round 2: c12-bst-nature-of-mgmt-01

Reviewer: fresh final reviewer (did not write or fix this lesson). Business Studies, Class 12, Ch 1, teachers' bank Q1, MCQ on a mini case, 1 mark, format `mcq`.

Read: step09 README, examiner / content-reviewer / screen-reviewer agent briefs, `subjects/business-studies/guide.md` §2, §3, §7, `question.json`, `lesson.json`, `script.md`, `review/round-1-*.md`, `review.md`, `validate.json`, `compare.json`, `status.json`, `voice-meta.json`, the three `test/*/report.json`, every contact sheet, and the single screenshots 1280 `13_1-2-s05.png` and `14_1-2-end.png`.

## 1. Round-1 fixes: did they land?

| Round-1 fix | Landed? | Evidence |
|---|---|---|
| Content 1: s01 sentence 3, either/or framing | Yes | s01 say[2] is now "Poocha hai, team efficient hai ya nahi, aur effective hai ya nahi?" (hi / dev / en as given). The `ask` highlight stays at 2.3. Content note A was also applied: the dev line reads "कैरो, टेक सॉल्यूशन्स". |
| Content 2: the trap on the main path | Yes (merged with Screen 1, which is a good reason) | The s04 `ok` praise is now "Perfect!" · "Budget cross hone se task adhoora nahi hota, team effective hi rahi." So the main path hears why (D) is wrong. The "option C" half moved to s05, where L5 is written. The suggested move of L5 to `ok:2.75` was replaced by Screen 1's new scene. That is right, because the praise sits under the open ask card. |
| Content 3: ask 2 is an `mcq` with the printed words | Yes | s04 `kind: "mcq"`. The options' `t` are exactly "(A) Efficient and Effective" to "(D) Neither efficient nor effective" (Python: they equal `question.json` options). `v`, nudges, hint, device and prompt are unchanged. compare.py: 0 errors, 0 warnings against -02 and -03. |
| Screen 1: the answer line is never seen | Yes | New scene s05 "The answer line" has no ask. L4 is written at 0.25 and L5 (green, mark 1) at 1.1. 390x844 `14_1-2-s05.png` and 360x640 `20_1-2-s05.png` show L4 in full and L5 with its ✓ 1 above Sir's bar, with no card over them. The video records at 390x844 (`record.js` default), so the video will show L5. |
| Screen 2: ₹ split from its amount | Yes | U+00A0 follows both ₹ in `question.source.text` (checked in Python), in L4, in the catch options and in the Budget word card. At 360x640, "₹ 2,00,000." now moves as one piece (`sheet0` 05 to 11). |
| Examiner optional note: word-card wording | Yes | The Effectiveness and Efficiency cards now carry the model answer's wording. |

## 2. Checks run

- `validate.py`: PASS, 0 errors, 0 warnings. Pattern T T A:catch A:mcq T, 17 voice clips.
- `compare.py`: PASS, compared with -02 and -03, 0 errors, 0 warnings.
- Test freshness: `index.html` was built at 20:47:21. The sheets are newer: 390x844 at 20:48:00, 1280x720 at 20:49:45 and 360x640-wrong at 20:50:31. There are exactly three test folders. No rebuild was needed.
- `report.json` ×3: all three runs finished with no errors, overflow, hidden items or size changes. Both asks were found. The wrong-first run took the `bud` → `cost` and (A) → (C) paths.
- Contact sheets, every screen:
  - **390x844 (`sheet0`, `sheet1`):** the case card fits. Underlines sit on `goal`, `bud`, `time` and `cost`, and the ask highlight wraps cleanly. The catch card and the mcq card show all four full options, and none of them wraps badly. Before the mcq, nothing on the board says "not efficient". s05 (`14`) shows L4 and L5 with ✓ 1. The end board follows.
  - **360x640-wrong (`sheet0`, `sheet1`):** the case and all four options fit on the first screen, and ₹ stays with its figure. The red nudge cards ("No problem!") are readable. The (A) tile is shown red, then (C) green. s05 (`20`) shows L4 and L5 with ✓ 1.
  - **1280x720 (`sheet0`, `sheet1`):** this is the same phone frame, centred. The sampled frames fall at the start of s05 (`13`, before L4) and at the moment the end card opens (`14`), which covers the lower half of L4 and all of L5. L5 is visible between those two samples: it is written above Sir's bar, as at the two phone sizes. The test reports 0 hidden items. This is not blocking (see note 1).
  - No Devanagari on screen. No text is cut off and nothing overlaps. No answer is shown before its ask.

## 3. The copy marked against the teachers' model answer

| # | Scene / at | Board line | Model answer | Mark |
|---|---|---|---|---|
| L1 | s02 / 0.35 | **Effectiveness** means completing the given task (achieving the goal) on time. | line 1, first sentence: word for word | none |
| L2 | s02 / 2.3 | The team finished the software within six months, so it was **effective**. | line 1, second sentence: word for word | none |
| L3 | s03 / 1.3 | **Efficiency** means doing the task at minimum cost, with the right use of resources. | line 2, first sentence: word for word | none |
| L4 | s05 / 0.25 | The team spent ₹ 2,00,000 more than the budget of ₹ 12,00,000, so it was **not efficient**. | line 2, second sentence: word for word (NBSP only) | none |
| L5 | s05 / 1.1 | Answer: (C) Effective but not efficient | line 3: word for word ("Answer:" unbolded, as guide §2 prints it) | 1 |

- Python, with `**`, NBSP and whitespace normalised: the copy joined equals the model answer joined, `True`. The order is the teachers' order, and nothing extra is on the copy.
- Marks: 1, on the answer line only. That equals the question's 1 mark.
- Format (guide §2, §3): the wrapped lines are 79, 74, 85 and 91 characters (limit 110). L5 is 39 characters (no wrap needed). Each term is bold once per line. Money is written `₹ 12,00,000` and `₹ 2,00,000`. The company name `'CARO Tech Solutions'` is in single quotes. Spelling is British. There is no `given` block, no "etc." and no introduction or conclusion line.
- Guide §7: items 4, 7, 9, 10, 14 and 15 are ✓; the rest are n/a.
- The question card, with tags stripped, equals `question.json` (text and options, `True`).

## 4. Numbers recomputed (Python)

- The budget of ₹ 12,00,000 and the additional expense of ₹ 2,00,000 match the case.
- Spent = 12,00,000 + 2,00,000 = 14,00,000 > 12,00,000, so the team is not efficient. "On time", within six months, so it is effective.
- Truth table over the four options: only (C) is true. (A), (B) and (D) are false, and each wrong option is a real mistake with a nudge that does not name the answer.
- No sum is shown or spoken anywhere. A search for "14,00,000", "14 lakh" and "chaudah" found nothing. The end says not to add the twelve lakh and the two lakh. No Rs., INR or million. Voice figures: barah lakh, do lakh, chhe mahine: all right.
- Main path: 229 words. validate counts it under the 100 s limit for 1 mark (0 warnings).

## 5. Remaining problems

None that blocks. Notes (not fixes):

1. At 1280x720, the end card opens while L4 and L5 are still at the bottom of the board, so the last sampled frame shows them covered. They are visible during s05 itself, and the video records at 390x844, where they show clearly. [player] candidate: when the end card opens, glide the last copy line above it. This is shared, so it belongs in KNOWN-ISSUES, not this lesson.
2. The voice is stale, as expected before voice (CLAUDE.md step 5 reviews before voice). `audio/` and `voice-meta.json` are from 17:49 to 18:14, before the round-1 edits. These clips must be recorded again: s01, s03, s04, s04_ok, s05 (new, has no clip yet), intro and end. After voicing, check:
   - the speech check hears the new s01 line and "CARO Tech" clearly;
   - validate still gives 0 warnings on length (the main path is about 99.6 s by its count, just under 100 s).

Final verdict: PASS
