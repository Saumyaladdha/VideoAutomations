# Plan · c12-bio-biotech-principles-01 (rules version 2)

This plan matches the built lesson (`make_lesson.py` writes `lesson.json` and prints the word budget).

**Budget (R6), stated first**

| | Allowed | Planned |
|---|---|---|
| Marks | 2 (1 + 1) | |
| Voice on the main path | 120 s at most | about 90 s (233 words at 2.6 words a second) |
| Asks | exactly 2 | 2 |
| First ask | within 20 s | at about 14 s |
| Longest talk without an ask | 45 s at most | about 38 s (between the asks); 37 s after ask 2 |
| Line after a right answer | 15 words | 12 and 15 words |
| Wrong-answer nudge | 18 words, ends "phir socho" | 16 words at most |
| End | 10 s | about 8.5 s (22 words) |

The lesson is kept well under the limit on purpose: the Biology teacher's first comment was "a bit lengthy, can be concise".

## Marks table

| Mark step | Marks | Who | How |
|---|---|---|---|
| (a) "Palindromic sequences" | ½ | **student** | ask 1: picks another such sequence out of three (builds each partner strand and reads it 5′→3′); Sir then shows the same test on the question's own site |
| (a) "restriction endonuclease (EcoRI)" | ½ | Sir | a plain fact (which enzyme has this site): told and written, not asked (R7) |
| (b) inspects the length, binds to its recognition sequence | ½ | Sir | shown on the figure (a line runs along the DNA, then the enzyme sits on the site), then written |
| (b) cuts each strand at specific points, leaves sticky ends | ½ | **student** | ask 2: judges two students' cuts; neither is EcoRI's. The real cuts then appear, the pieces part and show the sticky ends |

Both decisions that carry a mark are the student's. One ask in each part.

## The exam copy (planned first; the teachers' order and words)

```
row    "AAGCTT: partner strand, 5′→3′"  "AAGCTT"                         (appears with the answer of ask 1)
row    "Upper strand, 5′→3′"  "GAATTC"                                   (Sir shows the same test on the question's site)
row    "Lower strand, 5′→3′"  "GAATTC"
point  n "(a)"  head "Palindromic sequences"                             mark ½
       text "The sequence of base pairs reads the same on the two strands when the orientation of reading is kept the same."
write  "Trap: not one strand read backwards"                             red
point  head "Restriction endonuclease (EcoRI)"                           mark ½
       text "It recognises this specific palindromic nucleotide sequence in the DNA."
write  "5′– G | AATTC –3′"                                               green (appear with the answer of ask 2)
write  "3′– CTTAA | G –5′"                                               green
write  "Rule: cut a little away from the centre, between the same two bases on the opposite strands"   blue, wrap
point  n "(b)"  head "Recognition sequence"                              mark ½
       text "The enzyme inspects the length of a DNA sequence and binds to its recognition sequence."
point  head "Sticky ends"                                                mark ½
       text "It cuts each of the two strands at specific points in their sugar-phosphate backbones and leaves sticky ends."
```

Marks ½ + ½ + ½ + ½ = 2. The two sentences of (b) are the teachers' answer word for word; the heads of (a) are the teachers' two names; the sentences under them are NCERT's. The end card shows these four points as the model answer (`"end": {"answer": true}`).

## Scene by scene

| Section (part) | Scene | Tell / ask | What Sir says or shows | Written on the board | Ask: kind, prompt | Options (✓ / the mistake each catches) | Why this ask, here |
|---|---|---|---|---|---|---|---|
| intro | | tell (13 words) | Board 2026, 2 marks: part (a) asks the name of these two strands | question screen | | | |
| 1 · (a) Read both strands | s01 | tell (7 words) | "The name comes only from reading both strands." Sir sets the task; he does not read out the printed letters | question card, "What are such sequences called?" highlighted; figure `strands`; both printed strands underlined | | | The lesson opens with Sir, not with an ask |
| | s02 | **ask 1** at about 14 s | "Now three new sequences; only the upper strand of each is given. Which one is another such sequence?" | | `tiles` · `compute` · "Which is another such sequence? Tap one of 3 (upper strand, 5′→3′)." | GATTAG (one strand that reads the same backwards, the MALAYALAM idea: mistake 2; its partner reads CTAATC) · **AAGCTT ✓** (its partner, 5′→3′, is AAGCTT too) · GAAGAA (a repeat; its partner reads TTCTTC) | The step that earns "palindromic": the student carries out the test. Nothing about the test is written before the ask. With the answer: the row "AAGCTT: partner strand, 5′→3′ · AAGCTT" |
| | s03 | tell (50 words) | The same test on the question's own site (the arrows, "read 5′→3′", the glowing 5′ end, two rows); so it is a palindromic sequence, in the book's words; the trap with NCERT's own word example (MALAYALAM); then the enzyme | two rows · point (a) Palindromic sequences ½ · red trap line · point Restriction endonuclease (EcoRI) ½ | | | R11: the book's term in the book's words. The enzyme's name is a fact, so it is told |
| 2 · (b) Where EcoRI cuts | s04 | **ask 2** | A dashed line runs along the DNA (inspects the length), the enzyme outline sits on the six base pairs (binds). "Then it cuts both strands. Two students, Riya and Aman, wrote the cuts like this: whose cuts are right?" | figure `cut` with both students' cuts drawn; two status lines; the `students` block: Riya `5′– G | AATTC –3′` / `3′– C | TTAAG –5′`, Aman `5′– GAA | TTC –3′` / `3′– CTT | AAG –5′` | `two` · `compare-answers` · "Whose cuts are EcoRI's cuts? Tap Riya, Aman or Neither." | Riya (one straight cut; her lower cut is between C and T: mistake 4) · Aman (the centre of the site: mistake 5) · **Neither ✓** | The decision behind "leaves sticky ends". Neither the real cut nor the rule is on screen before the ask. With the answer: both real cuts on the figure, "Each strand is cut between G and A", the two cut strands written in green |
| | s05 | tell (60 words) | Heading "Why sticky ends form". The rule in NCERT's words; the two pieces move apart; the overhanging stretches are named sticky ends; the two exam points of (b), one sentence each | the rule line; labels "sticky end" on both overhangs; point (b) Recognition sequence ½ · point Sticky ends ½ | | | R10: the part ends with its exam answer in points |
| end | | tell (22 words) | Check a palindrome on both strands, 5′→3′; a cut between the same two bases gives sticky ends (the card names DNA ligase) | two remember points; "Next: DNA ligase joins the sticky ends."; the end card with the model answer | | | R8: 10 s at most |

## The outsider test (R7): what each ask needs from the chapter

- **Ask 1** needs: what "such sequences" are (the same on both strands, each read 5′→3′), base pairing (A with T, G with C) to build the partner strand, and that the partner is read from its own 5′ end. Only the upper strands are shown; nothing about the test is on the screen. Someone who has not studied the chapter cannot build a partner strand, and is drawn to GATTAG (it "reads the same" backwards) or to the repeat GAAGAA. The first version of this ask (read the lower strand; two tiles) failed the independent ask review: the hook and the prompt pointed to the right tile.
- **Ask 2** needs: EcoRI cuts between G and A on each strand, a little away from the centre, between the same two bases on the opposite strands. Neither the cut nor the rule is on the screen. An outsider has no reason to reject Riya's straight cut or Aman's centre cut; both look tidy.

## Explain-before-ask

- **Ask 1:** Sir says only that the name comes from reading both strands. The test itself is the student's chapter knowledge; Sir shows it on the question's own site straight after the answer (s03).
- **Ask 2:** the enzyme is shown inspecting and binding; Sir says it cuts both strands. Where it cuts is the student's chapter knowledge; the reason is taught straight after (s05).

## Taps

Each prompt says what to tap: "Tap one of 3" (three tiles in one row) and "Tap Riya, Aman or Neither." (three buttons). At 360×640 both students' lines sit fully above the card.

## Bridges

- After ask 1 → s03: "Ab question ki site…" (the test the student just used, now on the question's own strands), then the name.
- s03 → s04: the last sentence of s03 names EcoRI; s04 opens "Part (b): EcoRI…".
- After ask 2 → s05: "Rule: …" (the reason for the answer just given), then the pieces separate.

## Variety

`python3 pipeline/steps/step03_plan/variety.py` was run and `lessons/VARIETY.md` read. This is the first lesson of the chapter, so no chapter rule can clash.

| Choice | Value | Why |
|---|---|---|
| hook | `predict` | "Two strands, one name. Predict first: which other sequence earns the same name?" It does not say how the strands read (`surprise` was already used by a Biology lesson and gave a warning) |
| opening | `predict-first` | the student acts in the second scene |
| skeleton | `exam-copy` | fixed |
| exam | `copy-on-board` | fixed |
| ending | `next-topic-link` (the least used) | DNA ligase joins the sticky ends: the next step of the chapter. `recap-trap` is the most used and gave a warning |
| ask 1 | `tiles` · `compute` (a staple) | the student builds each partner strand and reads it 5′→3′ |
| ask 2 | `two` · `compare-answers` | two real wrong drawings of the cut, and "Neither" |

- **Signature interaction:** `two`. The first plan used `pick` (tap where the lower strand is cut). `compare.py` stops it: `pick` is already in all three other Biology lessons (budget 1 in 2). `two` is also better for the outsider test, because the upper cut and the rule no longer have to be shown before the ask.
- **Choose-one asks:** one (`two`), the limit for two asks.
- **Positions:** tell, ask, tell, ask, tell. The other Biology lessons ask at different points and open differently.

## Class 12 register

No story. The "scene" is the question's own sequence, drawn base under base. The three sequences of ask 1 are checked in `make_lesson.py` (complement, read backwards). The only example is NCERT's own (MALAYALAM), used for one sentence. Riya and Aman are two students' answers, introduced by name in Sir's sentence.

## Parts

`parts`: (a) 1 mark, (b) 1 mark. Part (b) played alone starts with one carried line ("From (a): palindromic sequence; enzyme EcoRI") and one sentence.

## Figures (computed, `fig_ecori.py`)

- `strands`: parts `dna` (on from the start), then in s03, after ask 1: `arrU` (upper arrow), `labU` (the words "read 5′→3′"), `arrL` (lower arrow and its words), `end5` (glow behind the lower 5′).
- `cut`: parts `joined` (on from the start), `scan`, `enz`, `cutR` and `cutA` (Riya's and Aman's cuts, named below the DNA), `cutU`, `cutL` (the real cuts), `apart`, `st1`, `st2`.
- Colours: G blue, A green, T crimson, C gold (the same in both figures; every base also carries its letter), the enzyme and the reading arrows purple, the students' cuts orange, the real cut red, sticky ends green.
- Nothing covers anything: every label, arrow and cut mark has its own free space in every state. `fig_ecori.py` checks this itself (no two boxes within 7 units, nothing outside the figure) and stops if it fails. No blank boxes, no icons.

## Length

233 words on the main path: 90 s by the words, about 1.5 minutes. The student's own time comes on top.

## Needs

None. Everything planned is in the player.
