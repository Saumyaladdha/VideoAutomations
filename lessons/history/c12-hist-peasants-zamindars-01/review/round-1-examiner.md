# Round 1 · Examiner review: c12-hist-peasants-zamindars-01

History · Class 12 · Ch 8 Peasants, Zamindars and the State · teachers' bank Q1 (p. 30) · Assertion–Reason · 1 mark · format `assertion-reason`

I did not write this lesson. Read: `question.json`, `lesson.json`, `script.md`, `subjects/history/guide.md` §2, §3, §7, `pipeline/rules/exam-first.md`, `pipeline/rules/formats.md`, and the bank text (`data/sme-cbq/pages/history/text.txt` lines 1047-1061).

## 1. The copy as the board shows it at the end

Question card (s01): the question text and options A to D, the same as the bank. Clues underlined: "Deserting the village", "Uncultivated land was relatively easy to get", "competition over labour resources". "ineffective" is highlighted (s02, during the praise).

| # | Scene | Block | Content | Mark |
|---|---|---|---|---|
| 1 | s02 (at 0.85) | `point` | **Check (R): true** · Peasants who left a village could find uncultivated land elsewhere, and their labour was in demand. | – |
| 2 | s02 (at ans) | `point` | **Check (A): false** · So desertion was an effective weapon in their hands. They used it when the panchayat failed to bring about a compromise over excessive revenue demands. | – |
| 3 | s03 (at ans) | `point` | **Link** · (R) is true, and it shows why (A) is false. | – |
| 4 | s03 (ok:2.4) | `write` green | Ans. D. (A) is false, but (R) is true. | **1** |

Marks on the copy: 1 = the question's 1 mark.

## 2. Model answer line → on the copy?

| Model answer line (bank) | On the copy? | Note |
|---|---|---|
| Ans. D. (A) is false, but (R) is true. [1] | Yes, block 4 | Word for word; 38 characters (under 40); the only marked line, as the guide puts the mark on the option line. |
| Explanation : (R) is true, and it shows why (A) is false. | Yes, block 3 | Word for word as the text of "Link". Moved after the checks, as guide §2 orders an A–R copy (checks, link, option line). This is also the sentence reviewer's list item 9 needs with key D and a true (R). |
| Peasants who left a village could find uncultivated land elsewhere, and their labour was in demand. | Yes, block 1 | Word for word; the head "Check (R): true" is the guide's own label. |
| So desertion was an effective weapon in their hands. | Yes, block 2 | Word for word; under "Check (A): false". |
| They used it when the panchayat failed to bring about a compromise over excessive revenue demands. | Yes, block 2 | Word for word; same point as the line before, like the guide's two-sentence Check (A) example. |

Nothing on the copy that the question did not ask for. Bank sentence order kept ((R) fact, then (A) judged); only the summary sentence moves to the link position, per the guide.

## 3. Format (guide §2, §3, §7)

- A–R shape: check, check, link, option line with the option's full text and "Ans.": correct.
- The checks match the option: (R) true, (A) false → D. Correct (item 9).
- No dates, eras, numbers, money or Indian terms needing a gloss; "Mughal India", "panchayat" as NCERT. No BC/AD, no "%", no straight quotes on screen (`remember` uses curly “ineffective”).
- Heads 4 to 16 characters (limit 56). Answer line is option D (short), so no `wrap` needed.
- No mark split shown, so no "sample" label needed (item 13). Marks add up: 1 of 1.
- No careful word in the bank to keep; nothing hardened into "proves".
- Question text and options in `lesson.json` equal `question.json` once the `[[key|…]]` clue markers are removed (checked in Python).

## 4. Numbers and facts

No numbers on the copy. Checked in Python: every `text` on the board is a substring of the bank's answer; marks sum to 1.0 = `marks`. Facts agree with the bank and with NCERT Theme Eight §2.2 (panchayat suggests compromise; where it fails, peasants desert; open land and competition for labour make desertion a potent weapon). Word cards (panchayat, compromise, revenue demand) say nothing beyond the chapter.

## 5. The asks

- **s02, mcq with bet: "Did leaving the village work? Is (A) true?"** Right option "It worked, but (A) denies it: false" is right. "It failed, and (A) agrees: true" is the real misreading of the chapter; "It worked, and (A) agrees: true" is the real trap of missing "in-" in "ineffective"; "It failed, but (A) denies it: false" is wrong on both steps (weak but wrong, and its feedback says so). The answer is not on the board before the ask: block 1 gives the evidence, block 2 (the verdict) appears only at `ans`.
- **s03, mcq: "Which option goes on the answer line?"** D is right; A, B, C are each a real A–R mistake (both-true with link, both-true without link, true/false swapped), and each feedback names the error without giving the letter. The two check heads are on the board, which is the intended route, not a giveaway of the option line.
- Two asks: within guide §4 (two at most for A–R). The option is never shown or asked before the checks.

## 6. Problems

No mark-earning line is missing or wrong, the marks add up, and no fact is wrong. Two small notes for the writer, not blocking:

- s02: the `mark` item underlining `desert` at 3.5 repeats the underline already drawn in s01 at 0.3. It changes nothing on the copy. If the aim is to point at the deciding word as Sir says "what does the Assertion say?", the target for that moment is `ineff`, but highlighting it before the ask would give the answer away, so the simplest fix is to drop the repeat. Optional.
- s02: block 1 (Check (R)) is written at 0.85 by Sir, not at `"at": "ans"` as `analysis.md` notes say for each check. This is consistent, because (R) is not an ask here (Sir states it as a direct fact), and the guide allows two asks at most. No change needed.

Examiner verdict: PASS

Fixes: none.
