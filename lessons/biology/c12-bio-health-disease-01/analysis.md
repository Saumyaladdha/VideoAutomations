# Analysis: c12-bio-health-disease-01

Biology, Class 12 · Chapter 7, Human Health and Disease · 2 marks · teachers' bank Q4, page 22 ("Competency-Based Question – Diagram/Graph Based")

**Status: clear to plan.** The question is not ambiguous and is inside the syllabus (NCERT Class 12 Biology, Chapter 7, the paragraph on B-lymphocytes and Figure 7.4). The teachers' model answer has **no error**: every line was checked against NCERT (part 9). The copy below is their answer, word for word, in their order.

Four notes. None is an error and nothing is changed.

1. **Hyphen.** The teachers write "Antigen-binding site". NCERT prints the label in Figure 7.4 as "Antigen binding site" (no hyphen); the term is only in the figure, not in the chapter's text. Both are the same term and both earn the mark. The copy keeps the teachers' line. Choice for the planner: the large label re-written on NCERT's picture should use the same hyphenated form as the copy, so that one board does not show two spellings.
2. **Marks inside (b).** The bank gives [1] for the whole of (b), which holds three asks (R, the symbol, the cells). `question.json` puts that "1" on the first line of (b). A tick of 1 beside "R – Antigen-binding site." would tell the student that R alone earns the mark. Part 3 uses a sample split, ½ + ½, as the guide allows (section 2: "a split inside a part is our sample split").
3. **Pointer R ends in open space, on purpose.** On the bank's page it stops between the tips of the long and the short chain of the left arm, touching neither (measured in part 9). That is why the question says "region R" and the answer is a site, not a chain. The redrawn figure must keep this.
4. **NCERT's own Figure 7.4 has a pointer with no label** (right side: a line from the base of the right light chain straight down into empty space). The guide lists "pointer ending in empty space" as the trap of this pattern, so it cannot be left as it is (part 8).

## 1. Pattern and format

- **Pattern: `standard-diagram`** (group: Recall), as `question.json` marks it. The question shows the textbook's antibody diagram with letters in place of labels and asks for the labels, then for two facts tied to the same paragraph. It is not `graph-or-data-interpretation`: there is no data to read, only parts to name. It is not `direct-fact`: the facts are asked through the figure, and part (a) cannot be answered without reading the drawing.
- **Format: `diagram`** (guide section 4: standard-diagram → diagram; the student "picks a part, names a label, says what it does"). One difference from a "draw and label" question: here the student draws nothing in the exam. The copy is four written lines; the figure is the question's own figure, pinned at the top. The copy's layout is the guide's row "Competency (a) + (b) … Figure-based: 'P – Heavy chain; Q – Light chain'", 1 mark per part.
- **Why the bank calls it competency-based:** the concept is the structure of an antibody (NCERT: "four peptide chains, two small called light chains and two longer called heavy chains. Hence, an antibody is represented as H_2L_2"). The unfamiliar situation is the drawing: not NCERT's coloured cartoon with printed labels, but a bare line drawing in black and grey with only the letters P, Q, R. The student must (i) use "small" against "longer" to decide which chain is which, (ii) read where a pointer ends (on a chain, or at the open tip of an arm), and (iii) count the chains in the drawing to justify H_2L_2. Honest size of it: this is the lightest kind of competency question, one step away from recall.
- **Length:** 2 marks, so 80 to 165 s on the main path and 1 to 2 asks (`formats.md`; the Biology profile changes only the 1-mark row). The copy is 4 lines. `exam-first.md` suggests 6 to 8 lines for 2 marks; the teachers' answer has 4 and must not be padded (guide, reviewer's list 14: no point that is neither in NCERT nor in the teachers' answer).

## 2. Answer

- (a) **P – Heavy chain; Q – Light chain.**
- (b) **R – Antigen-binding site.** The molecule has two heavy and two light chains, so it is represented as **H_2L_2**. Antibodies are produced by **B-lymphocytes**.

## 3. The copy, line by line

The teachers' four lines, unchanged (part 9 checks that they equal `model_answer` and the bank's text).

| # | Block | Text on the board | Mark |
|---|---|---|---|
| 1 | `write` | `(a) P – Heavy chain; Q – Light chain.` | **1** |
| 2 | `write` | `(b) R – Antigen-binding site.` | **½** (sample) |
| 3 | `write`, `wrap` | `The molecule has two heavy and two light chains, so it is represented as H_2L_2.` | none |
| 4 | `write`, `wrap` | `Antibodies are produced by B-lymphocytes.` | **½** (sample) |

Marks: (a) 1 + (b) ½ + ½ = 2, the question's marks. The bank's own split is 1 + 1 by part.

Notes for the planner and the writer:
- The ½ on line 4 is earned by lines 3 and 4 together (the symbol and the cells). If the planner prefers the bank's split with no sample split, put a single "1" on line 4, when part (b) is complete; never on line 2.
- Line 1 is 37 characters and line 2 is 29: both fit a marked `write` (limit 40). Line 4 is 41 characters with its full stop, one over the limit, so it needs `wrap: true` (do not drop a word). Line 3 is 78 characters: `wrap`.
- Line 1 is one line, as the teachers write it, with the semicolon. P ½ + Q ½ is inside that one line.
- `H_2L_2` is typed with the underscore markup (`never_on_screen` rejects a plain "H2L2"). En dashes in "P – Heavy chain", a hyphen in "B-lymphocytes".
- Green for the name lines (1, 2) and for the last line; red only if the trap is written (part 5).
- **Not on the copy, said by Sir only:** the reason for (a). The question says "Identify", so no reason is written; Sir says NCERT's words while pointing: the two small chains are the light chains, the two longer ones are the heavy chains.
- No `given` block (the guide's worked examples for this subject have none, and nothing is given but the figure).

## 4. Concepts

1. **Structure of an antibody molecule** (NCERT, Chapter 7, section on acquired immunity; Figure 7.4): "Each antibody molecule has four peptide chains, two small called light chains and two longer called heavy chains. Hence, an antibody is represented as H_2L_2." In the figure the two heavy chains run the whole length of the Y (stem and arm); a light chain lies along the outside of each arm; the labelled "Antigen binding site" is at the tip of each arm, where a heavy and a light chain end together.
2. **Who makes antibodies** (same paragraph): "The B-lymphocytes produce an army of proteins in response to pathogens into our blood to fight with them. These proteins are called antibodies. The T-cells themselves do not secrete antibodies but help B cells to produce them."

What the student must already know: that an antibody is a protein made against a pathogen (an antigen), and that there are two kinds of lymphocytes, B and T.

**Cut** (not asked; each can be its own lesson): the types of antibodies (IgA, IgM, IgE, IgG), humoral against cell-mediated response, active and passive immunity, memory, the s–s bridges and the letters N and C printed in Figure 7.4, the four colours of that figure. Terms that are **not in NCERT's chapter** and must not appear on screen or in Sir's speech: variable region, constant region, paratope, epitope, plasma cell, disulphide bond, hinge, immunoglobulin (checked in part 9).

## 5. The trap

Two places, both in part (b), in the question's own words:

- **"Name the region R."** P and Q are "parts": their pointers end on a chain. R is a "region": its pointer ends at the open tip of the left arm, between the ends of the long and the short chain, on neither. A student who has just named two chains in (a) names a third chain for R ("light chain", because the grey chain is nearest) and loses that ½.
- **"Name the region R. Write the symbolic representation of this molecule and name the cells that produce it. [1]"** Three asks sit in one mark. The usual loss is not a wrong fact but a missing one: the student names R and stops, or writes R and B-lymphocytes and forgets H_2L_2. Sir names this when he reads the question: (b) wants three things.

Inside (a) the smaller trap is the word **heavy**: the heavy chain is the longer one (the whole length of the Y), not the thicker or the darker one. In the bank's drawing both chains have almost the same thickness, so only length decides.

The chapter's standing trap (guide section 5, row 7) is **B-cells against T-cells**; it lands on the last line. The bank's own Q3, printed on the same page, is built on that mistake: "Antibodies in our blood are produced by T-lymphocytes".

## 6. Real mistakes

Each can be a wrong option as written.

| # | The mistake | What the student writes | Why it happens |
|---|---|---|---|
| 1 | P and Q swapped | "P – Light chain; Q – Heavy chain" | reads "heavy" as the short, stout-looking outer chain and "light" as the long thin one; or remembers only that there are two kinds. Loses the whole of (a) |
| 2 | Q named by its place, not as a chain | "P – Heavy chain; Q – Antigen-binding site" | Q's pointer is on an arm, and the student remembers that antigens bind at the arms. The pointer ends on the middle of the short chain, not at the tip |
| 3 | R named as a chain | "R – Light chain" (or "R – Heavy chain") | the pointer comes in from the side of the grey chain; the student does not notice it stops in the gap at the tip. The word "region" is missed |
| 4 | Antigen and antibody mixed up | "R – Antigen" or "R – Antibody-binding site" | R is where the antigen binds; it is a site on the antibody, not the antigen itself |
| 5 | Chains miscounted or mislabelled in the symbol | "HL" (one heavy and one light, read from one arm), "H_2L" or "HL_2" (the Y read as one piece), "H_4" or "L_4" (from "four peptide chains") | the count is not made on the drawing: 2 long + 2 short |
| 6 | A type of antibody given as the symbol | "IgG" (or "Ig") | "symbolic representation" is taken to mean the name of the antibody. Past-year question `biology-ch07-q104` asks the same symbol directly: "Why is the structure of an antibody molecule represented as H_2L_2?" |
| 7 | The wrong cell | "T-lymphocytes" (also "helper T-cells", "macrophages", "mast cells") | T-cells help B-cells but do not secrete antibodies; macrophages phagocytose; mast cells release histamine in allergy. Past-year MCQ `biology-ch07-q014` uses exactly Macrophages, Helper T-Lymphocytes and Cytotoxic T-Cells as its wrong options |
| 8 | Part (b) left one-third or two-thirds done | only "R – Antigen-binding site." | three asks in one mark (part 5). Not an option; it is what Sir warns about while reading |

Strongest wrong options: for line 1, mistakes 1 and 2; for R, mistake 3 and "Antigen"; for the symbol, "HL" and "H_4"; for the cells, "T-lymphocytes" and "macrophages".

## 7. Where marks are won or lost

Mark-carrying lines: 1, 2 and 4 (line 3 feeds line 4's ½). With 2 marks the lesson has at most 2 asks, at least half the marked lines must be the student's, and the final answer always is.

| Line | Decision in it | Ask? | Fitting kinds |
|---|---|---|---|
| 1 · P and Q | which chain is heavy: the longer one | **Yes, first choice.** The whole mark of (a) rests on one decision, and the figure can answer it | `pick` on the question's drawing ("tap a light chain": right = either short grey chain; wrong = a long chain, the tip R), or an `mcq` whose wrong options are mistakes 1 and 2 |
| 2 · R | region, not a chain | Second candidate. Recall once the pointer is read correctly | `mcq`: Antigen-binding site / Light chain / Antigen |
| 3 · H_2L_2 | count the chains in the drawing | Third candidate; the only item of (b) the drawing itself can answer. If Sir does it, he counts on the figure: two long, two short | `tiles`: H_2L_2 / HL / H_4 / H_2L |
| 4 · B-lymphocytes | B against T | **Yes, second choice.** It is the last line of the copy (the final answer is always the student's) and the chapter's standing trap | `mcq` (with `bet`): B-lymphocytes / T-lymphocytes / Macrophages / Mast cells |

Recommended pair: an ask on line 1 and an ask on line 4; Sir writes line 2 after pointing at where pointer R stops, and line 3 after counting the chains aloud on the drawing. That makes 2 of the 3 marked lines the student's. The cap is two asks: an ask on line 2 or line 3 can only take the place of the one on line 1, never of the one on line 4.

Rules that bite here:
- A name is never on the board, on a figure label or in Sir's speech before the ask that needs it (guide section 1 and reviewer's list 10). "Heavy chain" and "Light chain" must not appear anywhere, NCERT's printed labels included, until line 1 is answered.
- The letters P, Q, R are the question and are always visible.
- When Sir reads the question he says (b) has three asks; he does not say what they are worth.
- No ask on what is already on the board: after line 3 is written, "how many heavy chains?" is spent.

## 8. Figures and tables

No table. Two figures, as `question.json` → `figure_needs` lists them.

### Figure A: the question's drawing (`figure: "antibody"`), an SVG computed in Python

Redrawn exactly from `data/sme-cbq/pages/biology/p022.png` (911 × 1287 px). Coordinates below are page pixels, measured in part 9 (± 2 px). Subtracting (250, 630) gives a viewBox of `0 0 400 240` (height 0.6 of width), in which the Y is centred on x = 204.

| Part (`data-p`) | From → to (page px) | Drawn as |
|---|---|---|
| `heavyL` left long chain | tip (378, 671) → elbow (445.5, 762) → bottom (445.5, 860) | one polyline, about 6 px wide, near black (#222), round ends |
| `heavyR` right long chain | tip (530, 671) → elbow (462.5, 762) → bottom (462.5, 860) | mirror image about x = 454 |
| `lightL` left short chain | tip (359, 685) → lower end (421, 745) | one straight line, grey (about #6e6e6e), a little thinner, lying outside the left arm and parallel to it |
| `lightR` right short chain | tip (549, 685) → lower end (487, 745) | mirror image |
| `tickL`, `tickR` | (415, 749)–(427, 742) and (483, 742)–(494, 749) | a short thin bar across the lower end of each grey chain, touching the long chain |
| `bars` | y = 772 and y = 781, from x = 448 to x = 460 | two thin cross-bars joining the two stems just below the elbows |
| `pP` + letter **P** | pointer (518, 825) → (467, 821); letter centred (528, 824) | thin line ending **on the stem of the right long chain** |
| `pQ` + letter **Q** | pointer (571, 723) → (534, 707); letter centred (582, 728) | thin line ending **on the right grey chain**, about one-third of the way down it |
| `pR` + letter **R** | pointer (333, 652) → (366, 674); letter centred (323, 644) | thin line ending **in the open gap at the tip of the left arm**: 12 px left of the long chain's tip, about 10 px above the grey chain's tip, touching neither |

- All of it is visible from the first frame, exactly as the bank prints it: it is the question. Nothing else: no colours, no names, no "s–s", no N or C.
- Tappable regions (`data-pick`), transparent and generous for a phone: `heavy` (both long chains), `light` (both short chains), `site` (a circle of radius about 22 around the end of pointer R, and the same at the right arm's tip). Either chain of a kind must count: the molecule has two of each.
- Hidden until the student has answered, then shown as Sir writes the copy line: an outline `hi` over the long chains with the label "Heavy chain", over the short chains with "Light chain", over the left tip with "Antigen-binding site". Label size at least 15 units at a 400-wide viewBox.
- For line 3 Sir counts on this drawing: `heavyL`, `heavyR` light up one after the other ("two"), then `lightL`, `lightR` ("two").
- The tick bars and the cross-bars are not named and not asked. They stay as the bank drew them (reviewer's list 11: a redrawn figure must not differ from the bank's page).

### Figure B: NCERT Figure 7.4, "Structure of an antibody molecule" (page 135)

`python3 pipeline/tools/ncert.py svg BIO12L 7 7.4 --max 640` → `<svg viewBox="0 0 640 500">` with the picture as part `art` (the picture is 871 × 681 px; scale 0.7348). Checked: the tool returns it.

What the picture shows: two orange heavy chains with blue tips (the full Y), a shorter light chain outside each arm (red base, yellow tip), "s–s" bridges, N at one arm's tip, C under each stem, and these printed labels (boxes in viewBox units, measured in part 9, to be confirmed by the artist on the picture):

| Printed label | Box (x0, y0, x1, y1) | In this lesson |
|---|---|---|
| "Antigen binding site" (left) | 31, 55, 220, 73 | **cover from the first frame**; re-write large, show when line 2 is written |
| "Antigen binding site" (right) | 390, 51, 579, 69 | same part: the molecule has two such sites |
| "Light chain" | 69, 240, 132, 277 | **cover from the first frame**; re-write large, show when line 1 is written |
| "Heavy chain" | 96, 369, 214, 387 | **cover from the first frame**; re-write large, show when line 1 is written |
| N; C, C; "s–s" | 124–143, 84–101; 269–353, 458–476 | not asked, not taught: leave as printed, Sir does not mention them |
| a pointer with **no label** (right) | a vertical line at x = 400.5 from y = 283 to y = 365 | see below |

- **The unlabelled pointer.** It starts at the base of the right light chain and ends in empty space. Either cover it, or (cleaner) use it: put the large "Light chain" label at its lower end, so the label has a true pointer and no patch is needed there.
- **The background is grey, not white** (sampled #dedee4 at the top left, #d1d2d3 beside "Heavy chain", #cbcbd0 at the top right, with a gradient). A white cover (`<rect data-p="m1" data-on>`, guide section 6 step 5) will show as a white plate. Size each plate to hold the large label that will be written on it, so it reads as a label card, not a hole.
- Large labels: at least 24 units at width 640 (guide: 15 × width ÷ 400). "Antigen-binding site" at that size is about 240 units wide: it fits above each arm (x 20 to 270 and 370 to 620) and nowhere else.
- **Sides differ between the two figures.** In the bank's drawing P and Q are on the right and R on the left; NCERT's "Heavy chain" and "Light chain" pointers are on the left. Do not add P, Q, R to NCERT's picture.
- **The four colours are not explained by NCERT.** Sir says only "long chain: heavy; short chain: light" and never names a colour's meaning (the terms for them are outside NCERT, part 4).
- Examiner's note on use: every mark is earned on Figure A, so every ask is on Figure A. Figure B is the confirmation ("this is the Y in your book, Figure 7.4") after a name is won; nothing on it may show a name earlier. With 80 to 165 s it gets one short visit, or the planner may leave it for the end card. It is not needed to earn any mark.

## 9. Checks

Facts and wording, run from the project root (`python3 bio_hd01_checks.py <project root>`):

```python
# Checks for c12-bio-health-disease-01 (antibody molecule, 2 marks)
import json, re, subprocess, sys
root = sys.argv[1]
q = json.load(open(root + '/lessons/biology/c12-bio-health-disease-01/question.json'))

# 1. marks add up
marks = {'(a)': 1, '(b)': 1}
print('marks on the copy:', marks, 'sum =', sum(marks.values()), '| question marks =', q['marks'], '| equal:', sum(marks.values()) == q['marks'])
sample = {'P': 0.5, 'Q': 0.5, 'R': 0.5, 'H_2L_2 + B-lymphocytes': 0.5}
print('sample split:', sample, 'sum =', sum(sample.values()))

# 2. chain count behind H_2L_2
heavy, light = 2, 2
print('chains: heavy', heavy, '+ light', light, '=', heavy + light, 'peptide chains -> H_%dL_%d' % (heavy, light))

# 3. the copy is the teachers' answer, word for word
copy = [
 '(a) P – Heavy chain; Q – Light chain.',
 '(b) R – Antigen-binding site.',
 'The molecule has two heavy and two light chains, so it is represented as H_2L_2.',
 'Antibodies are produced by B-lymphocytes.',
]
model = [m['line'] for m in q['model_answer']]
print('copy == model_answer lines:', copy == model)
bank = open(root + '/data/sme-cbq/raw/biology.md', encoding='utf-8').read()
joined_a = copy[0]
joined_b = ' '.join(copy[1:]).replace('H_2L_2', 'H₂L₂')
print('(a) found in bank text:', joined_a in bank, '| (b) found in bank text:', joined_b in bank)

# 4. length of each board line (markup removed): 40 for a marked write, 110/130 with wrap
def shown(s): return s.replace('_', '')   # H_2L_2 is shown as four characters
for s in copy:
    n = len(shown(s))
    print('%3d chars  %s  %s' % (n, 'fits a plain marked line (<= 40)' if n <= 40 else 'needs wrap', s))

# 5. every fact against NCERT Class 12 Biology, Chapter 7
txt = subprocess.run([sys.executable, root + '/pipeline/tools/ncert.py', 'text', 'BIO12L', '7'], capture_output=True, text=True).stdout
facts = {
 'B-lymphocytes produce antibodies': 'The B-lymphocytes produce an army of proteins in response to pathogens into our blood to fight with them. These proteins are called antibodies.',
 'T-cells do not secrete antibodies': 'The T-cells themselves do not secrete antibodies but help B cells to produce them.',
 'four chains, light = small, heavy = longer': 'Each antibody molecule has four peptide chains, two small called light chains and two longer called heavy chains.',
 'H2L2': 'Hence, an antibody is represented as H₂L₂.',
 'Figure 7.4 is the antibody': 'A cartoon of an antibody is given in Figure 7.4.',
 'humoral': 'Because these antibodies are found in the blood, the response is also called as humoral immune response.',
 'T-lymphocytes mediate CMI': 'The T-lymphocytes mediate CMI.',
 'mast cells release histamine (not antibodies)': 'Allergy is due to the release of chemicals like histamine and serotonin from the mast cells.',
}
for k, v in facts.items():
    print('NCERT has  [%s]: %s' % (k, v in txt))
for w in ['antigen binding site', 'antigen-binding site', 'variable region', 'constant region', 'paratope', 'epitope', 'plasma cell', 'disulphide', 'immunoglobulin', 'hinge']:
    print('NCERT ch 7 text contains %-24r: %s' % (w, w in txt.lower()))
```

Output:

```
marks on the copy: {'(a)': 1, '(b)': 1} sum = 2 | question marks = 2 | equal: True
sample split: {'P': 0.5, 'Q': 0.5, 'R': 0.5, 'H_2L_2 + B-lymphocytes': 0.5} sum = 2.0
chains: heavy 2 + light 2 = 4 peptide chains -> H_2L_2
copy == model_answer lines: True
(a) found in bank text: True | (b) found in bank text: True
 37 chars  fits a plain marked line (<= 40)  (a) P – Heavy chain; Q – Light chain.
 29 chars  fits a plain marked line (<= 40)  (b) R – Antigen-binding site.
 78 chars  needs wrap  The molecule has two heavy and two light chains, so it is represented as H_2L_2.
 41 chars  needs wrap  Antibodies are produced by B-lymphocytes.
NCERT has  [B-lymphocytes produce antibodies]: True
NCERT has  [T-cells do not secrete antibodies]: True
NCERT has  [four chains, light = small, heavy = longer]: True
NCERT has  [H2L2]: True
NCERT has  [Figure 7.4 is the antibody]: True
NCERT has  [humoral]: True
NCERT has  [T-lymphocytes mediate CMI]: True
NCERT has  [mast cells release histamine (not antibodies)]: True
NCERT ch 7 text contains 'antigen binding site'  : False
NCERT ch 7 text contains 'antigen-binding site'  : False
NCERT ch 7 text contains 'variable region'       : False
NCERT ch 7 text contains 'constant region'       : False
NCERT ch 7 text contains 'paratope'              : False
NCERT ch 7 text contains 'epitope'               : False
NCERT ch 7 text contains 'plasma cell'           : False
NCERT ch 7 text contains 'disulphide'            : False
NCERT ch 7 text contains 'immunoglobulin'        : False
NCERT ch 7 text contains 'hinge'                 : False
```

Reading of the output: the copy equals the teachers' answer and the bank's text; marks add to 2; every fact of the answer is in NCERT's chapter text (B-lymphocytes produce antibodies; two small light chains and two longer heavy chains; H_2L_2). "Antigen binding site" is not in the chapter's text: it is the printed label of Figure 7.4, read from the fetched picture (`ncert.py fetch BIO12L 7 7.4`). None of the outside terms is in the chapter.

Positions on the bank's page and on NCERT's figure (`pipeline/.venv/bin/python bio_hd01_measure.py data/sme-cbq/pages/biology/p022.png fig74.png`; PyMuPDF reads the pixels):

```python
import sys, pymupdf
page, fig = sys.argv[1], sys.argv[2]

def load(p):
    pm = pymupdf.Pixmap(p)
    if pm.alpha: pm = pymupdf.Pixmap(pm, 0)
    if pm.n != 3: pm = pymupdf.Pixmap(pymupdf.csRGB, pm)
    return pm
def px(pm, x, y):
    i = y*pm.stride + x*pm.n
    s = pm.samples
    return s[i], s[i+1], s[i+2]
def bbox(pm, x0, y0, x1, y1, test):
    xs, ys = [], []
    for y in range(y0, y1):
        for x in range(x0, x1):
            if test(*px(pm, x, y)): xs.append(x); ys.append(y)
    return (min(xs), min(ys), max(xs), max(ys), len(xs)) if xs else None

# ---- bank page p022: the question's drawing ----
pm = load(page)
print('bank page', pm.width, pm.height)
X0, Y0, X1, Y1 = 290, 620, 630, 880
dark = lambda r,g,b: max(r,g,b) < 70
grey = lambda r,g,b: 85 <= r <= 135 and abs(r-g) < 12 and abs(g-b) < 12
ink  = lambda r,g,b: max(r,g,b) < 200
print('all ink bbox      ', bbox(pm, X0, Y0, X1, Y1, ink))
print('dark (long chains)', bbox(pm, 370, 665, 540, 870, dark))
print('grey left chain   ', bbox(pm, 340, 670, 430, 760, grey))
print('grey right chain  ', bbox(pm, 480, 670, 570, 760, grey))
# stems: scan a row through the stem and through the hinge
for y in (800, 772, 780, 760, 850, 858, 862):
    row = [x for x in range(420, 500) if dark(*px(pm, x, y))]
    runs, st = [], None
    for x in range(420, 501):
        d = x < 500 and dark(*px(pm, x, y))
        if d and st is None: st = x
        if not d and st is not None: runs.append((st, x-1)); st = None
    print('row y=%d dark runs' % y, runs)
# top of each long chain and each short chain: first row with ink in a column band
def top(test, x0, x1, y0, y1):
    for y in range(y0, y1):
        xs = [x for x in range(x0, x1) if test(*px(pm, x, y))]
        if xs: return (sum(xs)/len(xs), y)
def bottom(test, x0, x1, y0, y1):
    for y in range(y1, y0, -1):
        xs = [x for x in range(x0, x1) if test(*px(pm, x, y))]
        if xs: return (sum(xs)/len(xs), y)
print('left long chain tip  ', top(dark, 365, 400, 660, 700))
print('right long chain tip ', top(dark, 510, 545, 660, 700))
print('left grey tip        ', top(grey, 345, 375, 670, 710))
print('right grey tip       ', top(grey, 535, 565, 670, 710))
print('left grey lower end  ', bottom(grey, 395, 430, 700, 760))
print('right grey lower end ', bottom(grey, 480, 515, 700, 760))
print('stems bottom         ', bottom(dark, 430, 480, 800, 875))
# letters and pointers
print('letter R bbox', bbox(pm, 300, 630, 340, 660, dark))
print('letter Q bbox', bbox(pm, 565, 715, 600, 745, dark))
print('letter P bbox', bbox(pm, 515, 810, 545, 840, dark))
thin = lambda r,g,b: max(r,g,b) < 150
print('pointer R bbox', bbox(pm, 328, 648, 372, 678, thin))
print('pointer Q bbox', bbox(pm, 536, 700, 576, 728, lambda r,g,b: max(r,g,b) < 80))
print('pointer P bbox', bbox(pm, 470, 815, 522, 830, thin))

# ---- NCERT Figure 7.4 ----
f = load(fig)
W, H = f.width, f.height
k = 640 / W
print('\nNCERT 7.4 px', W, H, ' scale to viewBox 640:', round(k, 4), ' height', round(H*k, 1))
black = lambda r,g,b: max(r,g,b) < 90
regions = {
 'Antigen binding site (left)':  (30, 55, 315, 105),
 'Antigen binding site (right)': (515, 50, 805, 100),
 'Light chain':                  (80, 318, 180, 388),
 'Heavy chain':                  (118, 492, 292, 532),
 'N':                            (160, 105, 196, 138),
 'C (left)':                     (364, 624, 400, 658),
 'C (right)':                    (446, 624, 482, 658),
 'stray pointer (right, no label)': (538, 385, 552, 505),
}
for name, (x0, y0, x1, y1) in regions.items():
    b = bbox(f, x0, y0, x1, y1, black)
    vb = tuple(round(v*k, 1) for v in b[:4])
    print('%-32s px %s  viewBox %s' % (name, b[:4], vb))
for name, (x, y) in {'background near top-left label': (20, 85), 'background near Heavy chain label': (100, 540),
                     'background near right pointer': (600, 450), 'background top-right': (810, 80),
                     'heavy chain (orange)': (385, 480), 'heavy chain tip (blue)': (225, 190),
                     'light chain tip (yellow)': (175, 215), 'light chain base (red/pink)': (270, 330)}.items():
    print('%-34s rgb %s  #%02x%02x%02x' % ((name, px(f, x, y)) + px(f, x, y)))
```

Output:

```
bank page 911 1287
all ink bbox       (319, 639, 588, 862, 4723)
dark (long chains) (376, 671, 532, 861, 2581)
grey left chain    (356, 670, 429, 750, 611)
grey right chain   (480, 671, 569, 750, 629)
row y=800 dark runs [(443, 448), (460, 465)]
row y=772 dark runs [(443, 448), (460, 465)]
row y=780 dark runs [(443, 448), (460, 465)]
row y=760 dark runs [(441, 447), (461, 467)]
row y=850 dark runs [(443, 448), (460, 465)]
row y=858 dark runs [(443, 448), (460, 465)]
row y=862 dark runs []
left long chain tip   (378.0, 671)
right long chain tip  (530.0, 671)
left grey tip         (359.5, 670)
right grey tip        (549.5, 683)
left grey lower end   (415.0, 750)
right grey lower end  (493.0, 750)
stems bottom          (454.0, 861)
letter R bbox (319, 640, 327, 648, 46)
letter Q bbox (578, 723, 587, 733, 48)
letter P bbox (525, 820, 532, 829, 39)
pointer R bbox (333, 652, 366, 674, 45)
pointer Q bbox (536, 708, 571, 723, 6)
pointer P bbox (470, 821, 518, 825, 56)

NCERT 7.4 px 871 681  scale to viewBox 640: 0.7348  height 500.4
Antigen binding site (left)      px (42, 75, 299, 99)  viewBox (30.9, 55.1, 219.7, 72.7)
Antigen binding site (right)     px (531, 70, 788, 94)  viewBox (390.2, 51.4, 579.0, 69.1)
Light chain                      px (94, 327, 179, 377)  viewBox (69.1, 240.3, 131.5, 277.0)
Heavy chain                      px (131, 502, 291, 526)  viewBox (96.3, 368.9, 213.8, 386.5)
N                                px (169, 114, 195, 137)  viewBox (124.2, 83.8, 143.3, 100.7)
C (left)                         px (366, 624, 398, 648)  viewBox (268.9, 458.5, 292.4, 476.1)
C (right)                        px (449, 624, 480, 648)  viewBox (329.9, 458.5, 352.7, 476.1)
stray pointer (right, no label)  px (545, 385, 545, 497)  viewBox (400.5, 282.9, 400.5, 365.2)
background near top-left label     rgb (222, 222, 228)  #dedee4
background near Heavy chain label  rgb (209, 210, 211)  #d1d2d3
background near right pointer      rgb (211, 211, 213)  #d3d3d5
background top-right               rgb (203, 203, 208)  #cbcbd0
heavy chain (orange)               rgb (245, 129, 31)  #f5811f
heavy chain tip (blue)             rgb (0, 173, 239)  #00adef
light chain tip (yellow)           rgb (37, 34, 31)  #25221f
light chain base (red/pink)        rgb (237, 22, 80)  #ed1650
```

Reading of the output:
- Stems: dark runs at x = 443–448 and 460–465 on every row from y = 772 to 858, so two stems 6 px wide with centres 445.5 and 462.5, ending at y ≈ 860. At y = 760 the runs widen (441–447, 461–467): the elbows are at y ≈ 762.
- Tips of the long chains: (378, 671) and (530, 671), mirror images about x = 454.
- Grey chains: tips at about (359, 685) and (549, 685), lower ends at about (421, 745) and (487, 745). The script's "grey" boxes are a few pixels generous because the soft edges of the dark lines also read as grey; the tips were confirmed on a 3× enlargement of the page.
- Pointer R spans (333, 652) to (366, 674): its end is 12 px left of the long chain's tip (378, 671) and above the grey tip (359, 685): in the gap, on neither chain. Pointer P ends at x ≈ 467 beside the right stem (460–465) at y ≈ 821: on the heavy chain's stem. Pointer Q's inner end, about (534, 707) on the 3× enlargement, touches the right grey chain, whose centre line is at x ≈ 527 and outer edge at x ≈ 531 at that height (the script's strict threshold catches only the darkest pixels of this thin line).
- NCERT figure: label boxes and background colours as listed in part 8. The "Light chain" and "Heavy chain" boxes include the start of their pointer lines; the "N" box touches the chain's outline.

Sources checked:
- Question and answer: `data/sme-cbq/raw/biology.md` (Q4, lines 736–748) and the page image `data/sme-cbq/pages/biology/p022.png`, read by eye: figure, letters, parts, marks and solution agree with `question.json`.
- NCERT Class 12 Biology, Chapter 7: `python3 pipeline/tools/ncert.py text BIO12L 7 --grep antibod` (the paragraph beginning "The B-lymphocytes produce an army of proteins…"), and Figure 7.4 fetched and read (labels: Antigen binding site × 2, Light chain, Heavy chain, N, C, C, s–s).
- Past-year bank `data/pyq-bank/out/biology.json`: `biology-ch07-q014` (cells producing antibodies, MCQ), `biology-ch07-q104` (why H_2L_2), and four "draw and label an antibody" questions (`q191`, `q192`, `q194`, `q259`), used only as evidence for the mistakes in part 6. No year or source goes into the lesson: it shows "Competency-based question · teachers' bank".

## 10. Words a student may not know

| Word | Meaning, in NCERT's terms |
|---|---|
| Antibody | a protein produced by B-lymphocytes in response to pathogens, to fight with them |
| Antigen | what the body responds to: "living or dead microbes or other proteins" to which antibodies are produced |
| Peptide chain | one chain of the protein; an antibody molecule has four |
| Heavy chain | each of the two longer chains of an antibody (H) |
| Light chain | each of the two small chains of an antibody (L) |
| Antigen-binding site | the tip of each arm of the Y, where the antigen binds; an antibody molecule has two |
| H_2L_2 | the symbol of an antibody molecule: two heavy chains and two light chains |
| B-lymphocytes | the lymphocytes that produce antibodies; T-lymphocytes help them but do not secrete antibodies |
| Symbolic representation | writing the molecule with letters and numbers, as H_2L_2 |
