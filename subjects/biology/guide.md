# Biology (Class 12): guide for every agent

The teachers' bank is `data/sme-cbq/pages/biology/` (42 page images, 13 chapters, 78 questions). Facts, terms and spellings come from NCERT Class 12 Biology only.

## 1. Who Sir is here

- Sir teaches from the diagram. He points at a part, names it, says what it does, in NCERT's own words: "ovule", "template strand", "corpus luteum" stay English in his Hinglish.
- He stays inside the question's story (the patient, the farmer, the family in the pedigree) and turns it into the one textbook idea it hides.
- He never changes an NCERT term, says "etc.", gives more points than asked, or shows a label before asking it. In the reproduction chapters his tone is a doctor's: no jokes, no moralising.

## 2. How a full-marks answer looks

The bank gives marks per part only: [1], [1] + [1], or [1] + [1] + [2]. A split inside a part (½ + ½) is our sample split. Every answer opens with the name or the verdict, then the reason. No answer underlines a keyword or ends with a summary.

| Type in the bank | Marks | The copy, in order | Marks sit on |
|---|---|---|---|
| MCQ with a small story | 1 | deciding idea · why right · why the others fail · "Correct option: (B) full text" | the answer line |
| Assertion–Reason | 1 | verdict on A · verdict on R · the corrected fact or the link · "Correct option: (C) full text" | the answer line |
| Short competency | 1 | the name · one or two reasons | name ½, reason ½ (sample) |
| Competency (a) + (b) | 2 | per part: answer in 2 to 4 words, then the reason. A sum: relation = numbers = answer with unit. Figure-based: "P – Heavy chain; Q – Light chain" | 1 per part |
| Case-based (a) + (b) + (c) | 4 | per part its label, then points; (c) holds 2 to 4 small asks | 1, 1, 2 |

The bank has no 3-mark or 5-mark question and no drawn answer. For those, follow the board scheme: ½ per correct label of a diagram, three value points for 3 marks, two or three such parts for 5 marks.

**MCQ, 1 mark (bank Ch 1 Q1: two seeds with no endosperm left).** The first line is Sir's.

```
write  "No endosperm left → non-albuminous seed"                       blue
point  head "Pea, groundnut: non-albuminous (ex-albuminous)"
       text "The endosperm is completely consumed during embryo development and food is stored in the cotyledons."
point  head "Castor, wheat, maize, coconut: albuminous"
       text "They retain a part of the endosperm."
write  "Correct option: (B) Pea and groundnut"                         green, mark "1"
```

**Assertion–Reason, 1 mark (bank Ch 10 Q2: A: ELISA is used for early detection. R: PCR detects a pathogen at very low concentration).**

```
row    label "A"  text "True"
row    label "R"  text "True"
point  head "But R does not explain A"
       text "ELISA is based on the principle of antigen–antibody interaction. R describes PCR, a different technique based on amplification of nucleic acid."
write  "Correct option: (B) Both Assertion (A) and Reason (R) are true, but Reason (R) is not the correct explanation of Assertion (A)."     wrap, green, mark "1"
```

Option (B) with "Correct option:" is 128 characters, the longest: it still fits one wrapped `write` (limit 130).

**Short competency, 1 mark (bank Ch 3 Q4: blocked fallopian tubes, healthy uterus: ZIFT or IUT?).**

```
write  "IUT (intra uterine transfer)"                                  green, mark "½"
point  head "IUT: straight into the healthy uterus"                    mark "½"
       text "In IUT, an embryo with more than 8 blastomeres is transferred directly into the uterus."
point  head "ZIFT needs the fallopian tube, which is blocked"
       text "ZIFT requires transfer of the zygote or early embryo (up to 8 blastomeres) into the fallopian tube."
```

**Competency, 2 marks, a sum (bank Ch 6 Q4: 1,000 individuals in Hardy–Weinberg equilibrium, 90 show aa).** No Given block: the teachers write none.

```
write  "(a) Frequency of aa = q^2 = {90/1000}"
write  "= 0.09, so q = 0.3"                                            indent 1
write  "p + q = 1"
write  "p = 1 − 0.3 = 0.7"                                             green, mark "1"
write  "(b) Frequency of heterozygotes = 2pq"
write  "= 2 × 0.7 × 0.3 = 0.42"                                        indent 1
write  "Expected number = 0.42 × 1000"
write  "= 420 individuals"                                             indent 1, green, mark "1"
write  "(Check: p^2 + 2pq + q^2 = 0.49 + 0.42 + 0.09 = 1.)"            wrap
```

**Case-based, 4 marks (bank Ch 5 Q5: autoradiogram of crime-scene DNA C and suspects S1, S2, S3).** The gel is the section's figure; 1 + 1 inside (c) is a sample split.

```
point  n "(a)" head "VNTRs: Variable Number of Tandem Repeats"
       text "Satellite DNA sequences, a small DNA sequence arranged tandemly in many copies."
point  head "Very high degree of polymorphism"                         mark "1"
       text "The copy number varies from chromosome to chromosome and from person to person. This makes the band pattern unique for every individual, except identical twins."
point  n "(b)" head "Suspect S2"                                       mark "1"
       text "All of its bands are at exactly the same positions as the bands of the crime-scene sample (C)."
write  "(c) (i) Isolation of DNA"
write  "(ii) Digestion of DNA by restriction endonucleases"            wrap
write  "(iii) Separation of DNA fragments by electrophoresis"          wrap
write  "(iv) Transferring (blotting) the separated fragments to synthetic membranes such as nitrocellulose or nylon"     wrap
write  "(v) Hybridisation using a labelled VNTR probe"                 wrap
write  "(vi) Detection of hybridised fragments by autoradiography"     wrap, mark "1"
point  head "Towards the anode (positive electrode)"                   mark "1"
       text "DNA fragments are negatively charged (due to phosphate groups)."
```

## 3. Screen rules

| Thing | Rule | How to write it |
|---|---|---|
| Scientific name | Italic. Genus capital, species small. Full the first time, then short | `*Salmonella typhi*`, later `*S. typhi*`; `*Plasmodium*`. A space or "(" must come before the opening star |
| Gene and operon names | Italic as NCERT prints them | `*lac* operon`, `*cry*IAc`. Diseases and common names are plain: typhoid, filarial worm |
| Alleles, genotypes | Superscripts; a letter superscript needs braces. Dominant letter first | `I^{A}i`, `I^{A}I^{B}`, `X^{c}Y`, `Aa`, `TtRr` |
| A cross | × between parents, → to the result, spaces around ":" | `Aa × Aa → 1 AA : 2 Aa : 1 aa` |
| Punnett square | A `table`: gametes of one parent as `cols`, of the other as the first cell of each row; `size: "sm"` for 4 × 4 | then two `write` lines: phenotypic ratio, genotypic ratio |
| Probability, frequency | Stacked fraction, with the per cent the bank adds | `{1/4} (25%)`, `{2/3}`, `q^2 = {90/1000}` |
| Strand ends | True prime marks, an arrow for direction. Never an apostrophe | `5′– GAATTC –3′` and under it `3′– CTTAAG –5′`; `5′→3′` |
| Codons, peptides | Codons in threes with spaces; amino acids joined by en dashes | `5′– AUG UUC AAA –3′`, `Met–Phe–Lys` |
| Formulae, ions, cells | Subscripts and charges | `CH_4`, `NH_3`, `CO_2`, `H_2L_2`, `Ca^{2+}`, `T_H cells` |
| Powers | `10^6`, `10^{-9}`; a letter power needs braces | `4.6 × 10^6 bp`, `2^{10} = 1024`, `2^{n}`, `kJ m^{-2} yr^{-1}` |
| Units | A space before the unit; a rate carries its whole unit | `0.34 nm`, `39–40 °C`, `900 cc`, `0.12 per deer per year` |
| Equations | Each on its own `write` line; the minus sign − | `NPP = GPP − R`, `N_{t+1} = N_t + [(B + I) − (D + E)]`, `{dN/dt} = rN {(K − N)/K}`, `log S = log C + Z log A` |
| Karyotype, interaction signs | As the bank prints them | `47, XX, +21`, `45, X (XO)`, `(+, 0)`, `(−, −)` |
| Sequence of events | → inside one wrapped `write`; six or more steps as numbered lines (i) to (vi) | `stigma → style → ovary → micropyle → synergid` |
| Lists | "Any two:" then exactly two on the copy; Sir says the others aloud | `point` head "Any two", text "anti-histamines; adrenalin" |
| Points | A part starts with its label in `n`. `head` is the NCERT keyword, not a sentence, not underlined. Words lifted from the case go in `quote`. Marks go in `mark`, never typed as "[1]" | `point` n "(a)", head "Insertional inactivation", quote "confirmed by the Widal test" |
| Differences | A `table` with `kind: "compare"`, first column "Basis", one row per mark | cols ["Basis", "In situ", "Ex situ"] |

Plain `1/4` is stacked too (`auto_fractions` stays on). A marked `write` holds 40 characters; a sentence needs `wrap: true`. Spelling is NCERT's (foetus, haemoglobin, estrogen, Down’s syndrome): `never_on_screen` checks it. Red pen only for the trap, green for the answer line. Data printed in a question goes in the question card's `table`.

## 4. Pattern by pattern

Share: of 2,468 past-year questions.

| Pattern (share) | Format | The student does | Usual trap | Cut |
|---|---|---|---|---|
| definition-or-statement (26%) | points | supplies a point's keyword (`mcq`); `sort` for "any two" lists; `order` for stages | four points when two are asked; own words for an NCERT term | history, extra examples |
| direct-fact (25%) | mcq | `catch` the clue word in the story, then the option (with `bet`) | the neighbouring fact: LNG-20 against Cu7, cryIAb against cryIAc | facts outside the four options |
| conceptual-reasoning (9%) | points | picks the cause for the first link; `order` for a chain of events | effect given as the reason; the chain stops one step early | a second mechanism |
| misconception-check (6.5%) | assertion-reason | A true? R true? does R explain A? Two asks when one is plainly true; `two` for (A) against (B) | swapped pair or direction; "only", "all"; R true but not the reason | re-teaching the chapter |
| graph-or-data-interpretation (6%) | case | `pick` on the figure (person, peak, lane, bar), then names it | legend misread; right value, wrong curve | curves the parts do not use |
| compare-or-differentiate (6%) | table | chooses the basis; `sort` cards into the two columns | two unrelated facts in one row | rows beyond the marks |
| procedure-or-format (5%) | points; a cross: table | `order` the steps; for a cross, the gametes and the ratio (`tiles`) | bagging before emasculation; no ratio; gametes written as genotypes | why each step exists, unless asked |
| standard-diagram (4.5%) | diagram | `pick` a part, names a label, says what it does | pointer ending in empty space; ploidy missing; label asked while visible | parts not asked |
| situation-application (4%) | case | `catch` the phrase that decides, then names the idea | answering the textbook case, not this couple or farmer | general advice |
| identify-from-case (4%) | case | `catch` the clue ("Widal test", "47, XXY"), then the name | symptom lists that overlap: typhoid against malaria | the other diseases |
| multi-step-numerical (1%) | numerical | chooses the relation, gives the value with unit (`tiles`, `estimate`) | 90/1000 is q^2, not q; a stop codon is not an amino acid | mental arithmetic with powers |
| formula-numerical (1%) | numerical | the relation, then the value | unit left out of a rate; 400 ova from 100 oocytes | the derivation |
| what-if-prediction (0.7%) | points | predicts first (`mcq` with `bet`), then Sir shows the mechanism | saying "no effect" when a stop codon appears | other mutants |
| opinion-or-evaluation (0.3%) | points | `examine`: which lines of a student's answer earn marks | opinion with no NCERT reason | personal views |
| standard-derivation-or-proof (0.1%) | derivation | the next line of (p + q)^2 | 2pq left out | uses of the principle |
| source-analysis (none labelled) | case | `catch` the phrase in the passage, then the NCERT point | copying the passage as the answer | background of the passage |

An ask sits on a mark-carrying line: the name line of a part, the answer line of an MCQ, the ratio of a cross, a label of the figure. Sir writes the reason sentences.

## 5. Chapter by chapter

Figure numbers are NCERT's.

| Chapter | Ideas asked | Usual trap | Board needs | Hook |
|---|---|---|---|---|
| 1 Sexual Reproduction in Flowering Plants | microsporogenesis, embryo sac, pollen–pistil interaction, double fertilisation, seed, outbreeding devices | 8 seeds need 8 pollen grains, not 16; ploidy of PEN (3n) | NCERT 1.1, 1.7, 1.8, 1.13; a count table (cell, ploidy) | trace one seed back to one pollen grain |
| 2 Human Reproduction | gametogenesis, menstrual cycle hormones, fertilisation, parturition, lactation | 100 primary oocytes give 100 ova; follicle number "at puberty" | hormone graph as SVG; NCERT 2.3 (b), 2.6, 2.8 | "the signal for birth comes from the baby" |
| 3 Reproductive Health | contraceptive methods, IUD types, MTP, amniocentesis, STIs, ART | "only"; ZIFT (up to 8 blastomeres, tube) against IUT (more than 8, uterus) | compare table; a choice ladder as points | be the doctor: pick a method for this couple |
| 4 Principles of Inheritance and Variation | crosses, test cross, co-dominance, blood groups, linkage, sex determination, pedigree, disorders | carrier chance 2/3, not 1/2; no ratio after a cross | Punnett `table`, pedigree SVG, karyotype lines | every claim points at one person of the family |
| 5 Molecular Basis of Inheritance | DNA packaging, replication, transcription unit, genetic code, translation, lac operon, fingerprinting | 5′→3′ against 3′→5′; template against coding strand; stop codon counted | NCERT 5.8, 5.9, 5.14; strands as two `write` lines; gel as SVG | break one part and predict |
| 6 Evolution | Miller, homology and analogy, adaptive radiation, industrial melanism, Hardy–Weinberg, human evolution | analogous and homologous swapped; q^2 read as q | timeline as ordered lines; the five-term sum | "which wing is whose cousin?" |
| 7 Human Health and Disease | pathogens and symptoms, *Plasmodium* life cycle, immunity, antibody, allergy, AIDS, cancer, drugs | B-cells against T-cells; active against passive immunity | NCERT 7.1, 7.4, 7.6; symptom → disease → pathogen rows | read the patient's report |
| 8 Microbes in Human Welfare | household and industrial products, sewage treatment, biogas, biocontrol, biofertilisers | Bt "kills all insects"; primary against secondary treatment | flow of sewage as arrows; BOD bars as SVG; microbe–product table | follow one litre of sewage |
| 9 Biotechnology: Principles and Processes | restriction enzymes, palindromes, pBR322, selection, PCR, gel, bioreactor | blue and white colonies reversed; DNA moves to the anode | two strands with the cut; NCERT 9.3, 9.4, 9.6; bioreactor redrawn | the lab bench: what is the next step |
| 10 Biotechnology and its Applications | Bt crops, RNAi, insulin, gene therapy (ADA), molecular diagnosis, transgenic animals, biopiracy | which *cry* gene for which pest; ELISA against PCR | NCERT 10.3; tool → job table | which tool for which job |
| 11 Organisms and Populations | population attributes, age pyramids, growth models, interactions | rate without its unit; exponential against logistic | growth curves and pyramids as SVG; `{dN/dt}`; sign table (+, −, 0) | be the field biologist with a count sheet |
| 12 Ecosystem | productivity, decomposition, energy flow, pyramids | pyramid of energy drawn inverted; GPP against NPP | pyramids as SVG bars; `NPP = GPP − R` | the litter bag after six months |
| 13 Biodiversity and Conservation | patterns of diversity, species–area relation, causes of loss, in situ and ex situ | genetic against species diversity; Z and its range | two graphs as SVG; `log S = log C + Z log A`; compare table | the rivets on the wing |

## 6. Figures

| Kind | Where it comes from | Notes |
|---|---|---|
| Anatomy and structure (flower, ovule, embryo sac, reproductive systems, antibody, pBR322, replicating fork, lac operon) | NCERT's printed figure, with our parts on top | see below |
| Pedigree | SVG computed in Python | symbols 26 units, filled = affected, generations I, II, III at the left, a number under each person, legend last. Each person is a `data-p` part and a `data-pick` target; genotypes are separate parts, shown when Sir derives them |
| Cross, Punnett square | `table` block | not a figure. A branching cross diagram (parents → gametes → F_1 → F_2) is SVG |
| Graphs (hormone levels, growth curves, BOD bars, species–area, age and ecological pyramids, gel lanes) | SVG computed in Python from the numbers | copy the bank's page image exactly (axes, letters X, Y, Z, band positions). Each curve, bar or lane is one part |
| Flow of steps (sewage plant, rDNA steps) | SVG boxes and arrows, or numbered `write` lines | at most six boxes |

**Using NCERT's figure** (`pipeline/tools/ncert.py`; tried on chapters 5 and 7):

1. `python3 pipeline/tools/ncert.py figures BIO12L 5` lists number, page and caption: 5.8 Replicating Fork, 5.14 The lac Operon. Chapter 7 gives 7.4 Structure of an antibody molecule.
2. `… fetch BIO12L 7 7.4 out.png` saves the picture: open it and note where each part lies.
3. `… svg BIO12L 7 7.4 --max 640` prints an `<svg viewBox="0 0 640 500">` holding the picture as part `art` (always on); Figure 5.8 gives viewBox `0 0 589 640`. Ask for a lettered figure by the start of its caption: `svg BIO12L 2 "2.3 (b)"`.
4. The artist adds parts inside that `<svg>`, in its viewBox units: a `hi` outline over a region, a pointer line, a `<text class="lb">` label, a transparent `<rect data-pick="heavy">` for a `pick` ask. `show` items reveal them as Sir names each part.
5. NCERT's printed labels are tiny on a phone and give the answer away. Cover each label you teach or ask with a white `<rect data-p="m1" data-on>` and write it again as a large label part: at least 15 × (viewBox width ÷ 400) units, so 24 at width 640.
6. A tall picture (5.8 is 589 × 640) fills the screen: crop it with the viewBox; keep the height under 0.6 of the width.

**What cannot be done well yet**
- Figures listed without a picture cannot be fetched (the tool stops): 1.3, 1.5, 1.9, 1.12, 1.14, 1.15, 4.10, 4.14, 4.17, 6.3, 6.4, 9.7, 11.4. Redraw the needed part as SVG.
- "Draw a labelled diagram of…" (118 past-year questions): the student draws line art, not NCERT's colour picture, and clean line art of an ovule or a sectional view is beyond a computed SVG. Teach the labels on NCERT's picture and say so in the plan.
- Two strands with bases exactly one under the other, a cut site, a shifting reading frame: two `write` lines only approximate it.
- A pedigree or Punnett square the student fills in: he can only tap parts of an SVG.

## 7. Reviewer's list

1. A scientific name not in italics, or a species name with a capital.
2. A term that is not NCERT's, or an American spelling (fetus).
3. 5′ and 3′ missing, typed with an apostrophe, or the direction reversed: polymerisation is only 5′→3′.
4. A cross with no gametes or no ratio; a ratio with no phenotypes named; a probability with no cross behind it.
5. Pedigree evidence that does not name the people (II-2, I-1, I-2); carrier chance of an unaffected child given as 1/2.
6. A swapped pair: B- and T-lymphocytes, homologous and analogous, blue and white colonies, phenylalanine and tyrosine, template and coding strand, GPP and NPP.
7. A number at the wrong stage or without its unit: 60,000–80,000 follicles at puberty; a birth rate with no "per deer per year".
8. Assertion–Reason: the lesson never tests whether R explains A; the answer line lacks the full option text.
9. "Any two" answered with four points on the copy, or an answer ending in "etc.".
10. A figure label visible before the ask that needs it; an NCERT picture with its printed labels left uncovered.
11. A redrawn figure that differs from the bank's page: P, Q, R on other parts, a band or curve moved, a pedigree symbol changed.
12. A sub-part missing its label (a), (b), (c), or the marks of the parts not adding up to the question's marks.
13. A stop codon counted as an amino acid; a codon strip not in threes.
14. A point, example or value that is neither in NCERT nor in the teachers' answer; a definition reworded.

## From the teachers' review (21 December 2026)

Subject teachers reviewed the first lessons. Their comments are rules now: `pipeline/rules/teacher-review.md` (rules version 2), with the full analysis in `docs/teacher-review-2026-12.md`. Every new lesson declares `"rules": 2`.

For every subject:
- **Length follows the marks.** 1 mark: at most 75 s of voice and 1 or 2 asks. 6 marks: at most 300 s and 4 or 5 asks. The first ask comes within 20 s.
- **Every ask earns a mark** or is the trap of the question. No warm-up asks. At most one ask in three is choose-one.
- **Short feedback.** After a right answer: one word and the reason, 6 s at most. After a wrong answer: one nudge of 7 s at most that points to a place on the board.
- **Everything Sir works out is written.** Each part ends with its exam answer in points, with the marks.
- **The paper's own options and letters** when a part is an MCQ. Sir names an option by its words and its letter.
- **Class 12 register.** The student is 17, a few weeks from the board exam. No childish stories; the book's term first, in the book's words.
- **A clean screen:** the figure, the lines being written, one card.

What the Biology teacher said, and what it means here:
- "A bit lengthy, lacks engagement, can be concise." Follow the budget; cut the story before the first ask.
- "Q2: on a wrong guess for the number of chains in an antibody it says correct." The player fault is fixed. Also: **no guessing ask on a plain fact** (how many chains, how many chromosomes). Let the student count or tap it on the figure.
- "Glitch in voice while tapping options." Clips are checked for cuts at the wrong sentence before a lesson is shared.
- Explanations in Q1 and Q3 were judged correct: keep the way a cross, a pedigree and a labelled figure are written.
