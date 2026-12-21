# Final review, round 2: c12-hist-colonialism-countryside-01

History, Class 12 · Ch 9 Colonialism and the Countryside · Source-based, 4 marks (1 + 1 + 2) · teachers' bank Q5 "Deeds of hire". Reviewer: fresh final reviewer (did not write or fix the lesson).

Read: step 9 README, `examiner.md`, `content-reviewer.md`, `screen-reviewer.md`, `subjects/history/guide.md` sections 2, 3, 7, `question.json`, `lesson.json`, `script.md`, `review/round-1-*.md`, `review.md` (writer's "Changes made (round 1)"), `analysis.md` (NCERT citations).

## 1. Round-1 fixes: did they land?

| Round-1 fix | Landed? | Evidence |
|---|---|---|
| E1 / C2 / S3: no `quote` inside point (5.3) (I) | Yes | `lesson.json` has no `quote` key at all; the point is `n`, `head`, `text`, `mark`. Screens 390 `30_3-1-s06`, 360 `39_3-1-s06`: the sentence reads unbroken. |
| C2: clause shown on the source instead | Yes | `[[own|obtain a receipt in your own handwriting]]` tagged; s05 board: Sample split 0.5, card "The deed, for (5.3)" 0.8, underline `own` 1.3, `rcpt` 2.2, heading "(5.3) From the source" 3.0, point 3.15. 390 `29_3-0-s05`, 360 `38_3-0-s05` show both underlines while Sir reads them. |
| S3 (separate `quote` items) | Refused, good reason | No `quote` board block exists in the schema/player; C2's route meets the same aim (board not empty, sentence unbroken). |
| C3 / S4: s02 board not empty | Yes | Card at 0, underline `sold` 1.2, highlight `same` 1.7, rough line `“I have sold to you” → “the very same”` 1.75 (word for word from the source, no answer). Stays above the ask card at 360 (`14_ask-s02` to `18_after-s02`) and fits at 1280 (`14_after-s02`). |
| S1: rate visible during s04 ask | Yes | Rough line `Rate: “Rupees four a month”` at 1.35; visible above the ask card through the wrong tap and nudge at 360 (`31_ask-s04` to `36_2-1-s04-ok`). Does not give Rs 48. |
| C1: s06 trap ask needs the trap | Yes | `crop` replaced by `again` "He agreed not to claim payment without a receipt" (point (I) again); hint no longer names receipts; `rcpt` still position 1. |
| C6 + S2: s06 prompt | Yes | "Which complaint fits the receipt condition?" stands on its own; uses the question's word "condition". |
| C6: "shart" / "saboot" | Yes | grep: none left in `lesson.json`. |
| C7: s02 duplicate mistake | Yes | `owns` replaced by `kind` "The moneylender kindly lent them back to him" with its own nudge. |
| C4: copied opening | Yes | Intro sentence 1 is new; "Ghabrao mat" and "chalo saath me dekhte hain" gone; no "once owned" in the intro. |
| C5: s05 sentence 1 | Yes | "Ab (5.3), do marks, yaani do points; pehla point deed ki isi condition se." The s06 bridge now pre-empts a real doubt. |
| S5: s06 heading + title | Yes | Heading "(5.3) From the chapter" at 2.0; scene title "Point (II): from the chapter"; header fits one line at 360 and 390. |

All 12 round-1 items are in; the one refusal (S3's `quote` blocks) is justified.

## 2. Checks run

- `validate.py`: PASS, 0 errors, 0 warnings, 30 voice clips (pattern T T A:mcq A:catch A:mcq T A:mcq).
- `compare.py`: PASS, 0 errors, 2 warnings (catch in 2 of 3 History lessons; device "trap-word" in 2 of 3). These are library-budget warnings caused by `c12-hist-kinship-caste-class-01` gaining a catch after round 1; the catch on the source for (x.2) is what the History guide names for this pattern. Not a lesson fault; left to the orchestrator.
- Tests: `test/` holds exactly `390x844`, `360x640-wrong`, `1280x720`. Every `sheet*.png` (18:45 to 18:49) is newer than `index.html` (18:39:50). All three `report.json`: finished, 0 errors, 0 overflow, 0 hidden, 0 size changes, every ask found (360 run taps a wrong option first on all four asks).
- Looked at all 13 contact sheets (390: 4, 360: 5, 1280: 4) and `1280x720/14_after-s02.png` at full size. No cut-off, overlapping or wrapped-badly text; no Devanagari; no answer visible before its ask ("helpless", "4 × 12 = 48", "Rs 48", "refused to give receipts" and the `need` underline all appear only after the right tap); the catch target stays above the ask card at 360 (`22_2-0-ask`); no answer card covers what is asked.

## 3. The copy against the teachers' model answer

The copy at the end of the lesson:

| # | Scene | Block | On the board | Mark |
|---|---|---|---|---|
| 1 | s02 | write sm blue (rough) | “I have sold to you” → “the very same” | none |
| 2 | s02 | point (5.1) | **They reveal how helpless debt had made the peasant,** who now had to pay hire for the same carts and bullocks that the peasant had once owned. | 1 |
| 3 | s04 | write sm blue (rough) | Rate: “Rupees four a month” | none |
| 4 | s04 | write sm blue (rough) | 4 × 12 = 48 | none |
| 5 | s04 | point (5.2) | **The peasant would pay Rs 48 in a year.** Refusing was not possible, because the peasant could not continue to cultivate the land without animals. | 1 |
| 6 | s05 | write sm blue | Sample split: (I) 1 + (II) 1 | none |
| 7 | s05 | heading | (5.3) From the source | |
| 8 | s05 | point (5.3) (I) | **The peasant had agreed not to claim** that the hire was paid if there was no receipt, so even a real payment could be denied. | 1 |
| 9 | s06 | heading | (5.3) From the chapter | |
| 10 | s06 | point (II) | **Ryots complained that moneylenders** refused to give receipts. The peasant could thus be asked to pay again, and such deeds could be enforced through the court. | 1 |

| Model answer line | On the copy? | Note |
|---|---|---|
| (5.1) They reveal how helpless debt had made the peasant, … once owned. [1] | Yes, row 2 | `n + head + text` equals the bank line exactly (Python). Head 51 chars (≤ 56). |
| (5.2) The peasant would pay Rs 48 in a year. | Yes, row 5 head | Exact. "Rs 48" per guide section 3; rough sum before it. |
| Refusing was not possible, because … without animals. [1] | Yes, row 5 text | Exact; one block, one mark, as the bank. |
| (5.3) (I) The peasant had agreed not to claim … could be denied. | Yes, row 8 | Exact and now unbroken on screen. |
| (II) Ryots complained that moneylenders refused to give receipts. … through the court. [2 for (5.3)] | Yes, row 10 | Exact, bank's number "(II)". |

- Order matches the bank. Nothing on the copy the question did not ask for (the headings are the guide's own signposts; the rough lines are word for word from the source).
- Marks: 1 + 1 + 1 + 1 = 4 = question marks; per part 1, 1, 2 as printed; the (5.3) split is labelled "Sample split" once.
- Source box: `title`, `text` (markers stripped) and `from` equal `question.json` exactly; all four "..." and "(this)" kept. Parts equal the bank's wording, with the space before "?".
- Guide section 7 items 1 to 14: all clear (no BC/AD, no "%", "Rs" without full stop, NCERT spellings, careful words "could" kept, (5.1)/(5.2) from the passage, (5.3) (II) from the chapter and Sir says so, curly quotes, no invented year).

## 4. Numbers and facts, recomputed

- 4 × 12 = 48 → "Rs 48 in a year" ✓. Wrong option Rs 192 = 4 × 4 × 12 (hire per bullock) ✓, Rs 4 = monthly rate ✓.
- Voice: "attharah sau tihattar" = 1873 ✓; "adtalis" = 48 ✓; "chaar rupaye mahina, barah mahine" ✓.
- s06 distractors are true NCERT complaints not about receipts (new bond every three years; over Rs 2,000 interest on a loan of Rs 100), plus `again` = point (I) restated: each a real mistake, each wrong for (II) ✓.
- "refused to give receipts" (NCERT Theme Nine 3.6, p. 254; Source 8) and "such deeds could be enforced through the court" (NCERT Source 9's sentence cut by the bank) ✓. "Deccan Riots Commission … petitions" ✓.

## Remaining problems

None that meet the FIX bar (wrong fact or number, missing mark-earning line, broken or cut-off screen, answer given away).

Notes only (no fix asked):
- s05: "Sample split: (I) 1 + (II) 1" is on screen for only about 0.3 of a sentence before the (5.3) card covers the view (390 `28_3-0-s05`, 360 `37_3-0-s05`). It stays on the copy and the writer's order is deliberate (so the card can follow the marks); acceptable.
- `words`: the "hire" card's example "…the carriages and bullocks he once owned." can be opened via Aa before the s02 ask. The board already shows `“I have sold to you” → “the very same”` by then, and the card does not say "helpless", so it is not a give-away; a neutral example would be tidier.
- End card "No receipt, no proof of payment." is half-drawn under the "Lesson complete" sheet in the silent tests (390 `38_end`, 360 `50_end`): test timing, already logged in round 1; check it in the video.
- `compare.py` variety warnings (catch, trap-word): library budget, for the orchestrator.

Final verdict: PASS
