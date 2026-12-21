## Content review: round 2

Reviewer: content-reviewer (fresh agent; did not write this lesson or review round 1). Date: 2026-12-14.

**Inputs read.** `question.json` (now present; official answer R = 2 Ω, I = 3 A; source "Practice"), `lesson.json`, `script.md` (fresh export), `validate.json` (0 errors, 0 warnings), `compare.json` (0 peers, 0 errors), `review.md`, `review/round-1-content.md`, `dur.json`, `voice-meta.json`, `test/*/report.json`, the 390×844 contact sheet 1, and the player code for timing (`sentStarts`) and word cards. `analysis.md` and `plan.md` are still absent (this lesson is a hand-made example). `variety.md` is absent; there are no other Electricity lessons.

### Independent solution (Python, `fractions`)
- 1/R = 1/4 + 1/6 + 1/12 = 3/12 + 2/12 + 1/12 = 6/12 = 1/2, so R = 2 Ω. I = V/R = 6/2 = 3 A. This matches `question.json`.
- Branch currents: 6/4 = 1.5 A, 6/6 = 1 A, 6/12 = 0.5 A; their sum is 3 A ✓. R = 2 Ω < 4 Ω, the smallest resistor ✓.
- Distractors:
  - 3/22 = (1+1+1)/(4+6+12), numerators and denominators added separately ✓.
  - 1/22 = 1/(4+6+12), the series sum ✓.
  - R = 12 Ω is the LCM ✓. R = 1/2 Ω is the unflipped value ✓.
  - 12 A = V × R ✓. 1/3 A = R/V ✓.
- Sample marks ½ + 1 + ½ + 1 = 3 ✓.
- Every number in `hi`, `en` and `dev` matches the board. The numbers are spelled out in `dev` (वन पॉइंट फ़ाइव, सिंगल टू ओम, …). The figure labels and the current directions are right.

### Round-1 fixes: did they land?
| # | Fix | Landed |
|---|-----|--------|
| 1 | `source.label` "Practice question"; hook title "Practice · Class 10 · Electricity · 3 marks"; generator updated | ✓ (the card chip shows "Practice question") |
| 2 | s07 option `flip` → "No, R = 2 Ω" | ✓ |
| 3 | s04 option `b2` (6 Ω) feedback replaced | ✓ It names the mistake, does not give the rule outright, and ends "phir socho" |
| 4 | s05 s3 "Ab bas in teeno fractions ko add karna hai."; LCM line removed; s06 options `half`/`num`/`direct`; `sum` deleted; two `ok:` writes | ✓ `ok:1.3` lands on "3 by 12, plus…" and `ok:1.85` on "jo 1 by 2 hai" |
| 5 | s08 new say list; "I = {V/R}" removed; V, R at 1.8; `ans` write "I = {V/R} = {6/2} = 3 A"; rearrange nudges | ✓ 1.8 lands on "jis par poore 6 volt" |
| 6 | s07 praise in 4 sentences; red line `ok:1.3`, "R = 2 Ω" `ok:1.8`, check line `ok:3.5`; `wrong` line blue | ✓ Each lands on its words; Sir now says the check |
| 7 | s08 `i2`/`i3` at `ok:2.3`, check line at `ok:2.6` | ✓ They land on "teeno branches ka current" and "1.5 plus 1 plus 0.5" |
| 8 | hook text and intro sentence 1 ("part (a) ke last step par") | ✓ Both are accurate: missing the flip costs marks in (a) and in (b) |
| 9 | s09 bridge "To dono parts ho gaye, ab exam me aise likho." | ✓ |
| 10 | Sheet rows "(a) R = 2 Ω" and "(b) I = {V/R} = {6/2} = 3 A" | ✓ |
| 11 | s03 line "but the current is different in each branch" | ✓ 43 characters, at "alag-alag" |
| 12 | Generators marked HISTORICAL / do not re-run | ✓ Both `_make_example_c10.py` and `_make_example_c12.py` |
| 13 | "connected hain" in s02 and s03 (dev कनेक्टेड हैं) | ✓ |

**Voice.**
- All 23 clips match the current `dev` text: I recomputed `voice.py`'s hash for every clip, and each one equals `voice-meta.json`.
- There are no orphan clips. `s06_w0` is gone, and `s06_w1`/`s06_w2` map to 3/22 and 1/22.

**Tests.** All three runs (390×844, 360×640-wrong, 1280×720) finish, with no errors, 0 overflow and 0 size changes.

### Blocking: physics
- ✓ The final answer is correct and matches the official answer.
- ✓ Every number, unit and sign on the board and in the voice is correct.
- ✓ **Wrong options are real mistakes, and their nudges name the mistake without giving the answer.**
  - s04: 6 Ω is the "middle" guess; 12 Ω is the "more R, more current" mix-up.
  - s06: 3/22 is adding numerators and denominators separately; 1/22 is the series sum.
  - s07: ½ Ω is the unflipped value; 12 Ω is the LCM.
  - s08: 12 A is V × R; 1/3 A is R/V. With I = V/R no longer on the board, these are real rearrangement slips.
- ✓ The figure is physically right and agrees with the numbers.
- ✓ Both parts are covered, named on the board ("Solve (a)", "Solve (b)") and labelled in the exam sheet.

### Blocking: the student's experience
- ✗ **No ask has its answer visible before it is asked.**
  - The board and figure are clean:
    - no branch-current labels before s04;
    - no 1/2 before s06;
    - no "R = 2 Ω" before s07;
    - no 3 A before s08. The s04 line "I = V/R" sits in an earlier section, off screen at s08, and it is teaching, not the answer.
  - **But the word card for "equivalent resistance" gives away part (a).** `words[0]` says "Here the three resistors together act like a single 2 Ω resistor."
  - The "Aa" word-help button is in the header for the whole lesson.
  - No word is ever marked as met (`addWords` has no callers). So `openWords()` always opens card 0, which is this one.
  - A student who taps "Aa" during the read, exactly when Sir says "equivalent resistance", sees R = 2 Ω before solving (a) and before the s07 ask.
  - The player's own word-help prompt says "Do not reveal the final answer." (Fix 1.)
- ✓ Sir explains before each ask: s03 before s04, s05 before s06, the catch set-up in s07, and the "single 2 ohm resistor with 6 volts" framing in s08.
- ✓ **The student does the calculation steps.**
  - Sir gives the concept: reciprocals add, and he substitutes the values.
  - The student does the fraction addition (s06), the flip (s07, the trap) and Ohm's law with its rearrangement (s08).
  - That covers three of the four exam-sheet rows.
- ✓ Nothing on screen is in Devanagari (I checked every non-`dev` string).
- n/a Readability at 390×844 and 360×640: the screen reviewer covers this. The reports show 0 overflow.
- n/a Nothing jumps or vanishes: the screen reviewer covers this. The figure state carries across sections.
- ✓ All three test runs finish with no errors.
- ✓ No invented exam year or source: it is "Practice question" throughout.

### Important: quality
- ✓ **Board written as Sir says it.** I mapped every timed item with the player's own rule (sentence starts in the joined `hi`, then linear by characters). Each lands on its words:
  - s02: r1/r2/r3 on "4 ohm / 6 ohm / 12 ohm"; "par" on "parallel"; Given/Asked on "equivalent resistance".
  - s03: on "6 volt" and "alag-alag".
  - s05: the formula on "reciprocal add hote hain"; the values on "1 by 4…".
  - Every `ok:` item in s04, s06, s07 and s08.
  - s09: each sheet row on its sentence.
- ✓ **Hinglish sounds like a teacher.** Examples: "jahan resistance kam, wahan current zyada", "Bahut bachche yahin ruk jaate hain", "main hoon na". English physics words are used throughout, and there is no textbook Hindi.
- ✓ Each ask is the last sentence of a short scene, prompts are one line, and options are short (all ≤ 16 characters).
- ✓ Praise is a word plus the reason. Every wrong nudge ends "phir socho" / "Phir socho."
- ✓ **4 asks.** Kinds are pick, tiles, mcq, mcq. The correct position moves: s06 first, s07 middle, s08 last.
- ✓ **Bridges after every answer:**
  - s04→s05 "Ab part (a)…" (next step);
  - s06→s07 "To answer aa gaya…" (catch);
  - s07→s08 "Ab part (b)… single 2 ohm resistor…" (bank);
  - s08→s09 "To dono parts ho gaye…".
- ✓ The trap is told in context, in red, once (s07: "we found 1/R, not R: flip it!"), and Sir adds the check that R < 4 Ω.
- ✓ The exam sheet shows the steps in order, with a ½ / 1 / ½ / 1 split and the player's "sample" notice.
- ✓ **Length.** About 3.5 min of voice on the right-answer path (292 s in all clips), for 3 marks.

### Important: variety (same chapter)
- ✓ `compare.json` has no errors or warnings. There are no Electricity peers.
- n/a The hook, opening, closing and real-life connection have no chapter peers to compare with. The round-1 note still stands for future Electricity lessons: the opening is the rules' example line; the close matches c12; there is no real-life connection.
- ✓ The device fits the question: a what-if pick for the current split, and "check Sir's answer" for the flip trap.

### Notes for the orchestrator (not fixes for this lesson)
- **`video/` is stale.** It dates from 16:34–16:40, before the round-1 fixes (`lesson.json` 16:43), although `status.json` says video is "done". Re-record it after PASS.
- **Check the same pattern in c12.** The c12 example's word cards may leak values in the same way, e.g. "Here the ray turns by 30°." Worth checking in its own review.

Content verdict: FIX

1. **`words[0]` (the "equivalent resistance" card) gives away part (a) (Blocking).** Change only its third field (the "In this question" line), from "Here the three resistors together act like a single 2 Ω resistor." to "Here it is the one resistor that could replace the 4 Ω, 6 Ω and 12 Ω together."
   - Leave the meaning line as it is.
   - Word cards are not voiced, so no clip needs re-recording. Rebuild and run the tests only.
