# Visual review, round v1: c12-bst-nature-of-mgmt-01 (1 mark, MCQ)

Reviewer: fresh agent (not the writer). Rule: `pipeline/rules/visual-first.md`.

## What I checked

- **Files read:**
  - the rules: visual-first.md, figure-guide.md, schema.md (asks) and subjects/business-studies/guide.md;
  - the lesson's own files: lesson.json, question.json, review.md, fig_project.py;
  - for variety, the openings and asks of lessons -02 and -03.
- **validate:** PASS, 0 errors, 1 warning (3 asks against the profile's 1 to 2; visual-first's 2 to 3 for 1 mark wins). Pattern: T A:pick T A:catch A:mcq T.
- **compare:** 3 variety warnings. `pick` and where-on-figure are also in -03, and the pick budget is exceeded.
- **Length:** the main path is 227 words, about 98.7 s. The limit for 1 mark is 100 s. Within the limit, with no room left.
- **Pace (gap since the last ask or since the intro ended):**

  | Ask | Kind | At | Gap |
  |---|---|---|---|
  | s02 | pick | about 30 s after the intro | 30 s (at the edge) |
  | s03 | catch | | 17 s |
  | s04 | mcq | | 13.5 s |

  The tail (s04 ok, s05, end) is about 30 s with no ask. Acceptable.
- **Opening:** the picture is on screen at s01 t=0, inside 10 s. Sir does not read the question. He tells it in three short sentences, and each part of the picture (calendar, budget, outside firm, the "Delivered on time" tick) appears as he names it, with the deciding phrases underlined on the card. Good.
- **Every main idea has something to see:**
  - effectiveness: the calendar and tick pulse, then the EFFECTIVE stamp;
  - efficiency: the budget bar pulses, then the crimson + ₹ 2,00,000 overflow;
  - the verdict: the NOT EFFICIENT stamp.
- **Correctness:**
  - The copy equals question.json `model_answer` word for word (checked in Python, ignoring bold and nbsp). The order is L1 to L5. The mark is 1, on the answer line only.
  - Figure: the budget bar is 84 px = ₹ 12 lakh at 7 px per lakh. The overflow is 14 px = ₹ 2 lakh. The calendar has 6 months with the tick on month 6. Nothing is summed. Correct.
  - No answer is given away: the overflow block appears only after the catch, and each stamp only after it is earned.
- **Hinglish:** natural and short. Wrong-answer nudges end with "phir socho". No prop repeats in a row: pick, catch, mcq.
- **Screens:** the sheets are newer than index.html (18:40 to 18:42 against 18:39).
  - 390x844: every frame. Frame 15 checked at full size.
  - 360x640-wrong: sheets 0 and 2.
  - 1280x720: sheet 1.
  - L4 and L5 (✓ 1) are visible at 360x640 (frame 29).
  - The options are never cut off.
  - Figure labels are small but readable ("Deadline: 6 months", "Delivered on time" are `lb sm`).

## Problems found

- **Tap targets in the s02 pick are broken.** The most natural thing to tap for "effective" is the green ✓ and its label "Delivered on time". They sit in group `flag`, which has no `data-pick`. The player resolves a tap with `closest("[data-act]")`, so a tap on the tick does nothing.
  - The calendar's transparent tap rect (x 16 to 276, y 4 to 88) also overlaps the outside firm's rect (x 194 to 290, y 66 to 174) in the area x 194 to 276, y 66 to 88. This is where "Delivered on time" is written.
  - `out` comes later in the SVG, so it is on top. A tap there counts as "The outside firm" (wrong), and the student hears a nudge for a correct idea.
  - The pick card shows only "Tap it on the figure", with no list, so the student cannot get around this.
- **No predict.** visual-first §0.1 says every lesson needs a prediction. s01 ends "Batao: team efficient hai ya nahi…", but the student never commits. s02 starts defining at once.
- **The opening is close to -02.** "You are the manager" is only said, not played. So s01 is, like -02's s01, a picture built part by part with no tap. Each lesson of a subject should open differently (§1).
- **No daily-life analogy (§0b).**
- **[player] note, not a lesson fix:** at 390x844, frame `15_3-0-s04.png`, during the change to section 4, the question card from section 3 scrolls up under the pinned figure. "Software team", "Outside firm" and "Budget" print over the card text for a moment. Add it to KNOWN-ISSUES if it is not there already.
- **Voice is stale:**
  - dur.json has no s02b, s02_* or s05 clips;
  - status says build "22 clips, 9 with audio".
  - Record voice before video. This is not a lesson fix.

## Fixes

1. **fig_project.py / `figures.project` (s02 pick).** Make the tick and its label count as the calendar, and remove the overlap:
   - add `data-pick="time"` to `<g data-p="flag">`;
   - shrink the `cal` group's transparent rect to `x="16" y="4" width="260" height="56"`, so it ends at y 60, above the outside firm's rect.

   Then check with `render_svg.js`: a tap anywhere on the calendar, the ✓ or "Delivered on time" must give `time`, and no point may be inside two pick rects. Regenerate with the script; do not edit lesson.json by hand.
2. **s01 (predict, and an opening of its own).** End s01 with a one-tap gut call as the manager, before any definition. Replace sentence 4 with the ask's lead-in.
   - Use kind `two`, device `predict-then-see`. Riya says "Budget cross hua, team fail: neither". Aman says "Software time par aaya, team ne kaam kar diya".
   - The nudge for either choice says "dekhte hain", with no verdict. Both are half right, and that is the surprise s04 and s05 pay off.
   - To stay within 2 to 3 asks for 1 mark and to clear compare's pick and where-on-figure warnings, drop the s02 `pick`. s02 becomes a teach scene: write L1, then at about 1.0 pulse `cal` and `flag` while Sir says "ye calendar dekho, chhe mahine me deliver", then write L2 and show `stE`.

   **If the writer prefers to keep the pick instead, fix 1 is mandatory and fix 2 must remove a different ask.** The catch and the mcq earn the clue and the mark, so they stay.
   - Pace after this change: the `two` at about 28 s, then the catch about 22 s later.
3. **s05 (analogy, length neutral).** Add one daily-life analogy beside the real case: "Jaise auto time par pahuncha, par meter se zyada paisa laga: pahunche, par mehenga pada."
   - Draw it as a small `draw` pair (an auto with ✓ and a meter with ✗) under the NOT EFFICIENT stamp. Put it after L5 is written, so it does not give the s04 answer away.
   - Pay for it by cutting end sentences 0 and 1 ("Yaad rakho: task on time hua…" and "Kaam minimum cost par hua…"). The `remember` card already shows those words.
   - Keep the main path at or under 100 s. Re-run validate.

After the fixes: validate, compare, build, the three test.js runs, export_script, then voice for s01, s02, s02b, s05 and end.

Visual verdict: FIX
