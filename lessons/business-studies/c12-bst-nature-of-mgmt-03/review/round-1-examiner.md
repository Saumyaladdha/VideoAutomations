# Examiner review, round 1: c12-bst-nature-of-mgmt-03

Business Studies, Class 12, Chapter 1 (Nature and Significance of Management). Teachers' bank Q6, 6 marks.
Question: "Explain the following characteristics of management : (i) Management is a goal-oriented process (ii) Management is a continuous process (iii) Management is all pervasive".
Pattern `definition-or-statement`, format `points`. I did not write this lesson.

Read: `question.json`, `lesson.json`, `script.md`, `subjects/business-studies/guide.md` (sections 2, 3, 7), `pipeline/rules/exam-first.md`, `pipeline/rules/formats.md`. Screens checked: `test/390x844/43_3-0-s08-ok.png`, `test/390x844/50_3-2-s10.png`.

## 1. The copy as the board shows it at the end

There are no `given`, `table`, `journal` or `account` blocks. This is right: guide section 3 says "Never use a `given` block".

```
s01  question card (underlines on "Explain" and "the following"; these are not part of the copy)

s03  point (i)  Management is a goal-oriented process
                An organisation has a set of basic goals, which are the reason for its existence.
                Management unites the efforts of different individuals to achieve these goals.
s04  write      Its success is judged by how far the goals are achieved.
s04  write      Example: a company aiming to sell 5,000 heaters in winter
s04  write ind  plans, organises and directs all its efforts towards this target.                    [2]

s05  point (ii) Management is a continuous process
                Management is a series of functions (planning, organising, staffing, directing and
                controlling) performed by all managers, again and again, as long as the organisation exists.
s06  write      A manager performs these functions _simultaneously_, not one after another and then stops.
s07  write      Example: a manager may plan next month's production in the morning,
s07  write ind  recruit staff in the afternoon and check today's output in the evening.               [2]

s08  write red  ~~Management means management of work, people and operations.~~   (the other student's slip, struck out)
s08  point (iii) Management is all pervasive
                The activities of management are common to all organisations, whether economic, social or
                political, big or small, in any country.
s09  write      A school, a hospital, a political party and a business firm all need management.
s09  write      The basic functions are the same everywhere;
s10  write ind  only the way they are carried out differs with culture and conditions.                [2]
                                                                                          Total  6
```

## 2. Model answer line → on the copy? → note

I rebuilt each point from the board items in Python: point text, then the `write` lines, with each `indent` line joined to the line above and the red slip left out. I compared the result with `model_answer[k].text + " " + model_answer[k].then` as exact strings. All three are identical, character for character.

| Model answer line | On the copy? | Note |
|---|---|---|
| (i) heading "Management is a goal-oriented process" | Yes, s03 `point.head` | The question's own words, as guide section 3 asks. Label "(i)" copied |
| "An organisation has a set of basic goals, which are the reason for its existence." | Yes, s03 | Word for word |
| "Management unites the efforts of different individuals to achieve these goals." | Yes, s03 | Word for word. The student chose it in the s03 ask |
| "Its success is judged by how far the goals are achieved." | Yes, s04 | Word for word |
| "Example: a company aiming to sell 5,000 heaters in winter plans, organises and directs all its efforts towards this target." | Yes, s04 (two lines, the second indented) | Word for word. "5,000" matches the bank |
| Mark 2 on (i) | Yes, on the last line of s04 | Placed as in guide section 2, Q6 |
| (ii) heading "Management is a continuous process" | Yes, s05 | Same order as the question |
| "Management is a series of functions (planning, organising, staffing, directing and controlling) performed by all managers, again and again, as long as the organisation exists." | Yes, s05 | Word for word. The five functions are in NCERT order |
| "A manager performs these functions simultaneously, not one after another and then stops." | Yes, s06 | Word for word. The keyword is underlined (`__ __`) and the student chose it in the s06 ask |
| "Example: a manager may plan next month's production in the morning, recruit staff in the afternoon and check today's output in the evening." | Yes, s07 (two lines) | Word for word |
| Mark 2 on (ii) | Yes, on the last line of s07 | |
| (iii) heading "Management is all pervasive" | Yes, s08 | |
| "The activities of management are common to all organisations, whether economic, social or political, big or small, in any country." | Yes, s08 | Word for word. Written on the right answer |
| "A school, a hospital, a political party and a business firm all need management." | Yes, s09 | Word for word |
| "The basic functions are the same everywhere; only the way they are carried out differs with culture and conditions." | Yes, s09 + s10 (split at the semicolon) | Word for word. The student chose the idea in the s09 ask |
| Mark 2 on (iii) | Yes, on the last line of s10 | |

- **Order.** (i), (ii), (iii) follow the question. Inside each point, the lines follow the bank's order.
- **Nothing extra.** There is no introduction, no conclusion and no fourth point. The only other line is the red, struck-out slip in s08. It belongs to another student and is crossed out the moment the student spots the slip. On a real copy a struck line earns nothing and costs nothing, so I accept it (see note A).
- **Marks.** 2 + 2 + 2 = 6, which equals `question.marks`. Each 2 sits on the last line of its point, as the bank and guide Q6 have it. No other line carries a mark.
- **Length.** The three points have 57, 61 and 53 words of explanation. With the headings that is about 200 words, which matches CBSE's 6-mark length in guide section 2.

## 3. Format against the guide

| Rule (guide sections 2, 3, 7) | On the copy |
|---|---|
| Q6 layout: point (head + first sentences), `write wrap` lines, `indent` for the carry-over, mark on the last line | Matches the guide's Q6 block row for row |
| `point` text up to 200 characters | 160, 175 and 130 characters |
| `write wrap` up to 110 characters | Longest is 92 (s06) |
| Heading = question's words, no full stop, at most 48 characters | 37, 34 and 27 characters, no full stops |
| Numbering copies the question | (i), (ii), (iii) |
| British spelling | organisation, organises, organising, organisations: all British |
| ₹ / Indian commas | No money on the copy. "5,000" is the bank's figure (a count of heaters) and is written the same way |
| No "etc." (checklist 14) | None |
| No neighbour concept (checklist 4) | The multi-dimensional line appears only as the struck-out slip. It is taught as the trap, which is exactly the chapter's usual trap (guide section 5, Chapter 1) |
| "Explain" answered with headings only (checklist 6) | No: each heading has two or three sentences and an example or closing line |
| Scoring term bold once | "simultaneously" is underlined, not bolded. The handwriting font shows no bold, so the underline does the same job. Accepted (note B) |

## 4. Numbers and facts

- **Numbers (Python).** The copy has one number, "5,000". It is identical to the bank's figure, there is no working to redo, and the comma grouping is right for both Indian and international styles. In speech, "paanch hazaar" = 5,000; "paanch functions" = 5 names in the list (counted); "chhe me se chhe" = 6 = 2 + 2 + 2.
- **Facts against the model answer and NCERT.** Goal-oriented: management unites efforts towards the goals. Continuous: the functions are performed simultaneously, again and again. All pervasive: common to all organisations, and the functions are the same while the way differs with culture. All three match. In s07, Sir names the example's functions as "planning, staffing aur controlling" (plan production, recruit staff, check output): correct.

## 5. The asks

| Scene | Ask | Right option right? | Wrong options real and wrong? | Answer already on the board? |
|---|---|---|---|---|
| s02 | sort: Continuous / All pervasive | "Plans monthly" and "Hires every year" → Continuous (functions again and again); "Tea stall needs it" and "Club needs it too" → All pervasive (every organisation, including non-business). Correct | Mixing up continuous and all pervasive is a real confusion | No: the board is empty apart from the question card |
| s03 | mcq: why an organisation needs management for its goals | "To unite all efforts towards them" = the model's line. Correct | "His own goal" is personal objectives and "social objectives" is another list (objectives of management). Both are real wrong-list mistakes, and both are wrong here | No: point (i) is written only on the right answer |
| s06 | mcq: how a manager performs the five functions | "Simultaneously, all the time". Correct | "One by one, in a fixed order" is the textbook-list misreading; "only if the environment changes" is the neighbour feature (dynamic function). Both are real, both wrong | No: the board has the series of functions and "again and again", but not "simultaneously" |
| s08 | mcq: spot the slip | "It explains multi-dimensional". Correct (work, people, operations are NCERT's three dimensions) | "Group activity" is a neighbour feature; "No slip: it is NCERT's own line" is the real trap (a true line under the wrong heading). Both wrong | No: the red line on the board is the question, and the heading (iii) appears only on the answer |
| s09 | mcq: India and Japan, what is the same and what differs | "Functions same; the way differs" = the model's closing line. Correct | The reverse statement and "nothing differs" are both real misreadings and both wrong | No: only the examples line is on the board before the ask |

The asks fall on the mark-carrying lines of all three points (the scoring line of (i), the keyword of (ii), the definition and the closing line of (iii)). This meets exam-first's "students do the mark-winning steps".

## 6. Notes (no fix needed)

- **A.** In s08, the struck red slip stays on the final copy just above heading (iii). It is clearly crossed out, it is in red rather than the copy's blue, and Sir's line "is heading ke neeche likha" refers to the part heading "(III) ALL PERVASIVE", which is already on screen (`390x844/43`). No mark is affected.
- **B.** "simultaneously" is underlined where the guide says bold. This is a limit of the handwriting style, not a copy error.

No problems found. Every mark-earning line of the teachers' model answer is on the copy, word for word and in order, with marks 2 + 2 + 2 = 6 in the bank's places.

Examiner verdict: PASS

Fixes: none.
