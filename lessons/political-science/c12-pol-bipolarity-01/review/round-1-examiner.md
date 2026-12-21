# Examiner, round 1: c12-pol-bipolarity-01

Question: time-order MCQ, 1 mark (teachers' bank, Chapter 1 The End of Bipolarity, Q1). Format `mcq`, guide section 2 row Q1, `order` ask on a `slots` block variant.

Read: question.json, lesson.json, script.md, subjects/political-science/guide.md (sections 2, 3, 7), pipeline/rules/exam-first.md, pipeline/rules/formats.md, test end screens at 390x844, 1280x720 and 360x640.

## 1. The copy as the board shows it at the end

| # | Scene | Block | Text | Mark |
|---|---|---|---|---|
| 1 | s02 | `slots` title | Oldest first | - |
| 2 | s02 | slot 1 (student's tap) | (ii) Socialist Revolution in Russia | - |
| 3 | s02 | slot 2 (student's tap) | (i) Gorbachev became Gen. Secretary | - |
| 4 | s02 | slot 3 (student's tap) | (iii) fall of the Berlin Wall | - |
| 5 | s02 | slot 4 (student's tap) | (iv) disintegration of the USSR | - |
| 6 | s02 | `write` blue, wrap, at `ok:2.1` | 1917 → 1985 → November 1989 → December 1991 | - |
| 7 | s03 | `write` green, at `ans` | Answer: (B) (ii), (i), (iii), (iv) | 1 |

Total on the copy: 1 mark = the question's 1 mark. No `given` block (correct for this subject). The question card (s01) is not part of the copy.

## 2. Model answer line → on the copy? → note

| Model answer line | On the copy? | Note |
|---|---|---|
| **Ans. (B) (ii), (i), (iii), (iv)** [1] | Yes, row 7 | "Ans." dropped and "Answer:" used, as guide section 2 says. Full option text, not the letter alone (guide 7.7). Green, mark 1 on this line only. 34 characters, under the 40 limit, so no wrap needed. |
| Socialist Revolution in Russia (1917) | Yes, rows 2 + 6 | Slots variant: event without year, year added by Sir in row 6 at `ok:`. Allowed by guide section 2 ("a `slots` block replaces the four lines"). |
| Gorbachev became General Secretary (1985) | Partly, rows 3 + 6 | "General Secretary" is shortened to "Gen. Secretary" (fix 2). Year 1985 correct. |
| fall of the Berlin Wall (November 1989) | Yes, rows 4 + 6 | Bank's words exactly; month and year as NCERT. |
| disintegration of the USSR (December 1991) | Yes, rows 5 + 6 | Bank's words exactly; "USSR", no dots. |

Order: same as the model answer (oldest first). Nothing on the copy that the question did not ask for. Marks sit where the bank puts them (the answer line) and add up to 1.

## 3. Format against the guide

- Answer line: "Answer:", letter in brackets, full option text, green, with mark (guide 3, answer line rule). Pass.
- Years: full years; "November 1989", "December 1991" with no "th", no comma (guide 3). Pass.
- Arrow used only in a chain of years (guide 3). Pass.
- Numbering: (i) to (iv) for events, (A) to (D) for options, as printed. Pass.
- "USSR" for the state before December 1991; "Russia" only for the 1917 revolution (the bank's own wording) and for the UN seat after December 1991 (end card). Pass (guide 7.10).
- Question card: `highlight` on what is asked ("chronological order"), `underline` on "choose the correct option", "became", "broken". No `circle`, no `given`. Pass.
- Short names: "Gen." is an abbreviation with a dot that neither the bank nor NCERT uses (fix 2).

## 4. Numbers and facts (recomputed in Python)

- Order by year: (ii) 1917, (i) 1985, (iii) November 1989, (iv) December 1991 → (ii), (i), (iii), (iv) = option (B). Only (B) matches; (A), (C), (D) do not.
- Options that share first and last number with the right order: (B) and (C) only. Sir's line in s03 "two options have the same first and last number" is true.
- Gaps 68, 4 and 2 years (matches question.json challenge note). Years on the board match the bank: 1917, 1985, November 1989, December 1991 (guide 7.1).
- Facts in speech, checked against the bank and NCERT Chapter 1: Gorbachev was General Secretary of the Communist Party of the Soviet Union (1985); the Soviet Union did not intervene in East Europe under Gorbachev, so the Wall could fall; Russia inherited the Soviet seat in the UN Security Council after December 1991. All correct.
- Word card "USSR": "Its birth and its disintegration are two of the four events." Wrong: event (ii) is the Socialist Revolution in Russia (1917); the USSR itself was formed later (December 1922). NCERT says the USSR "came into being after the socialist revolution in Russia in 1917". The card names an event that is not on the list (fix 1).

## 5. The asks

- s02 `order`: the deciding idea (the order) comes before the options, as `formats.md` requires for `mcq`. Events shown without years, so the ask does not give its answer away (guide 7.13). The wrong-placement nudges for (i), (iii), (iv) each give a real reason and end "phir socho". Pass.
- s03 `mcq`: right option (B); wrong options are the real mistakes: (C) the middle pair swapped (the guide's named trap: the Wall before Gorbachev), (A) and (D) a wrong first event. The answer line is not on the board before the ask (written at `ans`). Pass.
- Two asks at 1 mark: allowed by the guide ("A 1-mark lesson may have two asks"); validate.json reports 0 warnings on length.

## 6. Problems and exact fixes

1. **[words, USSR card] A wrong fact on screen.** `words[1][2]` = "Its birth and its disintegration are two of the four events." The birth of the USSR is not one of the four events; event (ii) is the revolution that led to it.
   Fix: replace with "The revolution that led to it and its disintegration are two of the four events."
2. **[s02, ask.lines[1].t] The teachers' words shortened on a copy line.** "(i) Gorbachev became Gen. Secretary" cuts the bank's "Gorbachev became General Secretary" and adds a dotted abbreviation (guide 7.6, 3 "short names").
   Fix: set `"t": "(i) Gorbachev became General Secretary"` (38 characters; the longest other slot is 35). Rerun `test.js` at 360x640: the 35-character row already fills most of the slot width there, so check the row is not cut off. If it is, report it as a slot-width limit in pipeline/KNOWN-ISSUES.md rather than abbreviating the bank's words.

No mark-earning line is missing; the marks add up; every year and the answer are right. The verdict is FIX because of the wrong fact in fix 1.

Examiner verdict: FIX
1. USSR word card: "Its birth and its disintegration are two of the four events." → "The revolution that led to it and its disintegration are two of the four events."
2. s02 order line (i): "Gen. Secretary" → "General Secretary"; recheck the 360x640 test for overflow.
