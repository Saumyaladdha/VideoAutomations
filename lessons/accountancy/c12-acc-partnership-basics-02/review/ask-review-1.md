# Ask review 1: c12-acc-partnership-basics-02 (4 marks, case with four MCQ parts)

Reviewed: lesson.json as on disk 21 Dec 2026, 17:17. Rules version 2. Reviewer did not write the lesson.

## Every ask

| Scene | Kind | Prompt | Outsider test |
|---|---|---|---|
| s02 | pick on the figure (3 boxes) | "Tap the box: the interest the firm can allow in all" (₹ 1,50,000 / ₹ 90,000 / Nil) | **FAIL.** Sir's question is "Par profit nabbe hazaar hai: firm total kitna interest allow karegi?" and the right box is ₹ 90,000, captioned "the whole profit": the option repeats his last line. The intro ("par is saal profit kam hai") and the caption on Nil ("profit too small") push the same way. |
| s03 | mcq, paper part (i) | "(i) Choose the interest on capital allowed to Abha" | **PASS.** The student must know the ₹ 90,000 is divided in the ratio of interest due (1 : 2), not the profit-sharing ratio (2 : 1). ₹ 60,000 is what the outsider picks. |
| s05 | mcq, paper part (ii) | "(ii) Choose Babita's share in profit" | **PASS.** Share in profit against interest on capital: the outsider picks ₹ 60,000. |
| s06 | mcq, paper part (iii) | "(iii) Choose Babita's share in the remaining profit" | **PASS.** Two steps the student does alone; every wrong option is a real mistake (80,000 no interest first; 60,000 ratio swapped; 1,30,000 interest added). |

Amounts verified in Python: 50,000; 1,00,000; 1,50,000; 90,000 × 1/3 = 30,000; 90,000 × 2/3 = 60,000; 2,40,000 − 1,50,000 = 90,000; × 1/3 = 30,000; 2,40,000 ÷ 3 = 80,000; 30,000 + 1,00,000 = 1,30,000. Keyed answers (D), (C), (B), (C) and the option letters and order match the paper and the teachers' answer. Each part ends with its answer line and mark. Nudges are true, 15 words or fewer, end "phir socho". No sentence over 16 words. First ask at about 18 s; main path about 107 s.

## Fixes

1. **s02, remove the pick.** The right box repeats Sir's own question. Go from the two dues (s01) straight to the paper's part (i) (s03), and take out of the way everything that pre-digests it: the red line "…so only ₹ 90,000 can be allowed" and Sir's "To poora nabbe hazaar interest me hi jaayega" move to s04, after the answer. Then the student does both chapter steps in the paper's own MCQ: interest on capital is limited to the profit, and it is divided in the ratio of interest due. The paper's options are already the real mistakes (₹ 50,000 no limit; ₹ 60,000 profit-sharing ratio; ₹ 1,00,000 Babita's due). Three asks is within the table for 4 marks.
2. **Intro ("…par is saal profit kam hai") and s02 line ("Par profit nabbe hazaar hai").** Without the pick, keep only a neutral statement of the two facts: "Interest due dedh lakh hai. Profit nabbe hazaar." No "par", no "kam".
3. **Book's term (R11).** Sir uses "appropriation" as the reason in the nudge, the hint and the praise, but the lesson states what it means only in part (iv). Write it once in s04, in the book's words, with the working: "Interest on capital is an appropriation of profit: it is allowed only out of profit."
4. **If the pick is kept anyway:** the prompt must be plain ("How much interest on capital can the firm allow in total? Tap one of the 3 boxes on the figure"), the captions neutral (amounts only), and Sir's question must not name the profit.

Verdict: FIX
