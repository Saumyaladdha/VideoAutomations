# Writer notes: c12-hist-colonialism-countryside-01

## 21 December 2026: fixes 1 to 4 of `review/final-check.md`

Made by `reshape_r7.py` (changed and run; `lesson.json` is its output).

1. **s01b is the receipts prediction.** New title "A prediction: the receipt clause", Sir's single line as the reviewer wrote it (14 words). Its board only underlines `rcpt` at 0.3. The mcq of s06 moved here unchanged: prompt, the three options in the same order, nudges, praise, hint. The parts `rate`, `h48`, `h96`, `h192`, `h288` and `res` of the figure `hire` are deleted. The one line it had left was removed later too; see "Screen fix". The section title is now "The deed: a prediction".
2. **s03 carries the whole of (5.2).** Underline `rate` at 0.3, highlight `yr` at 0.4, the line "“the hire thereof”: one hire for the set" (small, blue) at 0.45, then the month strip (12 months × Rs 4 = Rs 48) and the point. Sir's two lines are unchanged, so s03 keeps its recording.
3. **s06 teaches; it has no ask.** Board: heading "(5.3) From the chapter", then a pulse on `den`, then `ref` is shown. See the next section for its line.
4. The lesson has 1 ask for 4 marks. The validator gives the expected C6 warning and no error.

### Not as written, and why

The one ask now comes at 19 s. Everything after it is one stretch of talk: the praise, s02, s03, s05, s06, s08 and the end. With fixes 1 to 3 exactly as written, that stretch was 154 words, about 59 s. R7 and C11 allow 45 s, and C11 is an error in a rules-2 lesson. No second ask passes the outsider test. The sum, the clue phrases, the court and "pay again" were all removed earlier for that reason. So the lines after the ask were cut back to 114 words, about 44 s, by removing repeats. Every mark-earning step is still said and written.
- s02: "(5.1): the very same dikhata hai, debt ne use helpless banaya." / "Mark condition ka hai, quotation ka nahi." (same two ideas, shorter)
- s05: "Ab (5.3), do marks: ek point source se, ek chapter se." and "Deed ki last line: contend yaani claim karna." become one sentence, "(5.3) ka pehla point source se: contend yaani claim karna." The "Sample split: (I) 1 + (II) 1" line still writes the split. The third sentence is unchanged. The board times moved with the sentences.
- s06: one line instead of the reviewer's two: "Doosra point chapter se: tumhara prediction, moneylenders receipts dene se refuse karte the." It keeps the reviewer's idea: the chapter point is the opening prediction.
- s08: one line for the two: "To hire dobara maanga ja sakta tha, aur deed court se enforce ho sakti thi." Point (II) is still the bank's sentence, written in full.
- end: one exam tip (R8: the one trap to remember): "Exam tip: two-mark part me ek point chapter se zaroor do." The tip about 1-mark parts was said already in s02 and s03, and it stays on the end card as a remember point.

### Voice

- The moved answer lines have the same words and kind, so the same hash. Their takes were copied from `s06_ok`, `s06_w0`, `s06_w2` and `s06_hint` to `s01b_ok`, `s01b_w0`, `s01b_w2` and `s01b_hint`, with their `voice-meta.json` entries.
- Recorded again: s01b, s02, s05, s06, s08, end.

### Screen fix after looking (the figure `hire` is gone)

- With the one-line figure "Sold for the debt, then hired back" kept after the source card, as fix 1 asked, the board at 360x640 glided to that line when the ask card opened. That pushed the underlined deed line out of view, so the card covered the line the ask is about.
- With the figure first and pinned, the ask card covered the source card.
- So s01 now has no figure. Its board is the deed, with "I have sold to you" underlined and "the very same …" highlighted as Sir says them. With the deed card alone on the board, its underlined last line stays in view above the ask card at all three sizes (`test/360x640-wrong/03_ask-s01b.png`). The figure and `fig_hire.svg` are deleted.
- s01b's title is "Receipts", not "A prediction: the receipt clause", so the heading "THE DEED: A PREDICTION · RECEIPTS" fits on one line. The two-line heading was cut at the top edge after the answer.
- `style.opening` is now `predict-first`, which is what the lesson does now. "draw-first" was no longer true, and "read-and-mark" gave one more variety warning.

### Numbers after the last build

- validate: 0 errors, 1 warning (C6, 1 ask). Voice 67 s of 210 s. First ask at 20 s, recorded; the limit is 20 s, with 10% slack for recorded time. Longest talk 47 s, recorded, against 45 s with slack to 49.5 s; by the words it is 44 s.
- Speech check: 15 of 15 clips pass. All three tests pass (360x640-wrong, 390x844, 1280x720).

### Left for the reviewer

- The first ask is at 20 s and the talk after it is 47 s. Both pass only because recorded time gets 10% slack. If the owner wants them strictly under the limits, cut about 3 words from s01 or the intro, and a few more after the ask.
- `compare.py` also warns that the opening "predict-first" is used in 2 of 3 lessons, and device "why" in 2 of 3.
- `compare.py` warns "no signature interaction". The deleted pick was the lesson's only one, and the one ask left is an mcq, moved unchanged as the fix asked. A bet on the prediction would be the only signature interaction that fits (History allows it), but no review has asked for one.
