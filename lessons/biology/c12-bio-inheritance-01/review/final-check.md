# Final check: c12-bio-inheritance-01 (Biology, 4 marks, thalassemia pedigree)

Reviewer did not write the lesson. State judged: `lesson.json` of 21 Dec 2026 18:41, `index.html` 18:59, screenshots 19:01 to 19:03 (the screenshots are newer than the lesson, so they show the current state). Four asks: mcq, tiles, sort, mcq. No confidence step. No cartoon faces in any figure.

## The genetics, recomputed

- Pedigree in `question.json`: I-1 (male) and I-2 (female) unaffected; their children II-1 (male, unaffected), II-2 (female, affected), II-3 (male, unaffected); II-4 (female, unaffected, married in); children of II-3 and II-4: III-1 (male, affected), III-2 (female, unaffected). 8 people, 2 affected. The drawn figure matches.
- Recessive: II-2 is affected and both parents are not, so both parents carry a hidden allele. Right.
- X-linked test: an affected daughter is XaXa, one Xa comes from the father's only X, so the father would be XaY and affected. I-1 is unaffected, so not X-linked. Checked in Python over every father and mother genotype: an affected daughter is possible only with an affected father; the mother can be a carrier; a brother gets the father's Y, so he need not be affected. "father" is the only option that must be affected.
- Punnett square Aa × Aa (Python): AA, Aa, Aa, aa, so 1 : 2 : 1. Affected = 1/4 (25%). Carrier given unaffected = 2 of 3 = 2/3. The wrong options are the real mistakes: 1/2 (all four cells counted), 1/3 (AA counted instead of Aa), 3/4 (chance of being unaffected).
- Sort against the pedigree: II-3 = Aa (unaffected, son III-1 is aa), III-1 = aa (affected), I-1 = Aa (unaffected, daughter II-2 is aa), II-4 = Aa (unaffected, son III-1 is aa), II-1 = AA or Aa (unaffected child of Aa × Aa, no child shown). All five are right and each has one box only.
- Board answers for (a), (b), (c) are the teachers' model answer word for word. Marks 1 + 1 + (1 + ½ + ½) = 4.

## Every ask

| Scene | Kind | On the board and said before it | Verdict | Why |
|---|---|---|---|---|
| s02 | mcq, 3 options | Question with "evidence" and "justify" highlighted; the bare pedigree and its legend. Sir: the marks are for the evidence; which fact proves recessive? | pass | All three options are true facts of this pedigree; "Only 2 of 8 are affected" draws anyone who thinks rare means recessive. Choosing the proof needs the chapter and is the mark of (a). The reason is written only after the answer. |
| s04 | tiles, 3 | Pedigree, II-2 pulsing, the line "Test: suppose the recessive gene is on X". The rule about a daughter's X is not yet said or drawn. | pass | Mother, father or brother cannot be chosen without knowing where a daughter's two X come from. It is the justification the mark of (b) is for. The X figure and the verdict come after. |
| s06 | sort, 5 people into aa, Aa, "AA or Aa" | Pedigree without genotypes, the line "A = normal allele · a = thalassemia allele". "Carriers" was said in (a), but not Aa. | pass | Carrier = Aa and the uncertain II-1 need the chapter. III-1 into aa is the one easy card. It is the genotype mark of (c), and II-1 sets up the trap. Genotype labels appear on the figure only after the sort. |
| s09 | mcq, 4 fractions | Pedigree with genotypes (II-1 = "AA or Aa"), the line "I-1 × I-2 is also Aa × Aa"; the square, the ratio and 1/4 were written in s08. Sir: "the same square". | pass | The trap of the question. Everything on the screen points an outsider to 1/2 (two of four cells, or two genotypes). 2/3 is nowhere on screen before the answer; the section title "Why 2/3" is listed in the steps menu only after it has been reached (checked in the player: "Steps so far"). |

Wording: every prompt can be understood without the voice; s02, s04 and s09 give the count of choices. Praise is a word and the reason (11 words at most). Every nudge is 13 to 16 words and ends "phir socho". Hinglish uses the book's terms (carrier, heterozygous, homozygous recessive, autosomal, X-linked). On screen everything is English; no Devanagari, no draft tag.

Earlier review (`review/ask-review-1.md`), its four fixes:
1. s04 "mother" nudge no longer names the other parent: applied with the wording given.
2. s02 nudges no longer repeat the right option; both now say "look at the generation above an affected child": applied.
3. s04 prompt is a question without a blank, with the count ("Gene on X: which relative of II-2 must be affected? Tap one of the 3."): applied, shorter than suggested, clear with the board line above it.
4. s02 prompt has the count: applied.

## Screens

Looked at all four contact sheets of `360x640-wrong`, the three of `1280x720`, one of `390x844`, and single screenshots for every ask as it opens, the two figures and the end screens.

No screen fault that belongs to this lesson. In detail:

- Asks: `360x640-wrong/03_ask-s02.png`, `11_ask-s04.png`, `20_ask-s06.png`, `30_ask-s09.png`, `1280x720/21_ask-s09.png`: the pedigree stays fully visible above the card, all options are complete, only the options, tiles and cards look tappable, the question is one tap away (page icon in the header).
- Figures: the pedigree is a clean textbook pedigree; genotype labels sit clear of the lines and of each other (`360x640-wrong/25_3-1-s07.png`, `28_3-2-s08.png`). The X figure has no faces: square, circles and chromosomes with letters (`17_2-1-s05.png`). The 2/3 figure: four cells, aa crossed, "3 cells left, 2 of them Aa, = 2/3" (`36_4-0-s10.png`).
- Exam copy: (a), (b) and each line of (c) are written with their marks (`09_1-1-s03.png`, `17_2-1-s05.png`, `28_3-2-s08.png`, `36_4-0-s10.png`).
- End: `360x640-wrong/37_end.png`, `390x844/25_end.png`, `1280x720/25_end.png`: no line is cut at the right edge; the model answer block has (a), (b), (c) complete with "Marks: 4 of 4" and can be copied as it stands; both remember lines are whole.

Passing frames and shared-player items (not faults of this lesson, nothing for the writer to do):

- `360x640-wrong/26_3-2-s08.png`, `390x844/17_3-2-s08.png`, `390x844/23_3-3-ask.png`: for a moment as a new heading comes in, the "Earlier boards" pill lies on row I of the pedigree, and in the first of these the tail "= aa)" of the genotype line shows under the status line. The next screenshot of each (`27_3-2-s08.png`, `390x844/18_3-2-s08.png`) is clean. The pill is in `pipeline/KNOWN-ISSUES.md`.
- `37_end.png` and both `25_end.png`: the top edge of the end card hides the yellow XP chip. Shared player, known.
- The genotype line of (c) written in s07 is not caught in any screenshot during the lesson (the test runs at 3x and s07 is 4 s); it is complete in the model answer at the end. From the layout it is written in free space under the status line.

## The numbers

- `python3 pipeline/steps/step05_validate/validate.py c12-bio-inheritance-01`: PASS, 0 errors, 0 warnings; pattern T A:mcq T A:tiles T A:sort T T A:mcq T; 33 clips. Voice on the main path 123 s of 210 allowed; first ask at 13 s; longest talk 37 s; 4 asks (3 or 4 allowed).
- `compare.json`: 0 errors, 2 variety warnings (the device "next-step" on a sort; same ending as c12-bio-health-disease-01).
- `test/360x640-wrong/report.json`, `test/1280x720/report.json`, `test/390x844/report.json`: finished true; errors, overflow, hidden, sizeChanges, figure, tapWarnings all empty. Wrong-first run: each ask found, wrong then right, 20 XP; the other two runs 40 XP.
- Speech check in `status.json`: 0 wrong, 0 unchecked. Note from the voice step: clip `s06_ok` is slow (1.92 words a second, 6.5 s for a praise line whose limit is 6 s); inside the pace limits, not worth a re-record on its own.
- Choose-one count: 2 mcq of 4 asks, which the validator accepts; the tiles ask is also one tap, so only the sort makes the student build. Acceptable here because each of the three taps is a reason, not a fact.

## Fixes

None needed. Optional polish, none of which misleads a student as it stands:

1. s02, nudge for "A son and a daughter affected" says "Ye fact part (b) ka hai", but the evidence that earns (b) is the affected daughter with an unaffected father, not both sexes being affected. Safer wording (18 words, one clip `s02_w` for that option to record again): hi "Ye sirf sex batata hai, dominant ya recessive nahi; affected child ke upar wali generation dekho, phir socho." en "That only tells the sex, not dominant or recessive; look at the generation above an affected child, think again."
2. s09, nudge for 1/3 says "square me carrier genotype kaunsa hai", but the square is above the screen while the card is open (all three sizes). Point to what is visible instead (one clip): hi "Teen cells sahi hain; pedigree me carrier parents ka genotype dekho, wahi count karo, phir socho." en "Three cells is right; look at the genotype of the carrier parents in the pedigree and count that one, think again."
3. End, remember line 1: at 1280x720 the fraction 1/2 drops alone to a second line (`1280x720/25_end.png`). Shorten to "Unaffected child of Aa × Aa: carrier {2/3}, not {1/2}" (drop "= "). No voice change.
4. s06 prompt: add the count, "Put each of the 5 people in the box of their genotype." No voice change.

Verdict: PASS
