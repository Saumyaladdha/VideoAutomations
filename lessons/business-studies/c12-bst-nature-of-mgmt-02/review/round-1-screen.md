# Screen review, round 1: c12-bst-nature-of-mgmt-02

Reviewer: screen-reviewer (fresh, not the writer). This is round 1: there is no `review.md` and no earlier `review/` round to check.

Runs (`test/*/report.json`): 1280x720 (36 screens), 360x640 wrong-first (39 screens), 390x844 (29 screens). All three finished, with no errors, no overflow, no hidden asks and no size changes. Every ask was found: s02 mcq+bet, s04 tiles, s05 mcq.

All 10 contact sheets were opened. I also opened single screenshots 360 `03_0-0-s01`, `13_0-1-ask`, 390 `05_0-1-s02` and 1280 `03_0-0-s01`.

## What works
- No Devanagari anywhere on screen. Board, cards, options and tiles are all English.
- The points follow the guide's Q3 shape at every size: heading, quote with a yellow band, one sentence, and the mark ✓1 on the right. Nothing runs past the edge. Quote words are not reworded, and `'Quick Solutions'` keeps its single quotes.
- s02 at 360x640 (`07_ask-s02`, `09`, `10`, `11`): the ask card leaves the underlined clue line ("was earning enough revenue to cover the costs") in view above it, so the card does not cover the thing being asked about.
- The s05 options are long quoted lines. They wrap cleanly to 2 or 3 lines inside their rows at 360x640 (`28_2-1-ask` to `33_after-s05`) and are not cut.
- Wrong-first run: the wrong tile or option stays faded red, and the nudge text fits in its bubble (`09`, `10`, `21`, `22`, `30`, `31`).
- Parts glide down and nothing vanishes. Earlier parts go into the "Earlier boards" pill, and the case card scrolls away only after s02.

## Problems

### 1. s01: the question line is never fully on screen, so Sir highlights words the student cannot see (360x640, 1280x720; half cut at 390x844)
- Screens: 360 `sheet0` → `02_0-0-s01`, `03_0-0-s01`; 1280 `sheet0` → `02_0-0-s01`, `03_0-0-s01`, `04_0-0-s01`; 390 `sheet0` → `03`, `04`, `05_0-1-s02`.
- The case card (159 words) is taller than the board. The view stays at the card's top, and the bottom of the card sits under Sir's caption strip.
  - At 360x640 and 1280x720 the card is cut mid-line at "...investment and hired more employees" or "...expanded their product". The ask line underneath ("Quoting lines, identify and state the objectives of management ...") never appears.
  - Sir says "identify karke state karo" and "shuru ke do words dhyan se padho, Quoting lines", and the `mark` items at 2.4 (`obj`) and 3.3 (`ql`) fire, but the highlight is off screen.
  - At 390x844 only "Quoting lines, identify and state the / objectives of management discussed in the" shows, and its second line is sliced by the caption strip.
- The student never reads the actual question at the two smaller sizes. This is the "long case pushes everything else off screen" case.
- Cause [player]: `peek()` in `pipeline/player/engine.js` does not move the view inside a question card that is taller than the board. Its limit ("moves up only as far as the newest written block stays fully on screen") keeps the tall card's top pinned. It also measures `H = elBoard.clientHeight` and allows only an 18 px margin, so a piece that sits under Sir's caption strip counts as visible. This is the same family as the open KNOWN-ISSUES item "Ask card hides the marked cells of a tall question card".
- Fix [lesson, now]: make the ask line reachable in s01. After the two marks, add one short `write` under the card at about 3.4, saying what Sir says, for example `Quoting lines = the case's exact words in " "`. A new block below a tall card makes `ensure()` scroll to it, so the highlighted ask line comes into view just above it. Rerun the tests and check that 360 `0x_0-0-s01` shows both highlights.
- Fix [player, record in KNOWN-ISSUES.md]: let `peek()` scroll inside a tall card to a marked piece. Treat the caption strip as covering the board, and pad the board bottom by the strip height so `maxY()` can reach the last line of the card. Add a tall-case-plus-mark-on-`question.text` case to `pipeline/tests/all-blocks/`.

### 2. s04: the answer is said before the ask
- Screens: 360 `sheet1` → `17_2-0-s04`, `18_2-0-s04`, then the tiles at `19_2-0-ask`. The same happens at the other sizes.
- s04 line 1 says: "...company started making profits, to doosra objective saaf hai, **Profit**." Two lines later Sir asks which objective the "It was a big incentive ..." line goes under, and the right tile is **Profit**.
- With Survival already used and "Personal" not among the three objectives Sir named in s02, the ask is answered before it opens. `validate.json` warns about the same thing: "Profit" is on the board in s03.
- Fix [lesson]: cut "to doosra objective saaf hai, Profit" from s04 line 1. Keep only the case's words ("...aur company started making profits"), so the student makes the link from "It" to "making profits" in the tiles. Sir then names Profit in the `ok` feedback, as he already does.

### 3. s04: the board is empty for the whole scene and the ask, and the line being asked about is not on screen
- Screens: 360 `17_2-0-s04`, `18_2-0-s04`, `19_2-0-ask` to `23_ask-s04`; 390 `13_2-0-s04` to `17_after-s04`; 1280 `16_2-0-s04` to `21_after-s04`.
- s04 opens a new part, "After survival", whose `board` holds only the point written at `ok:1.3`. For about 22 s of speech, plus the ask, the student sees only the part heading on a blank board.
- The case card has scrolled into "Earlier boards", so the line Sir reads aloud and asks about appears only as the truncated prompt "It was a big incentive for Sana and Mihir ..." on the ask card.
- Fix [lesson]: write the line as Sir reads it. Add a `write` `wrap` item at about 1.2 holding the case's words: `"... the company started making profits. It was a big incentive for Sana and Mihir ..."`. Keep the heading out of it, so it gives nothing away. Point 2 then follows at `ok:1.3`. This fits at 360x640: about 3 lines plus the point, under the part heading.
- Alternative fix: keep s04 in the "Start the copy" part, so the opening line and point 1 stay in view. That would show "profit" in the opening line just before the ask, though, so the `write` fix is better.

### 4. The part heading on screen reads `AFTER SURVIVAL · POINT 3, WITH "..."`
- Screens: 360 `sheet2` → `34_2-2-s06`, `35_2-2-s06`, `sheet3` → `36`, `37`; 390 `sheet2` → `24` to `27`; 1280 `31` to `34`.
- The scene title is shown beside the part title. `Point 3, with "..."` looks like a broken string on screen: a stray quote mark and an ellipsis in capitals. "After survival · Proof of growth" (s05) is acceptable but vague.
- Fix [lesson]: rename s06 `title` to `Point 3: Growth`.
- Optional: rename section `after` from "After survival" to "Points 2 and 3". It names no objective, so it gives nothing away before the s04 ask. The top bar's "After survival · Step 3/3" then also reads clearly.

## Minor (no fix needed from the writer; for the player list)
- **End card before the remember tips** [player, already in KNOWN-ISSUES].
  - Screens: 360 `37_2-2-end`, `38_end`; 390 `27_2-2-end`, `28_end`; 1280 `35_end`.
  - The "Lesson complete" card opens while tip 1 ("1. Covers costs only = Survival, not ...") is still being written. Tips 2 and 3 are never seen in the test.
  - Check it in the video.
- **Closing quote on a line of its own at 390x844** [player].
  - Screens: 390 `25_2-2-s06`, `26`, `27`.
  - The Growth quote ends with `...` and a closing `"` on a line by themselves.
  - The teachers' words must not be cut. A non-breaking join between the last word and `..."` in the point block would fix it.
- **"Earlier boards · 1" pill over the case card label** [player].
  - Screens: 360 `13_0-1-ask`, 390 `09_1-0-s03`.
  - For one frame, during the part change, the pill sits on top of "COMPETENCY-BASED 3 MARKS". It is transitional and gone by the next screen.
- **Half-hidden line above the s05 ask card at 360x640** [player edgeSnap].
  - Screens: 360 `28_2-1-ask` to `33_after-s05`.
  - The ask card cuts point 2's last line ("...to carry on the business.") through the middle. Point 2's quote, which is the thing that matters, stays fully visible.

Screen verdict: FIX

1. s01: the question line ("Quoting lines, identify and state the objectives of management ...") and its two highlights never come on screen at 360x640 or 1280x720, and are half cut at 390x844. Add a short `write` under the card at about 3.4 so the view scrolls to the ask line. Also record the `peek()`-in-tall-card bug in KNOWN-ISSUES.md [player].
2. s04: cut "to doosra objective saaf hai, Profit" from line 1. It gives away the tiles answer, which is Profit.
3. s04: the board is empty for about 22 s plus the ask, and the line asked about is not on screen. Write the case line (`"... the company started making profits. It was a big incentive for Sana and Mihir ..."`) on the board at about 1.2 as Sir reads it.
4. Rename s06 title `Point 3, with "..."` to `Point 3: Growth`. Optional: rename section "After survival" to "Points 2 and 3".
