# Screen review, round 1: c12-eco-national-income-01

Reviewer: screen-reviewer (fresh agent; did not write the lesson).
Runs looked at: `test/1280x720` (12 screens, 1 sheet), `test/390x844` (14 screens, 2 sheets), `test/360x640-wrong` (19 screens, 2 sheets). Every sheet was opened. These screens were also opened full size: 360 `04_0-0-s01`, `12_1-0-ask`, `14_after-s03`, and 1280 `02_0-0-s01`.
Earlier rounds: none (no `review.md`, no `review/` before this round).

## Reports
All three runs finished with no errors, no overflow, no hidden items and no size changes. Every ask was found. The 360 wrong-first run also got its nudges: s02 tapped `t-car` and then `f-dur`; s03 got a wrong plan and then the right one.

## Checklist (screen items)

| Item | Result |
|---|---|
| Text cut off / overlapping / past the edge | ✗ The question card is cut off in s01 at 360x640 and 1280x720 (see fix 1) |
| Table, journal, account | n/a (none in this lesson) |
| Matrix, fraction, arrow | n/a |
| Long question card pushing the rest off screen without Sir marking it | ✗ (fix 1) |
| Labels on figure lines | n/a (no figure) |
| Crowded screen / part heading | ✓ Part 2 "R on its own" starts a fresh part. The second card ("The statements, again") brings A and R back into view, so the screen after the heading is not crowded |
| Empty board while Sir talks | ✓ The card is always in view. In 360 `11_0-1-ask` and 390 `08_1-0-s03`, the empty space under the part 2 heading lasts only for the bridge line "Ab R ko alag se check karte hain" |
| Figure | n/a |
| Answer visible before its ask | ✓ "Check Assertion (A)" appears only after s02 is answered (`ok:1.4`). The `nd` highlight is `ok:2.4`. "Check Reason (R)" and the green answer line appear only after s03. No option is marked before an ask. The recap lines appear only on the end screen |
| Devanagari on screen | ✓ None (the lightning reactions "Nahi, ye sach hai." are in Roman script) |
| Answer card covering what is asked | ✓ s02 at 360 (`06_ask-s02`): the sheet leaves A's text in view down to "…non-durable in nature, regardless of whether they are used by". s03 at 360 (`12_1-0-ask`, `13_ask-s03`): all of R is in view, with "a common feature of durability" and "different end users" underlined |
| Options wrap badly | ✓ The four s02 options each wrap to 2 clean lines at 360. The five lightning cards fit (at most 2 lines) |
| Jump / vanished line between screens | ✓ The board only glides. "Check A" scrolls up before the second card appears (360 `11` → `12`). Nothing is wiped |
| Answer line | ✓ "Answer: (D) Assertion (A) is false, but Reason (R) is true." wraps green with ✓1 at 360 (`17_1-0-end`) and 390 (`12_1-0-end`) |

## Problems

### 1. The four options are never all in view in s01, and option (D) is hidden (360x640 and 1280x720): blocking
- **Screens:** 360 `sheet0`: `00_0-0-s01` to `04_0-0-s01` (full size: `04_0-0-s01.png`). 1280 `sheet0`: `00` to `02_0-0-s01` (full size: `02_0-0-s01.png`). Also 360 `05_0-1-s02`.
- **Scene:** s01, and the start of s02.
- **What is wrong:** The question card is 141 + 137 characters of statements plus four long options, so it is taller than the board. Throughout s01 the view stays at the top of the card. The only s01 mark is `ask` at 2.5, on "Choose the correct option", which is near the top. As a result:
  - option (C) is cut through its second line ("false" half-shown under the Sir bar);
  - option (D) never appears while Sir says "Aur sahi option choose karna hai";
  - in s02 (`05_0-1-s02`) the view moves only a little, and (D) is still cut ("…but Reason (R) is").

  A student first sees all four options only after s02 has been answered (`11_0-1-ask`). This is the "long question card that pushes the rest off screen without Sir marking it" case. At 390x844 the card fits whole, so the problem shows only at 360 and 1280.
- **Fix:**
  - Put a piece on each option letter in `question.options`: `"[[oa|(A)]] Both Assertion …"`, `"[[ob|(B)]] …"`, `"[[oc|(C)]] …"`, `"[[od|(D)]] …"`. The bank's words do not change.
  - Extend s01's last line so Sir walks through the options, for example: "Neeche chaar options hain, A, B, C, D; inme se sahi option choose karna hai."
  - Mark the four letters in turn with the same style, e.g. `underline` at 2.45, 2.6, 2.75 and 2.9, after the `ask` highlight. The last mark moves the view down to (D), so all four options are seen before s02. Since all four are marked alike, no single option is singled out.
  - Do not mark `nd`, or any option alone, before the ask: that would give the answer away.
  - Afterwards, check 360 `0x_0-0-s01` and 1280 `0x_0-0-s01`: option (D) must be fully visible above the Sir bar on the last s01 screen.

### 2. The lightning reaction about the previous card sits over the next card: player issue, not blocking for this lesson
- **Screens:** 360 `sheet1`: `14_after-s03.png` and `15_ask-s03`.
- **Scene:** s03 (lightning).
- **What is wrong:** The student taps False on card 1, "Both kinds of goods in R last for many years." (true). The red bubble "It was true · Nahi, ye sach hai." then appears directly above card 2, "Only capital goods are durable.", which is false. A student reads it as "Only capital goods are durable: it was true", the opposite of the lesson. This comes from `ASKX.lightning` in `pipeline/player/asks.js`: the reaction is set after `k++`, with the next card already drawn. Nothing in `lesson.json` can change it.
- **Fix [player]:** Either name the judged card in the reaction ("Card 1 was true"), or hold the judged card with its verdict for about 0.8 s before the next card is drawn. Until the player is fixed, add a line to `pipeline/KNOWN-ISSUES.md` next to the existing lightning entry. Do not edit the shared player for this one lesson.

## Notes (no change needed)
- At 360 the second card ("The statements, again") repeats all four options as well. They stay below the s03 sheet and come into view only on the end screen (`17_1-0-end`), so they do no harm.
- `18_end` at 360 catches recap line 3 mid-write ("3. A false: (A), (B), ✎"). The 390 `13_end` shows it complete: "3. A false: (A), (B), (C) are out".

Screen verdict: FIX

1. [lesson] s01: put pieces `oa`, `ob`, `oc`, `od` on the option letters. Make Sir's last s01 line walk through "A, B, C, D". Mark the four letters in turn with one style (last mark about 2.9) so the view ends with option (D) fully visible at 360x640 and 1280x720. Do not single out any option or `nd` before the ask.
2. [player] Lightning round: the reaction to card k shows over card k+1 ("It was true" above the false card "Only capital goods are durable."). Name the judged card in the reaction, or hold it about 0.8 s before the next card; log it in `pipeline/KNOWN-ISSUES.md` until fixed.
