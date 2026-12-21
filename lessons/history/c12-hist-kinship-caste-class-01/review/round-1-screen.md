# Screen review, round 1: c12-hist-kinship-caste-class-01

Runs checked: `test/360x640-wrong` (sheets 0 to 5, 65 screens, wrong option first), `test/390x844` (sheets 0 to 4, 49 screens), `test/1280x720` (sheets 0 to 3, 44 screens). All three `report.json` files show finished, 0 errors, 0 overflow, 0 hidden, 0 size changes. Every ask was found: 5 at 390 and 1280, and 10 taps at 360 (wrong, then right). This is round 1, so there are no earlier fixes to check (there is no `review.md` and no earlier `review/` file).

## What is fine

- **Question card (s01):** the 8-mark claim fits in six lines at 360 (`00` to `07`). The underlines on "exactly" and "no connection" and the highlights on "Evaluate both views" and "state your own conclusion" are clean and wrap without breaking. The card never pushes the board off screen.
- **Points:** every `point` block reads well at 360. The head is blue script, and a head of two lines wraps under its own indent with ½ level on the right. The text below never runs past the edge. Examples: (VI) "Women were expected to adopt the husband's gotra," (360 `34_2-1-s06`), (X) "Some members of the silk weavers' guild at Mandasor" (360 `44_3-0-s08`), (XII) "The Matanga Jataka," (360 `54_3-2-s10`).
- **Four points a screen:** the part headings keep each screen to four points or fewer. These are (I) to (IV) (360 `23_1-1-s04b`), (V) to (VIII) (360 `42_2-2-s07`) and (IX) to (XII) (360 `54_3-2-s10`). The opening (2 lines + sample split) and the "Thus," closing (3 lines, green then blue, ✓1) each sit on their own part.
- **Sample split:** "sample split: 1 + 12 × ½ + 1 = 8 marks" is on one line at every size.
- **Sort card (s03):** at 360 (`15_ask-s03`), the two bins and the four chips fit. The second row of chips sits just above the card's lower edge, but nothing is cut. After the sort (`18_after-s03`), the bins hold the chips with ticks, and "Brahmana trader" wraps neatly inside its chip.
- **No answer shown before its ask:**
  - s05: point (V) is written at `ans`, and the board is empty under the new heading (360 `25` to `29`).
  - s06: (VII) "exogamy" is not on the board while the tiles are up (360 `35` to `39`).
  - s09: (XI) "suggests … may have" is absent until the right tap (360 `47` to `51`).
  - s11: "Thus, both views are one-sided." comes only after the tap (360 `56` to `61`).
  - The sort chips are not yet points on the board.
- **The card never covers what is asked about.** The card in s06 covers only empty board below (VI). In s09 it covers part of (X), but the ask is about the epic, not the guild.
- **Clean text:** no Devanagari anywhere on screen. No BC or AD, no "%", and no figures, so no labels to check.
- **No jumps:** the board glides down, earlier parts go into "Earlier boards · N", and no line vanishes. The size stays the same when the card opens at all three sizes.

## Problems

1. **The marks on the question card are cut off or missing, and the source tag overhangs the card. This is at every size, scene s01.**
   - **390** (`sheet0`, `00_0-0-s01.png` to `07_0-0-s01.png`): a clipped "8 M" sticks out to the right of "COMPETENCY-BASED QUESTION · TEACHERS' BANK". It sits on and past the card's right border.
   - **360** (`sheet0`, `00` to `07`; see `07_0-0-s01.png`): the tag reaches the card's border and "8 MARKS" is not visible at all.
   - **1280** (`06_0-0-s01.png`, cropped): the tag's right end runs past the card border, and the marks are hidden.
   - The student never sees that this is an 8-mark question. It is the one fact that sets the answer length, and Sir builds the lesson on "satrah sentences".
   - **Fix [lesson]:** in s01, give the board item a shorter header. Change `{"type": "question", "at": 0}` to `{"type": "question", "at": 0, "label": "Competency-based question", "sub": "8 marks"}`. Two lessons already use this header pattern: c12-bst-nature-of-mgmt-03 and c12-bio-molecular-basis-01. `source.label` stays as it is, so nothing is invented.
   - **[player]:** `.chip` is `white-space:nowrap` in a flex row (`player.css:557-558`), so a long `srcChip` always pushes `.cht` out. The same finding is open in c12-hist-peasants-zamindars-01, c12-math-vectors-01 and c12-math-determinants-01. Add it to `pipeline/KNOWN-ISSUES.md` if it is not there already.

2. **Sir points at four points that are no longer on screen. Scene s05, 360 and 390.**
   - **360** (`sheet2`, `24_2-0-s05.png`): Sir says "Board par chaar points practice ko texts se match karte dikhate hain", then asks "How must point (V) begin?".
   - **390** (`sheet1`, `22_2-0-s05.png`): Sir says the same line.
   - At that moment the board has just started the new part "3 FIRST VIEW: (V) TO (VIII)" and is empty. Points (I) to (IV) are folded into "Earlier boards · 2".
   - The student is asked to reason from points they cannot see.
   - **Fix [lesson]:** in s05, change the line so it does not point at the board. For example: "Abhi jo chaar points likhe, wo practice ko texts se match karte dikhate the". The en line becomes "The four points we just wrote show practice matching the texts."
   - Or keep the heading of the "first" section until after the ask: put the `heading` change at `ans`, so (I) to (IV) stay on screen while the options are up.

3. **The board stays the same for about 18 seconds while Sir gives a full example. Scene s03, every size.**
   - **360** (`sheet0`, `11_0-2-s03.png` to `sheet1`, `13_0-2-s03.png`); **390** (`11` to `13`).
   - s03 has `board: []`. Sir tells the Manusmriti and Xuan Zang example, then "text aur alag witness, to yahan practice rule se match hui". Over three screens the board shows only the opening lines, and nothing new appears.
   - **Fix [lesson]:** write the one-line test at the start of s03 as a small `write`, so the board shows what Sir is saying. A plain line in blue script, for example "Test for each piece of evidence: did practice match the rule, or break it?" (not a mark line). Or mark the "exactly" and "no connection" underlines again on the question card while he explains.
   - Do not write the Manusmriti example there: it is point (IV), and it comes in s04b.

4. **Part headings run to two lines at 360 and slide under the "Earlier boards" pill (small).**
   - **360** (`sheet4`, `53_3-2-s10.png`): "RULE AGAINST PRACTICE: (IX) TO (XII) · A RULE QUESTIONED" wraps to two lines. The first line is hidden behind "Earlier boards · 3" and cut at the top.
   - The same two-line wrap is on these screens:
     - 360 `08` to `10` (s02, "· THE OPENING, 1 MARK")
     - 360 `22`, `23` (s04b, "· KINGS, PRIESTS AND CHANDALAS")
     - 360 `45` to `47` (s09, "· HOW FAR ONE EPIC GOES")
     - 390 `21_2-0-s05.png` (the s04b heading under the pill)
   - **Fix [lesson]:** shorten the section and scene titles so section · scene fits one line at 360 (about 38 characters). For example, the section "Rule vs practice: (IX)–(XII)" and the scenes s04b "Kings and chandalas", s09 "One epic" and s02 "The opening".

5. **Options wrap a single word onto a second line (nit). 360 and 390.**
   - s05 option C: "The second view is therefore fully / wrong," (360 `25` to `31`, 390 `24` to `26`).
   - s09 option C: "It is only a story, so it shows / nothing." (360 `47` to `52`).
   - The trailing commas on the s05 options ("…therefore correct,") look unfinished on a card.
   - **Fix [lesson]:**
     - s05 C: "The second view is fully wrong,", or drop the trailing commas from all three s05 options.
     - s09 C: "It is only a story; it shows nothing."

## Checked and not a problem

- Some screens catch a card in motion and are not faults:
  - 360 `14_0-2-ask.png` and `56_4-0-ask.png`: the card is sliding in, so its last option is below the edge.
  - 360 `19_0-2-ask.png` and `41_2-2-s07.png`: the praise card is sliding out.
  - 360 `53`: a ghost of Sir's caption as the card fades.
- End (360 `63`, `64`; 390 `48`; 1280 `43`): the recap "Both views tested: 8 marks / 1. Test the strong word… / 2. Each…" is still being written when the test stops. It sits in clear board above the end card and is not covered.

Screen verdict: FIX

1. s01: shorten the question card header to `"label": "Competency-based question", "sub": "8 marks"`. At present "8 MARKS" is cut off ("8 M" at 390) or hidden (360, 1280), and the tag overhangs the card border. [player] Make the `QHEAD` chip wrap, and record it in KNOWN-ISSUES.
2. s05: Sir's "Board par chaar points…" refers to points (I) to (IV), which have scrolled into "Earlier boards" when the ask comes. Reword the line to "abhi jo chaar points likhe…", or start the new part's heading at `ans`.
3. s03: the board shows nothing new for about 18 seconds of explanation. Add a one-line `write` of the test ("did practice match the rule, or break it?") as Sir says it.
4. Shorten the section and scene titles ("Rule vs practice: (IX)–(XII)", "Kings and chandalas", "One epic", "The opening") so the part headings fit one line at 360 and do not slide under the "Earlier boards" pill (360 `53_3-2-s10.png`).
5. Nit: remove the one-word option wraps. Change s05 C to "The second view is fully wrong," and s09 C to "It is only a story; it shows nothing." Drop the trailing commas on the s05 options.
