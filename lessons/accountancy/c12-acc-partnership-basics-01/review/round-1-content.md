# Content review, round 1: c12-acc-partnership-basics-01

Accountancy · Ch 1 Partnership: Basic Concepts · Assertion–Reason · 1 mark · teachers' bank Q2.
Earlier rounds: none (`review.md` does not exist; `review/` holds only this round's `round-1-examiner.md`).

## My own solution

- **A: correct.** Partners' salary is allowed only out of profits (NCERT 1.5.1, entry 4; p. 9 note: no salary in a year of loss). So it is debited to the P&L Appropriation Account, not the P&L Account.
- **R: correct.** It is a division of profit among the owners, not a charge.
- **Link: R explains A.** "Salary goes to the Appropriation Account because it is an appropriation" reads true.
- **Answer: (A).** This matches `question.json` → `model_answer`.

The lesson has no amounts. I checked the text in Python:
- The question text, with the `[[…]]` markup stripped, equals `question.json` exactly.
- The four options are unchanged.
- The board's Check A, Check R and Link points are the teachers' lines, with "A is correct." / "R is correct." / "So R correctly explains A." moved into the heads. Text lengths are 170, 198 and 76, inside the 200 limit.
- The answer line is the guide's Q2 form (75 characters, wrap).
- The single mark sits on the answer line, so the marks add up to 1.
- Main path is 229 words, about 99.6 s, at the top of the 40 to 100 s range.

Sort bins:
- Rent to a partner → charge. Correct (NCERT p. 15).
- Interest on loan → charge. Correct (NCERT Illus. 4; PYQ 2023 67/3/1).
- Partners' salary → appropriation. Correct.
- Interest on capital → appropriation. Correct (none allowed in a loss year).

## Checklist

### Blocking: correctness (accountancy reading of the physics items)
- ✓ The final answer (A) is correct and matches the model answer.
- ✓ Every statement on the board and in the voice is correct. The voice never calls debit "minus" and never says "always" about salary.
- ✓ Each wrong card is a real mistake:
  - rent and loan interest as appropriation: mistake 5, "anything paid to a partner";
  - salary and interest on capital as charge: mistake 2.
  - Each nudge names the mistake and ends "phir socho".
- n/a Figures: none needed.
- ✓ Single part, covered.

### Blocking: the student's experience
- ✓ No ask has its answer on the board. The copy (Check A and Check R) is written only after the sort. The "Partners' salary" card restates R from the question card, but R is the claim under test, and three of the four cards are not in the question. Accepted.
- ✓ Sir explains before the ask (s02 defines charge and appropriation, then gives the test of a year of loss). There is only one ask, so no ask follows another.
- ✗ **The student does the deciding step.** s04 is where the marks are won or lost: (A) against (B), mistake 1. Sir says "yahin marks kat-te hain: option A ya B?" and then answers it himself in the next two sentences, and the answer line is written for the student. `exam-first.md` (which wins over the other rules) says "always the final answer is the student's". The analysis (part 5) calls the A/B link the trap of this pattern, and the student never meets it. The sort only settles R, which the question card already states. The examiner flagged the same point (advisory a). → Fix 1.
- ✓ Nothing on screen is in Devanagari.
- ✗ **Readable at 360×640** (`test/360x640-wrong/09_hidden.png`, report `hidden: ["card: Interest on capital"]`). With a wrong-answer bubble open, the second chip row is cut at the bottom of the sheet. The plan's "Needs" explains that this is the player's sort sheet, not the lesson. → Fix 3 (player, not the writer).
- ✓ Nothing jumps or vanishes. The board only grows.
- ✓ All three test runs finished with no errors.
- ✓ No invented year or source. The label is "Competency-based question · teachers' bank", and the 2025 PYQ match is not shown.

### Important: quality
- ✓ What Sir says is written as he says it:
  - s01 and s02 underline the pieces of A and R on the card as he names them;
  - s03 and s04 write each point mid-sentence;
  - the end card writes the remember points as he says them.
  - s02's two definitions appear as underlines, not lines. That is right for an Assertion–Reason copy (no extra lines on the copy).
- ✗ **Sir's Hinglish sounds like a teacher.** It mostly does, with two exceptions:
  - s01 sentence 1 glues the task onto R: "Reason: ye salary profit ka appropriation hai, charge nahi, aur sahi option chunna hai". Heard (and in the subtitle), "aur sahi option chunna hai" sounds like part of R. → Fix 2.
  - Intro sentence 0, "har salary … me expense bani", reads translated. → Fix 4 (nit).
- ✓ The ask is the last sentence of s02. The prompt is one short line, and the chips are 16 to 19 characters.
- ✓ Praise is "Shabaash!" plus a reason that names all four cards. Every nudge ends "phir socho". The nudges are Socratic: none states the bin.
- ✓ Ask count: 1 ask for 1 mark. This is the exam-first table; the 3 to 7 asks rule is overridden by it. Fix 1 adds a second ask, a validator warning to be justified in `plan.md`.
- ✓ Bridging: "To A correct…" after the sort (bank), and "Ab dono correct hain…" into s04 (caution).
- ✓ The trap is told in context, once, in s04. The copy has no red line, and the guide's Q2 template has none. The bold **because** carries it.
- ✓ The copy is the teachers' four lines in their order. The mark is on the answer line.
- ✓ Length: about 100 s for 1 mark. That is the top of the range, so Fix 1 must be paid for by cuts (given below).

### Important: variety
- ✓ `compare.json`: 0 errors. Its one warning (device "why" on a sort) is justified in `plan.md` §6.
- ✓ `style` and `device` are honest.
- ✓ The sort teaches here: the test of a year of loss is applied to items the question does not name. Part titles are specific to this question.
- ✓ Against the chapter:
  - basics-02: hook `two-students`, ending `what-if-challenge`, asks examine/tiles/mcq/mcq.
  - basics-03: hook `examiner`, ending `next-topic-link`, asks two/mcq/tiles/mcq/mcq/tiles.
  - This lesson: `surprise` / `real-life-link` / sort at scene 2. The hook, opening sentence, closing sentence and praise opener all differ.
- ✓ The explanation device fits the question.

## Content verdict: FIX

1. **[lesson] Give the (A)-or-(B) decision to the student, before the copy is written.**
   - **Where the ask goes.** Teachers' Check A says "only out of profits, **so** …", and s03 sentence 0 says "isliye". Once either is up, the link is given. So the new ask goes **between s02 and the `checks` section**. It is a new scene `s03` in section `claim`, so the question card with A and R stays above it.
   - **New s03, "Does R explain A?"** It has no board items. Its `say` is 2 sentences, about 24 words:
     - "To R correct hai, aur A bhi."
     - "Ab yahin marks kat-te hain: A ke baad because lagao aur R padho, kya R hi A ki wajah hai?"
   - **The ask:**
     - kind `mcq`, device `why`;
     - prompt "Read 'A because R'. Does R explain A?";
     - right option second, in this order:
       - `"No: R is just another true fact"` (wrong, mistake 1). Nudge: "Deed sirf ye batata hai ki salary milegi ya nahi." / "Kis account me jaayegi, wo kis baat se tay hota hai, phir socho."
       - `"Yes: R is why A happens"` (ok).
     - `ok_say`: "Sahi pakda!" / "Salary wahan isliye jaati hai kyunki wo appropriation hai."
     - hint: "Ek sentence banao: salary Appropriation Account me jaati hai, because… R wahan fit hota hai?"
   - **Old s03 → s04.** Keep the board and the timings. Sentence 1 becomes "R bhi correct: yahi tumne sort kiya." Sentence 0 may keep its "isliye", because by now the student has decided.
   - **Old s04 → s05.** It is now a write-up, not a question. Drop "option A ya B?" and the "because" demonstration, which the student has now done. Use one sentence: "Copy me Link, aur answer option A, option ke words ke saath." Link point at about 0.3, answer write (mark 1) at about 0.65.
   - **Pay for it.** Shorten the end to about 35 words. For example, "Kisi bhi shop me loss wale saal bhi rent aur staff ki salary jaati hai: wo charge." / "Owners ko sirf profit me se milta hai: wo appropriation." / "Aur option se pehle A because R padh lena." Re-time `remember_at`. These cuts bring the main path to about 220 words (about 96 s). Do not exceed 230 words; the validator errors at 257.
   - **Plan note.** Add a line to `plan.md` §6 justifying 2 asks for 1 mark: the validator warning, and `exam-first.md` "always the final answer is the student's". Only the sort is a special interaction; the mcq is plain.
2. **[lesson] s01 sentence 1.** Separate R from the task: "Reason: ye salary profit ka appropriation hai, charge nahi; inme se sahi option chunna hai." Update `dev` and `en` to match, and keep the `ask` highlight on "sahi option" (about 1.8).
3. **[player] Sort sheet at 360×640.** With a nudge bubble open, the second chip row ("Interest on capital", "Interest on loan") is cut off (`test/360x640-wrong/09_hidden.png`). The fix belongs in `pipeline/player` (the sort's box `min-height`, or a scrolling chip pool), not this lesson. If the player cannot be fixed this round, log it in KNOWN-ISSUES.md. It also affects `c12-hist-kinship-caste-class-01`.
4. **[lesson, nit] Intro sentence 0** sounds translated. Use "Ab tak jo bhi salary dekhi, wo Profit and Loss Account me expense thi." Match `dev` and `en`.
