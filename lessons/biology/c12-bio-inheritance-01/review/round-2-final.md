# Final review, round 2: c12-bio-inheritance-01

Reviewer: fresh final reviewer (did not write or fix this lesson). Covers the examiner, content and screen checks in one pass.

Read: `pipeline/steps/step09_review/README.md`, `.claude/agents/examiner.md`, `content-reviewer.md`, `screen-reviewer.md`, `subjects/biology/guide.md` §2, §3, §7, `question.json`, `lesson.json`, `script.md`, `review/round-1-examiner.md`, `round-1-content.md`, `round-1-screen.md` and `review.md` (Changes made, round 1).

## 1. Checks rerun

| Check | Result |
|---|---|
| `validate.py` | PASS, 0 errors, 1 warning: three "=" on the (c) genotype line. This is the teachers' line word for word, so no change. |
| `compare.py` | PASS, 0 errors, 3 warnings: the bet repeats from c12-bio-molecular-basis-01. This is justified in plan.md, and round 1 accepted it. The next Biology lesson must not use a bet. |
| Freshness | The writer's sheets (18:35–18:38) were **older** than `index.html` (18:38:49). I rebuilt the page (`build.py`, 31 clips, identical byte size) and reran all three tests. All sheets are now newer than `index.html`. |
| `test.js` 390x844 | First run: FAIL on a 1-px figure height change (`pedigree@1: 340x212 → 340x213`), with 4 other lessons' tests running at the same time. Rerun alone: **PASS**, 0 errors, 0 overflow, 0 hidden, 0 size changes, 44 screens. The writer's run also had 0 size changes, so I read this as sub-pixel flake under load, not a lesson fault. |
| `test.js` 360x640 --wrong | PASS, 8 asks, 0 errors, 0 overflow, 0 hidden, 0 size changes, 56 screens |
| `test.js` 1280x720 | PASS, 0 errors, 0 overflow, 0 hidden, 0 size changes, 43 screens |

Every sheet was opened: 390x844 sheet0 to sheet3, 360x640-wrong sheet0 to sheet4, and 1280x720 sheet0 to sheet3. Where a sheet was too small to read, I opened the single screens (1280 `37_ask-s08`, `41_4-2-end`; 390 `42_4-2-end`; 360 `51_after-s08`).

## 2. Round-1 fixes: did they land?

| Round-1 fix | Landed? | Evidence |
|---|---|---|
| Examiner 1 / Content 1: limit 2/3 to Aa × Aa (remember[2], end.say[3], end.card) | Yes | remember[2] reads "Unaffected child of Aa × Aa: carrier = {2/3}, not {1/2}". end.say[3] reads "do carriers ka jo child unaffected dikh raha hai…" (dev and en match). The card reads "Aa × Aa, unaffected? Count 3 cells, not 4." (42 characters). The examiner's 48-character card text was over the limit, so this refusal is reasonable, and the meaning is kept. No "born", "paida" or "pehle se" is left in `lesson.json`. |
| Examiner 2: s01 sentence 4 and s08 sentence 1 now turn on whether the phenotype is known, not on being born | Yes | Both sentences now use the examiner's text. The underline on "car" moved to 3.5 and now falls on "II-1 ka". The II-1 pulse at 0.8 falls on "II-1 pedigree me". The s08 title is now "II-1". |
| Content 2: "recessive" added in end.say[2] and remember[1] | Yes | end.say[2] reads "Recessive disorder me affected daughter ke father unaffected hon…". remember[1] reads "Daughter aa, father unaffected: autosomal". |
| Content 3: s05 now says "X-linked recessive" | Yes | The prompt, Sir's test sentence, the ask sentence and the amber status all say "recessive". |
| Content 4 / Screen 1: cells stay in view at ask 4 | Yes | The status "I-1 × I-2 is Aa × Aa: AA, Aa, Aa, aa" stays above the answer card at all three sizes (390 `38_ask-s08`, 360 `46`–`50`, 1280 `37_ask-s08`). The heading "(C) TWO CHANCES · II-1" is one line. It shows the four cells but not the answer. |
| Content 5: Hinglish swaps | Yes | "Generally…", "unhe carriers kehte hain", "Cells phir se count karo", "Cells to sahi choose kiye" and "Tumne chaaron cells count kiye" are all in, with dev to match. None of the old Hindi words are left. |
| Screen 2: the (b) points are out of `ok:` and in a new scene s05b | Yes | Both (b) points are at rest under the figure with no card open (390 `26`/`27`, 360 `31`/`32`, 1280 `25`). |
| Screen 3: the II-1 copy lines are out of `ok:` and in a new scene s08b | Yes | The "AA or Aa" line and the 2/3 line are written with no card open. The 2/3 line is seen complete, with ✓½, at 360 `54_4-2-end`. See note N1 for 390 and 1280. |
| Screen 4: larger pedigree labels | Yes | At 360 size "s" (`51_after-s08`), "AA or Aa", "Aa", the person numbers and the legend are all readable. |
| Screen 5 / examiner nit: Punnett columns | Yes | The gametes are now a first row with an empty corner, and the three columns are nearly equal. The title says "II-3 (Aa) left, II-4 (Aa) top". The lowercase "a" gamete is kept correctly; putting it in `cols` would have printed it in capitals, which is why the writer refused that route. |

## 3. The copy, marked again against the teachers' model answer

| # | Scene | Copy line | Mark | Model answer line | Match |
|---|---|---|---|---|---|
| 1 | s03 | (a) **Recessive**: II-2 is affected although both her parents (I-1 and I-2) are unaffected; similarly III-1 is affected though both parents (II-3 and II-4) are unaffected. | 1 | (a) line 1 | word for word |
| 2 | s04 ok | So the parents must be carriers. | none | (a) line 2 | word for word |
| 3 | s05b | (b) **Autosomal**: The affected daughter II-2 has an unaffected father (I-1). | 1 | (b) line 1 | word for word |
| 4 | s05b | **Not X-linked recessive**: In X-linked recessive inheritance, an affected daughter must receive the defective X from her father, who would then also be affected. | none | (b) line 2 | word for word, plus a keyword head |
| 5 | s06 | (c) I-1 = Aa; II-3 = Aa; II-4 = Aa | 1 | (c) line 1 | word for word, split at the bracket |
| 6 | s06 | (both are unaffected but have an affected son, III-1 = aa) | none | (c) line 1 | word for word |
| 7 | s07 | Punnett table (gametes A, a × A, a → AA, Aa, Aa, aa), foot "AA, Aa: unaffected · aa: affected" | none | the cross behind 1/4 (guide 7.4) | allowed addition |
| 8 | s07 ok | Aa × Aa → 1 AA : 2 Aa : 1 aa | none | (c) line 2 | word for word |
| 9 | s07 ok | So the probability of an affected child = 1/4 (25%) | ½ | (c) line 2 | word for word |
| 10 | s08b | II-1 is unaffected, so he is AA or Aa from an Aa × Aa cross | none | (c) line 3 | word for word |
| 11 | s08b | Probability of being a carrier = 2/3 | ½ | (c) line 3 | word for word |

- Missing lines: none.
- Order: the teachers' order.
- Nothing is on the copy that the question did not ask for.
- Marks add up: 1 + 1 + (1 + ½ + ½) = 4, which is [1] + [1] + [2].
- Format (guide §3): the part labels are in `n`; the heads are verdicts; the cross uses × and → with spaces around ":"; the fractions are stacked; 1/4 carries "(25%)"; green is used only on answer lines and red only for the trap; spellings are NCERT's (thalassemia, haemoglobin).

Recomputed in Python:
- the Punnett cells are AA, Aa, Aa, aa, a ratio of 1 : 2 : 1;
- P(aa) = 1/4 = 25%;
- P(Aa | unaffected) = 2/3; P(AA | unaffected) = 1/3; P(unaffected) = 3/4; Aa out of all four cells = 1/2;
- marks total 4;
- the round-1 counter-example holds: for AA × Aa, P(carrier | unaffected) = 1/2. So limiting the 2/3 to Aa × Aa, as the fix did, was right.

Asks:
- s04, Both Aa: right. Both AA and "AA or Aa" are real mistakes and are wrong.
- s05, Father I-1: right. Mother I-2, Father II-3 and Mother II-4 are real mistakes and are wrong.
- s07 tiles, 1/4: right. 1/2 and 3/4 are real slips.
- s08, 2/3: right. 1/3, 1/2 and 3/4 are each a named slip.
- Nothing asked is on the board early: row "a" of the table appears only in the s07 praise; "AA or Aa" and the 2/3 line appear only after ask 4.

## 4. Screens

- No text is cut off or overlapping at rest.
- No Devanagari is on screen.
- No answer is visible before its ask, and no option wraps badly.
- The fractions render cleanly.
- The question card fits at 360.
- Transient glide frames at section changes (360 `34_4-0-s07`, `45_4-1-ask`; 1280 `41_4-2-end`) are the known player glide (KNOWN-ISSUES, shared player). They are not lesson faults.

## 5. Remaining problems

**Blocking: none.**

Notes, for the video check (no lesson change asked):
- **N1 (s08b):** at 390 (`41_4-2-s08b`) and 1280 (`40_4-2-s08b`), the 2/3 line is still being written when the end card opens. The test runs at 3×, and the pen does not speed up with the rate, so at 1× with real voice the line should rest about 2 s. At 360 it is seen complete. Confirm this in the video. If it does not rest, move s08b's second write from 1.3 to 1.15, onto "probability 2/3".
- **N2 (end):** remember tip 3 is not reached on screen before the end card in any test run. This is the known player issue "End card opens before the remember tips are written". Confirm it in the video.
- **N3:** the 1-px pedigree size change in a loaded 390 run did not repeat. If it comes back, it belongs in KNOWN-ISSUES.

Final verdict: PASS (0 fixes).
