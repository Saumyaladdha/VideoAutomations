# Content review · c12-bio-inheritance-01 · round 1

Reviewer: content-reviewer (fresh agent; did not write this lesson). This is the first round: there is no `review.md` and no earlier round, so there are no earlier fixes to check.

Read: `pipeline/rules/review-checklist.md`, `lesson-rules.md`, `exam-first.md`, `subjects/biology/guide.md` (§1, §7), `question.json` (bank Q5, p012, checked against `data/sme-cbq/raw/biology.md` lines 405–420 and the page image), `lesson.json`, `script.md`, `analysis.md`, `plan.md`, `validate.json`, `compare.json`, the three `test/*/report.json` files, and the other two Biology lessons (`c12-bio-health-disease-01`, `c12-bio-molecular-basis-01`).

## 1. Re-solve (Python)

- Pedigree, checked against page 12: I-1 male and I-2 female, both unaffected. Their children: II-1 (unaffected male), II-2 (affected female) and II-3 (unaffected male). II-3 × II-4 (unaffected female) have III-1 (affected male) and III-2 (unaffected female). `fig_pedigree.svg` matches the page: same symbols, same numbering, same legend.
- (a) Recessive: II-2 = aa, and both her parents are unaffected. The same holds for III-1 with II-3 and II-4. ✓
- (b) Autosomal: in X-linked recessive inheritance, the affected daughter II-2 would have an affected father, but I-1 is unaffected. ✓
- (c) I-1 = Aa (an unaffected parent of an aa child). II-3 = II-4 = Aa (unaffected parents of III-1 = aa). ✓
- Punnett square AA, Aa, Aa, aa. P(affected) = 1/4 (25%) ✓. P(carrier | unaffected) = 2/3 ✓.
- Distractors, recomputed:
  - 1/3: AA among the 3 unaffected cells;
  - 1/2: Aa over all 4 cells;
  - 3/4: P(unaffected);
  - 1/2 in the tiles: the two Aa cells read as affected;
  - 3/4 in the tiles: unaffected.

  Each one is a real mistake, and each nudge names it without giving the answer. ✓
- Marks: 1 + 1 + 1 + ½ + ½ = 4. The bank gives [1], [1], [2], so the split inside (c) is ours, as the plan says. ✓
- Every board line and option matches the teachers' words. "So the parents must be carriers." is the teachers' last sentence of (a). The head "Not X-linked recessive" and the table are additions the guide allows.
- Main path is 701 words, about 305 s (limit 320 s for 4 marks). 4 asks, 11 copy blocks. ✓

## 2. Checklist

### Blocking: correctness (Biology)

| Item | | Note |
|---|---|---|
| Final answer correct, matches the teachers' answer | ✓ | 1/4 and 2/3; the three genotypes; Recessive, Autosomal |
| Every number and statement in the board and voice correct | ✗ | **end**, sentence 3, and remember point 3: "jo child pehle se unaffected paida ho chuka hai, uska carrier chance 2/3 hai" / "Born unaffected: carrier = {2/3}, not {1/2}" states a false general rule. The 2/3 holds only for an unaffected child of two carriers (Aa × Aa). Example: an unaffected child of AA × Aa is a carrier with chance 1/2. **end**, sentence 2, and remember point 2: "Affected daughter ke father unaffected hon, to … autosomal hai" / "Daughter affected, father not: autosomal" is true only for a recessive disorder. In X-linked dominant inheritance an affected daughter can have an unaffected father (fixes 1, 2) |
| Each wrong option a real mistake, nudge names it without the answer | ✓ | s04, s05, s07, s08: every option has its own two lines ending "phir socho / phir dekho" |
| Figures right and agree with the numbers | ✓ | pedigree identical to p012; genotype labels match the copy |
| Every part covered and on the copy | ✓ | (a), (b), (c) each have a heading, a part label and their mark |

### Blocking: the student's experience

| Item | | Note |
|---|---|---|
| No ask answer visible before it is asked | ✓ | g-I-1/g-I-2 at ok of s04; "carriers" line after ask 1; row 2 of the square after ask 3; g-II-1 and the 2/3 line after ask 4 |
| Sir explains before each ask; bridge between asks | ✓ | s04 builds on s03 (aa, A/a named); s05 gives the X rule first; s07 works row 1 aloud; s08 recalls the s01 "farak" |
| Student does the deciding steps | ✓ | 3 of 5 marked lines, the decision behind the genotype line, and the final answer are the student's |
| No Devanagari on screen | ✓ | |
| Readable at 390×844 and 360×640 | ✓ (content side) | reports: overflow 0, hidden 0. Layout details are for the screen reviewer. But see fix 4: at ask 4 the answer card hides the Punnett cells the student must count |
| Nothing jumps or vanishes | ✓ | reports: sizeChanges 0 |
| Reaches the end in all three runs | ✓ | 1280×720, 390×844 and 360×640-wrong all finished with 0 errors |
| No invented exam year or source | ✓ | "Competency-based question · teachers' bank" |

### Important: quality

| Item | | Note |
|---|---|---|
| Sir's words written as he says them | ✓ | s02, s03, s05 status lines are mid-sentence; copy lines are timed on their sentences |
| Hinglish sounds like a teacher | ✗ | a few Hindi words where a Hinglish teacher says the English word (fix 5) |
| Ask is last sentence; one-line prompt; short options | ✓ | but the s05 prompt drops "recessive" (fix 3) |
| Praise = word + reason; nudges end "phir socho" | ✓ | |
| Kinds vary; correct position varies; 3–7 asks | ✓ | mcq, mcq, tiles, mcq+bet; positions 2, 2, 1, 3 |
| Bridging after answers | ✓ | s05 "Part (b) me bhi…", s06 "Ab (c)…" (recall), s07 "Ab pehla chance…" (next step), s08 "Ab last chance, read karte waqt…" (recall) |
| Trap told in context, in red, once | ✓ | named in s01 (next child vs II-1); red status at ok of s08; recap at the end (ending `recap-trap`) |
| Copy shows the marking steps in order with marks | ✓ | teachers' order; marks on the lines |
| Length fits the marks | ✓ | about 305 s |

### Important: variety

| Item | | Note |
|---|---|---|
| compare.json warnings addressed or justified in plan.md | ✓ | The bet is in 2 of the 3 Biology lessons. Justified in the Writer's notes, and the molecular-basis plan §7 agrees. This is the planned interaction for the 2/3 trap. The next Biology lesson must not use a bet. |
| style and devices honest | ✓ | `next-step`, `what-if` (s05 is a real "suppose X-linked" test), `compute`, `confidence-bet` |
| Special interaction teaches | ✓ | students are confidently wrong at 1/2; the bet targets exactly that |
| Hook, opening, closing, real-life differ in chapter | ✓ | first Chapter 4 lesson. Hooks in the subject: `predict` / `common-mistake` / `trap`. Endings: `recap-trap` / `exam-tip` / `next-topic-link` |
| Explanation device chosen for this question | ✓ | pedigree pulses and person-by-person evidence, per the guide's Chapter 4 hook |

### Biology reviewer's list (guide §7)

1–3 n/a. 4 ✓ (gametes, ratio and phenotypes named in the table foot). 5 ✓ in the lesson body (people named; 2/3, not 1/2), but see fix 1 for the end. 6–9 n/a or ✓. 10 ✓. 11 ✓. 12 ✓. 13 n/a. 14 ✓ in the copy.

## 3. Fixes

1. **[Blocking] end, sentence 3, and `remember[2]`: the 2/3 is not a general rule.**
   - Voice: change to "Aur do carriers ka jo child pehle se unaffected paida ho chuka hai, uska carrier chance 2/3 hai, 1/2 nahi, yahin par marks kat-te hain."
   - dev: "और दो कैरियर्स का जो चाइल्ड पहले से अनअफ़ेक्टेड पैदा हो चुका है, …"
   - en: "And for a child of two carriers who is already born unaffected, the carrier chance is 2/3, not 1/2; …"
   - `remember[2]`: "Unaffected child of Aa × Aa: carrier {2/3}" (42 characters).
2. **[Blocking] end, sentence 2, and `remember[1]`: the autosomal rule holds only for a recessive disorder.**
   - Voice: "Recessive disorder me affected daughter ke father unaffected hon, to wo X-linked nahi, autosomal hai."
   - dev: "रिसेसिव डिसऑर्डर में अफ़ेक्टेड डॉटर के फ़ादर अनअफ़ेक्टेड हों, तो वो एक्स लिंक्ड नहीं, ऑटोसोमल है।"
   - `remember[1]`: "Daughter aa, father unaffected: autosomal" (41 characters).
3. **s05: say "recessive" in the X-linked test.** "If X-linked", unqualified, has no single answer: under X-linked dominant inheritance either parent could be the affected one.
   - Ask prompt: "If X-linked recessive, who must be affected?" (44 characters).
   - Sentence 2: "Test karte hain: maan lo ye recessive gene X chromosome par hota." (dev: "…मान लो ये रिसेसिव जीन, एक्स क्रोमोसोम पर होता।").
4. **s08: keep the four cells in view at ask 4.** At 390×844 and 360×640 the answer card covers the Punnett cells. Only the title and the gametes row show (`test/390x844/31_ask-s08.png`, `test/360x640-wrong/40_ask-s08.png`). The student is asked to count cells he cannot see.
   - Change the s08 status line (at 1.5) from "II-1: a child of I-1 and I-2, both Aa" to "I-1 × I-2 is Aa × Aa: AA, Aa, Aa, aa" (36 characters).
   - Move it to about 1.8, on "to square wahi hai".
   - It shows the four cells and gives no answer.
5. **Hinglish: use the English word a Hinglish teacher would use** (lesson-rules §1). Update dev to match.
   - s04 wrong "AA or Aa": "Aam taur par unaffected person…" → "Generally, unaffected person AA ya Aa ho sakta hai."
   - s04 ok, sentence 3: "…carriers kehlaate hain." → "…unhe carriers kehte hain."
   - s07 wrong "3/4": "Cells ko phir gino, phir dekho." → "Cells phir se count karo, phir dekho."
   - s08 wrong "{1/3}": "Cells to sahi chhaante." → "Cells to sahi choose kiye."
   - s08 wrong "{1/2}": "Tumne chaaron cells gine." → "Tumne chaaron cells count kiye."

Not fixes, for the record:
- The validate warning about three "=" on the (c) line stays: it is the teachers' line word for word.
- The s07 tiles ask has no idle hint. It is optional, and the square is on screen.

Content verdict: FIX
1. End, sentence 3, and remember point 3: limit 2/3 to an unaffected child of two carriers (Aa × Aa).
2. End, sentence 2, and remember point 2: say "recessive"; the autosomal rule is false for X-linked dominant.
3. s05: prompt "If X-linked recessive, who must be affected?" and "recessive gene" in sentence 2.
4. s08: status line "I-1 × I-2 is Aa × Aa: AA, Aa, Aa, aa", so the cells stay visible above the answer card on phones.
5. Hinglish swaps: Generally, kehte hain, count karo/kiye, choose kiye.
