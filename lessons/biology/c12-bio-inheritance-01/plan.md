# Plan · c12-bio-inheritance-01

Biology, Class 12 · Chapter 4, Principles of Inheritance and Variation · teachers' bank Q5 (page 12) · case-based, 4 marks (1 + 1 + 2)
Pattern `graph-or-data-interpretation` · format `case` · topic "Pedigree analysis" · title "Reading a thalassemia pedigree" (30 characters)
Source: `{"label": "Competency-based question"}` (no year, no board paper).

**In one line:** the whole answer is read off eight people. (a) and (b) are told by the stem, so their marks are for naming the people who prove them; (c) reads one Punnett square twice, over 4 cells for the unborn child (1/4) and over 3 cells for II-1, who is already drawn as unaffected (2/3, the trap).

## 1. Marks table

| # | Mark step (a line of the copy) | Marks | Who |
|---|---|---|---|
| 1 | (a) "Recessive" + II-2 with unaffected parents I-1 and I-2 (similarly III-1) | 1 | Sir. The stem prints the verdict; he shows the people on the pedigree. The student then finishes (a): ask 1 gives its last line, "So the parents must be carriers." |
| 2 | (b) "Autosomal" + affected daughter II-2 has an unaffected father I-1 | 1 | **Student** (ask 2, tap on the pedigree) |
| 3 | (c) I-1 = Aa; II-3 = Aa; II-4 = Aa | 1 | The decision is the **student's**, made in ask 1 (unaffected parents of an aa child are Aa; I-1 is his own answer). Sir writes the line and carries the same reasoning to II-3 and II-4. |
| 4 | (c) probability of an affected child = 1/4 (25%) | ½ | **Student** (ask 3, tiles) |
| 5 | (c) probability that II-1 is a carrier = 2/3 | ½ | **Student** (ask 4, mcq with the bet): the final answer |

Total 4. The split 1 + ½ + ½ inside (c) is our sample split (the bank marks (c) as [2]). Three of the five marked lines are answered by the student on the line itself (2, 4, 5), the decision behind line 3 is his too, and the final answer is his.

Why (a) has no ask on its verdict: the stem says "autosome-linked recessive", so asking "dominant or recessive?" would only check reading. Why the genotype ask sits in (a) and not on line 3: the teachers' answer to (a) ends "So the parents must be carriers." Once that sentence is on the board, "II-3 = ?" in (c) is already answered. So the student makes that decision just before the sentence is written, and (c) line 3 is then routine and Sir writes it.

## 2. The copy (the board, in the teachers' order and words)

```
point  n "(a)" head "Recessive"                                          mark "1"
       text "II-2 is affected although both her parents (I-1 and I-2) are unaffected; similarly III-1 is affected though both parents (II-3 and II-4) are unaffected."
write  "So the parents must be carriers."                                blue          ← after ask 1

point  n "(b)" head "Autosomal"                                          mark "1"      ← after ask 2
       text "The affected daughter II-2 has an unaffected father (I-1)."
point  head "Not X-linked recessive"
       text "In X-linked recessive inheritance, an affected daughter must receive the defective X from her father, who would then also be affected."

write  "(c) I-1 = Aa; II-3 = Aa; II-4 = Aa"                              green, mark "1"
write  "(both are unaffected but have an affected son, III-1 = aa)"      wrap
table  id "px"  title "II-3 (Aa) × II-4 (Aa)"  cols ["Gametes", "A", "a"]  hold
       rows [["A", "AA", "Aa"], ["a", "Aa", "aa"]]
       foot "AA, Aa: unaffected · aa: affected"
write  "Aa × Aa → 1 AA : 2 Aa : 1 aa"                                    blue
write  "So the probability of an affected child = {1/4} (25%)"           wrap, green, mark "½"   ← after ask 3
write  "II-1 is unaffected, so he is AA or Aa from an Aa × Aa cross"     wrap                    ← after ask 4
write  "Probability of being a carrier = {2/3}"                          green, mark "½"         ← after ask 4
```

11 blocks (8 to 12 for 4 marks). No Given block (guide, section 2: the teachers write none). Differences from the layout in `analysis.md`:
- The (a) point holds the evidence sentence (152 characters) and "So the parents must be carriers." is its own `write` line, exactly as `question.json` splits the model answer. The split lets the ask come between them. No word of the teachers' answer changes.
- The head "Not X-linked recessive", the Punnett `table` and its foot are ours (guide, section 3 and reviewer's list item 4: a cross needs its gametes and the phenotypes named). The teachers' ratio line follows the table unchanged.

Every length was checked in Python (heads ≤ 48, point text ≤ 200, marked `write` ≤ 40, wrapped `write` ≤ 110, table cells ≤ 28, status lines, prompts and remember points ≤ 44): all pass. 1/4, 2/3 and the wrong options 1/2, 1/3, 3/4 were recomputed from the four cells AA, Aa, Aa, aa.

## 3. The question card

`question.figure` = `pedigree` (the question screen shows the pedigree as printed, no genotype labels). The card's text and parts are the bank's words, with these pieces:

| Key | Piece | Sir's mark | When (scene s01) |
|---|---|---|---|
| `ar` | "autosome-linked recessive" (stem) | underline: both verdicts are given | sentence 1 |
| `ev` | "one evidence from the pedigree" (a) | highlight: this is what earns the mark | sentence 2 |
| `just` | "Justify using the pedigree" (b) | highlight | sentence 2 |
| `next` | "next child" (c) | underline | sentence 4 |
| `car` | "II-1 is a carrier" (c) | underline | sentence 4 |

No circle. The trap is named here and only named: one chance is about a child not yet born, the other about II-1 who is already drawn in the pedigree. It is confirmed in the last line of the copy.

## 4. Scenes

Five sections, eight scenes, four asks. Tell/ask pattern: `T T T A:mcq A:pick T A:tiles A:mcq`.

| Section | Scene | Tell / ask | What Sir explains or shows | Written on the board | Ask kind + prompt | Options (✓ / the mistake each catches) | Why this ask, here |
|---|---|---|---|---|---|---|---|
| 1 · The case | s01 Read the case | tell | The stem already says autosome-linked recessive, so in (a) and (b) the mark is for the evidence from the pedigree. (c) asks three genotypes and two chances: one for the next child (not born), one for II-1 (already in the pedigree). "Ye farak yaad rakhna." | question card; marks `ar`, `ev`, `just`, `next`, `car` | none | | |
| 2 · (a) Dominant or recessive? | s02 Read the pedigree | tell | Square male, circle female, filled = affected. Two people are affected: II-2, a daughter, and III-1, a son. | `fig` pedigree (pinned); pulse II-2, III-1; status "Filled symbol = affected: II-2, III-1" | none | | |
| | s03 The evidence for (a) | tell | II-2 is affected but her parents I-1 and I-2 are both unaffected. If it were dominant, at least one parent would show it. The same pattern below: III-1 with II-3 and II-4. Copy: verdict first, then the people by name. A recessive disorder shows only when both alleles are a (A normal allele, a thalassemia allele), so II-2 and III-1 are aa. | pulses on the two trios; status "If dominant: one parent would be affected"; `point` (a) "Recessive" mark 1; figure labels aa under II-2 and III-1 | none | | |
| | s04 What are the parents? | **ask 1** | II-2 has two a alleles; her parents both look unaffected. "To batao, I-1 aur I-2 ka genotype kya hoga?" | on answer: labels Aa at I-1 and I-2; in the praise: `write` "So the parents must be carriers." | `mcq` · device `next-step` · "II-2 is aa. Her unaffected parents are…" | "Both AA" (unaffected read as normal: then II-2 could get no a) · **"Both Aa" ✓** · "One AA, one Aa" (one carrier thought enough: aa needs an a from each parent) · "Each AA or Aa" (the general rule for an unaffected person, ignoring the aa daughter) | The last sentence of (a) and the whole genotype line of (c) rest on this one decision. It comes before the sentence that would give it away. |
| 3 · (b) Autosomal or X-linked? | s05 Test X-linked | **ask 2** | (b) is also printed in the stem; justify from the pedigree. Test: suppose the gene were on the X. A son gets his X only from his mother and a Y from his father; a daughter always gets one X from her father, and he has only one. "To batao, X-linked hota to is family ke kis parent ko affected hona hi padta?" | `fig` pedigree; status "Test: suppose the gene is on the X", then "Daughter: one X always from the father"; on answer: rings on II-2 and I-1, status (green) "I-1 is unaffected, so not X-linked"; in the praise: `point` (b) "Autosomal" mark 1, then `point` "Not X-linked recessive" | `pick` on the pedigree · device `what-if` · "If X-linked recessive, which parent must be affected?" | **I-1 ✓** (father of the affected daughter II-2) · I-2 (a mother has two X: one normal X keeps her a carrier) · II-3 (uses III-1 as the evidence: a father gives his son a Y, so this tells nothing) · II-4 (a carrier mother is enough for an affected son) | The second trap: II-2 and III-1 both prove "recessive", only II-2 proves "autosomal". The evidence is a person, so the answer is a tap on that person (guide, section 4, and the chapter's hook: every claim points at one person of the family). |
| 4 · (c) Three genotypes | s06 I-1, II-3, II-4 | tell | I-1 you already found in (a): Aa. The same reasoning for II-3 and II-4: both unaffected, but their son III-1 is aa, so both are Aa. The reason goes in the bracket. | `fig` pedigree; rings hidden; pulse I-1; labels Aa at II-3 and II-4; `write` "(c) I-1 = Aa; II-3 = Aa; II-4 = Aa" mark 1; `write` the bracket | none | | |
| 5 · (c) Two chances, one square | s07 The next child | **ask 3** | Every child is a fresh Aa × Aa cross; that III-1 is affected changes nothing for the next child. Gametes A and a from each parent: II-4 across, II-3 down. First row: A gives AA and Aa. "Doosri row tum socho: next child ke affected hone ka chance kitna hai?" | `fig` pedigree, size "s"; pulse II-3, II-4; status "Every child: a fresh Aa × Aa cross"; `table` px (title, gametes), `reveal` row 0; on answer: `reveal` row 1; in the praise: ratio line, then the 1/4 line mark ½ | `tiles` · device `compute` · "Chance that the next child is affected" | **{1/4} ✓** · {1/2} (counts the two Aa cells, or "one of their two children is affected") · {3/4} (the chance of an unaffected child) | The student works the second row himself and counts over all four cells. This honest count over 4 is what makes 2 of 4 tempting in the next ask. |
| | s08 II-1, already born | **ask 4** | II-1 is also a child of Aa × Aa (I-1 × I-2): the same square. Recall from the reading: the next child was not born yet, II-1 is already drawn in the pedigree. "To II-1 ke carrier hone ka chance kitna hai?" | pulse II-1, I-1, I-2; status "II-1: child of I-1 × I-2 (Aa × Aa)"; on answer: label "AA or Aa" under II-1, status (red) "II-1 is not aa: count 3 cells, not 4"; in the praise: `write` the II-1 line, then "Probability of being a carrier = {2/3}" mark ½ | `mcq` with `"bet": true` · device `confidence-bet` · "Chance that II-1 is a carrier" | {1/3} (aa removed, but AA counted in place of Aa) · {1/2} (2 Aa of all 4 cells: aa not removed, the chapter's trap) · **{2/3} ✓** · {3/4} (answers "unaffected", not "carrier") | The trap of the question and the final answer. Students are sure of 1/2, so saying how sure they are is the point (see Variety). |

Position of the right option: 2nd, (tap), 1st, 3rd.

### Scene notes for the writer (timing, lines, bridges)

Draft Hinglish below shows the intent; the writer finalises the words. Everyday English words stay English (unaffected, parents, daughter, carrier, chance, cells, square).

**Intro (2 sentences).** Reassure, then the predict hook: "Ghabrao mat, is family ka pedigree hum saath me padhenge. Bas shuru karne se pehle ek guess kar lo ki unaffected bhai II-1 ke carrier hone ka chance kitna hoga, aur use yaad rakhna." No number is said.

**s01 Read the case** (4 sentences, about 60 words). `question` at 0; `ar` underline mid-sentence 1; `ev` and `just` highlight in sentence 2; sentence 3 names what (c) asks; `next` and `car` underline in sentence 4. No figure in this section: the card is long, and the pedigree arrives in section 2, where it is first read.
Bridge to s02: "To pehle family ko padhte hain."

**s02 Read the pedigree** (3 sentences). `fig` at 0 with all eight people, lines, numbers and legend on. Pulse II-2 and III-1 as Sir names them; the status line lands on "affected".
Bridge: "Ab (a)."

**s03 The evidence for (a)** (5 sentences, about 70 words).
1. II-2 affected, parents I-1 and I-2 unaffected (pulse II-2, then I-1 and I-2).
2. If dominant, at least one parent would show it; so recessive (status line).
3. The same pattern below: III-1 with II-3 and II-4 (pulse the three).
4. "Copy me verdict pehle, phir in logon ke naam ke saath evidence." The `point` (a) is written mid-sentence, mark 1.
5. A recessive disorder shows only when both alleles are a; A normal allele, a thalassemia allele; so II-2 and III-1 are aa (`show` the two aa labels on the words).
Do not write or say "carrier", "Aa" or "heterozygous" in this scene.

**s04 ask 1** (2 set-up sentences; praise 2 sentences).
- Right ("Both Aa"): praise word + "II-2 ko ek a har parent se mila, aur parents khud unaffected hain, to dono Aa" (at `ans`: `show` Aa at I-1 and I-2). Second sentence: such unaffected people who carry the a allele are called carriers (`write` "So the parents must be carriers." mid-sentence).
- Both AA: "Unaffected ka matlab AA hi nahi hota. Dono AA hote to II-2 ko a allele kahan se milta? Phir socho."
- One AA, one Aa: "II-2 ko do a chahiye, ek har parent se. AA wala parent a de hi nahi sakta. Phir socho."
- Each AA or Aa: "Aam taur par unaffected AA ya Aa ho sakta hai, par yahan unki beti aa hai. Isse kya pakka hota hai? Phir socho."
Bridge to s05 (bank and point ahead): "(a) poora ho gaya. Ab (b): yahan bhi verdict stem me hai, mark evidence ka hai."

**s05 ask 2** (4 set-up sentences, about 65 words; praise 3 sentences). New section, `fig` at 0 (the labels aa, Aa from (a) stay on).
- The four tappable people are the four parents: I-1, I-2, II-3, II-4. Each has its own line.
- Right (I-1): praise word + "II-2 affected daughter hai, to ek defective X father I-1 se aaya hota, aur wo khud affected hote" (at `ans`: rings on II-2 and I-1, green status). "Par I-1 unaffected hain, isliye gene autosome par hai" (`point` (b) mid-sentence, mark 1). "Yahi line copy me jaati hai" (`point` "Not X-linked recessive").
- I-2: "Mother ke paas do X hote hain; ek normal X ho to wo sirf carrier rehti hai. Phir socho."
- II-3: "II-3 apne son ko Y deta hai, X nahi; isliye III-1 ke liye uska affected hona zaroori nahi. Phir dekho."
- II-4: "III-1 ko X mother se mila, par do X me se ek normal ho to mother carrier hi rahegi. Phir socho."
- Hint: "Daughter ko ek X kis parent se milta hi hai? Us parent ko dekho."
Bridge to s06 (recall): "Ab (c). Teen genotypes poochhe hain, aur I-1 ka to tum (a) me hi nikaal chuke ho."

**s06 Three genotypes** (3 sentences, about 50 words). New section, `fig` at 0; `hide` the two rings at once. Genotype line written mid-sentence 2 with its mark, labels at II-3 and II-4 appear on the same words; the bracket in sentence 3 ("reason bracket me likh do").
Bridge to s07 (next step): "Ab pehla chance: II-3 aur II-4 ka next child."

**s07 ask 3** (5 set-up sentences, about 65 words; praise 3 short sentences). New section, `fig` size "s" so the square has room.
- Sentence 2 pre-empts the third trap (the next child does not depend on III-1).
- `table` px appears in sentence 3 with its title and the gametes; `reveal` row 0 in sentence 4. Row 1 stays held until the answer, so the student works the last row in his head.
- Right ({1/4}): praise word + "doosri row me Aa aur aa aate hain" (`reveal` row 1 at `ans`). "Ratio hua 1 AA : 2 Aa : 1 aa" (ratio line). "Affected sirf aa hai, chaar me se ek: 1/4, yaani 25%" (the 1/4 line, mark ½).
- {1/2}: "Aa wale cells carrier hain, affected nahi. Affected kaun sa genotype hai? Phir socho."
- {3/4}: "Ye to unaffected child ka chance hai; poocha affected ka hai. Phir dekho."
Bridge to s08 (recall + caution): "Ab last chance. Read karte waqt ek farak note kiya tha: next child paida nahi hua tha, par II-1 pedigree me pehle se bana hua hai."

**s08 ask 4, the bet** (3 set-up sentences, about 45 words; praise 3 sentences). No `heading` between s07 and s08: the square must stay in view. Sir does not say "unaffected", "open square" or "aa is out" before the ask.
- Right ({2/3}): praise word + "II-1 open square hai, unaffected, to aa cell uske liye ho hi nahi sakta" (at `ans`: label "AA or Aa" under II-1 and the red status line; `write` the II-1 line mid-sentence). "Bache teen cells, AA, Aa, Aa; unme se do carrier hain, yaani 2/3" (the 2/3 line, mark ½). "Shuru me jo guess kiya tha, use is se mila lo."
- `sure_say` (one sentence, names no mistake): "Itne sure the, par yahin par sabse zyada bachchon ke marks kat-te hain."
- {1/2}: "Tumne chaaron cells gine. II-1 ko pedigree me dekho: kya chaaron cells uske liye possible hain? Phir socho."
- {1/3}: "Cells to sahi chhaante, par carrier kaun sa genotype hai, AA ya Aa? Phir dekho."
- {3/4}: "Ye unaffected hone ka chance hai. II-1 unaffected hai ye to dikh hi raha hai; poocha carrier ka hai. Phir socho."

Four different praise openers (for example "Sahi pakda!", "Bilkul!", "Ekdum sahi!", "Shabaash!").

**End (recap-trap).** Title "One square, two chances". Card: "Unaffected already? Count 3 cells, not 4." (`card_at` on Sir's last sentence).
`remember`, in the order Sir says them:
1. "Evidence means people: II-2, I-1, I-2"
2. "Daughter affected, father not: autosomal"
3. "Born unaffected: carrier = {2/3}, not {1/2}"

`end.say` (4 sentences): you solved the case from the people of the pedigree; always name the people in the evidence (point 1); an affected daughter with an unaffected father means not X-linked (point 2); a child already born unaffected is a carrier with chance 2/3, not 1/2, "yahin par marks kat-te hain" (point 3). `remember_at` about [1.5, 2.5, 3.5].

**Hook card.** Title "Class 12 · Inheritance and Variation · 4 marks". Text: "II-1 is unaffected. How likely is he to be a carrier? Fix your guess now, then test it with Sir." No number on the card.

**Word cards** (from `analysis.md`, section 10): thalassemia, pedigree, affected / unaffected, autosome, X-linked, recessive, carrier, genotype, "I-1, II-3". A word card can be opened at any time, so none may hold an answer: the "carrier" and "heterozygous" cards must not say "(Aa)", and no card may hold 1/4 or 2/3. Before ask 1 nothing on the board may contain the words "both Aa".

## 5. Figure and table plan

**One figure: `pedigree`**, an SVG computed in Python by the figure artist (full brief in the planner's return). It is the question's figure and is pinned in sections 2, 3, 4 (full size) and 5 (size "s"). Its state carries from section to section.

| Part | Starts | Shown / used |
|---|---|---|
| lines, generation numerals, legend, the eight people with their numbers (`I-1` … `III-2`) | on (`data-on`) | pulsed when named |
| `g-II-2`, `g-III-1` ("aa") | hidden | s03, sentence 5 |
| `g-I-1`, `g-I-2` ("Aa") | hidden | s04, at `ans` |
| `ring-II-2`, `ring-I-1` | hidden | s05 at `ans`; hidden again at the start of s06 |
| `g-II-3`, `g-II-4` ("Aa") | hidden | s06, sentence 2 |
| `g-II-1` ("AA or Aa") | hidden | s08, at `ans` |
| III-2 | no genotype part | the question does not ask for it |

Tap targets (`data-pick`): only the four parents, `I-1`, `I-2`, `II-3`, `II-4`. Reason: in a `pick` ask every `data-pick` element becomes tappable, an ask holds at most four options, and a tap on a target with no option is marked wrong with no spoken line. This narrows the guide's "each person is a data-pick target" to the four people this lesson's ask needs; all eight are still separate `data-p` parts.

**The Punnett square** is a `table` block with `"hold": true`, not a figure: title and gametes in s07 sentence 3, row 0 in sentence 4, row 1 when ask 3 is answered. The same square serves II-1 in s08 (I-1 × I-2 is also Aa × Aa; Sir says so and the teachers' line says "from an Aa × Aa cross"). The board cannot strike out the aa cell: the red status line and the label "AA or Aa" under II-1 carry it. If the square has scrolled out of view at ask 4 on the 360 × 640 test, drop the table foot (Sir then says "AA, Aa unaffected; aa affected") before anything else.

No NCERT picture goes on the board (Figure 4.13 was the analyst's reference for the symbols; 4.14 has no picture).

## 6. Explain before ask

- **Ask 1 (s04).** Sir has shown the trio II-2, I-1, I-2 on the pedigree, said that a recessive disorder shows only as aa, named A and a, and labelled II-2 as aa. What is left is the one inference: what her unaffected parents must be.
- **Ask 2 (s05).** Sir sets up the test "suppose X-linked" and gives the rule the answer needs: a son's X comes from his mother only, a daughter always gets one X from her father. He names no person. The student applies the rule to the family and taps the parent it catches.
- **Ask 3 (s07).** Sir says each child is a fresh Aa × Aa cross, writes the gametes and works the first row aloud. The student works the second row and counts.
- **Ask 4 (s08).** The square is complete on the board, the student has just counted over four cells, and Sir recalls the difference marked at the reading: II-1 is already in the pedigree. He does not do the step (remove aa); that is the decision.

No ask repeats what is on the board: "carriers" is written after ask 1, the (b) points after ask 2, row 1 and the ratio after ask 3, the II-1 line after ask 4.

## 7. Variety

| Choice | Value | Why |
|---|---|---|
| hook | `predict` | Assigned, and it fits: the last answer is one students guess wrong with confidence. The guess is asked on the question screen and tested at ask 4. |
| opening | `given-first` | Fixed for exam-first lessons. There is no Given block (the teachers write none): the first scene reads the case and marks what is given (the stem's verdicts) and what is asked. |
| skeleton | `exam-copy` | Fixed. |
| exam | `copy-on-board` | Fixed. |
| ending | `recap-trap` | Assigned, and it fits: the lesson ends on "count 3 cells, not 4". |

| Ask | Kind | Device | Position (scene) |
|---|---|---|---|
| 1 | mcq | next-step (staple) | 4th |
| 2 | pick | what-if | 5th |
| 3 | tiles | compute (staple) | 7th |
| 4 | mcq + bet | confidence-bet | 8th |

- **Special interaction: the bet** (first choice assigned), on the 2/3 line. It fits because the mistake here is not ignorance but confidence: after the ratio 1 : 2 : 1 students are sure of 1/2. `order` was not needed: the copy's order is fixed by the part labels, so there is nothing to decide in it.
- **The tap on the pedigree (ask 2)** is the one the brief allows "if that is the natural way to answer one line". It is: the answer to (b) is a person, and the guide gives `pick` on a person as what the student does in this pattern. If another Biology lesson planned today also uses `pick` and the variety check warns (budget 1 in 2 within the subject), this ask becomes an `mcq` with the same four parents as options and the same spoken lines; nothing else changes.
- No slider, no `two`, no `catch`, no `order`: the other two Biology lessons were given tiles, two, pick and catch as first choices; none was given the bet.
- **Other lessons of this chapter:** none (this is the first lesson of Chapter 4 in Biology). The other two Biology lessons (Chapters 5 and 7) had no `plan.md` or `lesson.json` when this was written, so their hooks and endings were taken from the assignment, not read. `lessons/VARIETY.md` was refreshed; it lists five Physics lessons only, and the check compares within a subject.
- "One ask per sub-part" (`formats.md`, case): (a) and (b) have one each. (c) has two because it is three questions for 2 marks and its two probabilities are separate marked lines (guide, section 2: "(c) holds 2 to 4 small asks").
- The check is `python3 pipeline/steps/step05_validate/compare.py` after the first draft.

## 8. Length

Target for 4 marks: 200 to 320 s on the main path, 3 to 4 asks, 8 to 12 copy lines.

| Part | Words (hi), about |
|---|---|
| intro | 35 |
| s01 | 60 |
| s02 | 35 |
| s03 | 70 |
| s04 (set-up + praise) | 55 |
| s05 | 110 |
| s06 | 50 |
| s07 | 100 |
| s08 | 90 |
| end | 55 |
| **Total** | **660 words ≈ 287 s (4.8 min)** |

Four asks, 11 copy blocks. If the draft runs over 320 s, cut in this order: s02 to two sentences; the sentence about the bracket in s06; the "yahi line copy me jaati hai" sentence in s05 (write the second point during the sentence before).

## 9. What is left out

α and β thalassemia and their genes, sickle-cell anaemia, the genotype of III-2, X-linked dominant and Y-linked inheritance, X-linked genotype symbols on the board (the X test is spoken and shown on the status line only), any other family.

## Writer's notes (lesson.json, 2026-12-16)

Made by `make_lesson.py` in this folder (it reads `fig_pedigree.svg`). Where the lesson departs from this plan, and why:
- **Ask 2 is an `mcq`, not a `pick`.** `compare.py` warned "pick asks are in 2 of 3 lessons (budget 1 in 2)" because `c12-bio-health-disease-01` uses a pick. Section 7 gives this fallback: the same four parents as options ("Mother I-2", "Father I-1", "Father II-3", "Mother II-4") with the same spoken lines. The `data-pick` targets stay in the figure, unused.
- **Ask 1 has three options, not four.** With four, the praise bubble pushed option D under the controls (test at 390 × 844: "card: D … cut off"). "One AA, one Aa" was dropped. "Each AA or Aa" is written "AA or Aa" so the three options sit side by side without spilling at 360 px.
- **The Punnett square has no header row.** The player writes a table's `cols` in capitals, so the gamete "a" showed as "A". The gametes are row 0 of the table ("Gametes | A | a"), revealed when Sir names them; row 1 on "Pehli row"; row 2 when ask 3 is answered.
- **Tiles are written "1/4", not "{1/4}"**: the tile splits the text on "/" itself, and the braces showed.
- **Lesson `parts`** (a), (b), (c) added, as `validate.py` asks for a 3-part question. Part (c) carries "From (a): II-2 = aa, so I-1 = Aa, I-2 = Aa" with Sir's one line. s05 opens "Part (b) me bhi verdict stem me diya hai…" so that (b) played alone does not lean on (a).
- **Source label** is `question.json` → `source_text` ("Competency-based question · teachers' bank"), as the writer's instructions require.

Warnings left, with the reason:
- `validate.py`: "(c) I-1 = Aa; II-3 = Aa; II-4 = Aa" has three "=". It is the teachers' line word for word: three genotypes, not a chain of working. It stays.
- `compare.py`: "bet" in 2 of 3 Biology lessons, and the same as `c12-bio-molecular-basis-01`. This plan was given the bet, and the molecular-basis plan says (section 7) that the bet belongs to this lesson, but its lesson.json also uses one. The bet stays here, where it is the planned interaction on the 2/3 trap. Whichever lesson changes, it should be the molecular-basis one.

## Needs

- A table header that keeps lower-case letters (`cols` are set in capitals, so gametes A and a cannot be the header of a Punnett square). Worked around with a first row.
- At ask 4 (s08) on phones, the answer card covers most of the Punnett square: the student sees the title and the gametes row and must scroll up for the cells. Sir recalls the square in s08 and the status line says "II-1: a child of I-1 and I-2, both Aa". A way to keep a named block in view above the answer card would help.

## Reshaped for rules version 2 (21 December 2026)

After the teachers' review (`pipeline/rules/teacher-review.md`; Biology: "a bit lengthy, lacks engagement, can be concise"; the explanation of this question was judged correct) and the outsider test added the same day (R7: a person who has not studied the chapter must not be able to answer an ask from the screen). The sections above describe the first version; this section says what the lesson is now. `lesson.json` is written by `make_lesson.py` (the first `make_lesson.py` was out of date and is replaced).

| | Before | Now | Budget (4 marks) |
|---|---|---|---|
| Voice, main path | 298 s recorded (226 s by its words) | 108 s by its words (about 125 s at the voice's pace: genotypes are spelt out) | 210 s |
| Asks | 6: lightning, mcq, pick, sort, tiles, mcq with a bet | 4: mcq, tiles, sort, mcq | 3 or 4 |
| First ask | 31 s | 13 s | 20 s |
| Longest talk | 66 s | 29 s | 45 s |

**The lesson now, ask by ask**

| Part | Scene | What happens | Marks on the copy |
|---|---|---|---|
| | s01 | the question card: the stem gives "autosome-linked recessive"; the marks are for the evidence | |
| (a) | s02, ask 1 `mcq` | which fact from the pedigree proves "recessive"? | |
| (a) | s03 | the same pattern in III-1; such parents are carriers; the point "(a) Recessive" with the people named | 1 |
| (b) | s04, ask 2 `tiles` | suppose the gene is on the X: which relative of II-2 must be affected? (mother / father / brother) | |
| (b) | s05 | a daughter always gets her father's only X (drawn now, after the answer); I-1 is unaffected; the point "(b) Autosomal" | 1 |
| (c) | s06, ask 3 `sort` | the student sorts II-3, III-1, I-1, II-1 and II-4 into aa / Aa / AA or Aa (the lesson's one panel ask) | |
| (c) | s07 | the genotype line with its reason | 1 |
| (c) | s08 | Sir writes the Punnett square row by row, the ratio and {1/4} (25%) | ½ |
| (c) | s09, ask 4 `mcq` | the trap: the probability that II-1 is a carrier ({2/3}, not {1/2}) | |
| (c) | s10 | the square with the aa cell crossed; the line with the reason and {2/3} | ½ |

**The four asks and the chapter knowledge each needs (the outsider test)**

| Ask | What it needs from the chapter | What is not on the screen before it |
|---|---|---|
| 1 `mcq` (why) | a recessive trait can appear in a child of two unaffected parents; a dominant one cannot. The wrong options are real mistakes: "few are affected, so recessive" and the fact that belongs to (b) | Sir does not state the rule; the hook and the intro no longer mention the affected children and their parents |
| 2 `tiles` (what if) | sex-linked inheritance: a daughter gets one X from her father, so an affected daughter of an X-linked recessive trait needs an affected father. The usual mistake, "X comes from the mother", is an option | the rule and its drawing (`xtest`) come after the answer |
| 3 `sort` | genotype notation: affected = aa (homozygous recessive), a carrier = Aa (heterozygous), an unaffected person with no affected child shown = AA or Aa | no genotype is written on the pedigree before the sort; Sir gives only the symbols A and a |
| 4 `mcq` (compute) | conditional probability on the monohybrid ratio: II-1 is known to be unaffected, so the aa cell is dropped: 2 of 3. Reading the square on the board gives 2 of 4 = {1/2}, the wrong option most students choose | the reason and the crossed cell come after the answer |

The first rules-2 version failed this test in three asks: ask 1 was a count of filled symbols after Sir had said what to count; ask 2 came after Sir had said and drawn "a daughter always gets her father's X"; the sort came after a status line that gave the rule and after Aa had been written beside I-1. All three were replaced or stripped of the give-away. The bet on ask 4 was removed: a plain option card is one tap less and the screen says exactly what to do. After the ask review (`review/ask-review-1.md`, verdict PASS, four polish points applied): the two nudges of ask 1 and the "mother" nudge of ask 2 no longer name the place that is the answer (they point to "the generation above an affected child" and to "who has only one X"); the prompt of ask 2 is a question, not a blank; both prompts say how many choices there are. Once the genotypes are written on the pedigree no person is pulsed any more (a pulsing symbol grew with its number into the genotype under it), and the three options of ask 1 are one line each so that the whole pedigree stays visible above the card at 360×640.

**What was cut, and why**
- The true-or-false round at the start (`lightning`, 5 cards): a warm-up that earned no mark; it also pushed the first real step to 31 s (R7). The student now starts with the evidence itself at 13 s.
- The `mcq` on the parents' genotype in (a): the same rule is the student's job in the sort of (c), where it earns the mark (R7, R11).
- The `pick` on the pedigree in (b): three Biology lessons already use a tap on the figure, and `compare.py` fails a subject where every lesson has one. The pedigree stays pinned above the tiles.
- The `tiles` ask on {1/4}: the easy half mark, and finishing a square Sir has set up fails the outsider test; Sir writes the square, the ratio and the chance, every step on the board (R9).
- Praise that ran 10 to 20 s: now one word and the reason (at most 15 words) (R8).
- Nudges: one line each, at most 18 words, pointing at the pedigree or the square, ending "phir socho" (R8).
- The end: 2 sentences, about 8 s, the 2/3 trap (R8). The end board draws the model answer (`"end": {"answer": true}`, R10).

**Figures:** the two small figures (`xtest`, `two3`) lost their cartoon faces and drawn sperm and eggs (R8, R12). `xtest` is now one compact row (father, his Y and his only X, the daughter, the mother's X) so that the point of (b) is not cut off under the pinned pedigree. In `two3` the red cross on the aa cell sat on top of the label "aa"; it is now in the free top right corner of the cell, so nothing in a figure covers anything else. Same facts, same labels.

**What stayed:** the question and its pedigree exactly as the paper draws it; the teachers' model answer word for word (the ratio line and the 2/3 line are each one sentence of the teachers', with its ½ mark); the Punnett square as a table.

**Numbers checked in Python (`make_lesson.py`):** Aa × Aa gives AA, Aa, Aa, aa; affected = 1/4 = 25%; of the three unaffected cells two are Aa, so 2/3; two affected children have both parents unaffected.

**Variety:** hook `surprise` (the stem gives the answer, yet there are 4 marks), opening `work-backwards`, ending `recap-trap`; devices `why` (mcq), `what-if` (tiles), `next-step` (sort), `compute` (mcq).
