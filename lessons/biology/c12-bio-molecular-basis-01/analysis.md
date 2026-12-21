# Analysis: c12-bio-molecular-basis-01

Biology · Class 12 · Chapter 5 Molecular Basis of Inheritance · teachers' bank Q2 (page 14) · Assertion–Reason · 1 mark

**Status of the question and the teachers' answer:** the question is clear, inside the syllabus and has one answer. I checked the bank's page image (`data/sme-cbq/pages/biology/p014.png`) against `question.json`: the wording, the four options and the solution match word for word. **No error found in the teachers' model answer.** Every sentence of it is NCERT's own sentence (see Checks). Two notes, neither an error:

1. **Order.** The teachers print "Correct option" first and the explanation after it. The subject guide (section 2, Assertion–Reason) builds the copy the other way round: verdict on A, verdict on R, the corrected fact, then the option line with the mark. The copy below follows the guide's order and keeps every word of the teachers' sentences.
2. **Enzyme name.** The Reason and NCERT say "DNA-dependent DNA polymerases"; the teachers' explanation shortens it to "DNA polymerases". Both are right. The copy keeps the teachers' wording.

## 1. Pattern and format

- **Pattern: `misconception-check`** (Reasoning group). Two statements are given and the student must judge each. The Reason is NCERT's own sentence with one thing swapped: the direction.
- **Format: `assertion-reason`.** The copy is: Check A · Check R · the corrected fact (there is no "does R explain A" step, because R is false) · the answer with the option's full text. The one mark sits on the answer line.
- **Why it is competency-based.** It is not a memorised reason. The student must use one idea, "DNA-dependent DNA polymerases catalyse polymerisation only in one direction, that is 5′→3′", on a statement that looks exactly like the textbook line and sounds like a perfect explanation of A. A student who remembers only "polymerase works in one direction only" accepts R and marks (A). Only a student who knows which direction, and can see on the replicating fork why that direction forces one new strand to be made in pieces, reaches (C).
- **The unfamiliar part:** the textbook sentence is turned into a false statement that would still "explain" the Assertion if it were true.

## 2. Answer

**Correct option: (C) Assertion (A) is true, but Reason (R) is false.**

A is true: on one template strand replication is discontinuous. R is false: DNA polymerases catalyse polymerisation only in the 5′→3′ direction, not 3′→5′.

## 3. The copy, line by line

Total 1 mark. Five blocks, inside the 3 to 6 lines a 1-mark copy allows.

| # | Block | Content | Pen | Mark |
|---|---|---|---|---|
| 1 | `row` | label "A" · text "True" | | |
| 2 | `row` | label "R" · text "False" | | |
| 3 | `point` | head "Only in the 5′→3′ direction" · text "DNA polymerases catalyse polymerisation only in the 5′→3′ direction." | | |
| 4 | `point` | head "Continuous and discontinuous synthesis" · text "Because of this, replication is continuous on the template with 3′→5′ polarity and discontinuous on the template with 5′→3′ polarity. The discontinuous fragments are later joined by DNA ligase." | | |
| 5 | `write`, `wrap: true` | "Correct option: (C) Assertion (A) is true, but Reason (R) is false." | green | **1** |

Marks: 1 (on block 5) = 1, the question's marks.

Notes for the writer:
- The `text` of blocks 3 and 4 and the whole of block 5 are the teachers' sentences, unchanged. The two heads are ours: the head of block 3 is the corrected direction, the head of block 4 uses the two labels of NCERT Figure 5.8 ("Continuous synthesis", "Discontinuous synthesis").
- Block 4's text is 193 characters (limit 200). If it looks heavy on a phone, split the last sentence into its own point: head "DNA ligase", text "The discontinuous fragments are later joined by DNA ligase." That makes six blocks, still inside the limit. Do not shorten the sentences.
- Block 5 is 67 characters: one wrapped `write`. `checks.py` rule 6 needs the letter and the full text of the option on the copy.
- True prime marks (′, U+2032) and the arrow (→) everywhere: `5′→3′`, `3′→5′`. No apostrophes.
- Red pen only for the trap: the wrong direction in R (best shown as a mark on the question card, not as an extra line of the copy).
- No summary line after the answer, no underlined keyword.

## 4. Concepts

1. **The polymerase adds in one direction only.** DNA-dependent DNA polymerases catalyse polymerisation only in the 5′→3′ direction. The new strand always grows at its 3′ end.
2. **The two template strands have opposite polarity,** so at one replicating fork the same rule gives two results: on the template with 3′→5′ polarity the new strand grows towards the fork without a break (continuous); on the template with 5′→3′ polarity it has to be made in fragments, away from the fork (discontinuous). DNA ligase joins the fragments later.

The student must already know: the two chains of DNA have anti-parallel polarity (if one is 5′→3′, the other is 3′→5′); every chain has a 5′ end and a 3′ end; what a template strand is; how the four Assertion–Reason options are worded.

## 5. The trap

The trap is the last five characters of the Reason: **"only in the 3′→5′ direction"**.

NCERT's sentence is "The DNA-dependent DNA polymerases catalyse polymerisation only in one direction, that is 5′→3′." The Reason keeps every word and swaps the direction. A student reads "only in the … direction", recognises the textbook sentence and marks R true. Because a one-direction rule really is the cause of discontinuous replication, R then also looks like the correct explanation, and the student marks (A).

What makes the swap easy to miss: both 3′→5′ and 5′→3′ appear in the true explanation. The **template** on which replication is continuous has 3′→5′ polarity; the **new strand** is polymerised 5′→3′. A student who mixes the polarity of the template with the direction of polymerisation finds "3′→5′" familiar and lets it pass.

## 6. Real mistakes

| # | What the student does | Wrong answer it produces |
|---|---|---|
| 1 | Reads R as the textbook line ("polymerase works only in one direction") and does not check the arrow. Then sees that it explains A. | **(A)** Both true, R is the correct explanation. The commonest wrong answer. |
| 2 | Mixes the template's polarity with the direction of polymerisation: "the template is 3′→5′, so the enzyme works 3′→5′." Marks R true on purpose. | **(A)**, and in the explanation writes "polymerisation is in the 3′→5′ direction". |
| 3 | Marks R true by mistake 1, but does not see the link between a one-direction enzyme and fragments; treats them as two separate facts. | **(B)** Both true, R is not the correct explanation. |
| 4 | Thinks "replication is semiconservative, both strands are copied the same way", or thinks both new strands are made in fragments; so "on one of the template strands" looks wrong. Accepts R. | **(D)** A is false, R is true. |
| 5 | Gets (C) but swaps the templates in the explanation: "continuous on the template with 5′→3′ polarity, discontinuous on the template with 3′→5′ polarity." | Right option, wrong reason. In a "which template" ask this is the wrong choice: the template with 3′→5′ polarity named as the discontinuous one. |
| 6 | Corrects R wrongly: "DNA polymerase can polymerise in both directions", or names the wrong enzyme for joining: "the fragments are joined by DNA polymerase". | Right option, false corrected fact: "both directions" / "DNA polymerase" in place of "5′→3′" / "DNA ligase". |

Also a format slip, not a concept mistake: writing only "(C)" without the option's text. The teachers write "Correct option: (C) Assertion (A) is true, but Reason (R) is false."

## 7. Where marks are won or lost

The mark is on one line, the answer line, and it is decided by one judgement: the verdict on R. A's verdict is the easy one.

The subject's profile allows 1 to 2 asks for 1 mark (the format allows three at most). In order of value:

1. **Verdict on R (must be an ask).** This is the trap, and it is the decision that separates (C) from (A). Its wrong choices are mistakes 1, 2 and 6. It fits a `catch` on the question card (the student taps the piece of R that is wrong: the direction, against "only", "DNA-dependent DNA polymerases" and "one of the template strands"), or a direct question on the direction in which the new strand grows. `catch` is unused in the library so far (0 of 5 in `lessons/VARIETY.md`); the planner decides.
2. **The answer line (the mark-carrying line, always the student's).** The four printed options; (A), (B) and (D) are mistakes 1, 3 and 4. Ask it only if the board does not already make it mechanical: with "A True" and "R False" both written, the option is obvious from the lines above. The planner can ask it before the second row is written, or let the R ask and this one be the lesson's two asks with a confidence bet on this one.
3. **Verdict on A (Sir's, or a third ask only if the planner drops one above).** For a student of this chapter A is plainly true; the guide says two asks when one statement is plainly true. If asked, it belongs on the figure (`pick`: on which template is the new strand made in pieces?), with mistake 5 as the wrong tap.

There is no "does R explain A" ask here: R is false, so the link does not arise. Sir can say in one sentence that the corrected R (5′→3′) is exactly why A is true; that is the teachers' "Because of this".

Sir writes: the reason sentences of blocks 3 and 4.

Cut: Meselson and Stahl, semiconservative replication, origin of replication, the rate of polymerisation, transcription. None is asked.

## 8. Figures and tables

**The question prints no figure. No table is needed.** The lesson needs one figure: NCERT Class 12 Biology **Figure 5.8 "Replicating Fork"** (page 91).

- Source: `python3 pipeline/tools/ncert.py svg BIO12L 5 5.8 --max 640` gives `<svg viewBox="0 0 589 640">` with the picture as part `art`. I fetched and opened it: the parental duplex is at the top, the fork opens downward.
- What the picture shows (measured on the image, in viewBox units; the artist should confirm by rendering):

| Thing in NCERT's picture | Where | Meaning |
|---|---|---|
| Parental strands (blue), parallel | x ≈ 252 and x ≈ 315, y 29 to 300 | printed "5′" above the left one (box x 233–252, y 14–31), "3′" above the right one (x 321–341, y 12–28) |
| Fork junction | y ≈ 300 | the strands part here |
| Left template (blue) | from (252, 300) down to (57, 570) | its lower end is printed "3′" (x 27–46, y 557–573): read in the direction the fork moves, this template has **3′→5′** polarity |
| Right template (blue) | from (315, 300) down to (511, 570) | its lower end is printed "5′" (inside box x 467–540, y 565–621): this template has **5′→3′** polarity |
| New strand on the left (red), one unbroken arrow | from (98, 602) up to (252, 388), arrowhead at the top near y 399 | printed "5′" at its lower end (x 85–105, y 607–623), "3′" at its tip (inside box x 251–292, y 329–383): grows towards the fork |
| New strand on the right (red), three arrows | y 348–419, 430–509, 525–600 (x 286→335, 347→401, 416→468), arrowheads at the lower end of each (y ≈ 408, 498, 589) | printed "5′" at the top (same box x 251–292), "3′" at the bottom: each fragment grows away from the fork |
| Printed labels | "Template DNA (parental strands)" x 331–552, y 196–249; "Continuous synthesis" x 12–157, y 368–420; "Discontinuous synthesis" x 395–576, y 368–420; "Newly synthesised strands" x 165–392, y 561–608 | all too small for a phone, and three of them give the answer away |

- **Crop.** The picture is 589 × 640, too tall. Keep the height under 0.6 of the width: a viewBox near `0 275 589 353` holds the junction and both arms. The top of the parental duplex and its printed 5′, 3′ fall outside, so those two end labels are written again, large, beside the two strands just above the junction.
- **Our parts on top** (label size at least 15 × 589 ÷ 400 ≈ 22 units):
  - the 5′ and 3′ ends of the two template strands, large (four labels);
  - the two new strands. NCERT's red strands carry their arrowheads and their 5′, 3′ labels inside the picture, so they cannot be shown without the answer. Cover the inside of the fork with a white mask (roughly the triangle (284, 306), (73, 566), (497, 566), carried down to the lower edge) and redraw the strands as our own parts on the same lines: one unbroken line on the left, three pieces on the right;
  - an arrowhead on each new strand and piece, and the 5′, 3′ ends of the new strands, as separate parts;
  - tags "Continuous synthesis" and "Discontinuous synthesis" (NCERT's words), large, with white covers over the small printed ones;
  - a mark at the two gaps between the fragments (near (341, 425) and (408, 517)) with the label "DNA ligase".
- **What must NOT be visible before which ask:**
  - Before the ask on R (the direction): no arrowhead on any new strand, and no 5′ or 3′ on the new strands. The template's 5′ and 3′ ends may be visible: they are the structure the student reasons from.
  - Before any ask on A (which template gets the pieces): the tags "Continuous synthesis" and "Discontinuous synthesis" and the right-hand strand's gaps.
  - "DNA ligase" appears only when Sir says the last sentence of block 4.
  - NCERT's small printed labels stay covered from the start.
- The figure must agree with the copy: continuous on the template with 3′→5′ polarity (the left one), discontinuous on the template with 5′→3′ polarity (the right one), every new strand and fragment 5′→3′.
- A limit to state in the plan: two antiparallel strands cannot be shown by `write` lines; the direction lives on the figure only.

## 9. Checks

**Facts against NCERT** (`python3 pipeline/tools/ncert.py text BIO12L 5 --grep discontinuous`), one paragraph, which carries the whole answer:

> "In addition to DNA-dependent DNA polymerases, many additional enzymes are required to complete the process of replication with high degree of accuracy. For long DNA molecules, since the two strands of DNA cannot be separated in its entire length (due to very high energy requirement), the replication occur within a small opening of the DNA helix, referred to as replication fork. The DNA-dependent DNA polymerases catalyse polymerisation only in one direction, that is 5′→3′. This creates some additional complications at the replicating fork. Consequently, on one strand (the template with polarity 3′→5′), the replication is continuous, while on the other (the template with polarity 5′→3′), it is discontinuous. The discontinuously synthesised fragments are later joined by the enzyme DNA ligase (Figure 5.8)."

| Line | Checked against | Result |
|---|---|---|
| A: replication on one of the template strands is discontinuous | "on the other (the template with polarity 5′→3′), it is discontinuous" | true |
| R: polymerisation only in the 3′→5′ direction | "only in one direction, that is 5′→3′" | false |
| Teachers: "only in the 5′→3′ direction" | same sentence | correct |
| Teachers: continuous on the template with 3′→5′ polarity, discontinuous on the template with 5′→3′ polarity | "Consequently, on one strand (the template with polarity 3′→5′), the replication is continuous, while on the other (the template with polarity 5′→3′), it is discontinuous" | correct, not swapped |
| Teachers: "fragments are later joined by DNA ligase" | "later joined by the enzyme DNA ligase" | correct |
| Anti-parallel strands | "The two chains have anti-parallel polarity. It means, if one chain has the polarity 5′→3′, the other has 3′→5′." (`--grep anti-parallel`) | used in Concepts (the NCERT table stores this sentence with apostrophes; the copy uses true prime marks) |
| Figure 5.8 | fetched and opened (`ncert.py fetch BIO12L 5 5.8`): labels "Template DNA (parental strands)", "Continuous synthesis", "Discontinuous synthesis", "Newly synthesised strands"; ends as in the table of section 8 | agrees with the text |
| Bank page | `data/sme-cbq/pages/biology/p014.png` opened | question, options and solution match `question.json` |

Words that are NOT in NCERT Chapter 5 (number of paragraphs found: Okazaki 0, lagging 0, leading strand 0, primer 0, helicase 0): keep them off the screen and out of the copy (guide, reviewer's list 14). NCERT writes both "replication fork" (text) and "Replicating Fork" (figure caption).

**Python** (the options, a small model of the fork, the lengths of the copy lines, the teachers' words):

```python
import json, re, sys
q = json.load(open(sys.argv[1]))

# ---- 1. the four options: which one survives "A true, R false"
A_true, R_true = True, False          # verdicts from NCERT (paragraph quoted above)
R_explains_A = None                   # not defined when R is false
truth = {"(A)": A_true and R_true and R_explains_A is True,
         "(B)": A_true and R_true and R_explains_A is False,
         "(C)": A_true and not R_true,
         "(D)": (not A_true) and R_true}
for o in q["question"]["options"]:
    print(o[:3], truth[o[:3]], "|", o[4:])
ans = [o for o in q["question"]["options"] if truth[o[:3]]]
assert len(ans) == 1 and ans[0].startswith("(C)")
assert q["model_answer"][0]["line"] == "Correct option: " + ans[0]
print("answer line matches option (C) of the question, word for word: True")

# ---- 2. a small model of the fork: a polymerase adds a nucleotide only at a free 3' end
# The parental duplex lies along positions 0..N-1. Strand T1 reads 3'->5' in the direction the fork moves
# (its 3' end is at position 0); strand T2 is antiparallel, so it reads 5'->3' in that direction.
# A new strand is antiparallel to its template. The fork opens positions 0, 1, 2 ... one after another.
def new_strand_pieces(template_polarity_along_fork, N=12, step=4):
    pieces = []                                     # each piece: list of positions in the order they are added
    opened = 0
    while opened < N:
        lo, opened = opened, min(N, opened + step)  # the fork opens `step` more positions
        if template_polarity_along_fork == "3'->5'":
            # new strand runs 5'->3' the same way the fork moves: its 3' end faces the fork, so it just grows
            if not pieces: pieces.append([])
            pieces[0] += list(range(lo, opened))
        else:
            # new strand must run 5'->3' AWAY from the fork: every newly opened stretch needs a fresh start
            pieces.append(list(range(opened - 1, lo - 1, -1)))
    return pieces
for pol in ("3'->5'", "5'->3'"):
    p = new_strand_pieces(pol)
    kind = "continuous" if len(p) == 1 else "discontinuous"
    grows = "towards the fork" if p[0][0] < p[0][-1] else "away from the fork"
    print(f"template with polarity {pol}: {len(p)} piece(s) -> {kind}; each piece is built 5'->3', {grows}")
assert len(new_strand_pieces("3'->5'")) == 1 and len(new_strand_pieces("5'->3'")) == 3

# ---- 3. the copy: lengths against the player's limits
def n(s): return len(re.sub(r'[*_{}^]', '', s))
copy = [
 ("row A  text", "True", 44), ("row R  text", "False", 44),
 ("point 1 head", "Only in the 5′→3′ direction", 48),
 ("point 1 text", "DNA polymerases catalyse polymerisation only in the 5′→3′ direction.", 200),
 ("point 2 head", "Continuous and discontinuous synthesis", 48),
 ("point 2 text", "Because of this, replication is continuous on the template with 3′→5′ polarity and discontinuous on the template with 5′→3′ polarity. The discontinuous fragments are later joined by DNA ligase.", 200),
 ("answer line (wrap)", "Correct option: (C) Assertion (A) is true, but Reason (R) is false.", 110),
]
for name, text, lim in copy:
    print(f"{n(text):4d} / {lim:<4d} {'ok ' if n(text) <= lim else 'LONG'} {name}")

# ---- 4. the teachers' words are kept
ma = " ".join(l["line"] for l in q["model_answer"])
for piece in ("DNA polymerases catalyse polymerisation only in the 5′→3′ direction.",
              "Because of this, replication is continuous on the template with 3′→5′ polarity and discontinuous on the template with 5′→3′ polarity.",
              "The discontinuous fragments are later joined by DNA ligase.",
              "Correct option: (C) Assertion (A) is true, but Reason (R) is false."):
    print("in the teachers' answer, word for word:", piece in ma)
# ---- 5. prime marks and arrows are the true characters
txt = q["question"]["text"] + ma
print("prime U+2032:", txt.count("′"), "| apostrophes:", txt.count("'") + txt.count("’"), "| arrow U+2192:", txt.count("→"))
print("marks:", q["marks"], "| marks on the copy:", 1)
```

Output:

```
(A) False | Both Assertion (A) and Reason (R) are true and Reason (R) is the correct explanation of Assertion (A).
(B) False | Both Assertion (A) and Reason (R) are true, but Reason (R) is not the correct explanation of Assertion (A).
(C) True | Assertion (A) is true, but Reason (R) is false.
(D) False | Assertion (A) is false, but Reason (R) is true.
answer line matches option (C) of the question, word for word: True
template with polarity 3'->5': 1 piece(s) -> continuous; each piece is built 5'->3', towards the fork
template with polarity 5'->3': 3 piece(s) -> discontinuous; each piece is built 5'->3', away from the fork
   4 / 44   ok  row A  text
   5 / 44   ok  row R  text
  27 / 48   ok  point 1 head
  68 / 200  ok  point 1 text
  38 / 48   ok  point 2 head
 193 / 200  ok  point 2 text
  67 / 110  ok  answer line (wrap)
in the teachers' answer, word for word: True
in the teachers' answer, word for word: True
in the teachers' answer, word for word: True
in the teachers' answer, word for word: True
prime U+2032: 8 | apostrophes: 0 | arrow U+2192: 4
marks: 1 | marks on the copy: 1
```

The question has no number to compute. The model of the fork is a logic check of the teachers' second sentence: with a polymerase that adds only at a 3′ end, the template with 3′→5′ polarity gives one unbroken new strand and the template with 5′→3′ polarity gives pieces. It agrees with NCERT and with Figure 5.8.

Figure 5.8 positions (section 8) were measured from the fetched image with a short pixel scan (blue = template, red = new strands, dark = printed labels), scaled 600 px → 589 viewBox units.

## 10. Words a student may not know

| Word | Meaning, in NCERT's sense |
|---|---|
| Template strand | the parental strand of DNA on which a new strand is built |
| Polarity (5′ end, 3′ end) | the direction of a polynucleotide chain: one end is 5′, the other 3′ |
| Anti-parallel | the two chains of DNA run in opposite directions: if one is 5′→3′, the other is 3′→5′ |
| Polymerisation | joining nucleotides one after another into a chain |
| DNA-dependent DNA polymerase | the main enzyme of replication: it uses a DNA template to catalyse the polymerisation of deoxynucleotides |
| Replication fork | the small opening of the DNA helix within which replication occurs |
| Continuous / discontinuous | made as one unbroken strand / made in fragments |
| DNA ligase | the enzyme that joins the discontinuously synthesised fragments |
