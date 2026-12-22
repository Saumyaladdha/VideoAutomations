# Plan: c12-bio-health-disease-01

Biology, Class 12 · Chapter 7, Human Health and Disease · 2 marks · teachers' bank Q4 (page 22)

| | |
|---|---|
| Pattern · format | `standard-diagram` · `diagram` |
| Topic | `"topic": "Structure of an antibody molecule"` |
| Title (header) | `Antibody: name P, Q and R` (25 characters) |
| Source label | `Competency-based question · teachers' bank` (no year, none invented) |
| Style | `{"hook": "common-mistake", "opening": "given-first", "skeleton": "exam-copy", "exam": "copy-on-board", "ending": "exam-tip"}` |
| Asks | 2: `pick` (the special one) on line 1, plain `mcq` on line 4 |
| Sections · scenes | 3 · 5 |
| Main path | about 350 words of speech, about 150 s (limit for 2 marks: 80 to 165 s) |
| Figures | 2: `antibody` (the question's drawing, computed SVG) and `ncert74` (NCERT Figure 7.4 with our parts on top) |

The answer of record is the teachers' model answer, word for word (analysis part 3). Nothing in it is changed.

## 1. Marks table

| # | Line of the copy (mark step) | Marks | Who | How |
|---|---|---|---|---|
| 1 | `(a) P – Heavy chain; Q – Light chain.` | 1 | **student** | `pick` on the question's drawing: which one is a light chain |
| 2 | `(b) R – Antigen-binding site.` | ½ (sample) | Sir | told, with the trap shown on the pointer: R is a region, not a chain |
| 3 | `The molecule has two heavy and two light chains, so it is represented as H_2L_2.` | none of its own (counts towards line 4's ½) | Sir | counts the chains aloud on NCERT Figure 7.4 |
| 4 | `Antibodies are produced by B-lymphocytes.` | ½ (sample) | **student** | `mcq`: which cells produce antibodies. The last line of the copy |

- Marks on the copy: 1 + ½ + ½ = 2 = the question's marks. The bank's own split is 1 per part; the ½ + ½ inside (b) is our sample split (guide section 2 allows it; analysis note 2: a single "1" beside the R line would say that R alone earns the mark).
- The student's lines: 2 of the 3 marked lines, carrying 1½ of the 2 marks, and the final answer. Sir writes only the two lines between the two decisions.
- No `given` block: the `diagram` format has none and the teachers write none.
- The copy has 4 lines. `exam-first.md` suggests 6 to 8 for 2 marks; the teachers' answer has 4 and is not padded (guide, reviewer's list 14).

## 2. The copy, as it stands on the board at the end

| # | Block | Text | Pen | Mark | Written in |
|---|---|---|---|---|---|
| 1 | `write` | `(a) P – Heavy chain; Q – Light chain.` (37 characters) | green | `"1"` | s02, at the right answer |
| 2 | `write` | `(b) R – Antigen-binding site.` (29) | green | `"½"` | s03 |
| 3 | `write`, `wrap: true` | `The molecule has two heavy and two light chains, so it is represented as H_2L_2.` (78) | blue | none | s04 |
| 4 | `write`, `wrap: true` | `Antibodies are produced by B-lymphocytes.` (41, one over the plain limit, so `wrap`) | green | `"½"` | s05, at the right answer |

En dashes in "P – Heavy chain"; a hyphen in "Antigen-binding" and "B-lymphocytes"; `H_2L_2` with the underscore markup. No red line on the copy: the trap is shown on the figure (a red `status` line), not written into the answer. No summary line, no underlined keyword.

## 3. Question card

```
text:   The figure given below shows the structure of an [[ab|antibody molecule]].
parts:  (a) Identify the parts labelled [[pq|P and Q]]. [1]
        (b) Name the [[reg|region R]]. Write the [[sym|symbolic representation]] of this molecule and name the [[cells|cells that produce it]]. [1]
figure: antibody
```

The wording is the bank's, unchanged. Marks made in s01 (no `circle`): `underline` on `ab` (the given); `highlight` on `pq`, `reg`, `sym`, `cells` (the four things asked). The three highlights inside (b) are the point of the read: one mark, three asks.

Hook card (question screen): title `Class 12 · Human Health and Disease · 2 marks`; text `P and Q are chains, so most students name R as a chain too. That is where the mark goes.`

## 4. Scenes

Word budgets are for the Hinglish (`hi`) lines of the main path. The Hinglish below is the gist: the writer writes the final sentences.

| Section | Scene | Tell / ask | What Sir explains or demonstrates | What is written on the board | Ask kind + prompt | Options (✓ / the mistake each one catches) | Why this ask, here |
|---|---|---|---|---|---|---|---|
| (question screen) | intro | tell, 2 sentences, about 28 words | Reassures, then the hook: "P aur Q chains hain, isliye zyadatar bachche R ko bhi chain likh dete hain, aur wahin mark kat-ta hai." | the question with its drawing; the hook card | none | none | The trap is named before anything is solved (`exam-first.md`: no fake answer later) |
| 1 · The question | s01 Read the pointers | tell, 3 sentences, about 42 words | Reads the question on the drawing: an antibody molecule, a Y, three pointers P, Q, R. (a) wants P and Q. (b): "ek hi mark me teen cheezein hain: region R ka naam, molecule ka symbol, aur use banane wale cells." He does not say what any of them is | `question` (at 0); `fig` antibody (at 0.1, everything on it is there from the start); `mark` underline `ab` (0.3); `pulse` pP, pQ, pR (0.7); `mark` highlight `pq` (1.5); highlight `reg` (2.4), `sym` (2.6), `cells` (2.9) | none | none | Reading only. No ask: nothing is decided yet, and the second trap (three asks in one mark) is planted here |
| 2 · P, Q and R on the Y | s02 Which chain is which | **ask**, 3 sentences, about 42 words; right-answer line 3 sentences, about 34 words | "Pehle chains gino: antibody me chaar peptide chains hoti hain, do long aur do small" (the two long chains pulse, then the two short ones). "NCERT inhe do naam deti hai: heavy chain aur light chain." The two names are said as a pair and are not attached to any part. "P ka pointer ek chain par rukta hai, Q ka doosri par. To batao, is Y me light chain kaun si hai?" | `fig` antibody (carried from section 1); `pulse` heavyL heavyR (0.6); `pulse` lightL lightR (0.8); `status` blue `4 peptide chains: 2 long, 2 small` (0.9); `pulse` pP (2.1), pQ (2.3). At the right answer: `show` nL (ok:2.3); `show` nH (ok:2.7); `write` line 1, green, mark "1" (ok:2.8) | `pick` · device `where-on-figure` · prompt `Which one is a light chain?` | `light` ✓ (either short grey chain) · `heavy`: P and Q swapped, "heavy" not read as "the longer one" (mistake 1) · `site`: a place named instead of a chain, the tip of an arm (mistake 2) | Line 1 is the whole mark of (a) and rests on one decision that the drawing itself answers: which chain is the small one. The answer is a place on the figure, so the student answers on the figure. One tap settles both letters, because the two pointers end on the two different chains |
| 2 | s03 R is a region | tell, 3 sentences, about 48 words | Bridge (caution): "Ab part (b), yahin par marks kat-te hain: P aur Q chains nikle, to bachche R ko bhi chain likh dete hain." Then the pointer: "R ka pointer kisi chain ko nahi chhoota; left arm ke sire par, dono chains ke tips ke beech rukta hai, isiliye question ne 'region' kaha." Then the name: "Isi tip par antigen bind hota hai, to R hai antigen-binding site." | `pulse` pR (1.2); `status` red `Pointer R touches no chain` (1.5); `show` nS (2.4); `write` line 2, green, mark "½" (2.6) | none | none | Sir's line. The hook's mistake bites here and is shown on the pointer, not asked: with two asks allowed, the ask goes to the 1-mark line and to the final line. The name is recall once the pointer is read |
| 3 · The symbol and the cells | s04 Count the chains | tell, 3 sentences, about 44 words | Bridge (bank and point ahead): "R ho gaya, par part (b) abhi poora nahi hua: symbol baaki hai." Then the same Y in the book: "Ye wahi Y tumhari NCERT ki Figure 7.4 me hai: arms ke tips par antigen-binding site, do heavy chains, do light chains" (each is outlined and labelled as he says it; he counts one, two). "Heavy ka H, light ka L, dono do-do: isliye H two L two." | `fig` ncert74 (0.7; the printed labels are covered from its first frame); `show` tS (1.4); `show` h1 (1.55), h2 (1.65), tH (1.7); `show` l1 (1.8), l2 (1.9), tL (1.95); `write` line 3, wrap, blue (2.5) | none | none | Sir's line: routine once the chains are named. Counting on the book's figure ties the bare drawing of the question to the picture the student has revised from |
| 3 | s05 Who makes it | **ask**, 3 sentences, about 28 words; right-answer line 3 sentences, about 28 words | Bridge (next step): "Ab part (b) ki last cheez: is molecule ko banane wale cells." What they do, in NCERT's words: "Pathogen aane par ye cells antibodies ki poori army blood me bhej dete hain." Then the question | nothing new before the ask (the figure stays). At the right answer: `write` line 4, wrap, green, mark "½" (ok:1.3) | `mcq` · device `next-step` · prompt `Which cells produce antibodies?` | `T-lymphocytes`: they help B-cells but do not secrete antibodies (mistake 7, the chapter's standing trap) · `Macrophages`: they phagocytose and destroy microbes · `B-lymphocytes` ✓ (third) · `Mast cells`: they release histamine and serotonin in allergy | The last line of the copy is always the student's, and B against T is where this chapter loses marks (the bank's own Q3 on the same page is built on it). Plain `mcq`, no bet: the bet is left to the subject's other lessons |
| (end) | end | tell, 3 sentences, about 40 words | "Poora answer sirf chaar lines ka hai." The exam tip: "letter, dash, naam likho, aur part (b) ki teeno cheezein alag-alag likho; ek bhi chhooti to mark adhoora." Then the three points, in the order of `remember` | end title `Antibody: three names, one symbol`; `end.card` `(b) asks three things: write all three` with `card_at` 1.5; `remember_at` [2.1, 2.5, 2.8] | none | none | Ending `exam-tip`: how to present it |

Scene order of kinds: tell · **pick** · tell · tell · **mcq**. The two asks are of different kinds.

### The two asks in full

**s02 · `pick`, `where-on-figure`, on figure `antibody`** (targets `light`, `heavy`, `site`)

| Option | Sir's line (gist) |
|---|---|
| `light` ✓ | "Sahi pehchana!" + NCERT's words: "two small called light chains, two longer called heavy chains." + "Q ka pointer isi small chain par hai, to Q light chain; P ka pointer long chain ki stem par hai, to P heavy chain." The labels appear on the drawing and line 1 is written as he says the second half |
| `heavy` | "Ye chain stem se arm ke sire tak jaati hai, Y ki sabse long chain yahi hai. Naam par dhyan do, phir socho." (names the mistake, does not give the answer) |
| `site` | "Ye arm ka sira hai, yahan chains khatam hoti hain; ye khud chain nahi hai. Poori chain dhoondho, phir dekho." |
| hint | "Dono tarah ki chains ki length compare karo." |

**s05 · `mcq`, `next-step`** (four short options, side by side; the right one is third)

| Option | Sir's line (gist) |
|---|---|
| `T-lymphocytes` | "T-cells is kaam me help zaroor karte hain, par antibodies khud secrete nahi karte. Secrete kaun karta hai, phir socho." |
| `Macrophages` | "Macrophages microbes ko phagocytose karke destroy karte hain, protein ki army nahi banate. Phir socho." |
| `B-lymphocytes` ✓ | "Shabaash!" + "B-lymphocytes hi antibodies produce karte hain; T-cells khud secrete nahi karte, bas B-cells ki help karte hain." + "Part (b) ki teeno cheezein copy par aa gayin: poore do marks." Line 4 is written during the second sentence |
| `Mast cells` | "Mast cells allergy me histamine aur serotonin release karte hain, antibodies nahi. Phir socho." |
| hint | "Ye lymphocytes ka kaam hai; lymphocytes do tarah ke hote hain." |

Every nudge line is from NCERT Chapter 7 (checked: the B-lymphocytes paragraph; "macrophages in tissues can phagocytose and destroy microbes"; "release of chemicals like histamine and serotonin from the mast cells"). Two different praise openers; neither is among the most used in the ledger.

## 5. Figures

Two figures. No table.

### Figure `antibody`: the question's own drawing (computed SVG, Python script in the lesson folder)

- Redrawn exactly from `data/sme-cbq/pages/biology/p022.png`. `viewBox="0 0 400 240"` = page pixels minus (250, 630); the Y is centred on x = 204. Black and grey only, as the bank prints it.
- Parts that are on from the first frame (`data-on`), each its own `data-p`:

| Part | Geometry (viewBox units) | Drawn as |
|---|---|---|
| `heavyL` | (128, 41) → (195.5, 132) → (195.5, 230) | one polyline, about 6 wide, #222, round ends |
| `heavyR` | (280, 41) → (212.5, 132) → (212.5, 230) | mirror image about x = 204 |
| `lightL` | (109, 55) → (171, 115) | straight line, grey #6e6e6e, a little thinner, outside the left arm |
| `lightR` | (299, 55) → (237, 115) | mirror image |
| `tickL`, `tickR` | (165, 119)–(177, 112) and (233, 112)–(244, 119) | short thin bar at the lower end of each grey chain |
| `bars` | y = 142 and y = 151, x from 198 to 210 | two thin cross-bars joining the stems |
| `pP` + letter P | line (268, 195) → (217, 191); letter at (278, 194) | ends on the stem of the right long chain |
| `pQ` + letter Q | line (321, 93) → (284, 77); letter at (332, 98) | ends on the right grey chain |
| `pR` + letter R | line (83, 22) → (116, 44); letter at (73, 14) | ends in the open gap at the tip of the left arm, touching neither chain |

- Tap targets (`data-pick`), transparent: `heavy` (both long chains), `light` (both short chains), `site` (the tip of each arm). The two chains of an arm are only about 24 units apart (about 20 px on a small phone), so the targets must share the arm fairly: split each arm along the midline between the long and the short chain; the `light` target runs from that midline about 30 units outwards, the `heavy` target from the midline inwards and all around the stems. The `site` target is a circle of radius about 20 placed just beyond the two tips (covering the gap where pointer R ends), so that a tap on the body of a chain is never read as `site`. Both chains of a kind give the same value.
- Hidden parts, shown after the answers: `nL` (outline `hi` on both short chains + the label "Light chain" near Q), `nH` (outline on both long chains + "Heavy chain" near P), `nS` (a `hi` ring at the left tip + "Antigen-binding site", with the hyphen, near R). Labels at least 15 units, inside the viewBox with a margin of 8, on no line of the drawing. Suggested places: "Heavy chain" to the right of the letter P; "Light chain" under the letter Q, ending at x = 392; "Antigen-binding site" along the top, to the right of the letter R (x about 92 to 250, baseline about y = 16).
- Nothing else is added: no colours, no "s–s", no N or C, no names before their line is won.

### Figure `ncert74`: NCERT Class 12 Biology, Figure 7.4 "Structure of an antibody molecule"

- `python3 pipeline/tools/ncert.py svg BIO12L 7 7.4 --max 640` gives `<svg viewBox="0 0 640 500">` with the picture as part `art`. Checked today: the tool returns it.
- Crop with the viewBox so that the height is under 0.6 of the width: `viewBox="0 38 640 380"`. This drops the two letters C and the last part of the stems; N and the "s–s" marks stay as printed and are never mentioned.
- On from the first frame (`data-on`): four white plates over the printed labels, each sized to hold the large label that will be written on it (the background is grey, so a plate must read as a label card): `m1` over "Antigen binding site" left (31, 55, 220, 73), `m2` over the right one (390, 51, 579, 69), `m3` over "Light chain" (69, 240, 132, 277), `m4` over "Heavy chain" (96, 369, 214, 387). The plates must not hide NCERT's pointer lines.
- NCERT's own picture has a pointer with no label (a vertical line at x = 400.5 from y = 283 to y = 365, below the right light chain). Do not leave it pointing at nothing: write a second "Light chain" label at its lower end (part of `tL`), or, if that crowds the stem, cover the line with a patch of the background grey.
- Hidden parts, shown in s04 in this order: `tS` (both "Antigen-binding site" labels, hyphenated like the copy), `h1`, `h2` (an outline on the left and on the right heavy chain, so Sir can count one, two), `tH` ("Heavy chain"), `l1`, `l2` (outlines on the two light chains), `tL` ("Light chain"). Large labels at least 24 units.
- No P, Q, R on this picture (the sides differ from the question's drawing). No tap targets. The four colours are not explained.
- **Fallback if the picture is crowded at 360×640:** section 3 pins `antibody` again, Sir counts the chains there (`pulse` heavyL, heavyR, lightL, lightR), and `ncert74` moves to `end.figure` with every label on. The copy, the asks and the length do not change.

## 6. Explain-before-ask

- **s02 (pick).** Before the ask Sir has read the three pointers (s01), counted the four peptide chains on the drawing as two long and two small while they pulse, and said that NCERT calls them heavy chains and light chains. What he has not done is say which name goes with which size, show a label, or touch P or Q: that matching is the student's decision. NCERT's sentence ("two small called light chains and two longer called heavy chains") comes in the right-answer line, as the reason.
- **s05 (mcq).** Before the ask Sir has said what the cells do (they send an army of antibodies into the blood when a pathogen comes) and that this is the last of the three things (b) wants. He has not named any cell. "B-lymphocytes" is nowhere on the board, on either figure or in a word card before the ask.
- **Not asked, on purpose:** R (its name is recall once the pointer is read; Sir shows where the pointer stops) and H_2L_2 (after line 1 the count is already on the board in the status line, so asking it would only check reading).
- **Word cards** (`words`): antibody, antigen, peptide chain, symbolic representation. No card for heavy chain, light chain, antigen-binding site or B-lymphocytes: a card would show an answer before its ask.

## 7. Variety

| Choice | This lesson | Why |
|---|---|---|
| Hook | `common-mistake` | Assigned. It fits: after two chains the usual slip is to name R as a third chain (analysis part 5, mistake 3). Used once in 5 lessons, in another subject's chapter |
| Opening | `given-first` | Fixed for exam-first lessons. Here it is the read of the drawing; a diagram answer has no Given block |
| Skeleton | `exam-copy` | Fixed |
| Exam form | `copy-on-board` | Fixed |
| Ending | `exam-tip` | Assigned. It fits: the mark of (b) is lost by leaving out one of its three asks, which is a matter of presentation. Used once in 5 lessons |
| s02 | `pick` · `where-on-figure` | The special interaction (assigned first choice). The answer to (a) is a place on the drawing, and `question.json` picked this question because the student has to tap parts of a figure. `catch` was the second choice ("region" in the question) and is not needed: the word is highlighted in the read and shown on the pointer |
| s05 | `mcq` · `next-step` | Plain mcq, a staple device: the student supplies the last line of the copy |

- **Kinds and positions:** tell, pick, tell, tell, mcq. One special interaction, 2 asks, no slider (nothing here moves or changes continuously), no bet.
- **Budgets:** with this lesson `pick` is in 3 of 6 lessons and `where-on-figure` in 3 of 6: both exactly at their limit (1 in 2), not over. Reason for accepting it: fit beats variety here, since the question is a labelled diagram. The next Biology lessons should not use `pick`.
- **Against the other lessons:** Chapter 7 has no other lesson. The subject's two other lessons (`c12-bio-inheritance-01`, `c12-bio-molecular-basis-01`) are being planned at the same moment and have no `plan.md` yet; they were given tiles, two, order and bet as first choices, so this lesson uses none of those: no `two`, no `order`, no bet, and `tiles` is not needed. In the library, `c12-prism-min-deviation-01` shares the hook and `c12-tir-bulb-tank-01` shares the ending and a `pick`; both are Physics, Ray Optics, and neither is one of the last two lessons made (those use estimate, sort and two).
- **Check:** `python3 pipeline/steps/step05_validate/compare.py` after the writer's first draft.

## 8. Length

| Piece | Words (hi) | Seconds at 2.3 words per second |
|---|---|---|
| intro | 28 | 12 |
| s01 | 42 | 18 |
| s02 + right-answer line | 42 + 34 | 33 |
| s03 | 48 | 21 |
| s04 | 44 | 19 |
| s05 + right-answer line | 28 + 28 | 24 |
| end | 40 | 17 |
| **Main path** | **about 334 to 350** | **about 145 to 152 s** |

Inside the 80 to 165 s for 2 marks; `validate.py` fails the lesson above 185 s (425 words). A first full draft of these lines came to 413 words (180 s), so the budgets above are real cuts: the writer keeps each scene to its budget and does not add a sentence. Longest stretch without the student doing something: s03 + s04, about 40 s, with seven things appearing on the board in it.

## 9. Notes for the writer

- Names before their line: "heavy chain" and "light chain" are spoken once, as a pair, in s02 before the ask (the ask needs them); they are on no figure and on no board line until the pick is answered. "Antigen-binding site" is first said and shown in s03. "B-lymphocytes" first appears in s05's right-answer line.
- Terms that are not in NCERT's chapter must not be on screen or in Sir's speech: variable region, constant region, paratope, epitope, plasma cell, disulphide bond, hinge, immunoglobulin. Do not bring in IgA, IgM, IgE, IgG, humoral or cell-mediated response, or the colours of Figure 7.4: none is asked.
- One spelling on the board: "Antigen-binding site", with the hyphen, on the copy and on both figures (NCERT prints its own label without the hyphen; that printed label is covered).
- Sir says "H two L two"; the board shows `H_2L_2`.
- `status` lines sit under the figure and are not lines of the copy. The red one in s03 is the only red in the lesson.
- `remember` (in the order Sir says them): `Longer chain: heavy · small chain: light` · `Tip of the arm: antigen-binding site` · `H_2L_2, produced by B-lymphocytes`.
- The ½ + ½ inside (b) is a sample split: say so where the lesson shows it.
- Sir does not say "tap karo"; he asks "is Y me light chain kaun si hai?".

## Needs

Found by the writer while testing; the lesson uses the nearest correct workaround.

1. **The question screen shows every part of `question.figure`.** The player's paper view (`runtime.js` `paperHTML`) puts the raw SVG on screen without hiding parts that lack `data-on`, so the hidden names "Heavy chain", "Light chain" and "Antigen-binding site" were visible before the lesson began. Workaround: `make_lesson.py` adds a second figure, `antibody_q`, that is `antibody` with the parts `nL`, `nH`, `nS` and the tap areas removed; the question card uses it. Player fix: hide `[data-p]:not([data-on])` in the paper view.
2. **A plain `mcq` with four short options is cut off.** The card height counts text lines, not options: with a 31-character prompt the fourth option ("Mast cells") was below the card at 390×844, and with three short options side by side the buttons overflowed at 360×640 ("Macrophages" cut). Workaround: the prompt is "Which cells produce antibodies in our blood?" (44 characters), which opens the taller card; all four options fit at every size.
3. **The source chip pushes the marks chip off the card.** With the label "Competency-based question · teachers' bank" the "2 marks" chip on the question card is cut at the right edge on phones ("2 M"). Not changed: the label is the one `question.json` gives.
3. **A `status` line in a section with no figure shows nothing.** Found in round 1, when s05 moved to its own section "The cells" (no figure) so that the MCQ card no longer covers its answer line at 360×640: the two status lines "(b): R ✓ symbol ✓ cells ?/✓" were not drawn and the board was empty while Sir spoke. Workaround: a `note` "Part (b): three things" (Region R ✓, Symbol H_2L_2 ✓, Cells that make it: ?) at 0.3 of s05. Player fix: draw the status line under the section heading when the section has no figure.

## Reshaped for rules version 2 (21 December 2026)

After the teachers' review (`pipeline/rules/teacher-review.md`; Biology: "a bit lengthy, lacks engagement, can be concise"; "Q2: on a wrong guess for the number of chains in an antibody it says correct"), the outsider test added the same day (R7: a person who has not studied the chapter must not be able to answer an ask from the screen) and the ask review (`review/ask-review-1.md`, verdict FIX, fixes 1, 2, 4 and 5 applied). The sections above describe the first version; this section says what the lesson is now. `lesson.json` is written by `make_lesson.py`.

| | Before | Now | Budget (2 marks) |
|---|---|---|---|
| Voice, main path | 159 s recorded (141 s by its words) | 69 s by its words | 120 s |
| Asks | 4: estimate, pick, lightning, mcq | 2: pick, examine | 2 |
| First ask | 30 s | 17 s | 20 s |
| Longest talk | 42 s | 29 s | 45 s |

**The lesson now:** one sentence on what the two parts ask → ask 1, before any name is on the board: an antigen binds to this antibody, tap where it binds (P, Q or R) → the label "Antigen-binding site" at the tip → (a) Sir writes P and Q in NCERT's words (two small chains: light; two longer chains: heavy), with the mark → (b) ask 2: the student is the examiner of a part (b) of three lines (the figure is drawn small here so that all three lines stay above the card at 360×640) → Sir writes the correct (b) in three points with their marks → end: the one trap.

**The two asks and the chapter knowledge each needs (the outsider test)**

| Ask | What the student does | What it needs from the chapter | What is not on the screen before it |
|---|---|---|---|
| 1 `pick` | taps P, Q or R: where the antigen binds | the antigen binds at the tip of the arm of the Y, the antigen-binding site (NCERT Figure 7.4) | no name is on the figure: only the Y and the three pointers |
| 2 `examine` | marks three lines ✓ or ✗: "R – Antigen-binding site" (right), "Symbol: HL" (wrong), "Produced by T-lymphocytes" (wrong) | NCERT: four peptide chains, two light and two heavy, "hence represented as H_2L_2"; B-lymphocytes produce antibodies, "T-cells themselves do not secrete antibodies but help B cells to produce them" | the symbol and the cells are not written or said before the ask |

Two earlier rules-2 versions failed this test. First: Sir read out "small chains are light chains" and asked for the light chain, then the student counted chains for H_2L_2. Second: after "heavy chains and light chains" anyone taps the short chain, and with the chain names on the board "Antigen-binding site" was the only option that was a region. The ask review replaced both.

**What was cut, and why**
- The guess "How many chains make one Y?" (`estimate`): this is the ask the teacher reported. A number of chains is a plain fact and cannot be reasoned out by guessing (R7), and no far-off guess can now be called correct (R1).
- The opening story (Riya's cold and the "army" of antibodies, 19 s before the question) and its picture `army`: cartoon framing for a student of 17 (R8, R12). The figure files stay in the folder but are not used.
- The true-or-false round on R (`lightning`) and the `mcq` on the cells: the cells are now judged by the student in the examine (R7).
- NCERT's Figure 7.4 as a second figure (`ncert74`): the question's own Y now carries every name; one figure keeps the screen clean (R12).
- Praise and nudges: one short line each, ending "phir socho" (R8).
- The end: 2 sentences, about 9 s (R8). The end board draws the model answer (`"end": {"answer": true}`, R10).

**What stayed:** the question, its Y-shaped figure exactly as the paper draws it, and the teachers' model answer word for word. Marks: (a) 1; (b) 1, written as three points: R ½, the symbol and the cells together ½ (the symbol line has no chip of its own and stays in the end model answer; the final check asked for no quarter marks) (the teachers give 1 mark for the whole of (b); the split is our sample, chosen so that each of the three points carries a mark and all three show on the end board).

**Taps (R4):** the three tap spots sit where the pointers P, Q and R end on the drawing; the player rings each and gives it a 48 px tap area. They were on the letters at first, and the ring's centre dot hid the letter, so a student could not see which ring was P, Q or R; now each letter stays readable beside its ring. The prompt says exactly what to do: "An antigen binds to this antibody. Tap where it binds: P, Q or R."

**Hook:** "Part (b) asks three things for one mark. Most students write only one of them." (true to the analysis: the usual loss in (b) is a missing item; the examine tests the two items that go missing).

**Variety:** hook `common-mistake`, opening `read-and-mark`, ending `recap-trap`; devices `where-on-figure` (pick) and `be-the-examiner` (examine).
