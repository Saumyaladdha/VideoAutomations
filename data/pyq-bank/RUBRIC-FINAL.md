# Final decision: CBQ or Not CBQ (no middle value)

You take the final decision on the questions in your batch. Every question must end as `yes` (CBQ, competency-based) or `no` (Not CBQ).

## The rule, from CBSE's own documents

- CBSE circular Acad-30/2024: competency-based questions "assess application of concepts in real-life situations". An earlier circular says "real-life / unfamiliar situations". They can be MCQs, case-based, source-based or any other type.
- CBSE's own booklets "Competency Focused Practice Questions" (Class 12): "competency-based items, designed specifically to test conceptual understanding and application of concepts".

In one line: **a CBQ makes the student USE a concept; a non-CBQ lets the student REPRODUCE the textbook.**

### `yes` (CBQ) when the question does at least one of these

1. **Applies a concept to a real-life, practical, experimental or case situation**, even if the calculation or the answer is simple. CBSE's own examples:
   - "A heater on a 220 V supply uses 8 A in heating mode and 2 A in standby. How much more energy does it use in an hour of heating?"
   - "Students from two categories are selected for a state competition. R = {(x, y): x and y are from the same category}. Show R is an equivalence relation."
   - A described business, economic, biological or historical situation where the student must apply or identify the concept at work.
2. **Applies a concept in an unfamiliar or non-standard set-up**: a changed arrangement, two concepts combined, a hidden step, a condition to notice, a ratio or comparison of two cases. CBSE's examples: "n identical resistors in series, then in parallel: by what factor does the power change?"; "a network of resistors across a cell with internal resistance: find the total current and the power".
3. **Reads meaning from something given**: a graph, table, figure, circuit, map, set of accounts, cartoon or extract, and infers from it (not just copies from it).
4. **Reasons about the concept**: predict what happens when something changes, compare, justify, find the error, choose among options that each look right, decide whether one statement really explains another. CBSE's examples: "the switch is opened: what happens to the heat dissipated in R1?"; "why can you not tell from this experiment alone whether ball B is negative or neutral?".

### `no` (Not CBQ) when full marks come from reproducing or bare drill

- Recall: define, state, list, name, describe, write the features, functions, merits, steps or differences as the textbook gives them. CBSE's own non-example: "What is lanthanoid contraction?"; "State the laws of reflection."
- A standard textbook derivation, proof, labelled diagram, map item or format done exactly as taught.
- A bare drill: direct substitution in one formula with the values handed over and no situation and no twist ("Find the force between charges 2 μC and 3 μC kept 10 cm apart"); a routine exercise of a taught method on a bare expression ("Find ∫ x eˣ dx", "Find the derivative of …") or a standard-format account with nothing to judge.
- "Give reason" where the reason is a line memorised from the textbook.
- An assertion–reason or statement question made of two memorised facts with no reasoning link to test.
- A case or source question whose parts are answered by recall or by copying words from the passage (the handbook's example: a passage names who persuaded the king, and the question asks who persuaded the king).

### Points that settle most doubts

- A real-life or practical setting with the concept applied to it is enough for `yes`. Do not demand that the calculation be hard.
- A bare, abstract question is `yes` only if it has an unfamiliar set-up, a comparison, a prediction or reasoning in it (points 2 to 4). Otherwise it is drill or recall: `no`.
- In Accountancy, and in Economics numericals, every problem is a set of transactions or figures. A named firm or person is not by itself a real-life situation. It is `yes` when the student must decide the treatment from the facts of the case (which rule applies, a missing or hidden figure to deduce, an adjustment to notice, a distractor item to reject, a result to interpret or advise on). A standard format worked exactly as the textbook illustration, with every figure handed over, is `no`.
- In humanities, `yes` needs the student to interpret, connect, evaluate, argue or apply to a given situation, source, map or cartoon. Reproducing an account from the textbook ("Describe…", "Explain the features of…") is `no`, however long the answer.
- For a question with several parts, decide by where most of the marks lie. If the marks split evenly, it is `yes` when a part worth at least half the marks meets the rule.

## Judge every question yourself

Read each question and decide it on its own. Never produce the decisions or the reasons with code, keyword rules, a lookup or a template: a script may only be used to write out records you have already decided one by one. The checker rejects reasons that are copied or that follow one template. Each `why` must name something specific in its own question (a quantity, object, term, person, place, figure, transaction).

## Your output

For each question in your batch write one JSON object per line with exactly these keys:
- `id`: unchanged
- `cbq`: `yes` or `no`
- `why`: ONE plain sentence, at most 30 words, specific to this question, stating the deciding point (what the student must use the concept for, or why it is recall or bare drill). Do not mention "partly" or the first reader.

Decide each question on its own. Do not aim at any share.
