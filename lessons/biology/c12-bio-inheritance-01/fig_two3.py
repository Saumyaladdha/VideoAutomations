#!/usr/bin/env python3
"""Figure `two3` for c12-bio-inheritance-01 (visual rework): why II-1's carrier chance is 2/3.
The four cells of Aa x Aa (AA, Aa, Aa, aa); the aa cell is struck out because II-1 is shown unaffected;
of the three cells left, two are Aa (carriers): 2/3. Pinned at the top of the last section (c3), after the ask, and built
part by part as Sir says it (the head, with the gametes A / a of each parent, is on from the start): the four cells (c00 c01 c10 c11), the strike (cut), why (why), 3 left (left), = 2/3 (ans).
Colours as the pedigree's genotype labels: AA blue (1), Aa orange (2), aa crimson (4); the strike is red (the trap).

Figure polish: the gametes are drawn as gametes (the father I-1's two kinds of sperm along the top, the mother I-2's two kinds
of egg down the side, each carrying its allele letter), and every cell is a rounded tile that holds the son it stands for
(a face from the scene kit, pipeline/tools/scene.py): three healthy boys (AA, Aa, Aa) and one pale, unwell boy (aa), who is
the one struck out. Part names, labels, numbers and colours are the same as before.
usage: python3 lessons/biology/c12-bio-inheritance-01/fig_two3.py   -> writes fig_two3.svg (make_lesson.py reads it)
"""
import os, sys
from fractions import Fraction
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', '..', '..', 'pipeline', 'tools'))
import scene as K
W, H = 400, 212
CELLS = [['AA', 'Aa'], ['Aa', 'aa']]
COL = {'AA': 1, 'Aa': 2, 'aa': 4}
X0, Y0, C = 50, 62, 66                      # grid origin and cell side (visual review fix 4: moved right and down for the gametes)
PAD = 2.5                                   # each tile sits this far inside its cell, so the four read as four
left = [g for row in CELLS for g in row if g != 'aa']
p = Fraction(sum(g == 'Aa' for g in left), len(left)); assert p == Fraction(2, 3)
f = lambda v: f'{v:.1f}'.rstrip('0').rstrip('.')

def sperm(cx, cy, g):
    """A sperm swimming down into the grid: an oval head that carries the allele, a short middle piece and a wavy tail."""
    hx = cx + 6
    tail = f'M{f(hx - 11)} {f(cy)}q-3.5 -6 -7 0t-7 0t-7 0'
    return (f'<path d="{tail}" style="fill:none;stroke:{K.C[1]};stroke-width:2.2;stroke-linecap:round"/>'
            f'<path d="M{f(hx - 15)} {f(cy)}H{f(hx - 9)}" style="fill:none;stroke:{K.C[1]};stroke-width:4.4;stroke-linecap:round"/>'
            f'<ellipse cx="{f(hx)}" cy="{f(cy)}" rx="11.5" ry="10" style="fill:url(#two3-sp);stroke:{K.C[1]};stroke-width:2.2"/>'
            f'<text class="lb" style="font-size:18px" x="{f(hx)}" y="{f(cy + 6)}" text-anchor="middle">{g}</text>')

def egg(cx, cy, g):
    """An egg: a large round cell with its clear outer coat, carrying the allele."""
    return (f'<circle cx="{f(cx)}" cy="{f(cy)}" r="14" style="fill:#FFF6E0;stroke:{K.C[8]};stroke-width:1.4;stroke-dasharray:2.4 2.2;opacity:.9"/>'
            f'<circle cx="{f(cx)}" cy="{f(cy)}" r="11.3" style="fill:url(#two3-egg);stroke:{K.C[8]};stroke-width:2.2"/>'
            f'<text class="lb" style="font-size:18px" x="{f(cx)}" y="{f(cy + 6)}" text-anchor="middle">{g}</text>')

def son(cx, yb, g):
    """The son a cell stands for: healthy (AA, Aa) or pale and unwell (aa)."""
    if g == 'aa': return K.bust(cx, yb, 9.6, hair='short', top=4, mood='worried', skin='#F4E6D8')
    return K.bust(cx, yb, 9.6, hair='short', top=COL[g], mood='happy' if g == 'AA' else 'smile', skin='medium')

out = [f'<svg viewBox="0 0 {W} {H}" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Aa x Aa: AA, Aa, Aa, aa; aa struck out; 2 of 3 are carriers">']
out.append('<defs>'
           '<radialGradient id="two3-sp" cx=".35" cy=".3" r=".8"><stop offset="0" stop-color="#FFFFFF"/><stop offset="1" stop-color="#BFDcF5"/></radialGradient>'
           '<radialGradient id="two3-egg" cx=".35" cy=".3" r=".8"><stop offset="0" stop-color="#FFFFFF"/><stop offset="1" stop-color="#F6C9E3"/></radialGradient>'
           '<linearGradient id="two3-shine" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#fff" stop-opacity=".85"/><stop offset=".6" stop-color="#fff" stop-opacity="0"/></linearGradient>'
           '</defs>')
# visual review fix 4: the cross of I-1 x I-2 with its gametes, as in the s07 table (part head, on from the start)
head = f'<text class="lb" x="{X0-26}" y="{Y0-38}">I-1 (Aa) × I-2 (Aa)</text>'
for i, g in enumerate('Aa'):
    head += sperm(X0 + i * C + C / 2, Y0 - 15, g)          # the father's sperm: one kind above each column
    head += egg(X0 - 19, Y0 + i * C + C / 2, g)            # the mother's eggs: one kind beside each row
out.append(f'<g data-p="head" data-on>{head}</g>')
for r, row in enumerate(CELLS):
    for c, g in enumerate(row):
        x, y = X0 + c * C, Y0 + r * C; k = COL[g]; s = C - 2 * PAD
        out.append(f'<g data-p="c{r}{c}"><rect class="ln s{k} f{k} dep" x="{f(x + PAD)}" y="{f(y + PAD)}" width="{f(s)}" height="{f(s)}" rx="9"/>'
                   f'<rect x="{f(x + PAD + 2)}" y="{f(y + PAD + 2)}" width="{f(s - 4)}" height="{f(s - 4)}" rx="7" style="fill:url(#two3-shine)"/>'
                   f'{son(x + C / 2, y + 37.5, g)}</g>')
xa, ya = X0 + C, Y0 + C
out.append(f'<g data-p="cut"><path class="ray" d="M{xa+10} {ya+10}L{xa+C-10} {ya+C-10}M{xa+C-10} {ya+10}L{xa+10} {ya+C-10}"/></g>')
for r, row in enumerate(CELLS):        # labels on top of the strike, with a white halo so "aa" stays readable
    for c, g in enumerate(row):
        x, y = X0 + c * C, Y0 + r * C; k = COL[g]
        out.append(f'<text data-p="c{r}{c}" class="lb t{k}" style="paint-order:stroke;stroke:#fff;stroke-width:5px" x="{x + C/2}" y="{y + C - 7}" text-anchor="middle">{g}</text>')
TX = X0 + 2 * C + 22
out.append(f'<text data-p="why" class="lb r" x="{TX}" y="{ya+C/2+4}">aa: not possible,</text>')
out.append(f'<text data-p="why" class="lb r" x="{TX}" y="{ya+C/2+24}">II-1 is unaffected</text>')
out.append(f'<text data-p="left" class="lb" x="{TX}" y="{Y0+20}">3 cells left</text>')
out.append(f'<text data-p="left" class="lb t2" x="{TX}" y="{Y0+42}">2 of them Aa</text>')
out.append(f'<text data-p="ans" class="lb g" style="font-size:30px" x="{TX+150}" y="{Y0+34}" text-anchor="middle">= {p.numerator}/{p.denominator}</text>')
out.append('</svg>')
open(os.path.join(HERE, 'fig_two3.svg'), 'w').write(''.join(out) + '\n')
print('wrote fig_two3.svg')
