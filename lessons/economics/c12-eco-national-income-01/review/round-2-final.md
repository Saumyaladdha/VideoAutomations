# Round 2 · Final review · c12-eco-national-income-01

Economics, Class 12, Chapter 1 (National Income and Related Aggregates). Teachers' bank Q2, Assertion and Reason, 1 mark. Format `assertion-reason`.

Reviewer: a fresh final reviewer. I did not write or fix this lesson.

Read:
- step 9 guide; the examiner, content-reviewer and screen-reviewer agent files;
- `subjects/economics/guide.md` §2, §3 and §7;
- question.json, lesson.json, script.md;
- review/round-1-examiner.md, round-1-content.md, round-1-screen.md;
- review.md ("Changes made (round 1)").

## 1. Round-1 fixes

| Round-1 fix | Landed? | Where I checked |
|---|---|---|
| Content 1: the s02 `f-use` nudge must not confirm the verdict or point to the life of the goods | Yes | lesson.json s02 `f-use`: "Ye reason sirf ye batata hai ki use kaun karta hai, ghar ya firm." / "Par A khud kehta hai, households hon ya firms, farak nahi padta, to sirf user se A judge kaise hoga, phir socho." It no longer says "verdict theek hai" and no longer mentions durability. `dev` matches. The `en` is one sentence, as the validator requires. |
| Content 2: in s03 `ok_say[1]` and end `say[2]`, spoken "A" must mean only the option | Yes | "Assertion false hai, to options A, B, C gaye, teeno Assertion ko true maante hain." / "Assertion false ho, to options A, B, C bahar, sirf D bachta hai." |
| Content 3: end `say[0]` was a tautology | Yes | "Yaad rakho, A ko word by word padho, cars aur fridges durable hain, non-durable nahi." This is the reviewer's line without the opening "To", dropped for length. The meaning is unchanged. |
| Screen 1: option (D) was never in view in s01 at 360x640 and 1280x720 | Yes | Pieces `oa` to `od` sit on the option letters. With the markup stripped, the card and options still equal question.json word for word (checked in Python). The `ask` highlight is at 2.2, and the four letters are underlined alike at 2.6 to 2.9. The last s01 line names "A, B, C, D". 1280 `05_0-1-s02.png` (full size) shows all four options whole, with the letters underlined. At 360, `06_0-1-s02` shows (D) whole above the Sir bar. No option and not `nd` is singled out before the ask. |
| Screen 2 [player]: the lightning reaction to card k is drawn over card k+1 | Refused for the lesson, with a good reason | It lives in the shared `pipeline/player/asks.js` (`ASKX.lightning`, line ~208), and a writer must not edit `pipeline/` for one lesson. It is recorded under "Needs" in plan.md. **It is still not logged in `pipeline/KNOWN-ISSUES.md`.** Line 24 has only the older "reactions are not voiced" entry. Still visible at 360: `16_after-s03`/`17_ask-s03` show "It was true · Nahi, ye sach hai." above "Only capital goods are durable." This is for the director, not the lesson. |

## 2. Checks rerun

- `validate.py`: PASS, 0 errors, 0 warnings, 11 voice clips. Pattern T A:mcq A:lightning.
- `compare.py`: PASS, 0 errors, 2 warnings: device `why` is shared with -03. The warnings were justified in plan.md in round 1 and accepted by the content reviewer.
- Test folders: exactly three (`390x844`, `360x640-wrong`, `1280x720`). Their sheets date from 18:20 to 18:22; index.html dates from 18:19:20 and lesson.json from 18:19:19. The sheets are newer, so no rebuild was needed.
- report.json: all three runs `finished: true`, with 0 errors, 0 overflow, 0 hidden and 0 size changes. Every ask was found. The 360 wrong-first run tapped `t-car`, then `f-dur`, then a wrong lightning plan, then the right one.
- Contact sheets opened: 360 sheet0 and sheet1, 390 sheet0 and sheet1, 1280 sheet0 and sheet1. I also opened full size: 1280 `05_0-1-s02` and `13_1-0-s03-ok`.
  - No text is cut off at the edge. No Devanagari.
  - The s02 options wrap to two clean lines.
  - Check A appears only after the s02 ask, and Check R only after the lightning.
  - Nothing vanishes; the board only glides.
- The fresh test runs did not catch the green answer line on screen, because their screenshots fell between frames. So I ran test.js once more on a scratch copy at 360x640, rate 1.2, outside the lesson folder; the lesson's `test/` is untouched. It PASSED. Screen `20_1-0-s03-ok` shows "Answer: (D) Assertion (A) is false, but Reason (R) is true." in green, wrapped to two lines, with ✓1, fully above the card.
- Minor, not blocking: at 360, on the last s01 screen (`05_0-0-s01`), the second line of (D) ("true.") is still under the Sir bar. It is whole one screen later (`06_0-1-s02`), well before the ask.

## 3. The copy, marked against the model answer

The copy at the end of the lesson:

| # | Scene | Item | Text | Mark |
|---|---|---|---|---|
| 1 | s02 (`ok:1.4`) | point | **Check Assertion (A)**: Cars and refrigerators are not non-durable goods. They last for many years, so they are durable goods, whether households or firms use them. So A is **false**. | |
| 2 | s03 (`ok:0.5`) | point | **Check Reason (R)**: Consumer durable goods (used by households) and capital goods (used by firms) both last for many years. Only their end users are different. So R is **true**. | |
| 3 | s03 (`ok:2.3`) | write, wrap, green | Answer: (D) Assertion (A) is false, but Reason (R) is true. | 1 |

| Model answer line | On the copy? | Note |
|---|---|---|
| Answer: (D) Assertion (A) is false, but Reason (R) is true. [1] | Yes, item 3 | Equals "Answer: " + option (D), 59 characters (Python). Green and wrapped. Placed last, as guide §2 Q2 asks. |
| Assertion (A): Cars and refrigerators are not non-durable goods … So A is false. | Yes, item 1 | Equals `model_answer[1].text`, 159 characters, under 200, bold kept. |
| Reason (R): Consumer durable goods (used by households) … So R is true. | Yes, item 2 | Equals `model_answer[2].text`, 157 characters. |
| Link step | Correctly absent | A is false (guide §7 item 9). |

- Order: Check A, Check R, Answer.
- Marks: 1 on the copy (sum checked in Python), against 1 for the question.
- Nothing extra is on the copy.

Numbers and facts:
- There is no arithmetic in this question.
- Recomputed in Python:
  - the marks total, 1;
  - the lengths of the points (159, 157) and the answer line (59);
  - the lightning truth values, T F F F T, each right on the facts;
  - the main path: 229 words, about 100 s, inside the 1-mark target.
- Facts: cars and fridges are durable whoever uses them, so A is false. Consumer durables and capital goods are both durable and differ only in end user, so R is true. That gives (D), as the teachers' answer of record says.
- Asks: the s02 right option (`f-dur`) is right. Each of the three wrong options is a real mistake, and none of the nudges now gives the answer away. Each lightning card is judged before Check R or the answer line appears.

## Remaining problems

None in the lesson.

For the director, not for the lesson: the lightning reaction shows over the next card (round-1 screen problem 2), and it is still not logged. Add a line to `pipeline/KNOWN-ISSUES.md` beside line 24: "Lightning: the reaction to card k is drawn above card k+1 (asks.js `ASKX.lightning`, `bubTone` after `k++`), so 'It was true' can sit over a false card; name the judged card or hold it ~0.8 s." Or fix the shared player.

Final verdict: PASS
