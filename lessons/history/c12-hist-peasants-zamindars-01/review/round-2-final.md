# Round 2 · Final review: c12-hist-peasants-zamindars-01

History · Class 12 · Ch 8 Peasants, Zamindars and the State · teachers' bank Q1 (p. 30) · Assertion–Reason · 1 mark · format `assertion-reason`

I did not write or fix this lesson. I read the step 9 guide, the three reviewer specs (examiner, content-reviewer, screen-reviewer), `subjects/history/guide.md` sections 2, 3 and 7, `question.json`, `lesson.json`, `script.md`, `review/round-1-*.md` and `review.md`.

## 1. Did the round-1 fixes land?

| Round-1 fix | Landed? | Where I checked |
|---|---|---|
| Content 1: s03 `say[0]` and the option-A nudge no longer say that (R) is "about desertion itself" | Yes | s03 `say[0]`: "…desertion se hi juda lagta hai…". The option A nudge: "Reason desertion se juda hai, ye sahi hai, …". hi, dev and en all match. |
| Content 2: plain Ask 1 options | Yes | "It failed, so (A) is true" / "It worked, so (A) is true" / "It worked, so (A) is false" ✓ / "It failed, so (A) is false". Order, `v`, `ok` and nudges are unchanged, and each nudge still fits its option. |
| Content 3 / Screen 1: Assertion out of view at Ask 1 | Yes (in the lesson) | Prompt: "(A) calls desertion ineffective. Did it work? Is (A) true?" On screen at 360 `08_ask-s02`/`11_ask-s02`, 390 `07`/`08` and 1280 `07`. The `ineff` highlight still comes only at `ok:1.5`. The writer's reason for going against content fix 3's "do not copy (A)'s words" holds: the word is not marked, Sir reads it aloud in s01, and the student must still judge from Check (R) that desertion worked. The [player] part is recorded under plan.md "Needs". |
| Content 4: A–D badges on a non-option ask | Refused with a good reason ([player]) | Recorded in plan.md "Needs". With the plain wording of fix 2, the risk is small. |
| Content 5: intro and end-line nits | Yes | The intro opens "Ek mark, do statements, chaar options: …". The end line is "…yahan ek word, ineffective, ne poori baat ulat di." |
| Screen 2: marks badge pushed out of the card | Yes | `question` item `label: "Assertion–Reason · teachers' bank"`. "1 MARKS" sits inside the card at 360 (`00`), 390 (`00`) and 1280 (`00_0-0-s01.png`). The plural "MARKS" is [player] and recorded. |
| Screen 3: "Earlier boards" pill | No change needed ([player], known) | It still shows only on the end frames (360 `20`/`21`, 390 `15`/`16`, 1280 `13`/`14`), when the lesson is complete. |
| Examiner (optional note): drop the repeated `desert` underline in s02 | Yes | s02's board has no `mark desert` any more. |

## 2. Checks I ran

- `validate.py`: PASS, 0 errors, 1 warning ("1 sections"; a 1-mark Assertion–Reason question; justified in plan.md). 16 voice clips.
- `compare.py`: PASS, 0 errors, 0 warnings (against the 2 other History lessons).
- Freshness: `index.html` 18:12:18. Every `sheet*.png` is from 18:13:30 to 18:13:45, and every `report.json` is newer too. `test/` holds exactly the three runs, so no rebuild was needed.
- `report.json`: all three runs finished with 0 errors, 0 overflow, 0 hidden and 0 size changes. The 360 run went wrong first: s02 wrong then right, s03 A then D.
- Contact sheets, every one: 390 sheet0 and sheet1, 360-wrong sheet0 and sheet1, 1280 sheet0 and sheet1, plus the single shots 1280 `00`, `07` and `13`.
  - Nothing is cut off or overlapping, and the long options A and B wrap cleanly.
  - The ask options are one line each at 360.
  - No Devanagari is on screen, and there is no jump or vanished line.
  - Check (A) appears only after the right answer (360 `12`, 390 `09`). The highlight on "ineffective" comes only in the praise (360 `14`, 390 `11`). The Link and the answer line come only after the s03 ask (360 `20`, 390 `15`).
  - The end card fits at every size, caught mid-pen.

## 3. The copy, marked again

| # | Scene | Block | On the copy | Mark |
|---|---|---|---|---|
| 1 | s02 (0.85) | point | **Check (R): true**: Peasants who left a village could find uncultivated land elsewhere, and their labour was in demand. | – |
| 2 | s02 (ans) | point | **Check (A): false**: So desertion was an effective weapon in their hands. They used it when the panchayat failed to bring about a compromise over excessive revenue demands. | – |
| 3 | s03 (ans) | point | **Link**: (R) is true, and it shows why (A) is false. | – |
| 4 | s03 (ok:2.4) | write green | Ans. D. (A) is false, but (R) is true. | 1 |

| Model answer line | On the copy? | Note |
|---|---|---|
| Ans. D. (A) is false, but (R) is true. [1] | Yes, #4 | Word for word, and the only mark. |
| Explanation : (R) is true, and it shows why (A) is false. | Yes, #3 | Word for word. It sits in the link position (guide §2 A–R shape), which satisfies item 9 (key D with a true (R)). |
| Peasants who left a village could find uncultivated land elsewhere, and their labour was in demand. | Yes, #1 | Word for word. |
| So desertion was an effective weapon in their hands. | Yes, #2 | Word for word. |
| They used it when the panchayat failed to bring about a compromise over excessive revenue demands. | Yes, #2 | Word for word. |

Recomputed in Python:
- Every board sentence is a substring of the model answer, and nothing on the copy goes beyond it.
- The question text, with `[[…]]` removed, and the options equal `question.json`.
- Marks: 1.0 = `marks` 1. No split is shown, so no "sample" label is needed.
- The A–R truth table with (A) false and (R) true leaves only ['D'].
- In Ask 1, the only option with "worked" and "(A) false" is the one marked `ok`.
- No Devanagari, straight `"` or `%` in any on-screen string.

There are no numbers, dates or names to check. The facts agree with the model answer, and with NCERT Theme 8 §2.2.

## 4. Remaining problems

None that block.

Notes, not fixes:
- The three [player] items in plan.md "Needs" have not yet been copied into `pipeline/KNOWN-ISSUES.md`. That is the orchestrator's job, not the lesson's:
  - keeping the marked target in view when an ask opens;
  - the marks badge wrap and "1 MARKS";
  - the A–D badges on a non-option ask.

Final verdict: PASS. Remaining fixes: 0.
