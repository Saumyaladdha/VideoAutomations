# Content review, round 1: c12-eco-national-income-01

Reviewer: content-reviewer, a fresh agent and not the writer. Round 1: there is no earlier `review.md` or `review/` round to check.
Read: review-checklist, lesson-rules §1–2, exam-first, `subjects/economics/guide.md` (§1, §2 Q2, §4 misconception-check, §7), question.json, lesson.json, script.md, analysis.md, plan.md, validate.json, compare.json, test/*/report.json.

## Re-solve

- **A** says cars and refrigerators are non-durable. They last for many years, so they are **durable** goods, whoever uses them. **A is false.**
- **R** says consumer durables (households) and capital goods (firms) are both durable and differ only in end user. **R is true.**
- Options (A), (B) and (C) all take A as true, so the answer is **(D)**. There is no Link step because A is false. This matches the teachers' model answer and the CBSE scheme cited in the analysis.

## Checked in Python

- The question card with the `[[k|…]]` markup stripped matches question.json word for word. The four options also match word for word.
- Check Assertion (A) text equals the bank's text exactly (155 characters). Check Reason (R) equals it exactly (153 characters, with "(used by households)" and "(used by firms)" kept). Both are under the 200-character limit for a point.
- The answer line equals option (D) with "Answer:" in front. It is green, has `wrap` and carries mark 1. The marks add up to 1.
- The main path is 228 words, about 99 s. That is inside 40 to 100 s and under the 112 s fail line. `validate.json` has 0 errors and 0 warnings.
- The lightning cards follow the pattern T F F F T, and every truth value is right.
- All three test runs (1280x720, 390x844, 360x640-wrong) report `finished: true` with no errors.

## Blocking: correctness

| Item | | Note |
|---|---|---|
| Final answer correct, matches the model answer | ✓ | (D), with the full words |
| Every fact and word on the board and in the voice | ✓ | Copy is word for word from the bank. Heads are "Check Assertion (A)" and "Check Reason (R)", as guide §2 writes them |
| Each wrong option is a real mistake, and its feedback names it without giving the answer | ✗ | **s02, option `f-use`**: its nudge opens "Verdict theek hai" and then says "A to goods ki life ke baare me hai, kitne time chalte hain". Only two options say "False", so this tells the student to pick `f-dur`. The other two nudges (`t-car`, `t-used`) are good: each names its mistake and ends "phir socho" |
| Figures | n/a | none needed |
| Every part covered | ✓ | single part; the answer line is on the copy |

## Blocking: student's experience

| Item | | Note |
|---|---|---|
| No answer visible before its ask | ✓ | Check A appears at `ok:1.4`. `nd` is highlighted only at `ok:2.4`. Check R and the answer line appear only in `ok_say`. No word card calls a car or a fridge durable |
| Explain before each ask; a bridge between asks | ✓ | s02 gives the two ways to sort goods (by user, by life) and defines durable and non-durable with milk and bread. s03 opens "Ab R ko alag se check karte hain", which bridges from s02 |
| Student does the deciding steps | ✓ | Both verdicts belong to the student (mcq on A; the last lightning card on R). Sir writes (D) as a consequence, which is allowed by exam-first ("obvious from the line above → never asked") |
| No Devanagari on screen | ✓ | |
| Readable at 390x844 and 360x640 | n/a | left to the screen-reviewer |
| Nothing jumps or vanishes | ✓ | The question card is shown again as a new block in s03; nothing is wiped |
| All three runs finish | ✓ | |
| No invented year or source | ✓ | The label comes from question.json. The SQP line is not shown (analysis note 3) |

## Guide §7 reviewer's list (Economics)

| # | | Note |
|---|---|---|
| 9 | ✓ | No Link step, since A is false. The answer line has the letter and the option's full text |
| 13 | ✓ | Bank wording is unchanged. Only the order moves (answer line last), as guide §2 Q2 requires |
| 1–8, 10–12, 14 | n/a | not a numerical, table, chain or figure |

## Important: quality

| Item | | Note |
|---|---|---|
| Board follows Sir | ✓ | The A–R copy has no lines before the asks, so it is right that Sir's durable/non-durable definition is not written (exam-first: the board is the copy). The underlines `hf`, `dur` and `eu` land on the words as Sir says them |
| Hinglish sounds like a teacher | ✗ | (a) **s03 `ok_say[1]` and end `say[2]`**: spoken "A" means both Assertion A and option (A) in one breath ("A false hai, to options A, B, C gaye, teeno A ko true maante hain"; "A false ho, to A, B, C bahar"). A listener cannot tell which A is meant. (b) **end `say[0]`**: "non-durable durable nahi hai" sounds like a tautology ("non-durable is not durable") and does not say the point, which is that cars and fridges are durable |
| Ask is the last sentence; prompt short; options short | ✓ | Options are 47 to 62 characters |
| Praise = word + reason; nudges end "phir socho" | ✓ | "Sahi pakda!" + reason. The lightning `ok_say` has no praise, deliberately, because it plays whatever the score (plan) |
| Ask kinds vary; right option position varies; ask count | ✓ | mcq + lightning; right option is 2nd of 4. 2 asks is inside the guide's 1–2 for 1 mark |
| Bridging after answers | ✓ | next step (s03 opening); caution (A false rules out three options) |
| Trap told in context, once | ✓ | The flipped word is named in the s02 praise with the `nd` highlight, and recapped at the end. An A–R copy has no red line in the guide's Q2 board |
| Exam copy with marks | ✓ | |
| Length fits the marks | ✓ | about 99 s |

## Important: variety

| Item | | Note |
|---|---|---|
| compare.json clean or justified | ✓ | 0 errors. The two `why` warnings (shared with -03) are justified in plan.md: the s02 options are verdict + reason, so `why` describes the ask honestly, and only one special interaction is allowed |
| style and device honest | ✓ | `lightning` / `quick-recall` is a real true/false round. Its use before the answer line is argued in plan.md (it is the closing decision) |
| Signature chosen for the question | ✓ | Lightning is used 0 times in the library and is not in -02 or -03 |
| Hook, opening, ending differ in the chapter | ✓ | -02 and -03 use the hooks real-life and speed and the endings real-life-link and what-if-challenge. This lesson uses examiner and recap-trap |

Content verdict: FIX

1. **s02, option `f-use` nudge (Blocking).** The nudge must not confirm the verdict and point to the life of the goods. Replace both lines with:
   - hi "Ye reason sirf ye batata hai ki use kaun karta hai, ghar ya firm." · en "This reason only tells who uses the good, a home or a firm."
   - hi "Par A khud kehta hai, households hon ya firms, farak nahi padta, to sirf user se A judge kaise hoga, phir socho." · en "But A itself says it makes no difference whether households or firms use them, so how can the user alone judge A? Think again."
   - Write `dev` to match. Do not stress "non-durable" here.
2. **s03 `ok_say[1]` and end `say[2]` (Important).** Say "Assertion" where Assertion A is meant, so that "A" is only ever the option:
   - s03 `ok_say[1]`: hi "Assertion false hai, to options A, B, C gaye, teeno Assertion ko true maante hain." · en "The Assertion is false, so options A, B and C all go, because all three take the Assertion as true."
   - end `say[2]`: hi "Assertion false ho, to options A, B, C bahar, sirf D bachta hai." · en "If the Assertion is false, options A, B and C are out; only D is left."
   - Update `dev` to match.
3. **end `say[0]` (Important).** Replace with hi "To yaad rakho, A ko word by word padho, cars aur fridges durable hain, non-durable nahi." · en "So remember: read A word by word; cars and fridges are durable, not non-durable."
   - Update `dev` to match. This adds 2 words, about 231 in all, still under the 257-word limit.
   - Rerun validate, compare, build and the three tests afterwards.
