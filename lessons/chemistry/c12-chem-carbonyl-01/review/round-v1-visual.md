# Visual review v1: c12-chem-carbonyl-01

Reviewer: fresh (did not write the lesson). Rule: `pipeline/rules/visual-first.md`, with `figure-guide.md`, `schema.md` and `subjects/chemistry/guide.md`.

## What I checked

- **Files read:** lesson.json (every scene, board item, ask and praise), question.json, review.md (with the "Visual rework" notes), fig_clues.py, validate.json, compare.json, the three test reports.
- **validate.py:** PASS, 0 errors, 1 warning (the known `C_6H_3(NO_2)_2` false positive).
  - The 5.9 min it prints counts every clip, wrong branches included.
  - Main path (intro + scenes + right-answer praise + end) is 239 s. The limit for 3 marks is 165 to 255 s, so it is within.
- **Asks:** 5 (lightning, two, mcq, pick, tiles), the most a 3-mark lesson allows. No kind repeats in a row.
- **Gaps between the student's actions** (main-path speech seconds, after the intro):

  | Stretch | Seconds |
  |---|---|
  | intro → lightning | ~16 |
  | lightning → two | ~41 |
  | two → mcq | ~38 |
  | mcq → pick | ~26 |
  | pick → tiles | ~54 |
  | tiles → end | ~54 |

  Section 1 (about 120 s) has four asks. The last 118 s have one. Reactions 1 and 3 (s05, s07) are told, with no action.
- **compare.py:** 2 variety warnings, both caused by the s04 pick: pick is in 2 of 3 Chemistry lessons, and the device "where-on-figure" is in 2 of 3.
- **Opening:**
  - Sir no longer reads the question; he tells it in two short sentences ("Lab me ek bottle par sirf A likha hai…"). Good.
  - The first 10 s after the intro are only the question card with underlines (390 shots 00–02). The lightning cards appear at about 16 s.
  - The opening is a different kind from the other two Chemistry lessons (d-block: a lab picture with a colour change; solutions: three vessels on a bench, then examine). Good.
- **Something to see for each main idea:**
  - The four-tube picture is drawn part by part: tube, question, result. Good.
  - b1 shows acetophenone → C_6H_5COCI_3 with "3 H → 3 I". It is chemically right, and iodoform itself is not drawn.
  - r1, r2 and r3 are drawn as Sir names each part.
  - Weak spot: in s07, "KMnO_4 breaks the bond between C=O and CH_3" has nothing on the figure to show the bond breaking.
- **Correctness:**
  - The copy is word for word the teachers' model answer (A, B, C lines; "Reactions :"; three equations), with 6 × ½ = 3 marks.
  - The iodoform equation balances (Na 4 = 1 + 3, I 6 = 3 + 3).
  - The hydrazone and oxidation steps in Sir's words are right.
  - DNP orange, iodoform yellow, and no Tollens' mirror are right.
  - One colour problem in fig_clues, the KMnO_4 tube: see fix 5.
- **Giveaways:**
  - No picture shows an answer before its ask.
  - s02 tells "Tollens' asks about –CHO, no mirror" right before the Riya/Aman ask. s03 writes "all 3 H → I, then it leaves" right before the B ask.
  - These are "teach, then ask" and acceptable. The CH_3I and salt distractors still test the count.
- **Screens:**
  - Freshness: index.html is 18:19; the test folders are 18:21–18:26, so the sheets are fresh.
  - All three runs finished: 0 errors, 0 overflow, 0 hidden, 0 size changes.
  - 390x844: clean. The tube labels are about 11 CSS px: small but readable.
  - 1280x720: the phone column is clean.
  - 360x640-wrong: one real problem, at s03 (fix 4).
- **Hinglish:** natural and short. Sir never says "the question says…".
- **Repeats:** no repeated prop in a row.

## Fixes

1. **s01 / s01a: the first action takes about 16 s after the intro; the rule says 10 s.**
   - Cut s01 to one sentence: "Lab me ek bottle par sirf A likha hai, formula C_8H_8O, aur uspar chaar tests hue." Keep the underline marks, re-timed to this sentence.
   - Cut s01a's say to one sentence: "Pehle quick round: card ke ye claims sach hain ya galat?"
   - This puts the lightning cards on screen within about 10 s.

2. **s04 → s05: spread the asks; the reactions half is told, with no action.**
   - Remove the s04 `pick`. It was added in the rework; the C mark was never an ask. Removing it also clears both compare.py variety warnings (pick, where-on-figure).
   - Keep s04 as a short told scene. Pulse t4 and q4, then pulse r3 as Sir says "iodoform tube me bhi wahi CH_3 wala carbon gaya tha". Write `C = C_6H_5–COOH (Benzoic acid)` [½] when he says "benzoic acid".
   - In s05, replace say[0]–say[1] with a quick `order` ask (3 cards, about 8 s): "C=O meets the –NH_2 end" → "H_2O leaves" → "C=N–NH forms".
     - The ok_say is one line, and the C=N pulse on m2 stays.
     - Device: a step order (not where-on-figure).
   - The ask pattern becomes lightning, two, mcq, order, tiles: still 5, no kind twice in a row.

3. **s07: 23 s of talk with nothing to do and only the structures appearing, then a 54 s tail with no action.**
   - Give "KMnO_4, C=O aur CH_3 ke beech ka bond tod deta hai" something to see: add an r3 part (e.g. `cut`: a short crimson break mark across the C(=O)–CH_3 bond of m1, with `glow`). Show it at that sentence and hide the glow when m2 appears.
   - Delete say[3] "Bas, isi line par last half mark milta hai." (s07 becomes about 19 s).

4. **s03 at 360x640: the B picture is hidden while the student answers.**
   - In the 360 shots 20–23 (`ask-s03`), the b1 drawing (acetophenone → C_6H_5COCI_3) is fully under the pinned four-tube figure. Only "Acetophenone · 3 H → 3 I" peeks out above the ask card, so the visual anchor for the B ask is gone on a small phone.
   - Make b1 short: crop its viewBox height to 120 or less. Drop the "Acetophenone" name under the ring (the A line just above already names it) and keep "3 H → 3 I" beside the arrow.
   - Then re-run the 360 test and confirm that both structures of b1 are visible above the ask card in `ask-s03`.

5. **fig_clues, tube 4 (KMnO_4): the colour misleads.**
   - The tube is drawn full purple, with "acid C" written in the purple liquid. A student reads it as "C is a purple liquid".
   - Benzoic acid is colourless, and permanganate is used up in a drastic oxidation (its purple fades).
   - Draw tube 4 with a pale, almost colourless liquid holding "C". Keep "KMnO_4" in pink as the reagent label. (A small purple band at the top, as reagent being added, is fine.)
   - No other tube changes.

Visual verdict: FIX
