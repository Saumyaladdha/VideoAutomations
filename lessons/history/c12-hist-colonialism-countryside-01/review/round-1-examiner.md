# Examiner review, round 1: c12-hist-colonialism-countryside-01

History, Class 12 · Ch 9 Colonialism and the Countryside · Source-based, 4 marks (1 + 1 + 2) · teachers' bank Q5 "Deeds of hire"

Read: `question.json`, `lesson.json`, `script.md`, `subjects/history/guide.md` (sections 2, 3, 7), `pipeline/rules/exam-first.md`, `pipeline/rules/formats.md`, and the bank's text (`data/sme-cbq/raw/history.md`, lines 1208 to 1225). Screens checked: `test/1280x720/24_3-1-s06.png`, `29_3-1-s06-ok.png`.

## 1. The copy as the board shows it at the end

The source card (`question.source`) and the three parts sit above the copy. Marks on the card: underline `sold`, `rcpt`, `poss`, `need` (at the answer), `rate`; highlight `same`, `cond`, `yr`, `rfs`, `cmp`.

| # | Scene | Block | On the board | Mark |
|---|---|---|---|---|
| 1 | s02 | `point` (5.1) | **They reveal how helpless debt had made the peasant,** who now had to pay hire for the same carts and bullocks that the peasant had once owned. | 1 |
| 2 | s04 | `write` sm blue (rough) | 4 × 12 = 48 | none |
| 3 | s04 | `point` (5.2) | **The peasant would pay Rs 48 in a year.** Refusing was not possible, because the peasant could not continue to cultivate the land without animals. | 1 |
| 4 | s05 | `write` sm blue | Sample split: (I) 1 + (II) 1 | none |
| 5 | s05 | `point` (5.3) (I) | **The peasant had agreed not to claim** / quote: “In the absence of a receipt I shall not contend that the hire had been paid.” / that the hire was paid if there was no receipt, so even a real payment could be denied. | 1 |
| 6 | s06 | `point` (II) | **Ryots complained that moneylenders** refused to give receipts. The peasant could thus be asked to pay again, and such deeds could be enforced through the court. | 1 |

Marks on the copy: 1 + 1 + 1 + 1 = 4 = the question's marks. Per part: (5.1) 1, (5.2) 1, (5.3) 2, as the bank prints them. The (5.3) split is labelled "Sample split" once (guide section 2).

## 2. Model answer line → on the copy?

Checked in Python: for every point, `n + head + text` equals the bank's line(s) character for character.

| Model answer line (bank) | On the copy? | Note |
|---|---|---|
| (5.1) They reveal how helpless debt had made the peasant, who now had to pay hire for the same carts and bullocks that the peasant had once owned. [1] | Yes, row 1 | Word for word. Head split at the first comma (51 chars, under 56). Mark 1. |
| (5.2) The peasant would pay Rs 48 in a year. | Yes, row 3 head | Word for word. "Rs 48" as the guide writes money. Rough line `4 × 12 = 48` precedes it, as guide section 3 asks. |
| Refusing was not possible, because the peasant could not continue to cultivate the land without animals. [1 for (5.2)] | Yes, row 3 text | Word for word. Both halves in one block with one tick, matching the bank's single mark. |
| (5.3) (I) The peasant had agreed not to claim that the hire was paid if there was no receipt, so even a real payment could be denied. | Yes, row 5, **but broken by the quote** | Head + text are the bank's sentence, but the player puts `quote` between head and text (`pipeline/player/blocks.js` line 27), so the line reads "The peasant had agreed not to claim “In the absence of a receipt ...” that the hire was paid ...". See Fix 1. |
| (II) Ryots complained that moneylenders refused to give receipts. The peasant could thus be asked to pay again, and such deeds could be enforced through the court. [2 for (5.3)] | Yes, row 6 | Word for word, with the bank's number "(II)". |

Order: (5.1), (5.2) sum then reason, (5.3) (I) then (II): the bank's order. Nothing on the copy that the question did not ask for: no date, no Limitation Law, no Supa, no cotton boom.

## 3. Format against the History guide

- Source-based row (guide section 2): (5.1) and (5.2) one or two sentences each, (5.3) two points, marks 1, 1, 1 + 1. Matches.
- Numbering: "(5.1)", "(5.2)", "(5.3) (I)", "(II)", as the guide's sample. Matches.
- Money: "Rs 48", "Rs 2,000", "Rs 100"; the source's "Rupees four a month" kept in words. No "₹", no "Rs.". Matches.
- Dates: "November 1873" only inside the source; no century in figures, no BC/AD. Matches.
- Source box: `title`, `text`, `from` equal `question.json` once the `[[key|…]]` markers are removed; all four "..." and "(this)" kept; italic `from` line present. Parts equal the bank's wording, with the bank's space before "?". Matches.
- Quotes: curly. The one `quote` is word for word in the source (checked). But see Fix 1 on where it lands.
- Reviewer's list (section 7): items 1, 2, 3 (except Fix 1), 4, 6, 7, 8, 10, 11, 12, 13 all clear. Item 7: (5.1) and (5.2) are answered from the passage; (5.3) (II) brings the chapter's complaint and the court fact, and Sir says so ("chapter ek baat aur batata hai, box nahi").

## 4. Numbers, recomputed in Python

- 4 × 12 = 48 → "Rs 48 in a year". Correct.
- Wrong option "Rs 192" = 4 × 12 × 4 (a hire per bullock): 192. A real slip; correct as a wrong option.
- Wrong option "Rs 4" = the monthly rate copied: a real slip.

## 5. Facts

- "Ryots complained that moneylenders refused to give receipts": NCERT Theme Nine, section 3.6 ("In petitions that the Deccan Riots Commission collected, ryots described ... refused to give receipts when loans were repaid"); also Source 8. Correct.
- "such deeds could be enforced through the court": NCERT's full Source 9 ("In cases of conflict, these deeds could be enforced through the court"), a sentence the bank cut. Correct, and correctly treated as a chapter fact.
- s06 voice: "Deccan Riots Commission ne ryots ki petitions jama ki thi": matches NCERT's "petitions that the Deccan Riots Commission collected".
- `words`: "ryot ... the way the term raiyat was spelt in British records": NCERT's own gloss. Correct.

## 6. The asks

| Scene | Part | Kind | Right option | Wrong options: real mistakes? | Already on the board? |
|---|---|---|---|---|---|
| s02 | (5.1) | mcq | "Debt made him helpless: he now hires what he once owned" (the model line's idea) | "well off" (list read as wealth), "still owns" (misses "I have sold to you"), "new carts" (misses "the very same"): all real | No: point (5.1) is written at `ok:1.4` |
| s03 | (5.2) reason | catch | "without animals he could not continue to cultivate" (word for word in the source; the bank's reason) | "He had to sign a deed of hire" (how, not why), "So he took land on rent ..." (what, not why), "these animals and carts did not belong to him" (a clause): all real, all in the source | No: `need` is underlined only at `ans` |
| s04 | (5.2) sum | mcq | Rs 48 | Rs 4, Rs 192: real slips | No: `4 × 12 = 48` and the point are written after the answer |
| s06 | (5.3) (II) | mcq | "Moneylenders refused to give receipts" | three true NCERT complaints that are not about receipts: the right kind of distractor | No: "refused to give receipts" is never said or shown before |

Every right option is right, every wrong option is wrong, nothing asked is already on the board.

## 7. Problems and exact fixes

**Fix 1 (s05, point "(5.3) (I)"): the `quote` splits the mark-earning sentence on the copy.**
The `point` block renders `quote` between `head` and `text`. Here the head is a fragment ("The peasant had agreed not to claim"), so the copy reads: "The peasant had agreed not to claim “In the absence of a receipt I shall not contend that the hire had been paid.” that the hire was paid if there was no receipt, so even a real payment could be denied." A student copying the board writes a broken sentence for the first mark of (5.3), and the bank's line is no longer one sentence (guide section 7, item 3). The guide also keeps `quote` for "a clue the student has just found in the source"; there is no ask in s05, so the student found nothing here. The clause is already underlined on the card (`rcpt`, s01b) and read aloud by Sir in s05.
Exact fix: in `lesson.json`, scene `s05`, board item `{"type": "point", "n": "(5.3) (I)", ...}`, delete the key `"quote": "In the absence of a receipt I shall not contend that the hire had been paid."`. Keep `n`, `head`, `text`, `mark` and `at` as they are. Rerun `validate.py`, `build.py` and the three `test.js` runs.

## Notes (no fix asked from the examiner)

- (5.2) carries two asks (s03 `catch`, s04 `mcq`), while guide section 4 says "one ask a part" and `formats.md` says "one ask per sub-part at most" for `case`. The total, 4, is inside 3 to 4 for 4 marks, both asks are on mark-earning halves of the one (5.2) line, and the sum's final value is the student's (exam-first). The copy is not affected; the content-reviewer may rule on the ask rule.
- "(5.2) me do sawaal hain aur mark ek" (part say) is said again at the start of s03 ("Ab (5.2): do sawaal, mark ek"); and the (5.3) part say and s05's first line both say one point from the source, one from the chapter. Voice repetition only; the copy is not affected.

Examiner verdict: FIX

1. s05, point "(5.3) (I)": delete the `quote` key so the bank's sentence "The peasant had agreed not to claim that the hire was paid if there was no receipt, so even a real payment could be denied." reads unbroken on the copy.
