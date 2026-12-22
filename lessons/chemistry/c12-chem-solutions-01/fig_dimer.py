#!/usr/bin/env python3
"""Figure `dimer` for c12-chem-solutions-01: two ethanoic acid molecules in benzene held by two hydrogen bonds.
NCERT Class 12 Chemistry, Ch 1, Section 1.7, page 24 (unnumbered picture, CHE12L ch01 p024), redrawn by hand:
smiles.py cannot draw hydrogen bonds.

usage: python3 lessons/chemistry/c12-chem-solutions-01/fig_dimer.py     # checks the figure, writes fig_dimer.svg
       … fig_dimer.py --write                                           # also puts it into lesson.json → figures.dimer

Parts, in the order Sir reaches them (m1 is shown in s02 as Sir names ethanoic acid; m2, hb, lbl only at the praise of ask s03, `ok:`):
  m1   left molecule (blue s1/t1)  CH3–C(=O)–O–H  (C=O up, O–H down, H pointing right)
  m2   right molecule (orange s2/t2) C–CH3, the same molecule turned through 180°  (O–H up, H pointing left; C=O down)
  hb   the two hydrogen bonds, dotted, purple (s5):  top  O(left C=O) ···· H–O(right)
                                                   bottom O–H(left) ···· O(right C=O)
  lbl  green (t3) label under the drawing: "2 molecules → 1 particle"
The two –COOH groups close an 8-membered ring: C, O, H, O, C, O, H, O.
Never written on the figure: the words for the pairing, or the equation 2CH3COOH ⇌ (CH3COOH)2.
"""
import math, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
W, H = 400, 152
MARGIN = 8
# colour (figure-guide.md, "Colour"): m1 blue 1, m2 orange 2, hydrogen bonds purple 5, label green 3
C_M1, C_M2, C_HB, C_LBL = 1, 2, 5, 3
SUB_DY, SUB_SIZE = 5.0, 15       # lowered 3 of CH3: 5 px down, 15 px (smallest text allowed)
BASE = 6.5                       # a 19 px letter centred at y has its baseline at y + 6.5
GAP = 10.5                       # a bond stops this far from the centre of a letter

CX, CY = 200.0, 62.0             # centre of the ring (centre of symmetry)
DX_C, DX_O, DX_H, DY_O = 82.0, 46.0, 15.0, 40.0
# left molecule (m1); the right molecule is its image through the centre (x, y) → (2CX − x, 2CY − y)
L = dict(C=(CX - DX_C, CY), O_dbl=(CX - DX_O, CY - DY_O), O_oh=(CX - DX_O, CY + DY_O), H=(CX - DX_H, CY + DY_O))
inv = lambda p: (2 * CX - p[0], 2 * CY - p[1])
R = {k: inv(v) for k, v in L.items()}
ME_BOND = 30.0                   # C–CH3 bond: from the C, this long, then the CH3 text

f1 = lambda x: f'{x:.1f}'.rstrip('0').rstrip('.')

def seg(a, b, ga=GAP, gb=GAP, off=0.0):
    """a line from letter a to letter b, cut short at both letters, shifted sideways by off"""
    dx, dy = b[0] - a[0], b[1] - a[1]; d = math.hypot(dx, dy); ux, uy = dx / d, dy / d; nx, ny = -uy, ux
    p = (a[0] + ux * ga + nx * off, a[1] + uy * ga + ny * off); q = (b[0] - ux * gb + nx * off, b[1] - uy * gb + ny * off)
    return p, q

def line(a, b, ga=GAP, gb=GAP, off=0.0, style='', cls='ln'):
    p, q = seg(a, b, ga, gb, off)
    st = f' style="{style}"' if style else ''
    return f'<path class="{cls}"{st} d="M{f1(p[0])} {f1(p[1])}L{f1(q[0])} {f1(q[1])}"/>'

def atom(sym, p, cls='lb'):
    return f'<text class="{cls}" x="{f1(p[0])}" y="{f1(p[1] + BASE)}" text-anchor="middle">{sym}</text>'

CH3 = f'CH<tspan dy="{f1(SUB_DY)}" style="font-size:{SUB_SIZE}px">3</tspan>'

def molecule(M, side, n):
    """side −1: the left molecule (CH3 to the left of C), +1: the right one; n: its palette colour"""
    lc, tc = f'ln s{n}', f'lb t{n}'
    c = M['C']; me_end = (c[0] + side * (GAP + ME_BOND), c[1])
    anchor = 'end' if side < 0 else 'start'
    s = [atom('C', c, tc),
         f'<path class="{lc}" d="M{f1(c[0] + side * GAP)} {f1(c[1])}L{f1(me_end[0])} {f1(me_end[1])}"/>',
         f'<text class="{tc}" x="{f1(me_end[0] + side * 4)}" y="{f1(c[1] + BASE)}" text-anchor="{anchor}">{CH3}</text>',
         # C=O: two lines, one each side of the C→O axis
         line(c, M['O_dbl'], off=-2.6, cls=lc), line(c, M['O_dbl'], off=2.6, cls=lc), atom('O', M['O_dbl'], tc),
         # C–O–H
         line(c, M['O_oh'], cls=lc), atom('O', M['O_oh'], tc),
         line(M['O_oh'], M['H'], ga=9.0, gb=8.0, cls=lc), atom('H', M['H'], tc)]
    return ''.join(s)

def hbond(o, h):
    """dotted O····H in palette colour C_HB; round dots"""
    return line(o, h, ga=GAP, gb=8.0, style='stroke-width:3.4;stroke-dasharray:0.1 6.2', cls=f'ln s{C_HB}')

LBL_Y = 136.0

def build():
    s = [f'<svg viewBox="0 0 {W} {H}" xmlns="http://www.w3.org/2000/svg" role="img" '
         f'aria-label="Two ethanoic acid molecules in benzene facing each other, held by two hydrogen bonds">',
                  f'<g data-p="m1">{molecule(L, -1, C_M1)}</g>',
         f'<g data-p="m2">{molecule(R, +1, C_M2)}</g>',
         f'<g data-p="hb">{hbond(L["O_dbl"], R["H"])}{hbond(R["O_dbl"], L["H"])}</g>',
         f'<text data-p="lbl" class="lb t{C_LBL}" x="{f1(CX)}" y="{f1(LBL_Y)}" text-anchor="middle">2 molecules → 1 particle</text>',
         '</svg>']
    return ''.join(s)

def check(svg):
    bad = []; ok = lambda cond, msg: None if cond else bad.append(msg)
    ok(f'viewBox="0 0 {W} {H}"' in svg and 150 <= H <= 240, 'viewBox 400 × 150..240')
    ok(not re.search(r'<script|\son\w+\s*=|javascript:|<foreignObject|href\s*=', svg, re.I), 'no scripts or links')
    ok(not re.search(r'[ऀ-ॿ]', svg), 'English only')
    ok(not re.search(r'dimer|associat|pair|⇌|\(CH', svg, re.I), 'no giveaway words or the equation')
    ok('CH3' not in svg, 'CH3 written with a real subscript')
    names = re.findall(r'data-p="([^"]+)"', svg)
    ok(names == ['m1', 'm2', 'hb', 'lbl'], f'parts {names}')
    ok('data-on' not in svg, 'nothing is there from the start')
    # chemistry: each molecule C2H4O2 drawn as CH3, C, 2 O, 1 H; the ring is 8 atoms; each H-bond goes O(C=O) to H(O–H) of the other
    for M in (L, R):
        ok(abs(math.dist(M['O_dbl'], M['C']) - math.dist(M['O_oh'], M['C'])) < 1e-6, 'C–O bonds equal')
    ok(all(abs(inv(L[k])[0] - R[k][0]) < 1e-9 for k in L), 'right molecule is the left turned through 180°')
    ok(L['O_dbl'][1] == R['H'][1] and R['O_dbl'][1] == L['H'][1], 'each H-bond is straight O····H–O')
    ring = [L['C'], L['O_dbl'], R['H'], R['O_oh'], R['C'], R['O_dbl'], L['H'], L['O_oh']]
    ok(len(set(ring)) == 8, '8-membered ring')
    # inside the canvas: rough text widths (Caveat 19 px ≈ 9 px a letter)
    left_text = L['C'][0] - GAP - ME_BOND - 4 - 3 * 10
    ok(left_text >= MARGIN and 2 * CX - left_text <= W - MARGIN, f'CH3 text inside the margin ({left_text:.0f})')
    ok(L['O_dbl'][1] - 13 >= MARGIN and LBL_Y + 6 <= H - MARGIN, 'top O and label inside the margin')
    ok('shoe' not in svg, 'no analogy picture: every shape is from the question (teachers, 21 Dec 2026)')
    return bad

if __name__ == '__main__':
    svg = build(); bad = check(svg)
    if bad: print('\n'.join('FAIL: ' + b for b in bad)); sys.exit(1)
    out = os.path.join(HERE, 'fig_dimer.svg'); open(out, 'w').write(svg + '\n'); print('wrote', out, '· checks pass')
    if '--write' in sys.argv:
        import json
        p = os.path.join(HERE, 'lesson.json'); Lj = json.load(open(p))
        Lj['figures']['dimer'] = svg; json.dump(Lj, open(p, 'w'), ensure_ascii=False, indent=1); open(p, 'a').write('\n')
        print('figure dimer written into lesson.json')
