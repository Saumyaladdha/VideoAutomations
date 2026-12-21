# Content review, round 1: c12-geo-world-population-01

Reviewer: content-reviewer (I did not write this lesson). This is the first round: there is no earlier `review.md` or `review/` file, so no earlier fixes need checking.

Read: review-checklist, lesson-rules, exam-first, subjects/geography/guide.md (sections 1 to 7), question.json, lesson.json, script.md, analysis.md, plan.md, validate.json, compare.json, fig_curve.py, the three test runs and the 390x844 contact sheets.

## Re-solving the question

- Case clues: "deliberately control the family size" means a low birth rate. "Almost stable" means births are about equal to deaths, so the two lines nearly meet. "Highly urbanised and literate" fits NCERT's last stage but cannot be seen on a graph of rates.
- I recomputed the guide's curves independently in Python. Birth rate = 15.5 + 19.5/(1+e^(18(t−0.57))) and death rate = 15 + 20/(1+e^(17(t−0.32))):

| Pos | t | Birth | Death | Gap | Stage (bands at 0.15 / 0.85) |
|---|---|---|---|---|---|
| P | 0.10 | 35.0 | 34.5 | 0.5 | I: lines meet, but both high |
| Q | 0.33 | 34.7 | 24.2 | 10.6 | II: wide gap |
| R | 0.66 | 18.7 | 15.1 | 3.7 | II: gap still open |
| S | 0.94 | 15.5 | 15.0 | 0.5 | III: both low, lines meet |

- Only S has both clues, so the answer is **(D) S**. This matches the teachers' "Ans. (D) S" (1 mark). The reason line on the board is the bank's sentence word for word.
- `fig_curve.py` prints the same four pairs and "all checks pass". The death rate starts falling at t = 0.15, before the birth rate (t = 0.41). The figure has three bands, no fourth, and none of them shows before the pick.
- The voice says "lagbhag 15, almost equal" and the board says "near 15". Both are correct: the values at S are 15.5 and 15.0.

## Checklist

### Blocking: correctness (the subject's version of the physics block)
- ✓ The final answer is correct and matches question.json: (D) S, with the bank's reason line verbatim and "**last stage**" in bold once.
- ✓ Every number on the board and in the voice is correct (35, 15, "near 15"; see the table above).
- ✓ Each wrong option is a real mistake, and its nudge names the mistake without giving the answer:
  - s02 has four distinct misreadings: one line flat, "low" confused with "stable", the death rate falling.
  - s03 covers P (meet but high), Q (big gap) and R (birth rate fell, gap open).
- ✓ The figure is right: the death rate falls first, there are three stages, and the bands, ringS and gapR are hidden until after the pick. The figure agrees with the numbers.
- ✓ The question has one part and it is covered. The copy follows guide §2 "MCQ with the diagram": the rule (bank reason), the position (S line), the tempting option in red (R line), then the answer line in green with [1].

### Blocking: the student's experience
- ✓ No ask has its answer visible before it is asked:
  - The stage bands, ringS and the "last stage" copy line all come after the pick, as the analysis required.
  - The s02 status "Growth = gap between the two lines" is the teaching step, not the answer.
- ✓ Sir explains before each ask, and there is a bridge between the asks: the s02 praise leads into the s03 "second clue".
- ✓ The student makes both deciding steps: what "stable" looks like, and the position, which is the mark line.
- ✓ There is no Devanagari on screen. The board, options, cards and word cards are all English.
- n/a Readability at 390×844 and 360×640 is left to screen-reviewer. From the 390 sheet: the "Birth rate" label sits on Q's dotted column, and the last copy line is below the fold at "Answer: D, S". Please check both there.
- ✓ Nothing jumps: the figure stays, and the bands are shown by `show`.
- ✓ All three test runs finished with no errors (the wrong-path run tapped "flat" and "P").
- ✓ There is no invented year or source: "Competency-based question · teachers' bank".

### Important: quality
- ✓ What Sir says is written as he says it: highlight at 2.4, underlines at 0.6/0.45/1.15, the copy lines at 0.3/0.8/1.6/2.45/3.5. No long stretch of talk with an empty board.
- ✗ **The Hinglish sounds like a teacher in most places, but two lines sound translated or telegraphic** (fix 1):
  - s02 sentence 2: "…to growth lines ka gap hai."
  - s04 sentence 1: "…population stable ya slowly badhti." (no verb ending)
- ✓ Each ask is the last sentence of a short scene. The prompts are one line and the options are short.
- ✓ Praise is a word plus the reason ("Kamaal! Gap lagbhag zero…", "Wah! S par dono lines low…"). Wrong nudges end "phir socho" / "phir dekho", both allowed by lesson-rules ("Wrong answer" rule).
- ✓ Ask kinds vary (mcq, then pick). The correct positions differ (3, then 4). There are 2 asks, which is inside the geography profile for 1 mark (1 to 2).
- ✓ Each answer has a bridge: s02 ok leads to the next clue, s03 ok gives the three-stage caution, and s04 opens with "To ab copy".
- ✓ The trap is told in context, in red, once: the R line in s04. The "four letters, three stages" trap is said once in the s03 praise and kept in "remember".
- ✓ The exam copy is the board: reason, position, why not R, then the answer line [1]. The marks add up to 1.
- ✓ Length fits the marks. I recomputed the main path at 217 words, about 94 s, against a 40 to 100 s limit for 1 mark. There are 5 copy lines (3 to 6 allowed).
- ✗ **Unit on the copy** (fix 2). The s04 line "At S, … low (near 15) and almost equal." shows a rate with no unit. Guide §3 says rates are written as the bank writes them ("22.2 per 1000"), and Sir himself says "per thousand" in s01.

### Important: variety
- ✓ compare.json has 0 errors and 0 warnings, and validate.json has 0 errors and 0 warnings.
- ✓ `style` and `device` are honest: the s02 mcq is `next-step` (from clue to what to look for), and the s03 pick is `where-on-figure`.
- ✓ The pick is there because the answer is literally a place on the diagram (guide §4: "Transition curve: `pick` a stage"). The part titles are named for this question.
- ✗ **The opening and closing sentences repeat across the library** (fix 3):
  - The intro opens "Ghabrao mat, …" in all three geography lessons and in 9 of the library's 35 lessons.
  - The end opens "Dekha, … tumne khud …" in all three geography lessons (13 of 35).
  - The hook (real-life) and the ending style (next-topic-link) are different. It is the spoken first words that are copied.
- ✓ The explanation device fits this question: two clues turned into two features of a graph. It is not copied from the human-settlements catch or the primary-activities sort.

## Earlier fixes
None: this is round 1.

Content verdict: PASS

No Blocking item fails. The three fixes below are Important. Please apply them before the voice step: no clip is recorded yet, so it costs nothing. Each one keeps the main path under 100 s.

1. **s02, sentence 2 (and s04, sentence 1): make the Hinglish natural.**
   - s02, replace "Births deaths se zyada hon tabhi population badhti hai, to growth lines ka gap hai." with "Population tabhi badhti hai jab births deaths se zyada hon, isliye growth dono lines ke beech ka gap hai." Keep the status line at the same word ("gap").
   - s04, replace "…fertility aur mortality dono kaafi gir chuke, population stable ya slowly badhti." with "…fertility aur mortality dono kaafi gir chuke hain, aur population stable hai ya slowly badhti hai." Re-time the L1/L2 `at` values if the sentence split moves.
2. **s04, copy line 3: give the rate its unit.** Change "At S, both the birth rate and the death rate are low (near 15) and almost equal." to "At S, both the birth rate and the death rate are low (about 15 per 1000) and almost equal." This follows guide §3 on rates.
3. **The intro and end openers: stop reusing the library's stock first words.**
   - Intro: replace "Ghabrao mat, ye curve tumhari apni family ki kahani hai." with a line that starts differently, for example "Ye curve tumhari apni family ki kahani hai: dada-dadi ki badi family se aaj ki chhoti family tak."
   - End sentence 1: replace "Dekha, position tumne khud curve se padhi." with, for example, "Position tumne khud curve se padhi, kisi stage ke naam ke bina."
   - Leave the rest of the end as it is.
