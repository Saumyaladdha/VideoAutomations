# Content review · c12-math-vectors-01 · round 1

Reviewer: content-reviewer (did not write this lesson). Read: review-checklist, lesson-rules, exam-first, `subjects/maths/guide.md` (sections 1 and 7), question.json, lesson.json, script.md, analysis.md, plan.md, validate.json, compare.json, VARIETY.md, the other two Mathematics lessons, and the contact sheets at 390×844 (sheet0, sheet1). No earlier rounds exist (`review.md` and `review/` were empty), so there are no earlier fixes to check.

## 1. Re-solve (Python, exact fractions)

p = (1, 2, −1), q = (4, −1, 5). Internal 2:1, so R = (2q + 1·p)/3.

| Line / item | Lesson | Recomputed | |
|---|---|---|---|
| 2q | 8i−2j+10k (s03 voice and board) | (8, −2, 10) | ✓ |
| numerator | 9i+0j+9k | (9, 0, 9) | ✓ |
| R | 3i+3k | (3, 0, 3) | ✓ matches the teachers' answer |
| Independent check PR = 2·RQ | — | PR = (2, −2, 4), RQ = (1, −1, 2) | ✓ |
| Aman's line 3, (2p+q)/3 | marked wrong | (2, 1, 1), the 1:2 point | ✓ a real mistake (M1) |
| Option "9i+9k" | division by 3 forgotten | (9, 0, 9) | ✓ real mistake (M4) |
| Option "3i−{4/3}j+3k" | −2j+2j taken as −4j | (3, −4/3, 3) | ✓ real mistake (M6) |
| End challenge, ratio 1:2 | "Aman ki line 3" | (2, 1, 1) = Aman's line 3 | ✓ the clue is true |
| Figure | PR : RQ | 213.33 : 106.67 = 2.000 | ✓ |
| Praise arithmetic "8 plus 1, 9; minus 2 plus 2, zero; 10 minus 1, 9" | | | ✓ |
| Main path (validator's count) | | 376 words ≈ 163 s, limit 165 s for 2 marks | ✓ (only 2 s of room) |

## 2. Checklist

### Blocking: correctness (maths in place of physics)
- ✓ Final answer 3\hat{i}+3\hat{k} matches the teachers' model answer.
- ✓ Every number on the board, in the voice and in every option is right. No units are needed (none given; a position vector is not a distance).
- ✓ Each wrong option and Aman's wrong line is a real mistake; no nudge gives the answer.
- ✓ Figure: R at the second third from P, nearer Q; flat line, no values read off it; `w2`, `w1`, `ans` hidden until their asks are over.
- ✓ Only part (iii)(a) is asked; it is covered in full and ends with a "Hence" line.

### Blocking: the student's experience
- ✓ No ask has its answer visible before it is asked: `w2`/`w1`/status hidden until Ask 1 is done; the `0\hat{j}` line, the answer line, the Hence line and `ans` only after Ask 2.
- ✓ Sir explains before each ask (s02: the 2:1 path demonstrated on the figure; s04: "like terms together"); the two asks are separated by a teaching scene (s03).
- ✓ The student owns both marked decisions: which vector takes the 2 (examine) and the final value (mcq). Sir writes only the routine lines.
- ✓ Nothing on screen in Devanagari.
- ✓ Readability: the three test runs report no overflow, no hidden items, no size changes (the screen reviewer looks at it in detail).
- ✓ Nothing jumps: the figure gains parts by `show`; lines are never wiped.
- ✓ All three test runs finish with no errors (1280×720, 390×844, 360×640 wrong-first).
- ✓ No invented exam year or source ("Competency-based question · teachers' bank").

### Important: quality
- ✓ What Sir says is written as he says it (Let line on "vector p aur vector q"; 2 parts / 1 part as he says them; the status line on "2, vector q ko"; the copy lines in s03 and in the s04 praise; remember points on their words). One small gap, accepted: s02 sentence 3 describes Aman's copy, and the copy appears at 3.45. The writer moved it there to avoid a known false "too wide" alarm in `test.js` (plan, writer's notes).
- ✓ Hinglish sounds like a teacher: symbols read in English ("i cap", "2 plus 1", "1 into vector p"); everyday English words used ("equal parts", "close", "simplify", "last line"). No textbook Hindi.
- ✓ Each ask is the last sentence of a short scene; prompts are one short line; options short.
- ✓ Praise = word + reason; every nudge ends "phir socho" / "phir dekho". One nudge states a rule too broadly (fix 1).
- ✓ Kinds: examine, mcq; correct mcq option in position 2; 2 asks, as exam-first allows for 2 marks.
- ✓ Bridges: s03 "To ab copy me sahi line" (next step), s04 "Ab ise simplify karte hain" (next step), end "To checkpoint R mil gaya".
- ✓ The trap (the 2 goes with \vec{q}) is met in context, once: Aman's line 3 gets the red ✗, then the green status line gives the reason.
- ✓ The copy is the board, in the teachers' order and words, with 1 + 1 marks (set-up line and Hence line, as the guide asks).
- ✓ Length fits: about 163 s main path.

### Maths guide, reviewer's list (section 7)
- ✓ 8. Every vector has its arrow or cap, also inside the fractions and in Aman's copy; no scalar is set equal to a vector. The "⋅" in 1⋅\vec{p} is the teachers' own notation, and Sir reads it "1 into vector p", so it is not taken for a dot product.
- ✓ 12. Exact values kept.
- ✓ 14. One operation per line (add, then divide, as two lines); the part ends "Hence, …" in the story's words; marks add to 2; no OR path taught.
- n/a 1 to 7, 9 to 11, 13.

### Important: variety
- ✓ `compare.json`: 0 errors, 0 warnings against the two other Mathematics lessons.
- ✓ `style` and devices are honest: `examine` / `be-the-examiner` really marks a student's copy; `mcq` / `compute` really asks for the computed value.
- ✓ The special interaction teaches this question: the one mark-losing slip (2 on \vec{p}) is exactly what the student judges.
- ✓ Hook, opening, closing and real-life link differ from `c12-math-determinants-01` (speed hook, real-life-link ending) and `c12-math-integrals-01` (examiner hook, recap-trap ending). No sentence reused. The 1:2 challenge, answered by Aman's own wrong line, belongs to this question only.
- Note only: "Perfect!" is now used in 5 lessons (VARIETY.md). It is not on the planner's banned list, so no fix.

## 3. Script read as a student would hear it

Natural, short and teacher-like overall. Nothing robotic, no ask jumps in without a set-up, nothing asked that is already on the board in a way that decides the answer, Sir does not do the student's steps. Line 2 of Aman's copy (m : n = PR : RQ = 2 : 1) restates what Sir has just said and what the figure shows. That is acceptable as the "right" decoy line of an examine, because the real decision is line 1 against line 3.

Two wordings need care (non-blocking):

- **s02, nudge for line 2:** "Ratio **hamesha** P ki taraf se padha jaata hai" teaches a rule that is only true here: the ratio is read from the first-named end of the segment ("divides QP" is read from Q). A student who keeps "always from P" will get the next question wrong.
- **intro[0]:** "**Delivery** drone ko route par ek checkpoint par **rukna hai**" adds facts the question does not give (it says "a drone", and checkpoints "are to be marked"). This is small, but the copy elsewhere keeps to the story's words.

## Content verdict: PASS

No Blocking item fails. Two wording fixes for the writer to apply before voice (no new review round is needed for them). Keep the main path at or under 165 s (it is at 163 s now; both fixes keep the word count the same or lower):

1. **s02, `ask.lines[1].say[0]` (nudge when line 2 is marked wrong).**
   - hi: "PQ ko 2:1 me divide karna matlab pehle PR, phir RQ, phir dekho."
   - dev: "पी क्यू को टू इज़ टू वन में डिवाइड करना मतलब पहले पी आर, फिर आर क्यू, फिर देखो।"
   - en: "Dividing PQ in 2:1 means PR first, then RQ; look again."
2. **`intro[0]`.**
   - hi: "Drone ke route par ek checkpoint mark karna hai, aur control station ko uski exact position chahiye."
   - dev: "ड्रोन के रूट पर एक चेकपॉइंट मार्क करना है, और कंट्रोल स्टेशन को उसकी एग्ज़ैक्ट पोज़िशन चाहिए।"
   - en: "A checkpoint has to be marked on the drone's route, and the control station needs its exact position."
