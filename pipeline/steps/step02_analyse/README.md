# Step 2 · Analyse

**Who:** the `pyq-analyst` agent, one per question; run them in parallel.
**In:** `question.json`, the subject's `guide.md`.
**Out:** `lessons/<subject>/<id>/analysis.md`.

The analyst writes `analysis.md` with these headings:
1. **Pattern and format:** which of the 16 patterns the question is, which format the copy takes (`pipeline/rules/formats.md`), and what makes it competency-based: the concept to be used and the unfamiliar situation.
2. **Answer:** the final answer (with units, or the option's full text, or the conclusion sentence).
3. **The copy, line by line:** the full-marks answer as board blocks, in the teachers' order, with the mark on each line, point or table row; the marks add up. For a bank question this is the teachers' `model_answer`, re-verified; say plainly if a line of it is wrong.
4. **Concepts:** the 1 or 2 ideas the question rests on, and what the student must already know.
5. **The trap:** the word or step where students lose marks. Quote the exact words of the question.
6. **Real mistakes:** 3 to 6 specific wrong answers students give, each with the wrong result it produces. These become the wrong options.
7. **Where marks are won or lost:** which lines deserve a student ask, and why.
8. **Figures and tables:** what must be drawn or shown, exact values, where each comes from (computed SVG, SMILES, an NCERT picture, a table block), and what must NOT be visible before which ask.
9. **Checks:** the Python you ran to verify every number, and the source you checked each fact against (paste code and output).
10. **Words a student may not know:** for the word cards.

Rules: correctness first (lesson-rules §7). NCERT conventions, names and spellings. If the question is ambiguous or wrong, say so at the top and stop; Claude reports it to the user.

**Done when:** `analysis.md` exists with all ten parts and verified numbers and facts.
