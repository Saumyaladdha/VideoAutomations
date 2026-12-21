# Screen review, round 1: c12-bio-inheritance-01

Reviewer: screen-reviewer (fresh agent, not the writer). First review round: there is no earlier `review.md` or `review/` file to check against.

Runs looked at (every sheet, and single screens where the sheet was unclear):
- `test/360x640-wrong/` (wrong answer first; report size 360x640): finished, 0 errors, 0 overflow, 0 hidden, 0 size changes, 48 screens.
- `test/390x844/`: finished, 0 errors, 35 screens.
- `test/1280x720/`: finished, 0 errors, 39 screens (phone-shaped column, centred).

## What is fine

- **Question card (360, 00-07):** the long case and the three parts fit in one card. No part is cut off. Sir's highlights (`one evidence from the pedigree`, `Justify using the pedigree`) and underlines are on the right words, and part 2's heading starts under the card at 07.
- **Pedigree at full size (sections a, b, c1):** symbols, generation numerals, person numbers and the legend are all clear at 360. Genotype labels appear only when Sir derives them (`g-II-2`, `g-III-1` at s03; `g-I-1`/`g-I-2` only after the s04 answer; `g-II-1` "AA or Aa" only after the s08 answer). No label is shown before its ask.
- **No Devanagari on screen** anywhere. Options are short and never wrap. Stacked fractions in the tiles (s07) and in the MCQ (s08) render cleanly at all sizes.
- **(a) point (s03):** the head, the ✓1 and the three-line reason fit at 360 and 390 with nothing cut off (360 11/12, 390 09-11).
- **s07 Punnett ask:** the header row and the A row stay visible above the card at 360 (32-35) and 390 (26/27). The a row is held back until the answer, which is intended.
- **s07 copy lines** "Aa × Aa → 1 AA : 2 Aa : 1 aa" and "So the probability of an affected child = 1/4 (25%) ✓½" sit at rest once the card closes (360 38, 390 28/29). The wrap puts the fraction on a second line, which reads fine.
- **Status line:** it is replaced in turn (for example "Test: suppose the gene is on the X" → "Daughter: one X always from the father", 360 19→20). The schema defines status as the single live line under the figure, so this is not a vanished copy line.

## Problems

### 1. The Punnett square is under the answer card during the II-1 carrier ask (BLOCKING: the card covers the thing being asked about)
- **Scene:** s08 (ask "Chance that II-1 is a carrier").
- **Screens:**
  - 360: `sheet3` 40_ask-s08, 41_after-s08, 42_4-1-ask, 43_ask-s08. The whole table is gone: the board above the card shows only the pedigree and "II-1: a child of I-1 and I-2, both Aa".
  - 390: `sheet2` 30_4-1-ask, 31_ask-s08. Only the "Gametes A a" header row peeks out.
  - 1280: `33_4-1-ask.png`. Only the header and the A row show. The a row (Aa, aa) is under the card.
- **Why it matters:** the whole point of this ask (and of its trap) is to count the cells: 3 unaffected, 2 of them Aa. The student cannot see the cells.
- **Cause:** the sub-heading "(C) TWO CHANCES, ONE SQUARE · II-1, ALREADY BORN" wraps to two lines at 360 and 390. At 1280 it is cut by the "Earlier boards · 4" pill (33_4-1-ask). Together with the pinned figure and the status, that pushes the table below the card.
- **Fix:**
  - (a) Change the s08 status at 1.5 from "II-1: a child of I-1 and I-2, both Aa" to "II-1 from Aa × Aa: 1 AA : 2 Aa : 1 aa" (37 characters). The status sits directly under the figure, so the four outcomes stay in view above the card at every size. Sir already says "Aa cross Aa, to square wahi hai". The ratio was already written in s07, so nothing new is given away: the student still has to drop aa.
  - (b) Shorten or drop the sub-heading suffix "· II-1, already born" so that the heading is one line.

### 2. The part (b) verdict line is never readable at 360 (BLOCKING: a mark-carrying line vanishes)
- **Scene:** s05, the `ok:2.5` point "(b) Autosomal ✓1 · The affected daughter II-2 has an unaffected father (I-1)." and the `ok:3.3` point "Not X-linked recessive".
- **Screens:**
  - 360 `sheet2` 26_2-0-s05-ok (single screen checked): with the card open, the only board space left is the status line. The (b) point is written behind it: only "Father (I-1)." peeks out under "I-1 is unaffected, so not X-linked".
  - The next screen, 27_3-0-s06, is already section (c). In it, "(b) Autosomal ✓1" has slid under the pinned figure, the status overlaps the legend, and only "Not X-linked recessive" is visible.
  - 390 shows the point only beside the open card (20_2-0-s05-ok). In 21_2-0-ask its head is already half under the status ("(I-1).").
- **Fix:** take the two (b) points out of the `ok:` timeline and add a short scene after the ask (for example s05b, no card). Sir reads the copy line: "Copy me (b) aise: Autosomal, kyunki affected daughter II-2 ke father I-1 unaffected hain…". The card is then closed and both points sit at rest under the figure before section (c) starts.

### 3. The last two lines of the copy (II-1 carrier, 2/3) are never on screen at rest (BLOCKING: lines vanish and the final mark is never seen)
- **Scene:** s08, `ok:1.6` write "II-1 is unaffected, so he is AA or Aa from an Aa × Aa cross" and `ok:2.6` write "Probability of being a carrier = 2/3 ✓½". The end section follows straight after.
- **Screens:**
  - The "AA or Aa" line appears on **no** screen in any of the three runs. With the card open, the board glides it under the pinned figure at once (360 44 → 45, 1280 35 → 36).
  - The 2/3 line is seen only half-written: 360 `45_4-1-s08-ok.png` ("Probability of being a"), 1280 `36_4-1-s08-ok.png` ("Probability of being").
  - The end board then takes over. 360 `46_4-1-end.png`: the red status is cut by the "Earlier boards · 5" pill and "One sq…" is being written. 390 `sheet2` 33_4-1-end: the 2/3 line is squeezed under the red status "II-1 is not aa: count 3 cells, not 4" and overlaps it.
- **Fix:** as in fix 2, move both writes out of `ok:` into a closing scene s09 (no card) where Sir reads them as the copy line. Let them sit for about 2 s with the pedigree before `end`. The red trap status can stay in the s08 `ok:` praise.

### 4. The pedigree at size "s" is too small to read at 360 (important)
- **Scenes:** s07 and s08 (`fig` size "s").
- **Screens:** 360 `sheet2` 29-35, `sheet3` 36-45 (single screens 31_4-0-s07.png, 38_4-1-s08.png checked).
- **What is wrong:** the figure is about 190 CSS px wide. The genotype labels "Aa" under II-3/II-4, the person numbers and the legend "Affected / Unaffected" come out at about 5-6 CSS px. "AA or Aa" under II-1 is the answer the lesson builds to, and it is the hardest to read. 390 is borderline (sheet2 24-32).
- **Fix:** in `fig_pedigree.py`, raise the `lb b` genotype labels and the `lb sm` person numbers and legend by about 40% in viewBox units. The viewBox has room: the left margin between the numerals and II-1 is empty. Then rebuild and recheck 360 30-45.

### 5. The Punnett table columns are uneven (nit)
- **Scenes:** s07 and s08, table `px`.
- **Screens:** 360 31_4-0-s07.png, 38_4-1-s08.png; 390 `sheet2` 27-29.
- **What is wrong:** "Gametes" takes over half the width, while the A and a columns are narrow. The grid does not read as a square.
- **Fix:** add `"size": "sm"` (subject guide §3, Punnett square). Or move "Gametes" into the table `title` and leave the corner cell empty, so that the three columns come out nearly equal.

## Player notes (not lesson fixes; check against KNOWN-ISSUES.md)
- At every section change the previous board slides up under the pinned figure in a single frame. The status then overlaps the legend and cuts the first point head: 360 18_1-2-ask ("(a) Recessive" cut), 27_3-0-s06 ("Affected" struck through), 46_4-1-end (pill over the red status). This is the same glide family as the KNOWN-ISSUES desktop note. It only matters here because fixes 2 and 3 leave mark lines in that sliding region.
- The pulse on III-1 (390 `sheet1` 22_3-0-s06) briefly scales the square over its "aa" label and number. It is transient.

## For the content reviewer (not a screen fault)
- s05: the status "Daughter: one X always from the father" sits right above the ask "If X-linked, which parent must be affected?". It is a teach-before-ask bridge, but it is one short step from the answer.

Screen verdict: FIX

1. s08: keep the cells in view during the carrier ask. Set the status to "II-1 from Aa × Aa: 1 AA : 2 Aa : 1 aa" and make the sub-heading one line (drop "· II-1, already born"). At present the Punnett square is under the answer card at 360, 390 and 1280.
2. s05: move the (b) points "(b) Autosomal ✓1 …" and "Not X-linked recessive …" out of `ok:` into a short scene after the ask with no card. At 360 the (b) verdict is never readable.
3. s08: move "II-1 is unaffected, so he is AA or Aa…" and "Probability of being a carrier = 2/3 ✓½" into a closing scene s09 with no card, held for about 2 s before `end`. The first line never appears in any run, and the second is seen only half-written.
4. `fig_pedigree.py`: enlarge the genotype labels, person numbers and legend by about 40%. They are about 5 px at 360 in the size-"s" figure (s07, s08).
5. Table `px`: make the columns nearly equal (`size: "sm"`, or move "Gametes" into the title).
