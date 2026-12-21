# Analysis · c12-bio-inheritance-01

Biology, Class 12 · Chapter 4, Principles of Inheritance and Variation · teachers' bank Q5, page 12 (`data/sme-cbq/pages/biology/p012.png`) · Case-Based Question · 4 marks (1 + 1 + 2)

**Verdict on the teachers' answer: no error found.** Every line of the model answer was re-derived (Python, section 9) and every fact checked against NCERT Class 12 Biology, Chapter 4. The question is clear, complete and inside the syllabus. Nothing in the teachers' wording needs to change.

Four things the planner and the writer must know. None of them is an error.

1. **The stem gives the verdict away.** It says "Thalassemia is an autosome-linked recessive blood disease". So "Recessive" in (a) and "Autosomal" in (b) are not discoveries. The mark in each part is for the evidence: the people in the pedigree who prove it. Sir must not present the two verdicts as a surprise.
2. **(a) asks for "one evidence"; the teachers' line gives two** (II-2 with parents I-1 and I-2; "similarly" III-1 with parents II-3 and II-4). The line stays as the teachers wrote it. The first evidence alone earns the mark. The second is not waste: it is what fixes II-3 and II-4 as Aa in (c).
3. **In (c) the bracket "(both are unaffected but have an affected son, III-1 = aa)" explains II-3 and II-4 only.** The reason for I-1 = Aa is the last sentence of (a): he is an unaffected parent of II-2 = aa. Sir says this aloud when he writes I-1 = Aa. The teachers also use A and a without a key; Sir says "A normal allele, a thalassemia allele" when the first genotype appears on the pedigree. No extra line is added to the copy.
4. **The bank marks (c) as [2] for the whole part.** The split 1 + ½ + ½ below is our sample split (guide, section 2).

## 1. Pattern and format

- **Pattern: `graph-or-data-interpretation`** (Interpretation group), as `question.json` says. Every part is answered by reading a figure: the pedigree. The guide's row for this pattern fits exactly: the student does a `pick` on the figure (a person), then names what it shows. Part (c) has a `procedure-or-format` piece inside it (the cross Aa × Aa with its ratio), but the question as a whole is a figure to read.
- **Format: `case`.** Three labelled sub-parts (a), (b), (c), marks per sub-part, with the pedigree as the section's figure. The cross inside (c) is a `table` block (a Punnett square), not a second format.
- **Why it is competency-based.** NCERT prints no thalassemia pedigree. Its Figure 4.14 shows myotonic dystrophy and sickle-cell anaemia, and it leaves the rest to the class: "design pedigrees for characters linked to both autosomes and sex chromosome". The student must use three textbook ideas on a family he has never seen:
  - a recessive trait can appear in a child of two unaffected parents;
  - a father gives his only X to every daughter;
  - Mendel's law of segregation, Aa × Aa → 1 AA : 2 Aa : 1 aa.
  
  Each claim has to name a person (II-2, I-1, III-1). The last ask needs one more step that no textbook cross shows: the same 1 : 2 : 1 square read for a child who is already known to be unaffected, which gives 2/3 and not 1/2.

## 2. Answer

- (a) **Recessive.** II-2 is affected although both her parents, I-1 and I-2, are unaffected.
- (b) **Autosomal.** The affected daughter II-2 has an unaffected father, I-1; in X-linked recessive inheritance he would be affected.
- (c) **I-1 = Aa; II-3 = Aa; II-4 = Aa.** Probability that the next child of II-3 and II-4 is affected = **1/4 (25%)**. Probability that II-1 is a carrier = **2/3**.

## 3. The copy, line by line

The teachers' model answer in their order and their words, laid out as board blocks. The pedigree stays pinned at the top as the section's figure. Lengths are checked in section 9.

```
fig    pedigree (the question's figure, pinned; genotype labels hidden)

point  n "(a)" head "Recessive"                                          green, mark "1"
       text "II-2 is affected although both her parents (I-1 and I-2) are unaffected; similarly III-1 is affected though both parents (II-3 and II-4) are unaffected. So the parents must be carriers."

point  n "(b)" head "Autosomal"                                          green, mark "1"
       text "The affected daughter II-2 has an unaffected father (I-1)."
point  head "Not X-linked recessive"
       text "In X-linked recessive inheritance, an affected daughter must receive the defective X from her father, who would then also be affected."

write  "(c) I-1 = Aa; II-3 = Aa; II-4 = Aa"                              green, mark "1"
write  "(both are unaffected but have an affected son, III-1 = aa)"      wrap
table  title "II-3 (Aa) × II-4 (Aa)"   cols ["Gametes", "A", "a"]
       rows [["A", "AA", "Aa"], ["a", "Aa", "aa"]]
       foot "AA, Aa: unaffected · aa: affected"
write  "Aa × Aa → 1 AA : 2 Aa : 1 aa"
write  "So the probability of an affected child = {1/4} (25%)"           wrap, green, mark "½"
write  "II-1 is unaffected, so he is AA or Aa from an Aa × Aa cross"     wrap
write  "Probability of being a carrier = {2/3}"                          green, mark "½"
```

Marks: (a) 1 + (b) 1 + (c) 1 + ½ + ½ = 4.

Notes on the layout:

| Block | Teachers' answer | What was done |
|---|---|---|
| (a) point | two sentences: the evidence, then "So the parents must be carriers." | Both kept in one point text (185 characters, limit 200), so the copy stays at ten blocks. |
| (b) second point | the X-linked sentence | The head "Not X-linked recessive" is ours; the text is the teachers' sentence, unchanged. |
| (c) table | none: the teachers write the cross in one line | Added, unmarked, because the guide lays a cross out as a Punnett `table` with the gametes (reviewer's list, item 4: a cross with no gametes). The teachers' ratio line follows it unchanged. |
| (c) table foot | not in the teachers' answer | Names the phenotypes so that the ratio is not left without them (reviewer's list, item 4). It can be dropped if the screen is crowded; Sir then says it. |
| 1/4 line | "so the probability of an affected child = 1/4 (25%)" | 51 characters, so it is a wrapped line. |
| A separate "Given" block | none | None on the copy (guide, section 2: the teachers write none). |

The Punnett square is the same for both crosses in the family: I-1 × I-2 and II-3 × II-4 are both Aa × Aa. One table serves the 1/4 and the 2/3.

## 4. Concepts

1. **Reading a pedigree.** Two unaffected parents with an affected child means the trait is recessive and both parents are carriers (heterozygous, Aa). An affected daughter with an unaffected father rules out X-linked recessive, because a daughter always gets her father's only X.
2. **The monohybrid cross Aa × Aa** (law of segregation): gametes A and a from each parent, offspring 1 AA : 2 Aa : 1 aa. A probability is counted over the cells that are still possible: all four for an unborn child (1/4 affected), only three for a child who is known to be unaffected (2/3 carrier).

What the student must already know: the pedigree symbols of NCERT Figure 4.13 (square male, circle female, filled affected); how people are numbered (Roman numeral for the generation, number from the left); dominant and recessive alleles; homozygous and heterozygous; that a male is XY and a female XX.

## 5. The trap

- **Main trap: "What is the probability that II-1 is a carrier?"** II-1 is drawn as an open square: he is already known to be unaffected. So aa is ruled out and only three cells of the square remain, 1 AA and 2 Aa. The answer is 2/3. Students read the ratio 1 : 2 : 1 straight off and write 2/4 = 1/2. The guide names this as the chapter's usual trap: "carrier chance 2/3, not 1/2".
- **Second trap: "Justify using the pedigree."** Both II-2 and III-1 prove "recessive", but only II-2 proves "autosomal". III-1 is an affected son of unaffected parents, and that is exactly what an X-linked recessive trait also gives (mother a carrier). The evidence for (b) must be the affected daughter and her father.
- **Third trap: "the next child".** Each child is a fresh Aa × Aa cross. That III-1 is already affected changes nothing: the chance is still 1/4.

## 6. Real mistakes

| # | Where | The mistake | The wrong answer it produces |
|---|---|---|---|
| 1 | (c), II-1 | Reads 2 Aa out of all four cells; does not remove aa although II-1 is unaffected | carrier chance = 1/2 (50%) |
| 2 | (b) | Gives III-1 as the evidence: "the affected son has unaffected parents, so it is autosomal" | The verdict is right but the evidence proves nothing, since X-linked recessive fits II-3, II-4 and III-1 too (X^{A}Y × X^{A}X^{a} → X^{a}Y). No mark. |
| 3 | (c), genotypes | Treats II-3 like II-1: an unaffected child of carriers, so "AA or Aa" | II-3 = AA or Aa (or plain AA). Wrong: his affected son III-1 = aa fixes him as Aa. |
| 4 | (c), genotypes | "Unaffected means normal": writes the unaffected parents as AA | I-1 = AA. Then II-2 could never be aa, and the next child's chance comes out as 0. |
| 5 | (c), next child | "One of their two children is affected", or "one is already affected, so the next will be normal" | 1/2, or 0, in place of 1/4 |
| 6 | (c), next child | Answers for an unaffected child, or multiplies by 1/2 for a son | 3/4, or 1/8 |
| 7 | (a), (b) | Copies the stem: "It is recessive because thalassemia is an autosome-linked recessive disease", with no person named | No mark: the question says "from the pedigree" and "using the pedigree". |
| 8 | (c), genotypes | Writes X-linked symbols out of habit from haemophilia questions | I-1 = X^{A}Y, II-4 = X^{A}X^{a}: contradicts the student's own answer to (b) |

Mistakes 1, 2, 3 and 5 are the strongest wrong options. All the numbers are checked in section 9.

## 7. Where marks are won or lost

Five lines carry marks: "Recessive" (1), "Autosomal" (1), the three genotypes (1), 1/4 (½), 2/3 (½). For 4 marks the lesson takes 3 to 4 asks; at least half the marked lines and the final answer are the student's.

| Priority | Line | The ask | Why here |
|---|---|---|---|
| 1 | (c) "Probability of being a carrier = 2/3" (½, the final answer) | Value ask: 2/3 against 1/2, 1/4, 3/4 (or 1/3). Fits `mcq` with `bet`, `tiles`, or `two` (one student counts 2 of 4 cells, the other 2 of 3). | The trap of the question. Wrong options are mistake 1 and the neighbouring cells of the square. |
| 2 | (b) "Autosomal" (1) | `pick` on the pedigree: "Which affected person rules out X-linked?" Right: II-2. Tempting: III-1. | A real decision. (a) has just used both II-2 and III-1; only one of them works here (mistake 2). |
| 3 | (c) "I-1 = Aa; II-3 = Aa; II-4 = Aa" (1) | The genotype of II-3 (or II-4): Aa against "AA or Aa", AA, aa. | Mistakes 3 and 4. The line has three genotypes; ask one and let Sir write the other two by the same reasoning. |
| 4, optional | (c) "= 1/4 (25%)" (½) | `tiles`: 1/4 against 1/2, 3/4, 0 | Mistakes 5 and 6. Routine once the square is on the board, so it is the first ask to drop. |
| not asked as a verdict | (a) "Recessive" (1) | Sir shows it on the figure. If an ask is wanted, it is on the evidence, never on the word "recessive". | The stem prints the verdict. Both II-2 and III-1 are right evidence, so a `pick` here would need two correct targets. |

Sir writes without asking: the sentence in (a), the X-linked sentence in (b), the bracket in (c), the gametes and cells of the square, the ratio line, and the line "II-1 is unaffected, so he is AA or Aa…" (it must come after the 2/3 ask is answered, or it gives the answer away).

What is cut (the question does not ask for it): α and β thalassemia and their genes, how thalassemia differs from sickle-cell anaemia, the genotype of III-2, X-linked dominant and Y-linked inheritance, any other family.

## 8. Figures and tables

**Figure `pedigree`: the question's figure, an SVG computed in Python.** It must match page 12 of the bank exactly in structure and symbols (reviewer's list, item 11). Guide, section 6: symbols 26 units, filled = affected, generations I, II, III at the left, a number under each person, legend last.

| Person | Symbol | Position on the page image p012.png (centre, in pixels, read by eye; the artist measures again) |
|---|---|---|
| I-1 | open square (unaffected male) | (373, 267) |
| I-2 | open circle (unaffected female) | (481, 267) |
| II-1 | open square | (291, 363) |
| II-2 | filled circle (affected female) | (400, 363) |
| II-3 | open square | (508, 363) |
| II-4 | open circle; married in, not a child of I-1 and I-2 | (617, 363) |
| III-1 | filled square (affected male) | (535, 459) |
| III-2 | open circle | (590, 459) |

- Lines: a mating line I-1 to I-2, a drop from its middle (x ≈ 427) to a sibship bar from II-1 to II-3, a short drop to each of the three children. A mating line II-3 to II-4, a drop from its middle (x ≈ 563) to a sibship bar from III-1 to III-2. II-4 hangs from no bar.
- Labels: "I", "II", "III" in bold at the left (x ≈ 228); the numbers 1, 2 under generation I, 1, 2, 3, 4 under generation II, 1, 2 under generation III; the legend "Affected" (filled square) and "Unaffected" (open square) below.
- III-1 and III-2 sit close together on the page (55 pixels between centres against 109 in generation II). The spacing may be widened a little so that each is a comfortable tap target; the order, the lines and the symbols may not change.
- Parts: each person is one `data-p` part and one `data-pick` target (`I-1`, `I-2`, `II-1`, `II-2`, `II-3`, `II-4`, `III-1`, `III-2`). Each genotype label is a separate part, placed clear of the number under the symbol. A highlight ring for a person is a separate part too.

Hidden until Sir derives it or the ask is answered:

| Part | Shows | Not before |
|---|---|---|
| genotype of II-2, III-1 | aa | Sir reads "affected" in (a) |
| genotype of I-1, I-2 | Aa | the end of (a): "So the parents must be carriers" |
| ring on II-2 and I-1 | the father and daughter pair | the `pick` ask of (b) is answered |
| genotype of II-3, II-4 | Aa | the genotype ask of (c) is answered |
| genotype of II-1 | "AA or Aa" | the 2/3 ask is answered |
| genotype of III-2 | not shown at all | the question does not ask for it |

**Table: the Punnett square of Aa × Aa**, a `table` block (values in section 3): gametes A and a of one parent as `cols`, of the other as the first cell of each row; cells AA, Aa, Aa, aa. With `"hold": true` the two rows are written as Sir says them. The table must not be complete before a 1/4 ask, and the ratio line comes after the table.

**Fractions:** `{1/4} (25%)` and `{2/3}` as stacked fractions (guide, section 3).

**NCERT figures:** none goes on the board. Figure 4.13 "Symbols used in the human pedigree analysis" (page 72) was fetched and used as the reference for the symbols: square male, circle female, filled affected, a horizontal mating line, parents above and children below in order of birth from left to right. Figure 4.14, the sample pedigrees, has no picture in the table.

**What the board cannot do** (guide, section 6): the student cannot fill in a genotype on the pedigree or a cell of the square; he can only tap parts of the SVG. Striking out the aa cell of the table for II-1 is not a table feature; Sir says it, and the teachers' line "II-1 is unaffected, so he is AA or Aa…" carries it on the copy.

## 9. Checks

### The pedigree logic and both probabilities, in Python

The script tries every possible set of genotypes for the eight people under four modes of inheritance and keeps the sets that agree with the pedigree. It then counts the cross and simulates it.

```python
from fractions import Fraction as F
from itertools import product
import random

# The pedigree on page 12 of the bank (p012.png)
SEX = {'I-1':'M','I-2':'F','II-1':'M','II-2':'F','II-3':'M','II-4':'F','III-1':'M','III-2':'F'}
AFF = {'I-1':0,'I-2':0,'II-1':0,'II-2':1,'II-3':0,'II-4':0,'III-1':1,'III-2':0}
KIDS = {('I-1','I-2'):['II-1','II-2','II-3'], ('II-3','II-4'):['III-1','III-2']}
PEOPLE = list(SEX)

def auto_gams(g): return [g[0], g[1]]
def auto_child(f, m): return {''.join(sorted(a+b)) for a in auto_gams(f) for b in auto_gams(m)}
def aff_auto(g, mode): return (g == 'aa') if mode == 'AR' else ('A' in g)   # AD: A = disease allele

def x_geno(sex): return ['XAY','XaY'] if sex == 'M' else ['XAXA','XAXa','XaXa']
def x_alleles(g): return [c for c in g if c in 'Aa']                           # X-borne alleles
def aff_x(g, mode):
    al = x_alleles(g)
    return all(c == 'a' for c in al) if mode == 'XR' else ('A' in al)        # XD: A = disease allele
def x_child_ok(child, f, m, sex):
    ca, fa, ma = x_alleles(child), x_alleles(f), x_alleles(m)
    if sex == 'M': return ca[0] in ma                                         # son: X from mother only
    return any(sorted([fa[0], x]) == sorted(ca) for x in ma)                 # daughter: father's X + one of mother's

def consistent(mode):
    out = []
    if mode in ('AR','AD'):
        for gs in product(['AA','Aa','aa'], repeat=len(PEOPLE)):
            G = dict(zip(PEOPLE, gs))
            if any(aff_auto(G[p], mode) != bool(AFF[p]) for p in PEOPLE): continue
            if all(G[k] in auto_child(G[f], G[m]) for (f, m), ks in KIDS.items() for k in ks): out.append(G)
    else:
        for gs in product(*[x_geno(SEX[p]) for p in PEOPLE]):
            G = dict(zip(PEOPLE, gs))
            if any(aff_x(G[p], mode) != bool(AFF[p]) for p in PEOPLE): continue
            if all(x_child_ok(G[k], G[f], G[m], SEX[k]) for (f, m), ks in KIDS.items() for k in ks): out.append(G)
    return out

print('1. Which mode of inheritance fits the whole pedigree?')
for mode, name in [('AR','autosomal recessive'),('AD','autosomal dominant'),('XR','X-linked recessive'),('XD','X-linked dominant')]:
    sols = consistent(mode)
    print(f'   {name:20s}: {len(sols)} consistent genotype assignment(s)')
    if sols:
        for p in PEOPLE: print(f'      {p:6s} can be: {sorted({s[p] for s in sols})}')

print('2. Would III-1 alone (affected son, unaffected parents) rule out X-linked recessive?')
sub = [(f, m, k) for f in x_geno('M') for m in x_geno('F') for k in x_geno('M')
       if not aff_x(f,'XR') and not aff_x(m,'XR') and aff_x(k,'XR') and x_child_ok(k, f, m, 'M')]
print('   X-linked recessive assignments for II-3, II-4, III-1:', sub, '-> NOT ruled out by III-1')
sub2 = [(f, m, k) for f in x_geno('M') for m in x_geno('F') for k in x_geno('F')
        if not aff_x(f,'XR') and not aff_x(m,'XR') and aff_x(k,'XR') and x_child_ok(k, f, m, 'F')]
print('   X-linked recessive assignments for I-1, I-2, II-2 (affected daughter):', sub2, '-> ruled out by II-2')

print('3. The cross Aa x Aa')
cells = [''.join(sorted(a+b)) for a in 'Aa' for b in 'Aa']
print('   Punnett cells:', cells)
n = {g: cells.count(g) for g in ['AA','Aa','aa']}
print('   Genotypic ratio  AA : Aa : aa =', n['AA'], ':', n['Aa'], ':', n['aa'])
print('   Phenotypic ratio unaffected : affected =', n['AA']+n['Aa'], ':', n['aa'])
p_aff = F(n['aa'], 4); print('   P(next child of II-3 x II-4 affected) =', p_aff, '=', float(p_aff)*100, '%')
p_car = F(n['Aa'], n['AA']+n['Aa']); print('   P(II-1 is Aa | II-1 unaffected) =', p_car, '=', round(float(p_car), 4))

print('4. Simulation, 400000 children of Aa x Aa')
random.seed(4)
kids = [''.join(sorted(random.choice('Aa')+random.choice('Aa'))) for _ in range(400000)]
un = [k for k in kids if k != 'aa']
print('   affected fraction         =', round(kids.count('aa')/len(kids), 4))
print('   carriers among unaffected =', round(un.count('Aa')/len(un), 4))

print('5. The wrong answers (for the options)')
print('   carrier chance without removing aa      =', F(n['Aa'], 4))
print('   chance II-1 is AA given unaffected      =', F(n['AA'], n['AA']+n['Aa']))
print('   chance of an unaffected child           =', F(n['AA']+n['Aa'], 4))
print('   chance of an affected SON (1/4 x 1/2)   =', p_aff*F(1,2))
print('   two affected children in a row (1/4)^2  =', p_aff*p_aff)
print('   Aa x aa (II-4 taken as aa) affected     =', F([''.join(sorted(a+b)) for a in 'Aa' for b in 'aa'].count('aa'), 4))
print('   AA x Aa (one parent taken as AA) affected =', F([''.join(sorted(a+b)) for a in 'AA' for b in 'Aa'].count('aa'), 4))
print('   2/3 x 2/3 x 1/4 (parents not known to be carriers) =', F(2,3)*F(2,3)*F(1,4))

print('6. Marks: (a) 1 + (b) 1 + (c) 1 + 1/2 + 1/2 =', F(1)+F(1)+F(1)+F(1,2)+F(1,2))
```

Output:

```
1. Which mode of inheritance fits the whole pedigree?
   autosomal recessive : 4 consistent genotype assignment(s)
      I-1    can be: ['Aa']
      I-2    can be: ['Aa']
      II-1   can be: ['AA', 'Aa']
      II-2   can be: ['aa']
      II-3   can be: ['Aa']
      II-4   can be: ['Aa']
      III-1  can be: ['aa']
      III-2  can be: ['AA', 'Aa']
   autosomal dominant  : 0 consistent genotype assignment(s)
   X-linked recessive  : 0 consistent genotype assignment(s)
   X-linked dominant   : 0 consistent genotype assignment(s)
2. Would III-1 alone (affected son, unaffected parents) rule out X-linked recessive?
   X-linked recessive assignments for II-3, II-4, III-1: [('XAY', 'XAXa', 'XaY')] -> NOT ruled out by III-1
   X-linked recessive assignments for I-1, I-2, II-2 (affected daughter): [] -> ruled out by II-2
3. The cross Aa x Aa
   Punnett cells: ['AA', 'Aa', 'Aa', 'aa']
   Genotypic ratio  AA : Aa : aa = 1 : 2 : 1
   Phenotypic ratio unaffected : affected = 3 : 1
   P(next child of II-3 x II-4 affected) = 1/4 = 25.0 %
   P(II-1 is Aa | II-1 unaffected) = 2/3 = 0.6667
4. Simulation, 400000 children of Aa x Aa
   affected fraction         = 0.2503
   carriers among unaffected = 0.6653
5. The wrong answers (for the options)
   carrier chance without removing aa      = 1/2
   chance II-1 is AA given unaffected      = 1/3
   chance of an unaffected child           = 3/4
   chance of an affected SON (1/4 x 1/2)   = 1/8
   two affected children in a row (1/4)^2  = 1/16
   Aa x aa (II-4 taken as aa) affected     = 1/2
   AA x Aa (one parent taken as AA) affected = 0
   2/3 x 2/3 x 1/4 (parents not known to be carriers) = 1/9
6. Marks: (a) 1 + (b) 1 + (c) 1 + 1/2 + 1/2 = 4
```

What the output confirms, line of the teachers' answer by line:

| Teachers' line | Check | Result |
|---|---|---|
| (a) Recessive; II-2 and III-1 each have two unaffected parents | autosomal dominant: 0 sets fit | correct |
| (a) "So the parents must be carriers." | I-1, I-2, II-3, II-4 can only be Aa | correct |
| (b) Autosomal; affected daughter II-2, unaffected father I-1 | X-linked recessive: 0 sets fit, and the trio I-1, I-2, II-2 alone already gives 0 | correct |
| (c) I-1 = Aa; II-3 = Aa; II-4 = Aa | each has exactly one possible genotype | correct |
| (c) Aa × Aa → 1 AA : 2 Aa : 1 aa; affected child = 1/4 (25%) | counted and simulated (0.2503) | correct |
| (c) II-1 is AA or Aa; carrier = 2/3 | II-1 can be AA or Aa; 2 of 3 cells; simulated 0.6653 | correct |

### Board limits for the copy lines

```python
import re
def plain(t): return re.sub(r'\s+', ' ', re.sub(r'[*_{}^\\]', '', t)).strip()
copy = [
 ('point head', 48,  'Recessive'),
 ('point text', 200, 'II-2 is affected although both her parents (I-1 and I-2) are unaffected; similarly III-1 is affected though both parents (II-3 and II-4) are unaffected. So the parents must be carriers.'),
 ('point head', 48,  'Autosomal'),
 ('point text', 200, 'The affected daughter II-2 has an unaffected father (I-1).'),
 ('point head', 48,  'Not X-linked recessive'),
 ('point text', 200, 'In X-linked recessive inheritance, an affected daughter must receive the defective X from her father, who would then also be affected.'),
 ('write mark', 40,  '(c) I-1 = Aa; II-3 = Aa; II-4 = Aa'),
 ('write wrap', 130, '(both are unaffected but have an affected son, III-1 = aa)'),
 ('write',      40,  'Aa × Aa → 1 AA : 2 Aa : 1 aa'),
 ('write wrap', 130, 'So the probability of an affected child = {1/4} (25%)'),
 ('write wrap', 130, 'II-1 is unaffected, so he is AA or Aa from an Aa × Aa cross'),
 ('write mark', 40,  'Probability of being a carrier = {2/3}'),
 ('table cell', 28,  'II-3 (Aa) × II-4 (Aa)'),
 ('table foot', 60,  'AA, Aa: unaffected · aa: affected'),
]
for kind, lim, t in copy:
    n = len(plain(t)); print(f'{kind:11s} {n:3d} / {lim:3d}  {"ok" if n <= lim else "TOO LONG"}  {t[:60]}')
```

```
point head    9 /  48  ok  Recessive
point text  185 / 200  ok  II-2 is affected although both her parents (I-1 and I-2) are
point head    9 /  48  ok  Autosomal
point text   58 / 200  ok  The affected daughter II-2 has an unaffected father (I-1).
point head   22 /  48  ok  Not X-linked recessive
point text  134 / 200  ok  In X-linked recessive inheritance, an affected daughter must
write mark   34 /  40  ok  (c) I-1 = Aa; II-3 = Aa; II-4 = Aa
write wrap   58 / 130  ok  (both are unaffected but have an affected son, III-1 = aa)
write        28 /  40  ok  Aa × Aa → 1 AA : 2 Aa : 1 aa
write wrap   51 / 130  ok  So the probability of an affected child = {1/4} (25%)
write wrap   59 / 130  ok  II-1 is unaffected, so he is AA or Aa from an Aa × Aa cross
write mark   36 /  40  ok  Probability of being a carrier = {2/3}
table cell   21 /  28  ok  II-3 (Aa) × II-4 (Aa)
table foot   33 /  60  ok  AA, Aa: unaffected · aa: affected
```

The line "II-1 is unaffected, so he is AA or Aa from an Aa × Aa cross" holds a cross with no ratio in the same line; its result (2/3) is the next line. If the Biology check "a cross is followed by its result" objects, the writer keeps the two lines next to each other and does not reword the teachers' line.

### Facts against NCERT Class 12 Biology, Chapter 4

Read with `python3 pipeline/tools/ncert.py text BIO12L 4 --grep <word>` (words: halassemia, autosome, edigree, carrier, X-linked, heterozygous) and `… figures BIO12L 4`, `… fetch BIO12L 4 "4.13 Symbols"`.

| Statement in the question or answer | NCERT's words | Result |
|---|---|---|
| Stem: "Thalassemia is an autosome-linked recessive blood disease" | "Thalassemia : This is also an autosome-linked recessive blood disease transmitted from parents to the offspring when both the partners are unaffected carrier for the gene (or heterozygous)." | matches, word for word |
| Stem: "reduced synthesis of α or β globin chains leads to formation of abnormal haemoglobin and anaemia" | "…results in reduced rate of synthesis of one of the globin chains (α and β chains) that make up haemoglobin. This causes the formation of abnormal haemoglobin molecules resulting into anaemia…" | matches |
| (a) unaffected parents of an affected child "must be carriers" | "…when both the partners are unaffected carrier for the gene (or heterozygous)." For sickle-cell anaemia: "Heterozygous … individuals appear apparently unaffected but they are carrier of the disease". | matches; carrier = heterozygous = Aa |
| (b) in X-linked recessive inheritance an affected daughter needs an affected father | Haemophilia: "The possibility of a female becoming a haemophilic is extremely rare because mother of such a female has to be at least carrier and the father should be haemophilic". Colour blindness: "A daughter will not normally be colour blind, unless her mother is a carrier and her father is colour blind." | matches |
| The term "X-linked recessive" | "It is evident that this X-linked recessive trait shows transmission from carrier female to male progeny." | NCERT's own term |
| Pedigree symbols on the bank's page | Figure 4.13 "Symbols used in the human pedigree analysis" (page 72): square male, circle female, filled symbols affected, parents above and children below | matches |
| Aa × Aa → 1 AA : 2 Aa : 1 aa | Figure 4.4 (the Punnett square of a monohybrid cross) and its text: "1/4th of the random fertilisations lead to TT, 1/2 lead to Tt and 1/4th to tt … a 3:1 ratio, but a genotypic ratio of 1:2:1." | matches |
| Spellings: Thalassemia, haemoglobin, anaemia | the same in NCERT; none is on the subject's `never_on_screen` list | correct |

The figure on the bank's page was opened and compared with `figure_needs` in `question.json`: eight people, the same sexes, the same two affected (II-2, III-1), II-4 married in. They agree.

## 10. Words a student may not know

| Word | Meaning for the word card |
|---|---|
| Thalassemia | An inherited blood disease in which one of the globin chains of haemoglobin is made at a reduced rate. |
| Globin chain (α, β) | The protein chains that make up haemoglobin. |
| Anaemia | Too little working haemoglobin in the blood. |
| Pedigree | A family tree that shows who has a trait, generation by generation. |
| Affected / unaffected | Shows the disorder (filled symbol) / does not show it (open symbol). |
| Autosome | Any chromosome other than the sex chromosomes X and Y. |
| Autosome-linked (autosomal) | The gene lies on an autosome, so sons and daughters inherit it in the same way. |
| X-linked | The gene lies on the X chromosome. |
| Recessive | An allele that shows only when both copies are the same (aa). |
| Carrier | An unaffected person who has one copy of the recessive allele (Aa) and can pass it on. |
| Heterozygous | Having two different alleles of a gene (Aa). |
| Genotype | The alleles a person has for a gene: AA, Aa or aa. |
| I-1, II-3 | The way a person is named in a pedigree: generation in Roman numerals, then the number from the left. |
