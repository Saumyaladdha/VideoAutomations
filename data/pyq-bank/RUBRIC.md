# Marking rules: which board questions are competency-based (CBQ), and what type each one is

You get one chunk of CBSE Class 12 past-year questions (2020–2026) from one chapter, each with the subject teacher's solution.
For EVERY question in the chunk, write one record. Judge each question on its own.

## What a competency-based question is

CBSE's wording: competency-focused questions "assess application of concepts in real-life / unfamiliar situations". They come as MCQs, case-based questions, source-based integrated questions or any other form.

A teacher handbook on these questions gives this test. A question is competency-based when it:
1. tests a key concept of the chapter, and
2. is framed in an unfamiliar way, or sits in an authentic real-life, experimental or data context, and
3. cannot be answered by reproducing the textbook from memory: the student has to apply, analyse, compare, predict, interpret or justify, and
4. (for an MCQ) has wrong options that catch real misunderstandings.

The handbook's own examples:
- "State the laws of reflection." → NOT competency-based (recall).
- "What is lanthanoid contraction?" (Chemistry board paper) → NOT competency-based: identical to a textbook question.
- A boy covers part of a mirror with cloth; three friends stand at different places; who sees the image of the ball, and why? → competency-based: the same laws, applied to a new situation.
- A source passage followed by "Identify the person who persuaded the king": the answer is lifted straight from the passage → weak; the form is source-based but the thinking is not.

So the FORM does not decide it. A case-based question whose parts are plain recall is not a strong CBQ. A plain-looking short question that needs real reasoning is.

## The `cbq` value

- `yes`: needs at least "apply" level thinking AND has at least one of: an unfamiliar framing; a real-life, experimental or hypothetical situation to reason about; a graph, table, figure, circuit, map, account or extract to interpret; a "what happens if … changes" prediction; a justification that links two or more ideas; a deliberately tempting wrong idea to reject.
- `partly`: has such a feature only weakly. Typical cases: an assertion–reason pair of two memorised facts; a "give reason" whose reason is a standard textbook line; a numerical with one small twist over the textbook drill; a case-based question where most parts are recall or are lifted from the passage.
- `no`: the answer can be reproduced from memory or by routine drill. Typical cases: define, state, list, name, write the formula or unit; a standard textbook derivation, proof or labelled diagram; a one-formula numerical with the values handed over; a standard format exercise done exactly as in the textbook with no judgement needed.

For a question with sub-parts (case study, OR parts, (a)(b)(c)), judge the question as a whole by what most of its marks need, and say so in `why`.

Do not guess from the year or the section. Do not aim at any share of CBQs: mark what each question really is.

## The record for each question

Write one JSON object per line (JSON Lines), in the same order as the chunk, with exactly these keys:

| key | value |
|---|---|
| `id` | the question id from the chunk, unchanged |
| `cbq` | `yes`, `partly` or `no` |
| `why` | ONE plain sentence, at most 30 words, specific to this question: what the student must do that is beyond recall, or why it is recall. Name the feature (the situation, the graph, the twist). No generic lines like "requires application". |
| `form` | how the question is set: `mcq`, `assertion-reason`, `fill-blank`, `true-false`, `match`, `very-short`, `short`, `long`, `case-based`, `source-based`, `map`, `other` |
| `nature` | the main kind of thinking or answer. Pick from the list below. If nothing fits, write a new short label starting with `new:` (for example `new:ratio-comparison`). |
| `nature2` | a second kind if the question clearly has one, else `""` |
| `skill` | the highest level needed: `remember`, `understand`, `apply`, `analyse`, `evaluate`, `create` |
| `context` | what the question is set in: `none`, `real-life`, `experiment`, `hypothetical`, `graph`, `data-table`, `figure`, `case-passage`, `source-extract`, `map`, `accounts-data` |
| `topic` | the specific topic inside the chapter, 2 to 6 words |

`nature` list (use these exact labels):
- `direct-fact`: recall a fact, name, value, unit, date, place, term
- `definition-or-statement`: define a term; state a law, principle, feature, function, merit
- `standard-derivation-or-proof`: a textbook derivation, proof, or expression to obtain
- `standard-diagram`: draw or label a textbook diagram, structure, graph or map item
- `formula-numerical`: one formula, values given, substitute and compute
- `multi-step-numerical`: several steps or formulas, a condition to notice, units to handle
- `conceptual-reasoning`: explain why, justify, give the reason, using a concept
- `compare-or-differentiate`: distinguish, compare, rank, classify
- `graph-or-data-interpretation`: read a graph, table, figure, circuit, map, statement or account and infer from it
- `situation-application`: apply a concept to a described or real-life situation to decide, predict or advise
- `what-if-prediction`: say how a result changes when something is changed
- `identify-from-case`: name the concept, principle, function, process or item at work in a described case
- `misconception-check`: decide whether statements are true and whether one explains the other; reject a tempting wrong idea
- `procedure-or-format`: carry out a set procedure or format (journal entries, accounts, statements, steps of a process, formulation, construction)
- `source-analysis`: interpret an extract, picture, cartoon, quotation or passage
- `opinion-or-evaluation`: assess, argue, evaluate, suggest, with reasons

## Judge every question yourself

Read each question and its solution and decide it on its own. Never produce the marks or the reasons with code, keyword rules, a lookup or a template: a script may only be used to write out records you have already decided one by one. The checker rejects reasons that are copied or that follow one template. Each `why` must name something specific in its own question (a quantity, object, term, person, place, figure, transaction).

## How to work

1. Read the chunk file named in your task from start to end. The text was taken from a PDF: fractions are stacked over two lines, powers have lost their raised position (10−19 means 10⁻¹⁹), and a symbol may sit a line too high or low. Read through that.
2. Use the teacher's solution to see what the question really needs. A figure is not in the text; judge from the wording and the solution.
3. Write the records to the output file named in your task, one JSON object per line, nothing else in the file.
4. Run the checker named in your task. Fix the file until the checker prints PASS.
5. Reply with one line: the chunk id, the number of records, and the counts of yes / partly / no. Nothing else.
