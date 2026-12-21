# Examiner review, round 1: c12-bio-inheritance-01

Thalassemia pedigree, Case-Based Question, 4 marks (1 + 1 + 2), teachers' bank Biology Q5 (page 12).
Read: question.json, lesson.json, script.md, subjects/biology/guide.md (sections 2, 3, 7), pipeline/rules/exam-first.md, pipeline/rules/formats.md, and the bank's page image p012.png.

## 1. The copy as the board shows it at the end

| # | Scene | Block | Text on the copy | Mark |
|---|---|---|---|---|
| 1 | s03 | point (a) | **Recessive**: II-2 is affected although both her parents (I-1 and I-2) are unaffected; similarly III-1 is affected though both parents (II-3 and II-4) are unaffected. | 1 |
| 2 | s04 | write | So the parents must be carriers. | none |
| 3 | s05 | point (b) | **Autosomal**: The affected daughter II-2 has an unaffected father (I-1). | 1 |
| 4 | s05 | point | **Not X-linked recessive**: In X-linked recessive inheritance, an affected daughter must receive the defective X from her father, who would then also be affected. | none |
| 5 | s06 | write | (c) I-1 = Aa; II-3 = Aa; II-4 = Aa | 1 |
| 6 | s06 | write | (both are unaffected but have an affected son, III-1 = aa) | none |
| 7 | s07 | table "px" | II-3 (Aa) × II-4 (Aa): Gametes / A / a; A / AA / Aa; a / Aa / aa. Foot: AA, Aa: unaffected · aa: affected | none |
| 8 | s07 | write | Aa × Aa → 1 AA : 2 Aa : 1 aa | none |
| 9 | s07 | write | So the probability of an affected child = 1/4 (25%) (stacked fraction) | ½ |
| 10 | s08 | write | II-1 is unaffected, so he is AA or Aa from an Aa × Aa cross | none |
| 11 | s08 | write | Probability of being a carrier = 2/3 (stacked fraction) | ½ |

Not part of the copy: the status lines in s02 to s08 and the genotype labels on the pedigree (aa, Aa, "AA or Aa"). They support Sir's explanation, and none of them conflicts with the copy.

Marks: 1 + 1 + (1 + ½ + ½) = 4. This matches [1] + [1] + [2]. The 1 + ½ + ½ inside (c) is our sample split; the bank marks per part only (guide section 2).

## 2. Model answer line, on the copy, note

| Teachers' model answer line | On the copy? | Note |
|---|---|---|
| (a) Recessive. II-2 is affected although both her parents (I-1 and I-2) are unaffected; similarly III-1 is affected though both parents (II-3 and II-4) are unaffected. [1] | Yes, row 1 | Word for word. Verdict first, then evidence naming the people (guide 7.5). The mark sits on this line. |
| So the parents must be carriers. | Yes, row 2 | Word for word, in the teachers' order. The s04 ask leads to it. |
| (b) Autosomal. The affected daughter II-2 has an unaffected father (I-1). [1] | Yes, row 3 | Word for word. The mark sits on this line. |
| In X-linked recessive inheritance, an affected daughter must receive the defective X from her father, who would then also be affected. | Yes, row 4 | Word for word. The added head "Not X-linked recessive" is a keyword, not a new fact. |
| (c) I-1 = Aa; II-3 = Aa; II-4 = Aa (both are unaffected but have an affected son, III-1 = aa). [2 for (c)] | Yes, rows 5 and 6 | Word for word, split at the bracket. The validate warning about three "=" signs on one line is the teachers' own line: no change. |
| Aa × Aa → 1 AA : 2 Aa : 1 aa, so the probability of an affected child = 1/4 (25%). | Yes, rows 7, 8 and 9 | Word for word, split over two lines. The Punnett table (row 7) adds gametes behind the cross, as guide 7.4 requires. It is not a side topic. |
| II-1 is unaffected, so he is AA or Aa from an Aa × Aa cross; probability of being a carrier = 2/3. | Yes, rows 10 and 11 | Word for word, split at the semicolon. |

- Missing lines: none.
- Order: the teachers' order throughout.
- Copy lines the question did not ask for: none (the table is the cross behind 1/4).

## 3. Format against the Biology guide

- Sub-part labels: (a), (b) and (c) are each on their first line (guide 7.12).
- Point heads are the verdicts, "Recessive" and "Autosomal": no sentence and no underline.
- Marks are in `mark`, never typed as "[1]".
- Genotypes are written as Aa and aa, dominant letter first.
- The cross uses × and →, with spaces around ":" (guide 3).
- Probabilities are stacked fractions, and 1/4 carries "(25%)", as the bank has it.
- Marked lines:
  - "(c) I-1 = Aa; II-3 = Aa; II-4 = Aa" has 34 characters.
  - "Probability of being a carrier = {2/3}" has 38 characters.
  - The 1/4 line has 53 characters and has `wrap: true`.
- Green is used only on answer lines. The red status line is the trap ("count 3 cells, not 4").
- Spelling: thalassemia, haemoglobin (NCERT).
- Punnett table: gametes go across the top and down the first column, but through a "Gametes" header row rather than `cols` (guide 3). The title does not say which parent is on top; Sir says it is II-4. This is a nit. It does not cost a mark and is not a fix.
- Pedigree SVG against p012.png:
  - same 8 people, sexes and filled symbols;
  - same numbering 1–2 / 1–4 / 1–2;
  - II-3 × II-4 marriage line, with III-1 and III-2 below it;
  - legend "Affected / Unaffected" at the bottom;
  - Roman numerals at the left.
  - It matches (guide 7.11). The line geometry was checked: every drop meets the symbol's centre.

## 4. Numbers recomputed in Python

- Aa × Aa gives the gametes A, a × A, a, so the four cells are AA, Aa, Aa, aa: 1 AA : 2 Aa : 1 aa.
- P(affected) = 1/4 = 25%.
- P(carrier, given unaffected) = 2 out of 3 = 2/3. P(AA, given unaffected) = 1/3. P(unaffected) = 3/4.
- Marks: 1 + 1 + 1 + ½ + ½ = 4.

Facts checked:
- Recessive: two unaffected parents have an affected child (II-2 from I-1 × I-2, and III-1 from II-3 × II-4).
- Autosomal: under X-linked recessive inheritance, an X^{a}X^{a} daughter needs an X^{a}Y father, who would be affected. I-1 is unaffected.
- The genotypes Aa (I-1, I-2, II-3, II-4), aa (II-2, III-1) and "AA or Aa" (II-1) all follow.

Everything agrees with the model answer.

## 5. The asks

| Scene | Ask | Right option | Wrong options: is each a real mistake, and wrong? | Already on the board? |
|---|---|---|---|---|
| s04 | mcq: II-2 is aa; her unaffected parents are… | Both Aa: correct | "Both AA" (unaffected read as AA) is wrong. "AA or Aa" (the general answer, ignoring the aa daughter) is wrong here. | No. The g-I-1 and g-I-2 labels and the "carriers" line appear only on the right answer. |
| s05 | mcq: If X-linked, which parent must be affected? | Father I-1: correct | "Mother I-2" (a carrier mother is enough for a son, not for a daughter) is wrong. "Father II-3" (gives his son a Y) is wrong. "Mother II-4" (a carrier is enough for III-1) is wrong. | No. Point (b) and the rings appear in the praise. |
| s07 | tiles: chance that the next child is affected | 1/4: correct | "1/2" (counts the Aa carriers) and "3/4" (the unaffected chance) are both real slips and both wrong. | No. Row 2 of the square and the ratio are written in the praise. |
| s08 | mcq + bet: chance that II-1 is a carrier | 2/3: correct | "1/2" (all four cells, the trap of guide 7.5) is wrong. "1/3" (counts AA, not Aa) is wrong. "3/4" (the unaffected chance) is wrong. | No. "AA or Aa" and both copy lines appear in the praise. |

Every praise gives the reason, and every wrong answer ends in a nudge.

## 6. Problems

**P1 (fact stated too broadly, on screen and in the voice): remember[2], end.say[3], end.card.**
- The takeaway "Born unaffected: carrier = 2/3, not 1/2" is shown as a general rule.
- It holds only when both parents are carriers (Aa × Aa). An unaffected child of AA × Aa has a carrier chance of 1/2.
- Guide 7.4 asks that a probability always have its cross behind it. A student who memorises this card will misapply it.

**P2 (misleading reason): s01 sentence 4 and s08 sentence 1.**
- Sir puts the difference between the two chances as "next child not yet born" against "II-1 already in the pedigree".
- Being born is not what changes the answer: III-1 is born and is aa.
- What decides it is that II-1's phenotype is known to be unaffected, which removes the aa cell. The s08 praise says this correctly; the set-up lines should say the same.

## Examiner verdict: FIX

1. **remember[2]** (lesson.json `remember`): change "Born unaffected: carrier = {2/3}, not {1/2}" to **"Unaffected child of Aa × Aa: carrier = {2/3}, not {1/2}"**.
   **end.say[3]**:
   - hi: "Aur do carriers ka jo child unaffected dikh raha hai, uska carrier chance 2/3 hai, 1/2 nahi, yahin par marks kat-te hain."
   - en: "And for a child of two carriers who is known to be unaffected, the carrier chance is 2/3, not 1/2; this is exactly where marks are lost."
   - Update `dev` to match.
   **end.card**: change it to "Known unaffected, Aa × Aa? Count 3 cells, not 4." Keep the old card if it no longer fits.
2. **s01 sentence 4**:
   - hi: "Ek chance next child ka hai, jiska phenotype abhi pata nahi, aur doosra II-1 ka, jo pedigree me unaffected dikh raha hai; ye farak yaad rakhna."
   - en: "One chance is for the next child, whose phenotype is not known yet, and the other is for II-1, who is shown unaffected in the pedigree; remember this difference."
   **s08 sentence 1**:
   - hi: "Ab last chance, read karte waqt ek farak note kiya tha: next child ka phenotype pata nahi tha, par II-1 pedigree me unaffected dikh raha hai."
   - en: "Now the last chance; while reading we noted a difference: the next child's phenotype was not known, but II-1 is shown unaffected in the pedigree."
   - Update `dev` in both sentences.
   - Keep the `at` timings of the board items in s01 (the underline of "car" sits at 3.55) and in s08 (the II-1 pulse sits at 0.8) on the matching words.

These fixes need no change to the copy, the marks or the asks: every mark-earning line is present, word for word, in the teachers' order, and the marks add up to 4.
