# Ask review 1: c12-eco-national-income-02 (4 marks, two-firm numerical)

Reviewed: lesson.json as on disk 21 Dec 2026, 17:23 (the writer may still be editing). Rules version 2. Reviewer did not write the lesson.

## Every ask

| Scene | Kind | Prompt | Outsider test |
|---|---|---|---|
| s02 | examine (3 lines of Kunal's copy) | "Mark each line of Kunal's Step 1" | **FAIL.** Sir has just written on the board "Row (iv): Purchases by firm Y from firm X = 150", directly above Kunal's "Y's purchases = ₹ 200 crore". Line 2 is wrong by reading two lines of the board; line 3 follows from line 2. Only line 1 (the formula) needs the chapter. |
| s05 | mcq (4) | "How do we get the output of firm X?" | **PASS.** The student turns the GVA formula round and picks X's own purchase. Wrong options are real mistakes, each computed (minus for plus; Y's 150; "same output"). |
| s06 | tiles (4) | "Tap the domestic sales of firm X (in ₹ crore)" (700 / 650 / 600 / 750) | **FAIL (weak).** Sir reads out and writes "exports of X = ₹ 100 crore, additions to stock of X = ₹ 50 crore" just before the ask, and formula 2 is on the board. What is left is 750 − 100 − 50. |
| s07 | mcq (4) | "Choose the domestic sales of firm Y" | **PASS.** Needs "an item not given is nil" and "sales to firm X are still domestic". An outsider picks "Cannot be found" or ₹ 500 crore. |

Amounts verified in Python: 700 − 150 = 550; 550 + 200 = 750; 750 − 100 − 50 = 600; domestic sales of Y = 700. Wrong options: 550 − 200 = 350; 550 + 150 = 700; 750 − 100 + 50 = 700; 750 − 100 = 650; 700 − 200 = 500. The working, the two formulas before the numbers and the four marks equal the teachers' answer. Every spoken calculation is written. Nudges are true, 16 words or fewer, end "phir socho"; no sentence over 16 words. First ask at about 15 s; main path about 98 s.

## Fixes

1. **s01 and s02, the examine ask is a reading check.** Take off the board the two lines "Row (ii): … = 200" and "Row (iv): … = 150" and Sir's "Table me do purchase rows hain". Write Kunal's slip in the book's term, so that judging it needs the chapter: line 1 "GVA of Y = Value of Output − Intermediate consumption" (right); line 2 "Intermediate consumption of Y = sales of Y to X = ₹ 200 crore" (wrong: a firm's intermediate consumption is what it buys, ₹ 150 crore); line 3 "GVA of Y = 700 − 200 = ₹ 500 crore" (wrong). Nudge for line 2: "Intermediate consumption firm ki apni purchases hoti hain; table me Y ne kya khareeda, phir socho."
2. **s06, Sir collects the numbers for the student.** Stop after "X ka output saat sau pachaas crore hai, par poora desh me nahi bika" and ask. Remove the sentence "Table se X ke exports sau crore hain, aur additions to stock pachaas crore" and the board line "From the table: …". The student finds the two rows in the table and their signs from formula 2. Nudges that say "board ki line me…" then point to formula 2 instead.
3. **Book's term (R11): "A purchase is the buyer's cost".** This everyday line is the red note in s04, the first "remember" point and the end line. Write the term: "A firm's purchases from other firms are its intermediate consumption." Sir may add "buyer ki cost" once as the gloss, after the term.
4. **s02 praise ("Do sau X ne khareeda, to wo X ki cost hai").** Say the term: "Sahi pakda! Do sau X ne khareeda: wo X ki intermediate consumption hai."
5. **End of the working.** After "Domestic sales of Y = ₹ 700 crore" add one answer line with both results, since "both the firms" is asked: "Answer: Domestic sales of X = ₹ 600 crore, of Y = ₹ 700 crore."

Verdict: FIX
